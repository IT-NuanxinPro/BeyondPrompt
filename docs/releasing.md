# BeyondPrompt · 维护和发布 · Maintaining releases

[中文首页](../README.md) · [English](../README.en.md)

**网页发布**　先更新 VERSION 和版本说明，合并到 main。打开 [Publish release](https://github.com/IT-NuanxinPro/BeyondPrompt/actions/workflows/release.yml)，选择 Run workflow，分支选 main，填入含 v 前缀的新版本号。工作流会检查版本、测试并创建标签和发行包。网页和命令行方式二选一，已有标签请勿重复创建。

**Web release**　After merging the version and notes into main, choose Run workflow in Publish release, select main and enter a fresh tag such as v6.0.0. Use this path or push a tag below, never both.

在受信任的维护环境操作。发布前确认 GitHub 账号和目标仓库，确认没有真实日志、个人信息或密钥进入提交。

1. 更新 VERSION、首页和安装指令中固定的版本、技能元数据、CHANGELOG.md 和 release/vX.Y.Z.md。核对 [catalog.json](../skills/catalog.json) 中的单一入口及配套文件。核对根目录和 Skill 中的 MIT 声明。
2. 从项目根目录运行以下检查。最后一条依赖本地 Codex CLI，使用临时目录检查发现结果，无模型请求。
3. 合并经过检查的变更，再对确定的提交创建版本标签并推送。分支更新只检查，版本标签触发 Release。首次使用需允许 GitHub Actions 运行并写入 Releases。
4. 查看发布任务结果，核对 Release 页面、ZIP 和 SHA256SUMS。重新下载并在空白项目验证。标签不可复用，修复请发布新版本。

```bash
python3 tests/check.py
python3 tests/modules.py
python3 tools/demo.py
python3 tools/package.py
python3 tools/check_codex.py
```

```bash
tag="v$(cat VERSION)"
git tag -a "$tag" -m "BeyondPrompt $tag"
git push origin "refs/tags/$tag"
```

If Actions is unavailable and the tag already exists on GitHub, check for an existing release first. Run the following fallback only if the release is absent and no publisher is running.

```bash
tag="v$(cat VERSION)"
gh release create "$tag" "dist/BeyondPrompt-$tag.zip" dist/SHA256SUMS \
  --verify-tag --repo IT-NuanxinPro/BeyondPrompt --title "BeyondPrompt $tag · Spec Helper" \
  --notes-file "release/$tag.md"
```

**Release checklist**　Update VERSION, pinned instructions, metadata, changelog, package allowlist and bilingual notes. Run checks, confirm the account and inspect staged paths for private files. Push a fresh annotated tag after merging the reviewed commit. The tag workflow verifies the version, runs checks, builds the package and creates the release. Verify the public assets and checksum using a clean download. Never reuse an existing version.

## 核对单入口 / Verify the single entry point

确认压缩包只有 `spec-helper/` 一个顶层目录，入口只引用包内实际存在的文件。用访谈、提示词改写、先试跑、只读验收和授权修复分别试用。确认只读请求未写入项目、修复后复测了原用例，且提速结论有可比基线。

Check that the ZIP contains only `spec-helper/` at its root and all referenced files are present. Exercise interviews, rewriting, prototypes, read-only verification and authorized fixes. Confirm read-only runs leave the project untouched, fixes rerun the original case and measured speedups use a comparable baseline.
