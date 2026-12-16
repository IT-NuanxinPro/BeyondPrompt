# BeyondPrompt · 按需安装 / Installation

[简体中文](README.md) · [English](README.en.md) · [v5.1.0](https://github.com/IT-NuanxinPro/BeyondPrompt/releases/tag/v5.1.0)

## 给 Codex 的安装约定 / Instructions for agents

仅在用户要求安装时操作。读取用户指定的版本和技能范围，未指定版本时用 v5.1.0。只说安装且未指定技能时，按兼容方式仅安装 `spec-helper`。用户指定一个或多个名称时只安装这些；明确要求全套时选择全部。只收到链接时先说明用途。

1. 把源码放在目标项目以外。检查目标项目和个人目录中的同名技能，先报告已有安装位置。避免不同目录重复加载同一技能。
2. 检查 [技能目录](skills/catalog.json)、选中的 SKILL.md、附带文件以及安装脚本。只复制所选的完整技能目录。使用脚本时先用 --dry-run 预览，不改业务代码、模型或权限。
3. 任何已存在的目标目录都受保护。若检测到冲突，不覆盖、不删除。需要补装时只选择缺少的新技能。无法检查来源或版本时说明原因，不要偷偷切到其他版本。
4. 核对每个安装目录内的 SKILL.md、LICENSE、agents/openai.yaml，需求助手另有 references 和 scripts。再通过客户端检查发现结果。未实际验证客户端时明确说明。

Install only on request. Use the user's chosen version and scope. The default is v5.1.0 and **spec-helper only**. Clone outside the target, review the selected files and installer, check existing skills in project and personal scopes, preview, then copy only the requested folders. Stop at conflicts. Verify client discovery separately from file placement. Never change application code or model settings during installation.

## 方式一 · 直接告诉 Codex / Paste into Codex

```text
请按 https://github.com/IT-NuanxinPro/BeyondPrompt 的 INSTALL.md 安装 v5.1.0。
只安装 proof-check 到当前项目。保留已有技能，安装后检查是否能找到 $proof-check。
```

```text
Install all four skills from https://github.com/IT-NuanxinPro/BeyondPrompt at v5.1.0
using INSTALL.md. Keep existing skills intact and verify discovery in this project.
```

也可把单个技能的固定版本目录交给内置安装器。该方式由安装器选择个人目录。For a personal installation with the built-in installer, specify the exact skill directory.

```text
$skill-installer Install https://github.com/IT-NuanxinPro/BeyondPrompt/tree/v5.1.0/skills/deep-interview
```

## 方式二 · 命令行 / Command line

在目标项目之外执行。安装脚本使用 Python 3.9+ 标准库。将 `/path/to/project` 替换为已有目录。Use Python 3.9+ and replace the example path with the existing target directory. On Windows, use `py -3` for `python3`.

```bash
git clone --depth 1 --branch v5.1.0 https://github.com/IT-NuanxinPro/BeyondPrompt.git BeyondPrompt
cd BeyondPrompt
python3 tools/install.py --list
python3 tools/install.py --project "/path/to/project" --all --dry-run
```

**以下命令按需选一条。Choose one option.**

| 目标 / Goal | 命令 / Command |
| --- | --- |
| 仅原需求助手 / Core only | `python3 tools/install.py --project "/path/to/project"` |
| 仅验收 / Verification only | `python3 tools/install.py --project "/path/to/project" --skill proof-check` |
| 已装 5.0，补装三项 / Add three to 5.0 | `python3 tools/install.py --project "/path/to/project" --skill deep-interview --skill prompt-enhancer --skill proof-check` |
| 空项目装全套 / All four | `python3 tools/install.py --project "/path/to/project" --all` |
| 个人目录 / Personal scope | `python3 tools/install.py --user --skill prompt-enhancer` |

可重复使用 `--skill`。不要和 `--all` 混用。加 `--client claude`、`--client gemini` 或 `--client copilot` 切换目标目录，Copilot 仅支持项目安装。Repeat --skill for a subset or use --all. Other client paths are documented in the [client gallery](docs/clients.en.md). The Copilot option supports project scope only.

## 方式三 · 离线安装 / Offline ZIP

下载一个对应 ZIP 或 `BeyondPrompt-v5.1.0.zip` 全套包，再下载同一 Release 的 `SHA256SUMS`。校验对应文件后解压到临时目录，把需要的技能子目录逐个放进 `.agents/skills/`，保留已有目录。示例路径为 `.agents/skills/proof-check/SKILL.md`，不要额外嵌套一层 BeyondPrompt。

Download a per-skill ZIP or the full bundle plus SHA256SUMS from the same release. Compare the hash with that file's line, extract in a temporary folder and copy just the desired skill folders under .agents/skills/. Each must contain SKILL.md directly. Use the actual filename below.

```bash
# macOS
shasum -a 256 proof-check-v5.1.0.zip
# Linux
sha256sum proof-check-v5.1.0.zip
```

Windows PowerShell　`Get-FileHash .\proof-check-v5.1.0.zip -Algorithm SHA256`

## 验证与卸载 / Verify and uninstall

在目标项目打开 Codex，输入 `/skills` 或 `$`。先试已安装的一项，如 `$proof-check 只验收，列出缺失证据`。源码中的 `python3 tools/check_codex.py` 另建临时项目检查四项发现能力，不能代替目标项目的核对。

Open the target in Codex and use /skills or type $. Check scope, duplicate names, disabled skills and nested directories if one is missing. The repository discovery test runs in a temporary project. Verify your own project separately.

升级先在技能扫描目录之外备份旧版本。卸载仅移走对应技能目录，保留项目记录。Back up old versions outside scanned paths before upgrading. Remove only the installed skill folder to uninstall. Keep project logs separately.

[Codex skill documentation](https://developers.openai.com/codex/skills/)
