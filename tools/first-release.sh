#!/usr/bin/env bash
# Only for the owner publishing the clean initial source archive.
set -euo pipefail
cd "$(dirname "$0")/.."
repo=IT-NuanxinPro/codex-skills
about='让 Codex 把口语需求变成可验证的交付。需求访谈、项目分析、任务拆解、变更追踪与实证验收。Bilingual Agent Skills for Codex, with guides for Claude Code, Gemini CLI and Copilot.'
tag="v$(cat VERSION)"
[[ "$tag" == v5.0.0 && -f "release/$tag.md" ]]
python3 tests/check.py
python3 tools/package.py
if [[ "${1:-}" != --publish ]]; then
  echo "Dry run only. To publish $repo publicly, run bash tools/first-release.sh --publish"
  exit 0
fi
[[ "$(gh api user --jq .login)" == IT-NuanxinPro ]] || { echo 'Check GitHub account'; exit 1; }
[[ ! -e .git ]] || { echo 'Use a fresh extracted source archive.'; exit 1; }
git init -b main
git add -- .github/workflows/{check,release}.yml .gitignore CHANGELOG.md INSTALL.md LICENSE README.md README.en.md VERSION \
  docs/{clients,clients.en,codex,codex.en,releasing}.md docs/media/change-{zh,en}.svg "release/$tag.md" \
  skills/spec-helper/{LICENSE,SKILL.md,agents/openai.yaml,references/playbook.md,references/tracking.md,scripts/inspect_project.py,scripts/track.py} \
  tests/check.py tools/{install.py,demo.py,package.py,check_codex.py,first-release.sh}
git diff --cached --check
git -c user.name=IT-NuanxinPro -c user.email=105851435+IT-NuanxinPro@users.noreply.github.com commit -m "Publish Codex Skills $tag"
gh repo create "$repo" --public --description "$about" --source=. --remote=origin --push
git -c user.name=IT-NuanxinPro -c user.email=105851435+IT-NuanxinPro@users.noreply.github.com tag -a "$tag" -m "Codex Skills $tag"
git push origin "refs/tags/$tag"
echo "Release workflow requested. Check https://github.com/$repo/actions and https://github.com/$repo/releases/tag/$tag"
