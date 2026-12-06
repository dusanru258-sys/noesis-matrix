2026 AI Vibe Coding 大赛  
主办单位｜香港中文大学（深圳）人文社科学院跨文化交流学科部

2026 AI Vibe Coding Competition  
Presented by the Division of Intercultural Communication  
School of Humanities and Social Science  
The Chinese University of Hong Kong, Shenzhen

# 智域矩阵 / Noesis Matrix

[开始试玩 / Play](https://empty-seahorse-57.loca.lt/rpg/noesis/) · [AI 协作日志 / AI log](competition/AI_LOG.md) · [用户反馈 / Feedback](competition/FEEDBACK.md)

## 为谁解决什么问题 / Users and problem

为希望通过游戏练习课程知识的学生，把内置基础英语或自己上传的课件组织成学习笔记、答题战斗和错题复习，帮助他们知道先学什么、答错后复习什么。

For students who want to practise course knowledge through a game, Noesis Matrix turns starter English or their own materials into study notes, question battles and mistake review, giving learners a clear place to start and revisit errors.

## 当前作品 / Current experience

- 团队自编的基础英语课程：3 个星域、18 个知识点、36 道题，覆盖日常词汇、基础句型和短文理解；说明与游戏界面支持中英切换。
- 第一次开始会出现可跳过的新手指南，也可以随时重看，最后一步直接进入第一条学习笔记。
- 默认入门难度：敌人生命与护盾降低、反击最多造成 1 点伤害；可在开始新战役前改选标准难度。答题计数和胜败按真实操作记录。
- 三个学派、学士招募、知识星图、答题战斗和错题复习组成完整练习流程。
- 保留上传课件：PDF、PPTX、DOCX、TXT、MD。当前服务使用 DeepSeek 整理可复制文字，生成课程笔记、来源页码和选择题，再创建独立存档。支持生成进度、刷新恢复和直接进入游戏。
- 试玩者无需账号或配置密钥。内置英语不调用模型；上传的课件内容会发给服务端配置的 AI 服务。原文件在处理结束后释放，生成内容随课程存档保存。请使用获准分享的资料，AI 内容需对照原文核查。

The original starter course contains 3 sectors, 18 topics and 36 questions covering everyday words, simple sentences and short reading. The interface and explanations support Chinese and English. A skippable, replayable guide takes new players to their first note. Beginner difficulty is selected by default, with lower enemy health and shields and counterattacks capped at 1 damage; Standard is available before creating a campaign. Answer counts and battle results reflect actual play.

Upload PDF, PPTX, DOCX, TXT or MD materials to generate a separate course with study notes, source references and multiple-choice questions. The current service uses DeepSeek to process selectable text. Visitors need no login or model key. The built-in English course makes no model calls; uploaded content is sent to the configured AI provider. Original files are released after processing, while generated content remains in the campaign. Use materials you are permitted to share and check generated content against the source.

每次最多 3 个文件，单个 10 MB、合计 20 MB、最多 120 页或 12 万字符。扫描件、图片和图示中的信息需要先 OCR 转为文字；含文字的文档只提取可复制文字，跳过的纯图片页会提示。传统 `.ppt`、`.doc` 请先转成 `.pptx`、`.docx`。上传后生成所选界面语言的内容；之后切换界面语言会保留课程原来的内容语言。

Each import accepts up to 3 files, 10 MB each, 20 MB total, and 120 pages or 120,000 characters. Apply OCR to scanned files, images and information in diagrams first. The current text service reads selectable text and reports skipped image-only pages. Convert legacy `.ppt` and `.doc` files to modern formats. Generation uses the selected interface language; switching the interface later preserves the imported content language.

## 如何使用 / How to play

1. 打开试玩地址。如果临时托管平台显示确认页，将页面显示的 IP 填入输入框并点击 Continue。
2. 选择中文或 English。首次建议保留启明学派和入门难度，点击开始。
3. 看完三步新手指南，进入学习笔记；读规则、例句和常见错误，再挑战守卫。
4. 先选择「普通攻击」，再选择答案；阅读解析，点击「下一回合」。不确定时可以提示或撤退学习。
5. 在「错题复习」重做失误题。保留带 `campaign` 参数的网址，刷新后可继续同一战役。
6. 使用自己的课件：在初始页展开「上传自己的课件」，选择学派、难度与文件，点击「上传并生成课程」。等待就绪，再点击「接入智域战略总图」。游戏中可用「切换学派/课程」返回此入口。

1. Open the demo. If the temporary hosting provider shows a confirmation form, enter the IP displayed on that page and press Continue.
2. Choose Chinese or English. Lumina and Beginner are recommended for a first visit.
3. Follow the three-step guide to Study notes. Read a rule, example and common mistake before challenging a guard.
4. Choose Standard strike, select an answer, read its explanation and press Next turn. Use a hint or retreat to study when needed.
5. Revisit missed questions under Review mistakes. Keep the URL with the `campaign` parameter to resume after a refresh.
6. For your own materials, expand Upload your course materials on the starting page, choose a faction, difficulty and files, then select Upload and generate course. Once ready, select Open sector map. Change course returns to this entry from the game.

## 两位真实用户反馈与改进 / Two real users' feedback and changes

反馈由团队于 2026-12-06 提供，团队已确认两位用户均同意匿名用于比赛材料。以下为真实原话节选，不公开姓名或聊天头像。设备信息与修改后的用户复测结果尚未提供。

The team supplied the feedback on 6 December 2026 and confirmed both users' consent to anonymous competition use. The quotations below are excerpts from actual feedback; identities and chat avatars are not published. Device details and user retests after the changes have not yet been supplied.

| 用户 / User | 反馈 / Feedback | 实际改进 / Implemented change |
| --- | --- | --- |
| U01 | “挺有意思的，画面挺精美的，也确实有辅助学习的作用，让学习更有意思了一些”；“就是感觉比较适合学习英语这种纯记忆的学科”；“学 AI 或者其他比较复杂的理科可能效果没那么好”。 / Enjoyed the visuals and learning experience, but felt the format suited English memorisation better than complex science subjects. | 默认示例采用基础英语，重写词汇、句型、短文笔记和题库；另保留自带课件入口，不声称已验证复杂学科的学习效果。 / Made beginner English the default example with rewritten notes and questions, while retaining user uploads and limiting learning-effect claims. |
| U02 | “一进游戏没有新手教程玩的比较懵逼”；“可以考虑内置一个基础学科，比如数学英语，而且最好默认难度设置低一点”。 / Found the initial experience confusing, suggested an accessible subject and a lower default difficulty. | 增加三步新手指南、随时重看入口和直达第一条笔记；默认基础英语与入门难度，标准难度仍可选择。 / Added a three-step guide, replay access and a direct route to the first note; made beginner English and Beginner difficulty the defaults. |

U01 对学习帮助的评价属于个人感受。上述修改由团队根据反馈作出；自动验收不能替代两位用户的复测，也不构成学习效果研究。详见 [完整反馈记录](competition/FEEDBACK.md)。

U01's view of learning benefits is a personal impression. These changes respond to the feedback; automated checks do not replace user retests or establish educational effectiveness. See the full feedback record.

## 三人团队与 AI 协作 / Team and AI collaboration

| 成员 / Member | 分工 / Contribution |
| --- | --- |
| 杜中天 / Du Zhongtian | 游戏设计、前端开发、游戏试玩、debug / Game design, frontend, playtesting and debugging |
| 于俊杰 / Yu Junjie | 游戏设计、游戏制作与迭代、后端开发 / Game design, game development and iteration, backend |
| 王子皓 / Wang Zihao | debug、整合、项目 main 部分开发 / Debugging, integration and main application development |

三位成员均使用 Codex。AI 协助实现代码、调试和整理文档；人负责提出需求、选择方向、报告实际问题、征集用户反馈、决定采用哪些修改。当前可核实的对话来自杜中天，另两位成员尚未提供原始记录，未替他们补造 Prompt。

All three members used Codex. AI assisted with implementation, debugging and documentation; humans set requirements, chose the direction, reported issues, gathered feedback and decided which changes to adopt. Currently verifiable conversations come from Du Zhongtian; the other members have not supplied original records, and their prompts have not been reconstructed.

开发协作工具为 Codex；应用运行时的课件整理与出题服务为 DeepSeek。独立版最初仅提供内置课程，随后根据参赛者明确要求恢复上传功能，详见 AI 日志第五轮。

Codex was the development collaborator; DeepSeek supplies runtime course authoring. The independent edition initially contained only the starter course, then restored uploads following the participant's explicit request, documented in iteration five.

本作品基于团队此前开发的学习游戏代码继续迭代。本次建立独立仓库、独立数据与启动入口，重新制作基础英语内容、新手引导和入门难度，并根据上述反馈调整展示范围。它不是从零开始的全新代码。保留的游戏美术为团队已有资产，第三方库和字体声明见 [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md)。

This work iterates on learning-game code previously developed by the team. This edition has its own repository, data and launcher, with new beginner English content, onboarding and difficulty changes guided by the feedback. It does not claim that all code was created from scratch. The game artwork comes from existing team assets; third-party library and font notices are preserved.

## 本地运行 / Run locally

需要 Python 3.11 或更新版本。首次安装：

```powershell
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe run.py
```

之后 Windows 双击 `start.cmd` 即可；`start-dev.cmd` 使用独立测试数据库打开开发面板。普通网址加 `?dev=1` 不能开启开发功能。源码包已包含浏览器脚本，正常运行无需 Node.js。修改前端后需 `npm ci`、`npm run build`。

On Windows, use `start.cmd` after installation. `start-dev.cmd` opens the developer panel with a separate test database. Adding `?dev=1` to the ordinary URL does not enable it. The browser bundle is included; Node.js is needed only to rebuild changed frontend sources with `npm ci` and `npm run build`.

普通进度保存在 `.local/play/noesis.sqlite3`，开发进度在 `.local/dev/noesis.sqlite3`，均不纳入 Git。部署说明见 [DEPLOYMENT.md](competition/DEPLOYMENT.md)，验收状态见 [VERIFICATION.md](competition/VERIFICATION.md)。

Normal and developer saves are stored separately under `.local/` and excluded from Git. See the deployment and verification records for operational details.

配置 AI 上传：Windows 双击 `configure-model.cmd`，在本机窗口填入 DeepSeek API Key；配置保存于被 Git 忽略的 `.local/model.json`。云端可以设置 `DEEPSEEK_API_KEY`。没有配置时，内置课程照常可玩，上传只支持至少四条同语言「术语：定义」的本地整理。

For AI uploads on Windows, use `configure-model.cmd` to enter a DeepSeek key in a local masked window; settings are saved in Git-ignored `.local/model.json`. Cloud deployments can set `DEEPSEEK_API_KEY`. Without a model, the starter game still works and uploads are limited to local practice from at least four term/definition pairs in the selected language.

当前公开地址为临时隧道，需要运行电脑保持开机、联网和不休眠，重新连接可能改变地址。尚未取得长期托管，Docker 配置不代表已经完成云端部署。

The public URL is a temporary tunnel requiring the host computer to stay powered, connected and awake. Reconnecting may change the URL. Long-term hosting is not secured, and the Docker configuration is not evidence of a completed cloud deployment.
