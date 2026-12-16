# BeyondPrompt · 维护和发布 · Maintaining releases

[中文首页](../README.md) · [English](../README.en.md)

**网页发布**　先更新 VERSION 和版本说明，合并到 main。打开 [Publish release](https://github.com/IT-NuanxinPro/BeyondPrompt/actions/workflows/release.yml)，选择 Run workflow，分支选 main，填入含 v 前缀的新版本号。工作流会检查版本、测试并创建标签和发行包。网页和命令行方式二选一，已有标签请勿重复创建。

**Web release**　After merging the version and notes into main, choose Run workflow in Publish release, select main and enter a fresh tag such as v6.2.0. Use this path or push a tag below, never both.

在受信任的维护环境操作。发布前确认 GitHub 账号和目标仓库，确认没有真实日志、个人信息或密钥进入提交。

1. 更新 VERSION、首页和安装指令中固定的版本、技能元数据、CHANGELOG.md 和 release/vX.Y.Z.md。核对 [catalog.json](../skills/catalog.json) 中的入口及配套文件。核对根目录和 Skill 中的 MIT 声明。
2. 从项目根目录运行以下检查。带 codex 的命令依赖本地 Codex CLI，使用临时目录检查发现结果，无模型请求。
3. 合并经过检查的变更，再对确定的提交创建版本标签并推送。分支更新只检查，版本标签触发 Release。首次使用需允许 GitHub Actions 运行并写入 Releases。
4. 查看发布任务结果，核对 Release 页面、ZIP 和 SHA256SUMS。重新下载并在空白项目验证。标签不可复用，修复请发布新版本。

```bash
python3 tests/check.py
python3 tests/modules.py --codex
python3 tests/specialists.py
python3 tools/demo.py
python3 tools/package.py
python3 tools/check_codex.py
python3 tools/check_codex.py --skill code-reviewer
```

```bash
tag="v$(cat VERSION)"
git tag -a "$tag" -m "BeyondPrompt $tag"
git push origin "refs/tags/$tag"
```

If Actions is unavailable and the tag already exists on GitHub, check for an existing release first. Run the following fallback only if the release is absent and no publisher is running.

```bash
tag="v$(cat VERSION)"
gh release create "$tag" dist/*-"$tag".zip dist/SHA256SUMS \
  --verify-tag --repo IT-NuanxinPro/BeyondPrompt --title "BeyondPrompt $tag" \
  --notes-file "release/$tag.md"
```

**Release checklist**　Update VERSION, pinned instructions, metadata, changelog, package allowlist and bilingual notes. Run checks, confirm the account and inspect staged paths for private files. Push a fresh annotated tag after merging the reviewed commit. The tag workflow verifies the version, runs checks, builds the package and creates the release. Verify the public assets and checksum using a clean download. Never reuse an existing version.

## 扩展目录

同一流程中不同的工作阶段继续放在 `spec-helper/references/`。只有能单独安装、有独立任务和验收方式的工作才拆成 Skill。不要为了增加入口数量拆开访谈、改写和验收。

1. 在 `skills/<name>/` 放入 `SKILL.md`、`agents/openai.yaml` 及根目录 MIT LICENSE。名称为小写字母、数字与连字符组成的短名，最长 64 字符。入口元数据的 name 与目录名一致。默认提示中包含 `$<name>`。
2. 在 [catalog.json](../skills/catalog.json) 增加同名键。值含 `zh`、`en` 及可选的 `extra` 文件列表。只填模块内相对路径，三个基础文件自动包含。每个参考文档从入口直接链接。独立安装不依赖其他模块。
3. 同步更新中英文示例。运行上面的检查。测试在临时目录追加一个示例模块，验证单装、混装、批量失败回退、独立 ZIP 和全套 ZIP。示例模块不会进入发行包。只有一个模块时只生成全套包，避免重复下载。
4. 新增可升级版本时，用上一版干净安装目录的 `maintenance.fingerprint` 注册可信摘要。保留旧摘要。升级和回滚使用相同版本的管理脚本。
5. 分别试用访谈、只改写、试跑、只读验收和授权修复。确认只读不改动项目和日志，提速结论有可比基线。CLI 发现测试不调用模型。

### Extending the catalog

Keep related phases in the core. Add a separate skill only when users can install, run and verify it independently. Match its folder, catalog key and front matter name. Provide SKILL.md, agents/openai.yaml with a dollar-prefixed invocation and a copy of the root license. Register Chinese and English labels and any extra relative paths in the catalog. Link reference documents from the entry point. Test standalone and combined installs with the commands above. A temporary extension exercises multi-skill packaging without entering the release. A single-skill release produces only the bundle. Register known previous fingerprints in maintenance.py before supporting new upgrades. Test model behavior separately from CLI discovery.
