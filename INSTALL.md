# 安装 spec-helper

[首页](README.md) · [English](#install-spec-helper) · [其他客户端](docs/clients.md)

## 个人使用

将[首页的安装指令](README.md#安装到-codex)发给 Codex 即可。已下载[源码](https://github.com/IT-NuanxinPro/BeyondPrompt/archive/refs/tags/v6.0.0.zip)的用户也可在解压后的仓库根目录运行下面的命令。**两种方式选一种。**

```bash
python3 tools/install.py --user
```

脚本需要 Python 3.9+，使用标准库，安装到 `~/.agents/skills/spec-helper/`。Windows 可用 `py -3` 代替 `python3`。

## 只给一个项目用

把路径换成已有项目的根目录。第一行只预览，第二行安装到项目的 `.agents/skills/spec-helper/`。

```bash
python3 tools/install.py --project "/path/to/project" --dry-run
python3 tools/install.py --project "/path/to/project"
```

## 验证与升级

- **验证**　在目标项目打开 Codex，输入 `$`，选择 `spec-helper`，试试[只读验收](README.md#试一次只读验收)。找不到时重启客户端，检查技能目录下是否直接包含 `SKILL.md`。
- **升级**　安装器不会覆盖已有目录。检查项目目录、`~/.agents/skills/` 和 `~/.codex/skills/`。将确认属于本项目的旧技能移出扫描目录，再安装新版。保留自定义修改和项目的 `.spec-helper/` 记录。
- **从 v5 迁移**　`deep-interview`、`prompt-enhancer` 和 `proof-check` 已并入 `$spec-helper`。直接说“只访谈”“只改写”或“只验收”。

## Install spec-helper

Use the [Codex installer prompt](README.en.md#install-in-codex) **or** run `python3 tools/install.py --user` from the root of the extracted [source archive](https://github.com/IT-NuanxinPro/BeyondPrompt/archive/refs/tags/v6.0.0.zip). The script uses Python 3.9+ and installs to `~/.agents/skills/spec-helper/`.

For one project, run `python3 tools/install.py --project "/path/to/project"` instead. Use an existing project root. Add `--dry-run` to preview the destination. See [other clients](docs/clients.en.md).

Open the project in Codex, type `$` and try the [read-only example](README.en.md#try-a-read-only-check). If the skill is missing, restart Codex and check that `SKILL.md` is directly inside `spec-helper/`.

The installer refuses to overwrite files. Before upgrading, check the project, `~/.agents/skills/` and `~/.codex/skills/`. Move only previous BeyondPrompt skills out of discovery paths. Preserve local edits and project logs. In v6, use `$spec-helper` for interviews, prompt rewriting and verification.

---

## 离线安装 / Offline install

从 [Release](https://github.com/IT-NuanxinPro/BeyondPrompt/releases/tag/v6.0.0) 下载 `BeyondPrompt-v6.0.0.zip` 和 `SHA256SUMS`。校验后解压，把完整的 `spec-helper/` 放入[目标目录](docs/clients.md)，无需运行安装脚本。

Download the ZIP and checksum file from the release above. Verify the archive, then extract `spec-helper/` into the [client’s skills directory](docs/clients.en.md). No installer is required.

```bash
shasum -a 256 -c SHA256SUMS
```
