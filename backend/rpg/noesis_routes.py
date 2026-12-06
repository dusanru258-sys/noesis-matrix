"""FastAPI routes for NOESIS MATRIX (《智域矩阵》) RPG campaign & tactical battle engine."""

from __future__ import annotations

import json
from sqlite3 import Connection
from typing import Literal
from uuid import uuid4
from pathlib import Path, PureWindowsPath

from fastapi import APIRouter, HTTPException, Request, File, Form, UploadFile
from pydantic import BaseModel, ConfigDict, Field

from ..db import connection
from . import noesis_catalog, noesis_engine
from . import noesis_ingest
from ..model_config import resolve_llm_config

router = APIRouter(prefix="/rpg/noesis", tags=["Noesis Matrix RPG"])


class _NoesisBody(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)


class LanguageRequest(_NoesisBody):
    lang: Literal["zh", "en"]


class CreateCampaignRequest(_NoesisBody):
    lang: Literal["zh", "en"] = "zh"
    faction_id: Literal["lumina", "axiom", "arbiter"] = "lumina"
    course_source: Literal["builtin"] = "builtin"
    difficulty: Literal["beginner", "standard"] = "beginner"
    course_title: str | None = None


class NodeActionRequest(_NoesisBody):
    chapter_id: str | None = None
    node_id: str


class NodeQuizActionRequest(_NoesisBody):
    chapter_id: str | None = None
    node_id: str
    question_id: str | None = None
    choice_index: int | None = Field(default=None, ge=0, le=3)


class RiftClearRequest(_NoesisBody):
    rift_id: str | None = None
    node_id: str | None = None
    question_id: str | None = None
    choice_index: int | None = Field(default=None, ge=0, le=3)


class RecruitRequest(_NoesisBody):
    ally_id: str
    answers: list[int] | None = None


class SquadRequest(_NoesisBody):
    ally_id: str | None = None


class BattleStartRequest(_NoesisBody):
    chapter_id: str | None = None
    node_id: str
    mode: Literal["standard", "boss", "invasion"] = "standard"


class BattleInsightRequest(_NoesisBody):
    mode: Literal["hint", "omni_insight"] = "hint"


class BattleTurnRequest(_NoesisBody):
    action: Literal["standard", "defend", "ultimate", "ally_assist"] = "standard"
    choice_index: int = Field(ge=0, le=3)


class SwitchFactionRequest(_NoesisBody):
    faction_id: Literal["lumina", "axiom", "arbiter"]


def _load_campaign(conn: Connection, campaign_id: str, lang: str = "zh") -> dict:
    row = conn.execute(
        "SELECT id, faction_id, course_title, state_json FROM noesis_campaigns WHERE id=?",
        (campaign_id,),
    ).fetchone()
    if row is None:
        raise HTTPException(404, f"Campaign not found: {campaign_id}" if lang == "en" else f"找不到智域矩阵战役：{campaign_id}")
    return json.loads(row["state_json"])


def _save_campaign(conn: Connection, campaign_id: str, state: dict) -> None:
    conn.execute(
        """UPDATE noesis_campaigns
           SET faction_id=?, course_title=?, state_json=?, updated_at=strftime('%Y-%m-%dT%H:%M:%fZ','now')
           WHERE id=?""",
        (state["faction_id"], state["course_title"], json.dumps(state, ensure_ascii=False), campaign_id),
    )


def _resolve_chapter_id(state: dict, chapter_id: str | None, node_id: str) -> str:
    if chapter_id:
        return chapter_id
    ch, _ = noesis_engine._find_node_anywhere(state, node_id)
    return ch["id"]


def _translate_error(exc: noesis_engine.NoesisError) -> HTTPException:
    return HTTPException(exc.status_code, exc.detail)


@router.get("/catalog")
def get_catalog(lang: Literal["zh", "en"] = "zh"):
    """Return static Noesis Matrix catalog: factions, allies, bosses and the English starter course."""
    return noesis_catalog.get_catalog_payload(lang)


