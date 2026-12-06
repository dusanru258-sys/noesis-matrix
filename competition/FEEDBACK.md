# 真实用户反馈记录 / Real user feedback

整理日期：2026-12-06。团队明确确认：两位用户均已同意将反馈匿名用于参赛材料。只公开匿名转述和原话节选，不复制聊天截图中的头像或身份信息。

Prepared on 6 December 2026. The team explicitly confirmed consent from both users for anonymous competition use. Only anonymous summaries and selected quotations are published.

## U01

来源：团队提供的真实聊天截图。原话节选：

> 挺有意思的，画面挺精美的，也确实有辅助学习的作用，让学习更有意思了一些
>
> 就是感觉比较适合学习英语这种纯记忆的学科
>
> 学 AI 或者其他比较复杂的理科可能效果没那么好

English summary: The user enjoyed the visuals and learning experience, but thought the format was more suitable for English memorisation than complex science subjects.

团队判断：先用基础英语验证可用性，不将一次个人感受解释为学习效果已经得到验证。保留词汇练习，也加入基础句型和短文理解，给读笔记、回答和解析之间建立明确联系。

Decision: Focus on beginner English, including vocabulary, simple sentences and short reading, while avoiding claims that one user's impression establishes learning effectiveness.

修改位置：`backend/rpg/english_course.py`，README 的用户与演示范围。实际改动：3 个章节、18 个知识点、36 道题，全量替换原有专业课程内容。

Implementation: An original bilingual English course with 3 chapters, 18 topics and 36 questions, with the README scoped accordingly.

## U02

来源：团队逐字转述的反馈。以下原话节选保留用户用词，略去涉及旧课程名称的部分：

> 一进游戏没有新手教程玩的比较懵逼
>
> 可以考虑内置一个基础学科，比如数学英语，而且最好默认难度设置低一点

English summary: The user felt lost without a tutorial, found the professional content inaccessible and recommended a foundational subject and a lower default difficulty.

团队判断：采纳新手引导、基础英语和默认入门难度。本轮没有新增数学课程，避免截止前扩大内容范围而无法充分检查。

Decision: Add onboarding, beginner English and a lower default difficulty. A mathematics course was not added in this iteration.

修改位置：`public/rpg/noesis/beginner-guide.js`、`index.html`、`styles.css`，以及 `backend/rpg/noesis_engine.py`。首次开局提供三步引导，可跳过、重看并直达第一条笔记；入门敌人降低生命和护盾，反击上限为 1；标准难度可在新战役前选择，已选难度随存档保存。

Implementation: A three-step guide supports skipping, replaying and opening the first note. Beginner difficulty reduces enemy health and shields and caps counterattack damage at 1. Standard remains available; the selected difficulty persists with the campaign.

## 验证边界 / Verification limits

两位用户的具体设备、完整操作过程和修改后复测结果未提供，因此不补填。技术验收另见 [VERIFICATION.md](VERIFICATION.md)，不计作用户复测。后续拿到用户的新反馈后再追加记录。

Device details, complete task histories and post-change retests have not been supplied. Technical checks are documented separately and are not counted as user retests.
