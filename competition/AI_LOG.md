# 真实 AI 协作日志 / Authentic AI collaboration log

整理日期：2026-12-06。工具：Codex。此文是基于真实消息与代码的事后整理，引用为原话节选，其余为过程摘要。可核实对话来自杜中天；另外两位成员确认使用 Codex，但尚未提供自己的原始记录。

Prepared on 6 December 2026. Tool: Codex. This is a retrospective account grounded in actual messages and code. Quotations are original excerpts; the remaining text summarises the process. Records are currently available from Du Zhongtian; the other two members report using Codex but have not supplied their original chats.

## 迭代一：确定开发调试范围 / Iteration 1: choosing the debug scope

日期：2026-12-03，属于已有游戏基础的开发过程。

> 游戏制作中开发者模式应该有啥功能

问题：测试不同学派、场景与课程节点需要重复游玩，也容易修改正常学习进度。AI 检查状态机并提出场景跳转、资源调整、真实战斗结算、内容检查和独立测试存档。

Problem: Repeated play made scenario testing slow and risked altering normal progress. AI inspected the state machine and proposed scene navigation, resource controls, shared battle settlement, content inspection and isolated test saves.

人的判断：选择完整调试面板、课程副本及独立启动方式，并以明确计划要求下一轮实现。本轮形成实施方案，没有冒充已完成代码。

Human decision: Choose a full panel, course copies and a dedicated launcher, then require an explicit implementation plan. The outcome of this round was a plan.

## 迭代二：实现、验收与修正 / Iteration 2: implementation and correction

日期：2026-12-03，已有游戏基础的实施轮。

> PLEASE IMPLEMENT THIS PLAN:
> 新版「智域矩阵」开发者模式

问题：强制胜败需要执行正常奖励与解锁，同时防止测试写入普通存档或通过普通接口泄露答案。

Problem: Forced outcomes must use normal rewards and unlocks without writing into normal saves or exposing answer keys through ordinary APIs.

修改：新增测试存档登记及创建时快照，共用结算函数；加入开发面板和双语状态同步。验收发现复制测试等待过早、切换测试存档后语言未同步等问题，随后修正。

Changes: Register test saves and their baseline snapshots, reuse settlement, add the developer panel and synchronise language. Verification revealed a premature read in the copy test and missing language updates after changing saves, which were corrected.

人的判断：要求独立存档、事务回滚、正常结算和中英文作为验收边界。历史验收结果仅描述当时版本；本次独立项目的结果见独立验收记录。

Human decision: Require isolated saves, rollback, real settlement and both languages. Historical checks describe that version; the independent edition has its own verification record.

## 迭代三：公开试玩与真实材料 / Iteration 3: public access and documentation

日期：2026-12-06。

> 我们来负责处理公开试玩链接和整理真实AI日志和README

> 没有，先做可访问的试玩链接

问题：团队没有云托管账号，本机网址不能供外部用户试玩。初次免费隧道遇到超时、限速和地址失效；浏览器还发现手机答题后的继续按钮不在视口内。

Problem: No hosting account was available, and the local URL was unsuitable for external testing. Free tunnel attempts encountered timeouts, throttling and expired addresses. Browser verification also found that the phone's continue control fell below the viewport.

修改：使用普通离线试玩服务与独立数据；打包浏览器脚本，压缩完整响应以降低网络开销；手机答题后滚到继续按钮；准备双语说明与日志。用户明确要求先交付临时链接，因此如实保留电脑持续运行与地址可能变化的限制。

Changes: Provide an offline public service with separate data, bundle scripts and compress complete responses, scroll phone feedback to the continue control, and prepare bilingual documentation. The user selected a temporary link first, so its operational limits were disclosed.

## 迭代四：根据真实反馈制作独立作品 / Iteration 4: feedback and an independent edition

日期：2026-12-06。

> 两位都已同意

这是用户对“两位用户是否已同意把反馈匿名用于比赛材料”的明确回复。

This was the user's explicit confirmation that both testers consented to anonymous competition use.

> 我打算把这部分上传到一个新的仓库，做成一个完全独立的项目

> noesis-matrix

