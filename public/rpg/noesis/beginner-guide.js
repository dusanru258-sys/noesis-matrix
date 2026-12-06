import { msg } from '../../js/locale.js';
import { escapeHtml } from '../../js/utils.js';

const key = 'noesis-matrix.guide.v1';

export function createBeginnerGuide({ startReading, hasCampaign }) {
  const dialog = document.createElement('dialog');
  dialog.id = 'beginner-guide';
  dialog.className = 'beginner-guide';
  dialog.setAttribute('aria-labelledby', 'guide-title');
  document.body.append(dialog);
  let step = 0;
  let previousFocus;
  const steps = () => [
    [msg('先学一点，再打一场', 'Learn a little, then try a battle'),
      msg('用内置英语或自己的课程练习。先在「学习笔记」读一个例句，再答题推进星图；答错后会保留解析和复习记录。',
          'Practise with starter English or your own course: read an example in Study notes, then answer questions to explore the map. Mistakes leave an explanation and a review record.'),
      msg('建议第一次选启明学派与入门难度。基础英语从问候、物品和简单句子开始。',
          'Start with Lumina and Beginner difficulty. The English course begins with greetings, everyday objects and simple sentences.')],
    [msg('星图上的按钮怎么用', 'Find your way around'),
      msg('「课程总图」查看章节；「学习笔记」阅读并练习；「错题复习」重做答错的题。点击发光星域，可以查看里面的知识点。',
          'Course overview shows chapters. Study notes lets you read and practise. Review mistakes revisits missed questions. Select a glowing sector to see its topics.'),
      msg('算力是游戏里的招募资源，声望记录进度。学士是可选的战斗伙伴，第一次可以先不招募。',
          'Credits recruit optional allies; reputation tracks progress. You can finish your first battle without recruiting anyone.')],
    [msg('战斗只需四步', 'Four steps in a battle'),
      msg('① 选择「普通攻击」 ② 选择答案 ③ 阅读解析 ④ 点击「下一回合」。答对会造成伤害，答错会记录为复习题；战斗结束后返回学习。',
          '1. Choose Standard strike. 2. Select an answer. 3. Read the explanation. 4. Press Next turn. Correct answers deal damage; missed questions become review tasks.'),
      msg('入门难度的反击最多造成 1 点伤害。可以用提示、撤退再学，也能随时点「新手指南」重看。',
          'Beginner counterattacks deal at most 1 damage. Use a hint or retreat to study again. Reopen Beginner guide whenever you need it.')],
  ];
  function remember() { try { localStorage.setItem(key, 'seen'); } catch { /* Private browsing. */ } }
  function close() { remember(); dialog.close(); }
  function render() {
    const items = steps();
    const [title, text, note] = items[step];
    dialog.innerHTML = `<div class="guide-progress">${msg('新手指南', 'Beginner guide')} · ${step + 1} / ${items.length}</div>
      <h2 id="guide-title" tabindex="-1">${escapeHtml(title)}</h2>
      <p>${escapeHtml(text)}</p><p class="guide-note">${escapeHtml(note)}</p>
      <div class="guide-actions">
        <button type="button" class="btn-cyber ghost" data-guide="skip">${msg('跳过，稍后再看', 'Skip for now')}</button>
        ${step ? `<button type="button" class="btn-cyber ghost" data-guide="back">${msg('上一步', 'Back')}</button>` : ''}
        <button type="button" class="btn-cyber gold" data-guide="next">${step < 2 ? msg('下一步', 'Next') : hasCampaign() ? msg('去读第一条笔记', 'Read the first note') : msg('明白了，去选择学派', 'Choose a faction')}</button>
      </div>`;
    dialog.querySelector('[data-guide="skip"]').onclick = close;
    dialog.querySelector('[data-guide="back"]')?.addEventListener('click', () => { step--; render(); });
    dialog.querySelector('[data-guide="next"]').onclick = () => {
      if (step < 2) { step++; render(); }
      else { close(); if (hasCampaign()) startReading(); }
    };
    dialog.querySelector('#guide-title').focus();
  }
  dialog.addEventListener('cancel', remember);
  dialog.addEventListener('close', () => previousFocus?.focus());
  function open({ automatic = false } = {}) {
    if (automatic) {
      try { if (localStorage.getItem(key) === 'seen') return; } catch { /* Show the guide. */ }
    }
    previousFocus = document.activeElement;
    step = 0;
    render();
    if (!dialog.open) dialog.showModal();
    dialog.querySelector('#guide-title').focus();
  }
  document.querySelectorAll('[data-open-guide]').forEach(button => button.addEventListener('click', () => open()));
  window.addEventListener('noesis-matrix:locale', () => { if (dialog.open) render(); });
  return { open };
}
