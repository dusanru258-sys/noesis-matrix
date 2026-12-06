"""English localization catalog and runtime translation helpers for NOESIS MATRIX."""

from __future__ import annotations

from copy import deepcopy
from typing import Any

DEFAULT_COURSE_TITLE_EN = "English Launchpad: Words, Grammar and Reading"

ARCHETYPE_ZH_TO_EN: dict[str, str] = {
    "概念与辨析型": "Concept & Distinction",
    "公式与定理型": "Formula & Theorem",
    "机制与流程型": "Mechanism & Pipeline",
    "因果与鉴别型": "Causality & Diagnosis",
    "文本与阐释型": "Text & Interpretation",
}

ARCHETYPE_EN_TO_ZH: dict[str, str] = {v: k for k, v in ARCHETYPE_ZH_TO_EN.items()}

ARCHETYPES_EN: list[str] = list(ARCHETYPE_ZH_TO_EN.values())


def normalize_lang(lang: str | None) -> str:
    return "en" if str(lang or "").strip().lower().startswith("en") else "zh"


def localize_archetype(arch: str, lang: str = "zh") -> str:
    if normalize_lang(lang) == "en":
        return ARCHETYPE_ZH_TO_EN.get(arch, arch if arch in ARCHETYPE_EN_TO_ZH else "Concept & Distinction")
    return ARCHETYPE_EN_TO_ZH.get(arch, arch)


def is_formula_or_mechanism(arch: str) -> bool:
    return arch in (
        "公式与定理型",
        "机制与流程型",
        "Formula & Theorem",
        "Mechanism & Pipeline",
    )


FACTIONS_EN = {'lumina': {'name': 'Lumina Vanguard', 'en_name': 'LUMINA VANGUARD', 'mode_label': 'Preview // Zero-Prerequisite Primer', 'tagline': 'Build clear mental models first, then enter tactical combat', 'commander': 'Linsi', 'passive_name': 'Foresight Shield', 'passive_desc': 'Foresight Shield (+3 Shield on your first battle at any unmastered node)', 'ultimate_name': 'Omni-Insight', 'ultimate_en': 'OMNI-INSIGHT', 'ultimate_desc': 'Omni-Insight (2 EN: on correct answer, heal 3 HP, deal +2 DMG, reveal intuition & eliminate 1 wrong option)'}, 'axiom': {'name': 'Axiom Array', 'en_name': 'AXIOM ARRAY', 'mode_label': 'Deep Study // Rigorous Derivation', 'tagline': 'Master equations and mechanisms to forge a structured matrix', 'commander': 'Lucian', 'passive_name': 'Derivation Resonance', 'passive_desc': 'Derivation Resonance (+1 DMG on Formula/Mechanism nodes, stacking resonance per hit)', 'ultimate_name': 'Theorem Overdrive', 'ultimate_en': 'THEOREM OVERDRIVE', 'ultimate_desc': 'Theorem Overdrive (2 EN: on correct answer, deal 2x burst DMG and shatter all enemy shields)'}, 'arbiter': {'name': 'Aegis Arbiter', 'en_name': 'AEGIS ARBITER', 'mode_label': 'Exam Sprint // Weakness Purge', 'tagline': 'Purge weakness rifts and chain high-crit exam strikes', 'commander': 'Karn', 'passive_name': 'Negentropy Verdict', 'passive_desc': 'Negentropy Verdict (2x Reputation from Weakness Rifts; Combo 2+ guarantees +2 Crit DMG)', 'ultimate_name': 'Entropy Execution', 'ultimate_en': 'ENTROPY EXECUTION', 'ultimate_desc': 'Entropy Execution (2 EN: deal piercing DMG equal to ATK + Combo*2 + current Shield)'}}

ALLIES_EN = {'sora': {'name': 'Sora', 'role': 'English learning companion', 'talent_name': 'Cross-Domain Triage', 'talent_en': 'CROSS-DOMAIN TRIAGE', 'assist_desc': 'On a correct answer, restore 4 HP and immediately purify 1 Weakness Rift', 'trial_questions': []}, 'orion': {'name': 'Orion', 'role': 'English learning companion', 'talent_name': 'Aegis Phalanx', 'talent_en': 'AEGIS PHALANX', 'assist_desc': 'On a correct answer, gain 5 Logic Shield and counter for 2 piercing DMG', 'trial_questions': []}, 'cmd_lumina': {'name': 'Linsi', 'role': 'English learning companion', 'talent_name': 'Aurora Veil', 'talent_en': 'AURORA VEIL', 'assist_desc': 'On a correct answer, heal 3 HP, gain 3 Shield, and reveal intuition on the next turn', 'trial_questions': []}, 'cmd_axiom': {'name': 'Lucian', 'role': 'English learning companion', 'talent_name': 'Matrix Breaker', 'talent_en': 'MATRIX BREAKER', 'assist_desc': 'On a correct answer, shatter 4 enemy Shield and deal 3 precision DMG', 'trial_questions': []}, 'cmd_arbiter': {'name': 'Karn', 'role': 'English learning companion', 'talent_name': 'Crimson Verdict', 'talent_en': 'CRIMSON VERDICT', 'assist_desc': 'On a correct answer, deal +4 piercing DMG and grant +1 Combo', 'trial_questions': []}, 'vera': {'name': 'Vera', 'role': 'English learning companion', 'talent_name': 'Scarlet Flash', 'talent_en': 'SCARLET FLASH', 'assist_desc': 'On a correct answer, deal +3 piercing DMG and immediately refund 1 Energy', 'trial_questions': []}}

BOSSES_EN = {'cipher': {'name': 'Cipher Warden CIPHER-01', 'title': 'Vocabulary guardian', 'quote': 'Read the note, then use the context to find the answer.'}, 'arbiter_boss': {'name': 'Zero Adjudicator ARBITER-09', 'title': 'Grammar guardian', 'quote': 'Read the note, then use the context to find the answer.'}, 'architect': {'name': 'Entropy Architect ARCHITECT-Ω', 'title': 'Reading guardian', 'quote': 'Read the note, then use the context to find the answer.'}}

def localize_faction(faction: dict[str, Any], lang: str = "zh") -> dict[str, Any]:
    out = deepcopy(faction)
    if normalize_lang(lang) == "en" and out.get("id") in FACTIONS_EN:
        out.update(deepcopy(FACTIONS_EN[out["id"]]))
    return out


def localize_ally(ally, lang='zh'):
    from .english_course import trial_questions
    out = deepcopy(ally)
    if normalize_lang(lang) == 'en':
        for key, value in ALLIES_EN.get(out['id'], {}).items():
            if key != 'trial_questions': out[key] = deepcopy(value)
    out['trial_questions'] = trial_questions(normalize_lang(lang))
    return out

def localize_boss(boss: dict[str, Any], lang: str = "zh") -> dict[str, Any]:
    out = deepcopy(boss)
    if normalize_lang(lang) == "en" and out.get("id") in BOSSES_EN:
        out.update(deepcopy(BOSSES_EN[out["id"]]))
    return out


