# BeyondPrompt · 安装、验证、更新 / Installation

[中文首页](README.md) · [English home](README.en.md)

**仓库已更名，技能名仍是 `spec-helper`。已安装用户无需重装。** 版本标签里的旧文档可能仍使用原仓库名，请以本页为准。

The repository is now BeyondPrompt. The skill ID remains `spec-helper`. Existing installations need no changes. Use this page for current links if a pinned snapshot shows the former repository name.

## 给 Codex 的安装说明

只在用户要求安装的情况下执行。目标是用户当前工作项目，源码仓库应放在其他临时目录。默认版本 `v5.0.0`。如果用户指定其他版本，优先遵循明确选择。检查来源和版本标签，下载失败时不要把未验证的分支当成该版本。

1. 检查目标项目的 `.agents/skills/spec-helper`、个人技能目录和客户端的技能列表。如果已有同名 Skill，先报告路径及差异，保留原文件。不要在同一个客户端里重复安装。
2. 只读取并检查 `skills/spec-helper/` 下的主文件、两份参考、两段 Python 程序及界面配置。可用下方命令从独立目录复制。先看 dry run，再安装。无需执行其他项目命令、变更模型或提供额外密钥。
3. 检查目标有 `SKILL.md`，其中 `name: spec-helper`。验证 references、scripts、agents 目录齐全。在项目中打开新会话，用 `/skills` 或输入 `$` 查找，再发只读试用提示。无法检查客户端发现时明确说明只验证了文件。
4. 只分享仓库链接，未表达安装意图时，先介绍用途。遇到权限或网络限制可改用下方离线方案。

## Commands · 命令行

将 /path/to/project 替换为真实的目标项目绝对路径。请在其它目录克隆源码。
Replace /path/to/project with your existing target directory. Clone the source outside that directory.

```bash
git clone --depth 1 --branch v5.0.0 https://github.com/IT-NuanxinPro/BeyondPrompt.git BeyondPrompt
cd BeyondPrompt
python3 tools/install.py --project "/path/to/project" --dry-run
python3 tools/install.py --project "/path/to/project"
```

For personal Codex scope, choose `python3 tools/install.py --user` instead of project scope. Windows users can use `py -3` in place of `python3`. With the built-in installer, another option is to send the following to Codex. This installs in its skill directory and does not select a specific project.

若需要个人安装，选择上面的 `--user` 方式，或单独把下方指令发给 Codex。个人安装和项目安装二选一。

```text
$skill-installer Install https://github.com/IT-NuanxinPro/BeyondPrompt/tree/v5.0.0/skills/spec-helper
```

## Offline · 离线

下载同一版本的 `spec-helper-v5.0.0.zip` 和 `SHA256SUMS`，放在同一文件夹。macOS 运行 `shasum -a 256 -c SHA256SUMS`，Linux 运行 `sha256sum -c SHA256SUMS`。Windows 可用 `Get-FileHash .\spec-helper-v5.0.0.zip -Algorithm SHA256` 比对。校验后解压到临时目录，只复制一层 `spec-helper` 到目标项目的 `.agents/skills/`。

Download the ZIP and SHA256SUMS from the same release, verify the checksum, extract to a temporary location and copy the single spec-helper folder into the project's .agents/skills directory. The final path must be `.agents/skills/spec-helper/SKILL.md`.

## Verify and maintain · 验证与维护

```text
$spec-helper 只读说明这个项目的入口和现有测试。不要修改任何文件。
```

- 在目标项目打开 Codex，输入 `/skills` 或 `$`。看不到时检查当前工作目录、重复名称、技能是否被禁用以及是否多嵌套了一层目录。项目只读时在可写副本安装。Python 低于 3.9 时可按文本流程工作，脚本不保证可用。
- 更新时先把旧技能备份到技能扫描范围之外，核对新旧版本差异后再安装。回滚时换回备份。卸载只需移走对应的技能目录，项目日志单独保留。
- Open the target in Codex, list skills and try the read-only prompt above. Check scope, disabled skills, duplicate names and nested directories if discovery fails. Python 3.9+ is needed for the bundled tools. Back up an existing skill outside scanned folders before upgrading. Restore that copy to roll back. Removing the installed folder leaves project records intact.

[Official Codex skill documentation](https://developers.openai.com/codex/skills/)
