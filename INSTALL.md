# 安装 BeyondPrompt

[首页](README.md) · [English](#install-spec-helper) · [其他客户端](docs/clients.md)

## 首次安装

任选一个模块，把[两行安装指令](README.md#安装到-codex)发给 Codex，或下载 [v6.2.0 源码](https://github.com/IT-NuanxinPro/BeyondPrompt/archive/refs/tags/v6.2.0.zip)，在解压后的仓库根目录使用 Python 3.9+。两种方式选一种。Windows 可用 `py -3` 代替 `python3`。

```bash
python3 tools/install.py --user
```

上面的命令默认只装 `spec-helper`。需要全套或只补装四个模块时，直接使用[按需安装](#按需安装)中的命令。打开目标项目，在 Codex 输入 `$`，选择 `spec-helper`，试试[只读验收](README.md#试一次只读验收)。找不到时重启客户端并检查安装目录下是否直接包含 `SKILL.md`。

## 按需安装

先选对安装位置，以下以个人目录为例。项目级安装将 `--user` 换为 `--project "/path/to/project"`。使用 Codex 专用目录时换为 `--codex-home ~/.codex`。在源码根目录执行，以下安装方式选一种即可。

| 想怎么装 | 命令 |
| --- | --- |
| 查看所有模块 | `python3 tools/install.py --list` |
| 只装架构分析 | `python3 tools/install.py --user --skill project-architect` |
| 审查与诊断一起装 | `python3 tools/install.py --user --skill code-reviewer --skill bug-hunter` |
| 全新安装五件套 | `python3 tools/install.py --user --all` |

**已经装了 v6.1.0 需求助手**，核心内容相同，只需补四项。先检查安装状态。若已有其他模块，只保留缺少的名称。先用 `--dry-run` 预览，确认后去掉它再执行。

```bash
python3 tools/install.py --user --doctor
python3 tools/install.py --user --skill project-architect --skill code-reviewer --skill bug-hunter --skill performance-optimizer --dry-run
```

任一目标已存在会阻止整批写入。四个独立模块均无需先装需求助手。在 Codex 输入 `$` 后选择已安装的名称。重启后仍未找到时，检查每个技能目录中是否直接包含 `SKILL.md`。

## 升级与回滚

**先找到原来装在哪里。** 下列命令只检查选中的目录，不会自动跨目录搬移。请先下载上面的源码，安装 ZIP 里不含管理脚本。

| 安装位置 | 在源码根目录运行 |
| --- | --- |
| 个人目录 `~/.agents/skills/` | `python3 tools/install.py --user --doctor` |
| Codex 专用目录 `~/.codex/skills/` | `python3 tools/install.py --codex-home ~/.codex --doctor` |
| 项目内 `.agents/skills/` | `python3 tools/install.py --project "/path/to/project" --doctor` |

自定义了 CODEX_HOME 时把 `~/.codex` 换成实际目录。路径须存在。以下示例使用个人目录，其他位置替换整段 `--user`。同名副本请逐一核对。

```bash
python3 tools/install.py --user --upgrade --dry-run
python3 tools/install.py --user --upgrade
```

- `current` 表示已经是当前内容。`missing` 表示该目录未安装。不要仅凭一个目录的结果重复安装。
- 支持原版 v5.0、v5.1 和 v6.0 的需求助手。备份保存在与 `skills/` 同级的 `beyondprompt-backups/spec-helper-before-6.2.0/`。一次升级一个 Skill，保留项目 `.spec-helper/`。避免同时修改安装文件。
- 如需撤销本次升级，使用同一份源码运行 `python3 tools/install.py --user --rollback --dry-run`，核对路径后去掉 `--dry-run`。回滚把备份移回原位置。
- `custom or unknown` 表示有本地改动、额外文件或未识别版本。先在扫描目录外备份并核对差异。工具拒绝替换未知内容。v5 的 `deep-interview`、`prompt-enhancer`、`proof-check` 仅提示，确认来源再手动移出。继续用 `$spec-helper` 说“只访谈”“只改写”“只验收”。

## Install spec-helper

Choose a single skill with the [Codex instructions](README.en.md#install-in-codex) or extract the [v6.2.0 source](https://github.com/IT-NuanxinPro/BeyondPrompt/archive/refs/tags/v6.2.0.zip) and run `python3 tools/install.py --user` with Python 3.9+. Open the project and try the [read-only check](README.en.md#try-a-read-only-check). Restart Codex if needed.

Use one scope throughout. Choose `--user` for `~/.agents/skills`, `--codex-home ~/.codex` for `~/.codex/skills` (substitute your actual Codex home), or `--project "/path/to/project"` for an existing project. [Other clients](docs/clients.en.md) use their own paths. Each command checks only the selected scope.

```bash
python3 tools/install.py --user --doctor
python3 tools/install.py --user --upgrade --dry-run
python3 tools/install.py --user --upgrade
```

The installer recognizes original v5.0, v5.1 and v6.0 core files. A backup goes to `beyondprompt-backups/spec-helper-before-6.2.0/` beside `skills/`. To undo, run `python3 tools/install.py --user --rollback --dry-run`, then remove `--dry-run` after checking both paths. Rollback moves the backup back. Avoid concurrent edits. Custom files and unknown versions require manual review. The three retired v5 names are reported only. Keep project logs in `.spec-helper/`.

Run `python3 tools/install.py --list` to see available skills. The default is spec-helper. All five skills can be installed separately. Explicitly invoke the four specialists by name in Codex. Any existing target blocks the batch. Pick one command below. Replace `--user` with your scope. The v6.1.0 core is unchanged. To add the four specialists, omit any you already have, preview and then remove `--dry-run`.

```bash
# One
python3 tools/install.py --user --skill code-reviewer
# All five on a clean install
python3 tools/install.py --user --all
# Preview adding the four specialists
python3 tools/install.py --user --skill project-architect --skill code-reviewer --skill bug-hunter --skill performance-optimizer --dry-run
```

## 离线安装 / Offline install

从 [Release](https://github.com/IT-NuanxinPro/BeyondPrompt/releases/tag/v6.2.0) 下载全套包或单项包和 `SHA256SUMS`。在下例替换文件名。确认校验通过后，把所需的完整技能文件夹放到[对应客户端的 skills 目录](docs/clients.md)，不要覆盖本地文件。

Download a single ZIP or the bundle, plus SHA256SUMS. Enter the downloaded file name below. After verifying it, copy the desired folders into your [client’s skills directory](docs/clients.en.md) without overwriting existing files.

```bash
file=BeyondPrompt-v6.2.0.zip
awk -v f="$file" '$2 == f' SHA256SUMS | shasum -a 256 -c -
```