@router.post("/campaigns", status_code=201)
def create_campaign(body: CreateCampaignRequest, request: Request):
    """Create a new Noesis Matrix campaign from the bilingual English starter course."""
    try:
        state = noesis_engine.create_campaign(
            faction_id=body.faction_id, course_title=body.course_title,
            content_lang=body.lang, difficulty=body.difficulty,
        )
    except noesis_engine.NoesisError as exc:
        raise _translate_error(exc) from None

    with connection(request.app, write=True) as conn:
        campaign_id = f"nm-{uuid4().hex[:12]}"
        conn.execute(
            """INSERT INTO noesis_campaigns(id, faction_id, course_title, state_json)
               VALUES(?, ?, ?, ?)""",
            (campaign_id, state["faction_id"], state["course_title"], json.dumps(state, ensure_ascii=False)),
        )
        if request.app.state.noesis_dev:
            from .noesis_dev import register_save
            register_save(conn, campaign_id, state)
        return noesis_engine.build_campaign_view(campaign_id, state)


@router.get('/upload-options')
def upload_options():
    config = resolve_llm_config()
    vision = bool(config and config.get('provider') != 'deepseek' and 'deepseek' not in config['model'].lower())
    extensions = sorted(noesis_ingest.SUPPORTED_SUFFIXES)
    if not vision:
        extensions = [s for s in extensions if s not in {'.png', '.jpg', '.jpeg', '.webp'}]
    return dict(enabled=True, generation_mode='ai' if config else 'local', vision=vision,
                extensions=extensions, max_files=3, max_file_bytes=noesis_ingest.MAX_UPLOAD_FILE_BYTES,
                max_total_bytes=20 * 1024 * 1024)


@router.post('/ingest', status_code=202)
async def ingest_course_files(request: Request, files: list[UploadFile] = File(...),
                              faction_id: Literal['lumina', 'axiom', 'arbiter'] = Form('lumina'),
                              course_title: str = Form('', max_length=120),
                              lang: Literal['zh', 'en'] = Form('zh'),
                              difficulty: Literal['beginner', 'standard'] = Form('beginner')):
    payload = []
    total = 0
    try:
        if not 1 <= len(files) <= 3:
            raise HTTPException(422, '请选择 1 至 3 个文件。 / Choose 1 to 3 files.')
        options = upload_options()
        for upload in files:
            name = PureWindowsPath(upload.filename or 'course.txt').name[:160]
            if Path(name).suffix.lower() not in options['extensions']:
                raise HTTPException(415, '请选择 PDF、PPTX、DOCX、TXT 或 MD；图片需要视觉模型。 / Use PDF, PPTX, DOCX, TXT or MD; images need a vision model.')
            content = bytearray()
            while chunk := await upload.read(64 * 1024):
                content.extend(chunk)
                total += len(chunk)
                if len(content) > options['max_file_bytes'] or total > options['max_total_bytes']:
                    raise HTTPException(413, '单文件最多 10 MB，合计最多 20 MB。 / Maximum 10 MB per file, 20 MB total.')
            if not content:
                raise HTTPException(422, '文件内容为空。 / The file is empty.')
            payload.append((name, bytes(content)))
        try:
            job_id = noesis_ingest.start_ingest_job(request.app, files_payload=payload, faction_id=faction_id,
                                                   course_title=course_title, lang=lang, difficulty=difficulty)
        except noesis_engine.NoesisError as exc:
            raise _translate_error(exc) from None
        return noesis_ingest.get_ingest_job(job_id, app=request.app)
    finally:
        for upload in files:
            await upload.close()


@router.get('/ingest/{job_id}')
def poll_ingest_job(job_id: str, request: Request, lang: Literal['zh', 'en'] | None = None):
    job = noesis_ingest.get_ingest_job(job_id, lang=lang, app=request.app)
    if job is None:
        raise HTTPException(404, '导入任务已失效，请重新上传。 / This import expired; please upload again.')
    return job


@router.get("/campaigns/{campaign_id}")
def get_campaign(campaign_id: str, request: Request, lang: Literal["zh", "en"] = "zh"):
    """Read current full campaign snapshot."""
    with connection(request.app) as conn:
        state = _load_campaign(conn, campaign_id, lang)
        return noesis_engine.build_campaign_view(campaign_id, state)