问题：U01 认为形式更适合基础英语；U02 表示缺少新手教程、专业内容门槛较高并希望默认难度更低。团队进一步选择独立仓库与品牌。

Problem: U01 felt the format suited beginner English. U02 reported confusing onboarding, inaccessible professional content and excessive starting difficulty. The team chose an independent repository and identity.

修改：抽出独立后端、数据库、启动器及前端；移除无关游戏和旧课程数据；自编基础英语笔记与题目；加入可跳过、可重看的三步引导；默认入门难度，并保留标准难度。将 README 与本日志生成为可公开打开的网页，供报名表填写。

Changes: Extract a standalone backend, database, launcher and frontend; remove unrelated games and previous course data; write the English curriculum; add replayable three-step onboarding and Beginner difficulty, with Standard still available. Publish readable README and log pages for the submission form.

人的判断：采纳两位用户共同指出的入门问题，优先做英语；数学扩展与复杂学科学习效果不在本轮承诺内。新仓库保留真实的已有代码基础说明，独立项目不等于全部代码从零生成。

Human decision: Address the shared onboarding barrier with English first. Mathematics expansion and learning-effect claims for complex disciplines are outside this iteration. The independent repository discloses the prior code foundation.

结果与边界：代码与浏览器检查记录在 [VERIFICATION.md](VERIFICATION.md)。两位用户尚未提供修改后的复测，未将自动验收写成真人反馈。

Outcome and limits: Technical results are in the verification record. The two users have not supplied post-change retests; automated checks are not presented as user feedback.

## 迭代五：恢复独立版的课件上传 / Iteration 5: restoring course uploads

日期：2026-12-06。

> 我希望保留上传课件的功能

> 沿用之前的模型服务

> deepseek

> 已保存配置

问题：独立化时上传被移除，用户明确要求保留通用课件入口。检查旧服务没有找到可直接沿用的凭据，用户在本机隐藏输入窗口完成了 DeepSeek 配置，密钥没有进入公开日志或仓库。

Problem: The extraction had removed uploads, and the participant explicitly requested a general course-material entry point. Existing credentials were unavailable; the user configured DeepSeek through a local masked input window. Credentials are absent from public logs and the repository.

修改：将文档读取、课程生成和上传界面接入独立后端，支持 PDF、PPTX、DOCX、TXT 和 MD；显示真实阶段进度，生成独立课程，支持刷新恢复与进入答题战斗。加入文件大小、页数、并发限制，保留错误提示、事务回滚和普通接口隐藏答案。默认基础英语仍可直接试玩。

Changes: Restore document readers, generation and upload controls within the standalone backend. Support PDF, PPTX, DOCX, TXT and MD, display real progress, create independent campaigns, restore after refresh and enter normal battles. Bound upload size, pages and concurrent jobs, retain clear failures, transactional saves and hidden answer keys. Starter English remains immediately playable.

人的判断：保留“默认英语降低门槛”和“自带课程扩展内容”两个入口，选用 DeepSeek。当前只读取可复制文字，扫描件与纯图片需先 OCR；修改 README 和报名介绍，避免把内置体验范围写成产品全部范围。

Human decision: Keep both accessible starter English and user-supplied courses, using DeepSeek. The current integration reads selectable text; scans and images need OCR first. Update the README and form description to reflect both paths.

结果：使用自编运动学资料真实调用 DeepSeek，生成 1 个章节、4 个知识点、8 道题，并完成一个真实答题回合。本地桌面与手机尺寸上传流程已验收。技术检查无法代替用户复测，未声称题库完全正确或已验证所有学科的学习效果。

Result: A live DeepSeek call on original motion notes produced 1 chapter, 4 topics and 8 questions, followed by a real answer turn. Local desktop and phone-size upload flows were checked. Technical checks do not replace user retests or establish universal question accuracy or learning effectiveness.

## 证据 / Evidence

[原始消息节选](evidence/codex-excerpts.json)记录选定消息及文本校验值。完整私有聊天保留在本地，不公开系统信息、工具原始输出或私人文件路径。

Selected original messages and content hashes are preserved in the evidence file. Full private chats remain local; system context, raw tool output and private filesystem paths are not published.
