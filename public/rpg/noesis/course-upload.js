import { getLocale, msg } from '../../js/locale.js';
import { escapeHtml } from '../../js/utils.js';

export function mountCourseUpload({ api, getSettings, onReady, onBusy, dev }) {
  const host = document.querySelector('#course-upload');
  const key = `noesis-matrix.upload.${dev ? 'dev' : 'play'}.v1`;
  let options, busy = false, job = null, ready = null;
  let saved;
  try { saved = JSON.parse(localStorage.getItem(key) || 'null'); } catch { /* Storage is optional. */ }
  const remember = value => { try { value ? localStorage.setItem(key, JSON.stringify(value)) : localStorage.removeItem(key); } catch {} };
  const status = () => host.querySelector('[data-upload-status]');
  function progress(value) {
    job = value;
    const stage = ['','读取文件','整理知识点','生成笔记与题目','保存课程'][value.stage_index] || '处理课程';
    const stageEn = ['','Read files','Map topics','Write notes and questions','Save course'][value.stage_index] || 'Process course';
    const percent = Math.max(0, Math.min(100, Number(value.percent || 0)));
    status().innerHTML = `<strong>${escapeHtml(msg(stage, stageEn))} · ${percent}%</strong>
      <progress max="100" value="${percent}" aria-label="${escapeHtml(msg('课程生成进度', 'Course generation progress'))}"></progress>
      <p>${escapeHtml(value.error || value.message || '')}</p>`;
  }
  function setBusy(value) {
    busy = value;
    host.querySelectorAll('input, button').forEach(el => { el.disabled = value; });
    onBusy(value);
  }
  function accepted(campaign) {
    ready = campaign;
    remember({ campaignId: campaign.campaign_id });
    onReady(campaign);
    status().innerHTML = `<strong>${escapeHtml(msg(`已生成《${campaign.course_title}》`, `${campaign.course_title} is ready`))}</strong>
      <p>${escapeHtml(msg(`${campaign.chapters.length} 个星域，${campaign.stats.total_nodes} 个知识点。点击「接入智域战略总图」开始。`,
        `${campaign.chapters.length} sectors and ${campaign.stats.total_nodes} topics. Select Open sector map to begin.`))}</p>
      ${campaign.skipped_image_pages ? `<p>${escapeHtml(msg(`有 ${campaign.skipped_image_pages} 页图片未读取；需先 OCR 才能补充这些内容。`, `${campaign.skipped_image_pages} image-only pages were skipped. Apply OCR to include them.`))}</p>` : ''}
      ${campaign.generation_mode === 'ai' ? `<p>${msg('AI 生成内容请对照原课件核查。', 'Check AI-generated content against the original course materials.')}</p>` : ''}`;
  }
  async function follow(initial) {
    let value = initial, errors = 0;
    const deadline = Date.now() + 20 * 60 * 1000;
    while (Date.now() < deadline) {
      progress(value);
      if (value.status === 'completed') { accepted(value.campaign); return; }
      if (value.status === 'failed') { remember(null); throw new Error(value.error || value.message); }
      await new Promise(resolve => setTimeout(resolve, 1300));
      try {
        value = await api(`/rpg/noesis/ingest/${encodeURIComponent(value.job_id)}?lang=${getLocale()}`);
        errors = 0;
      } catch (error) {
        if (++errors >= 5) throw new Error(msg('连接中断。刷新页面可继续检查进度；请勿重复提交。',
          'Connection interrupted. Reload to check progress; avoid submitting the same files again.'));
      }
    }
    throw new Error(msg('生成仍在进行。刷新页面可继续检查进度。', 'Import is taking longer. Reload to check its progress.'));
  }
  function fail(error) { status().textContent = error.message; }
  function render() {
    const title = host.querySelector('#upload-course-title')?.value || '';
    const selected = host.querySelector('#upload-course-files')?.files;
    host.innerHTML = `<summary data-course-upload>${msg('上传自己的课件', 'Upload your course materials')}</summary>
      <div class="course-upload-fields">
        <p>${options?.generation_mode === 'ai'
          ? msg('AI 会根据课件整理学习笔记并生成题目。课件内容将发送至已配置的 AI 服务；请上传获准分享的学习资料。',
            'AI prepares study notes and questions from your materials. Content is sent to the configured AI service; upload materials you are permitted to share.')
          : msg('当前为本地整理模式：每份课程至少需要四条“术语：定义”，语言与界面一致。AI 自动拆课需要服务端配置模型。',
            'Local mode needs at least four term: definition pairs in the interface language. General AI course generation requires a server model configuration.')}</p>
        <p>${msg('原文件不保留；生成的笔记、题目和来源信息保存在课程存档中。最多 3 个文件，单个 10 MB，合计 20 MB，120 页。',
          'Original files are not retained. Notes, questions and source references are saved in the campaign. Up to 3 files, 10 MB each, 20 MB total and 120 pages.')}
          ${options?.vision ? '' : msg('扫描件和图片请先做 OCR 文字识别。', 'Apply OCR to scanned files or images first.')}</p>
        <label for="upload-course-title">${msg('课程名称（可选）', 'Course name (optional)')}</label>
        <input id="upload-course-title" maxlength="120" autocomplete="off" value="${escapeHtml(title)}" />
        <label for="upload-course-files">${msg('选择课件', 'Choose course files')} · PDF / PPTX / DOCX / TXT / MD${options?.vision ? ' / PNG / JPG / WEBP' : ''}</label>
        <input id="upload-course-files" type="file" multiple accept="${(options?.extensions || ['.pdf','.pptx','.docx','.txt','.md']).join(',')}" />
        <button type="button" class="btn-cyber gold chamfer-sm" id="btn-import-course">${msg('上传并生成课程', 'Upload and generate course')}</button>
        <div data-upload-status role="status" aria-live="polite"></div>
      </div>`;
    if (selected?.length) { try { host.querySelector('#upload-course-files').files = selected; } catch {} }
    host.querySelector('#btn-import-course').onclick = upload;
    if (ready) accepted(ready); else if (job) progress(job);
    host.querySelectorAll('input, button').forEach(el => { el.disabled = busy; });
  }
  async function upload() {
    if (busy) return;
    const files = [...host.querySelector('#upload-course-files').files];
    if (!files.length || files.length > 3) return fail(new Error(msg('请选择 1 至 3 个文件。', 'Choose 1 to 3 files.')));
    if (files.some(f => f.size > 10 * 1024 * 1024) || files.reduce((sum, f) => sum + f.size, 0) > 20 * 1024 * 1024)
      return fail(new Error(msg('单文件最多 10 MB，合计最多 20 MB。', 'Maximum 10 MB per file and 20 MB total.')));
    const form = new FormData(), settings = getSettings();
    files.forEach(file => form.append('files', file));
    form.append('faction_id', settings.factionId);
    form.append('difficulty', settings.difficulty);
    form.append('lang', getLocale());
    form.append('course_title', host.querySelector('#upload-course-title').value.trim());
    setBusy(true);
    status().textContent = msg('正在上传，生成可能需要几分钟……', 'Uploading; generation can take several minutes…');
    try {
      const initial = await api('/rpg/noesis/ingest', { method: 'POST', body: form });
      remember({ jobId: initial.job_id });
      ready = null;
      await follow(initial);
    } catch (error) { fail(error); }
    finally { setBusy(false); }
  }
  async function init() {
    try {
      options = await api('/rpg/noesis/upload-options');
      render();
      if (!saved || new URL(location.href).searchParams.has('campaign')) return;
      host.open = true;
      setBusy(true);
      if (saved.campaignId) accepted(await api(`/rpg/noesis/campaigns/${encodeURIComponent(saved.campaignId)}`));
      else if (saved.jobId) await follow(await api(`/rpg/noesis/ingest/${encodeURIComponent(saved.jobId)}?lang=${getLocale()}`));
    } catch (error) { fail(error); }
    finally { setBusy(false); }
  }
  render();
  window.addEventListener('noesis-matrix:locale', render);
  init();
  return { reset() { if (busy) return; ready = null; job = null; remember(null); render(); host.open = false; } };
}