@router.post("/campaigns/{campaign_id}/language")
def set_campaign_language(campaign_id: str, body: LanguageRequest, request: Request):
    """Switch the campaign language in place, including an ongoing battle."""
    with connection(request.app, write=True) as conn:
        state = _load_campaign(conn, campaign_id, body.lang)
        noesis_engine.switch_language(state, body.lang)
        _save_campaign(conn, campaign_id, state)
        view = noesis_engine.build_campaign_view(campaign_id, state)
        settled = state.get("settled_battle")
        view["settled_battle"] = noesis_engine.sanitize_battle(state, settled) if settled else None
        return view


@router.post("/campaigns/{campaign_id}/comprehend")
def comprehend_node(campaign_id: str, body: NodeActionRequest, request: Request):
    """Mark a node as pre-studied via its Four-Stage Manual, unlocking downstream paths & awarding credits."""
    with connection(request.app, write=True) as conn:
        state = _load_campaign(conn, campaign_id)
        try:
            ch_id = _resolve_chapter_id(state, body.chapter_id, body.node_id)
            result = noesis_engine.comprehend_node(state, ch_id, body.node_id)
        except noesis_engine.NoesisError as exc:
            raise _translate_error(exc) from None
        _save_campaign(conn, campaign_id, state)
        return {"result": result, "campaign": noesis_engine.build_campaign_view(campaign_id, state)}


@router.post("/campaigns/{campaign_id}/train")
def train_node(campaign_id: str, body: NodeQuizActionRequest, request: Request):
    """Train a node (via answer quiz or direct drill) up to Lv.3 mastery cap."""
    with connection(request.app, write=True) as conn:
        state = _load_campaign(conn, campaign_id)
        try:
            ch_id = _resolve_chapter_id(state, body.chapter_id, body.node_id)
            result = noesis_engine.train_node(
                state,
                ch_id,
                body.node_id,
                question_id=body.question_id,
                choice_index=body.choice_index,
            )
        except noesis_engine.NoesisError as exc:
            raise _translate_error(exc) from None
        _save_campaign(conn, campaign_id, state)
        return {"result": result, "campaign": noesis_engine.build_campaign_view(campaign_id, state)}


@router.post("/campaigns/{campaign_id}/mine")
def mine_node(campaign_id: str, body: NodeQuizActionRequest, request: Request):
    """Harvest Compute Credits at a mine facility node."""
    with connection(request.app, write=True) as conn:
        state = _load_campaign(conn, campaign_id)
        try:
            ch_id = _resolve_chapter_id(state, body.chapter_id, body.node_id)
            result = noesis_engine.mine_node(
                state,
                ch_id,
                body.node_id,
                question_id=body.question_id,
                choice_index=body.choice_index,
            )
        except noesis_engine.NoesisError as exc:
            raise _translate_error(exc) from None
        _save_campaign(conn, campaign_id, state)
        return {"result": result, "campaign": noesis_engine.build_campaign_view(campaign_id, state)}


@router.post("/campaigns/{campaign_id}/rift-clear")
def clear_rift(campaign_id: str, request: Request, body: RiftClearRequest | None = None):
    """Purify a Weakness Rift (double reputation for Arbiter faction)."""
    req = body or RiftClearRequest()
    with connection(request.app, write=True) as conn:
        state = _load_campaign(conn, campaign_id)
        try:
            result = noesis_engine.clear_rift(
                state,
                rift_id=req.rift_id,
                node_id=req.node_id,
                question_id=req.question_id,
                choice_index=req.choice_index,
            )
        except noesis_engine.NoesisError as exc:
            raise _translate_error(exc) from None
        _save_campaign(conn, campaign_id, state)
        return {"result": result, "campaign": noesis_engine.build_campaign_view(campaign_id, state)}


@router.post("/campaigns/{campaign_id}/recruit")
def recruit_ally(campaign_id: str, body: RecruitRequest, request: Request):
    """Recruit a neutral specialist or cross-faction commander (optionally verifying 2-question trial)."""
    with connection(request.app, write=True) as conn:
        state = _load_campaign(conn, campaign_id)
        try:
            result = noesis_engine.recruit_ally(state, body.ally_id, answers=body.answers)
        except noesis_engine.NoesisError as exc:
            raise _translate_error(exc) from None
        _save_campaign(conn, campaign_id, state)
        return {"result": result, "campaign": noesis_engine.build_campaign_view(campaign_id, state)}


