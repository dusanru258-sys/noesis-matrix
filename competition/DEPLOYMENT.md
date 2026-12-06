# 独立项目运行与公开链接 / Operation and public access

项目可只用本仓库安装和运行，不需要原项目目录、数据或配置。内置课程无需模型密钥。AI 上传可用环境变量或本机 `.local/model.json` 配置，不加载旧项目 `.env`。

This repository runs independently of the original source directory, data and configuration. The starter course needs no model key. AI uploads use environment variables or repository-local `.local/model.json`; old project settings are not loaded.

当前试玩：[Noesis Matrix](https://empty-seahorse-57.loca.lt/rpg/noesis/)。报名表还需要 [双语 README 网页](https://empty-seahorse-57.loca.lt/competition/readme.html) 和 [AI 日志网页](https://empty-seahorse-57.loca.lt/competition/ai-log.html)。首次若显示确认页，输入页上展示的 IP 后点 Continue。

The form also needs the public README and AI log links above. If a provider confirmation page appears, enter the IP displayed there and continue.

## 本地与公网 / Local and public service

Windows 安装依赖后双击 `start.cmd`，本地服务会选择可用端口并在确认就绪后打开浏览器。开发模式用 `start-dev.cmd`，会使用单独数据库。

After installing dependencies, `start.cmd` selects an available local port and opens the browser only after readiness. `start-dev.cmd` uses a separate developer database.

公开服务（项目根目录）：

```powershell
$env:NOESIS_DEV = '0'
$env:NOESIS_DATA_DIR = Join-Path (Get-Location) '.local/public'
.venv\Scripts\python.exe -m uvicorn backend.main:app --host 127.0.0.1 --port 8030 --workers 1
```

另开 PowerShell 启动隧道（需要 Node.js）：

```powershell
npx --yes localtunnel --port 8030 --local-host 127.0.0.1 --subdomain noesis-matrix
```

以输出的实际 HTTPS 地址为准，申请的名称不一定能获得。重新连接后更新三份提交链接；保持本机开机、联网和不休眠。免费隧道在测试中出现过超时或换地址，不能保证长期稳定。

Use the actual HTTPS URL printed by the tunnel; the requested name may not be available. Update all three submission links after reconnection. Keep the host powered, connected and awake. Timeouts and URL changes have occurred during testing, so long-term stability is not guaranteed.

## 构建与容器 / Build and container

修改前端后运行 `npm ci`、`npm run build`。修改材料后，先安装 `requirements-dev.txt`，运行 `.venv\Scripts\python.exe scripts/build_docs.py`，重新生成公开网页。

Rebuild frontend edits with `npm ci` and `npm run build`. After documentation changes, install development requirements and run `scripts/build_docs.py` with the project's Python environment to regenerate the public pages.

Dockerfile 使用单个后端进程；部署平台应挂载持久目录 `/data/noesis`。目前尚未执行 Docker 构建、购买云服务或完成长期部署，文件存在不代表这些工作已经完成。

The Dockerfile runs one backend worker. Hosting should persist `/data/noesis`. A Docker build, cloud purchase and durable deployment have not yet been performed.

## DeepSeek 课件生成 / DeepSeek course generation

当前公开服务已配置 DeepSeek。Windows 在 `configure-model.cmd` 的本机窗口内输入密钥；无需把密钥写进前端或 README。完整配置仅存储在被 Git 忽略的 `.local/model.json`，源码 ZIP 不含此配置。部署到新电脑或云端时，需要重新设置 `DEEPSEEK_API_KEY`，可选 `DEEPSEEK_MODEL`（默认 `deepseek-chat`）和 `DEEPSEEK_BASE_URL`（默认 `https://api.deepseek.com`）。OpenAI 兼容服务也可使用 `NOESIS_LLM_API_KEY`、`NOESIS_LLM_BASE_URL`、`NOESIS_LLM_MODEL`。

The current public service is configured for DeepSeek. Enter a key locally with `configure-model.cmd`. Keep credentials out of frontend code and documentation. The private `.local/model.json` is excluded from Git and the source ZIP. On another host, configure `DEEPSEEK_API_KEY`; optional settings are `DEEPSEEK_MODEL` (default `deepseek-chat`) and `DEEPSEEK_BASE_URL` (default `https://api.deepseek.com`). Other compatible services can use `NOESIS_LLM_API_KEY`, `NOESIS_LLM_BASE_URL` and `NOESIS_LLM_MODEL`.

上传文件内容会发送至配置的模型提供方。当前 DeepSeek 路径只读取可复制文字；扫描件和图片需预先 OCR。每次最多 3 个文件、10 MB/文件、20 MB 合计、120 页或 12 万字符；同时最多两个生成任务。任务进度暂存在内存中，成功的课程才以事务写入数据库。服务重启后未完成任务需要重新上传，已完成课程可继续使用。

Uploaded content is sent to the configured model provider. The current DeepSeek path reads selectable text; scans and images require OCR first. Limits are 3 files, 10 MB each, 20 MB total, and 120 pages or 120,000 characters, with at most two concurrent imports. Progress jobs are held in memory; completed campaigns are saved transactionally. A server restart interrupts unfinished imports but preserves completed campaigns.
