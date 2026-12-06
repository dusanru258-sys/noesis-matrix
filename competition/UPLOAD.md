# 上传到新的 GitHub 仓库

新仓库名称：`noesis-matrix`。此目录已初始化为独立 Git 仓库，当前分支是 `codex/standalone`，没有连接旧仓库。尚未上传到 GitHub。

## 在这台电脑上使用 GitHub Desktop

1. 打开 GitHub Desktop，点击左上角 **File → Add local repository**。
2. 点击 **Choose**，选中本文件所属项目的 `noesis-matrix` 文件夹，然后点击 **Add repository**。不要选父文件夹或旧项目。
3. 左下角 **Summary** 填写 `Initial standalone Noesis Matrix`，点击 **Commit to codex/standalone**。这是把当前文件保存为本地版本。
4. 点击窗口上方 **Publish repository**。名称填 `noesis-matrix`；如需公开源码，取消勾选 **Keep this code private**，再点击 **Publish repository**。
5. 上传完成后，点击 **Repository → View on GitHub**。网页上应能看到 `README.md`、`backend`、`public` 和 `competition`。看到这些文件才算上传完成。

如果你是在其他电脑上解压 ZIP 后操作，先在 GitHub Desktop 添加解压后的文件夹；若提示该目录还不是 Git 仓库，点击提示中的 **create a repository here**，创建后从第 3 步继续。

源码包不包含密钥、数据库、原项目 Git 历史或本机依赖。第一次本地运行按 README 安装依赖；AI 上传需要用 `configure-model.cmd` 在目标电脑重新配置 DeepSeek，压缩包不会携带你的密钥。上传源码不会自动变成可运行网站，当前试玩地址仍依赖运行电脑和公网隧道。