@router.post("/campaigns/{campaign_id}/squad")
def update_squad(campaign_id: str, body: SquadRequest, request: Request):
    """Equip or unequip a recruited ally into the active tactical squad."""
    with connection(request.app, write=True) as conn:
        state = _load_campaign(conn, campaign_id)
        try:
            result = noesis_engine.equip_squad(state, body.ally_id)
        except noesis_engine.NoesisError as exc:
            raise _translate_error(exc) from None
        _save_campaign(conn, campaign_id, state)
        return {"result": result, "campaign": noesis_engine.build_campaign_view(campaign_id, state)}


@router.post("/campaigns/{campaign_id}/battle/start")
def battle_start(campaign_id: str, body: BattleStartRequest, request: Request):
    """Initialize a tactical turn-based encounter with telegraphed enemy_intent."""
    with connection(request.app, write=True) as conn:
        state = _load_campaign(conn, campaign_id)
        try:
            ch_id = _resolve_chapter_id(state, body.chapter_id, body.node_id)
            battle = noesis_engine.start_battle(state, ch_id, body.node_id, mode=body.mode)
        except noesis_engine.NoesisError as exc:
            raise _translate_error(exc) from None
        _save_campaign(conn, campaign_id, state)
        return {
            "battle": battle,
            "enemy_intent": battle["enemy_intent"],
            "campaign": noesis_engine.build_campaign_view(campaign_id, state),
        }


@router.post("/campaigns/{campaign_id}/battle/insight")
def battle_insight(campaign_id: str, request: Request, body: BattleInsightRequest | None = None):
    """Pre-answer tactical insight: eliminate 1 wrong option & reveal intuition (or arm Lumina Omni-Insight)."""
    req = body or BattleInsightRequest()
    with connection(request.app, write=True) as conn:
        state = _load_campaign(conn, campaign_id)
        try:
            result = noesis_engine.use_battle_insight(state, mode=req.mode)
        except noesis_engine.NoesisError as exc:
            raise _translate_error(exc) from None
        _save_campaign(conn, campaign_id, state)
        return {
            "insight": result,
            "battle": result["battle"],
            "enemy_intent": result["battle"]["enemy_intent"],
            "campaign": noesis_engine.build_campaign_view(campaign_id, state),
        }


@router.post("/campaigns/{campaign_id}/battle/turn")
def battle_turn(campaign_id: str, body: BattleTurnRequest, request: Request):
    """Resolve one tactical turn with structured `turn_events` and next `enemy_intent`."""
    with connection(request.app, write=True) as conn:
        state = _load_campaign(conn, campaign_id)
        try:
            outcome = noesis_engine.resolve_battle_turn(state, body.action, body.choice_index)
        except noesis_engine.NoesisError as exc:
            raise _translate_error(exc) from None
        _save_campaign(conn, campaign_id, state)
        return {
            "battle": outcome["battle"],
            "enemy_intent": outcome["enemy_intent"],
            "turn_events": outcome["turn_events"],
            "campaign": noesis_engine.build_campaign_view(campaign_id, state),
        }


@router.post("/campaigns/{campaign_id}/battle/retreat")
def battle_retreat(campaign_id: str, request: Request):
    """Safely withdraw from an ongoing battle."""
    with connection(request.app, write=True) as conn:
        state = _load_campaign(conn, campaign_id)
        try:
            result = noesis_engine.retreat_battle(state)
        except noesis_engine.NoesisError as exc:
            raise _translate_error(exc) from None
        _save_campaign(conn, campaign_id, state)
        return {"result": result, "campaign": noesis_engine.build_campaign_view(campaign_id, state)}


@router.post("/campaigns/{campaign_id}/switch-faction")
def switch_faction(campaign_id: str, body: SwitchFactionRequest, request: Request):
    """Switch active faction cleanly (for evaluation or changing study cadence)."""
    with connection(request.app, write=True) as conn:
        state = _load_campaign(conn, campaign_id)
        try:
            result = noesis_engine.switch_faction(state, body.faction_id)
        except noesis_engine.NoesisError as exc:
            raise _translate_error(exc) from None
        _save_campaign(conn, campaign_id, state)
        return {"result": result, "campaign": noesis_engine.build_campaign_view(campaign_id, state)}
