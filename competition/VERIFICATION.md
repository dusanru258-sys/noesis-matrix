# 独立版验收记录 / Standalone verification

日期：2026-12-06。只描述本仓库的检查；没有沿用原项目的测试数量。

Date: 6 December 2026. This record describes this repository's checks; previous project test counts are not carried over.

| 检查 / Check | 结果 / Result |
| --- | --- |
| 独立 Python 环境按 requirements 安装 / Fresh project Python environment | 成功 / Passed |
| 新题库、难度、语言、游戏、开发接口与课件上传 / Curriculum, difficulty, language, gameplay, developer API and uploads | 30 passed |
| 前端语法与元素检查 / Frontend syntax and element IDs | Passed |
| 浏览器脚本构建 / Browser bundle | Passed |
| 本地桌面与手机尺寸验收（内置与上传课程） / Local desktop and phone-size browser, starter and uploaded courses | 4 passed |
| 此前公开链接内置课程验收 / Previous public starter-course checks | 2 passed；恢复上传后的公网检查另记 / Upload recheck recorded separately |
| 启动器端口占用与身份检查 / Launcher port selection and server identity | 8030 已占用时自动选 8031，正确识别自身服务 / Selected 8031 when 8030 was occupied and verified its own service |

公开验收地址：[Noesis Matrix](https://empty-seahorse-57.loca.lt/rpg/noesis/)。使用 Microsoft Edge，桌面 1360×900，手机尺寸 390×844。手机检查是窗口模拟，未在实体手机或 Safari 上验证。

Public checks used Microsoft Edge at 1360×900 and 390×844. The phone check used a simulated viewport, not a physical phone or Safari.

实际验证：默认入门设置、首次引导、跳过、再次打开、直达第一条笔记、基础英语战斗真实胜利、答错记录、中英文切换、刷新恢复和公开材料页面。已查看截图。调试结算没有替代正常战斗验收。

Checked: Beginner defaults, first-run guide, skipping and replay, opening the first note, a real English battle victory, mistake recording, language switching, refresh recovery and public documentation. Screenshots were inspected. Debug settlement was not substituted for normal battle play.

后端检查还覆盖三学派、普通战/首领/反扑/裂隙、学士、开发存档来源只读、快照重置、只删选中存档、无效指令回滚、重复结算冲突和普通接口隐藏答案。题库检查核对 36 道题的中英文题目 ID、选项与答案位置一致。

Backend checks also cover all factions, ordinary/boss/invasion battles and rifts, allies, read-only source copying, snapshot resets, targeted deletion, invalid-command rollback, duplicate-settlement conflicts and hidden answers in ordinary views. All 36 question IDs, options and answer positions agree across language editions.

独立化检查确认：运行依赖中没有原项目模块，源码与公开文件中没有旧课程编号或旧项目标识，数据库路径属于本仓库。材料保留了真实的已有代码基础说明与第三方声明。

Independence checks found no dependency on the old project modules, no old course identifier or project branding in source/public files, and repository-local data paths. The documents retain the actual prior-code foundation and third-party notices.

公开线路记录：首次公网验收通过后，旧临时地址在复查中发生断线、502 和 503；已更换为上方新地址。验收通过只代表当次访问成功，不代表长期可用。

Public connection history: after the initial passing run, the previous temporary URL disconnected and returned 502/503 responses. The address above is the replacement. A passing check establishes access at that time only.

网页使用 WebP 角色图片，九张图的总传输体积由 11,253,874 字节降至 1,550,362 字节；原始 PNG 仍随源码保留。

The game uses WebP portraits: the nine images total 1,550,362 bytes, down from 11,253,874 bytes. Source PNG files are retained.

## 上传恢复检查 / Restored upload checks

- 五种格式 PDF、PPTX、DOCX、TXT、MD 均完成解析、保存、读取来源与进入战斗检查；原有内置存档未被修改。
- 检查空文件、伪造格式、大小超限、Office 宏、错误难度、生成服务失败、任务隔离、并发限制，以及开发登记失败后的事务回滚。
- 自编运动学资料实际调用 DeepSeek，生成 1 章、4 个知识点、8 道题，完成一个答题回合；没有用模拟输出替代该项。摘要见 [live-upload.json](evidence/live-upload.json)。
- 本地桌面与手机尺寸检查了上传表单、输入快捷键隔离、生成后刷新恢复、选择课程和真实答题，截图已查看。公开隧道复查中曾因公式样式请求挂起而阻塞启动，已让该可选样式异步加载，并为读取请求增加超时和有限重试；写入请求不会自动重发。

All five file formats were read, saved with source references and used in a battle without changing existing starter saves. Checks cover empty/corrupt/oversized files, Office macros, invalid difficulty, upstream failures, job isolation, concurrency and rollback. A real DeepSeek call produced the 1-chapter, 4-topic, 8-question course and a real answer turn. Local browser checks cover form input, refresh recovery and gameplay. A stalled optional math stylesheet blocked a public check; it now loads asynchronously, and reads have bounded retry/timeout handling. Writes are never automatically retried.

补充实测：中文基础化学资料真实调用 DeepSeek，生成 1 章、4 个知识点、8 道题。运行中的普通服务在本机地址完成了桌面、手机尺寸两项 AI 上传后进入战斗的浏览器验收；它们没有替代公网检查。见 [中文调用摘要](evidence/live-upload-zh.json)。

A live Chinese chemistry import also produced 1 chapter, 4 topics and 8 questions. Two browser checks used the running service on its local address and real AI authoring before entering battle. These local-address checks do not substitute for public connectivity checks.

## 可复现命令 / Reproduce

```powershell
.venv\Scripts\python.exe -m pytest tests -q
npm run check
npm run build
npm run test:e2e
$env:TEST_BASE_URL = 'https://empty-seahorse-57.loca.lt'
npm run test:e2e
```

## 截图 / Screenshots

- [桌面新手引导 / Desktop guide](evidence/desktop-guide.png)
- [手机新手引导 / Phone guide](evidence/mobile-guide.png)
- [桌面英语战斗 / Desktop English battle](evidence/desktop-battle.png)
- [手机英语战斗 / Phone English battle](evidence/mobile-battle.png)
- [桌面课件上传 / Desktop course upload](evidence/desktop-upload.png)
- [手机课件上传 / Phone course upload](evidence/mobile-upload.png)
- [上传课程战斗 / Uploaded-course battle](evidence/desktop-upload-battle.png)

## 本轮公网复查 / Public recheck for this update

免费隧道在本轮复查中多次返回 502、发生请求超时或更换地址。此前内置版本的公网通过记录保留为历史结果；本轮 AI 上传的本机验收通过，公网端到端验收暂未通过。当前临时地址仅供尝试，提交评审需要再次确认可用性。

The free tunnel returned 502 responses, timed out or changed its address during this update. Previous public starter-game results remain historical. Real AI upload passed on the local service; the public end-to-end recheck has not yet passed. Treat the temporary URL as provisional and recheck before review submission.

## 尚未验证 / Not verified

两位用户修改后的复测、长期学习效果、实体移动设备、大量并发、Docker 构建和长期云托管未验证。Python 检查有上游依赖弃用警告，没有测试失败。免费隧道可能超时或换地址，当前通过不保证截止后持续在线。

Post-change user retests, long-term learning effects, physical mobile devices, high concurrency, a Docker build and durable hosting are not verified. Python checks emitted upstream deprecation warnings without test failures. A passing run does not guarantee continuing availability of the free tunnel.
