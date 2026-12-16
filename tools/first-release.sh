#!/usr/bin/env bash
# Only for the owner publishing the clean initial source archive.
set -euo pipefail
cd "$(dirname "$0")/.."
repo=IT-NuanxinPro/BeyondPrompt
about='BeyondPrompt · 从一句话到可验收的交付。让 Codex 先问清需求，再拆解任务、执行并用测试结果验收。需求变了，自动标出需要复测的任务。Bilingual Agent Skill for Codex · From intent to verified delivery.'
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
  docs/{clients,clients.en,codex,codex.en,releasing}.md docs/media/beyondprompt.svg docs/media/change-{zh,en}.svg "release/$tag.md" \
  skills/spec-helper/{LICENSE,SKILL.md,agents/openai.yaml,references/playbook.md,references/tracking.md,scripts/inspect_project.py,scripts/track.py} \
  tests/check.py tools/{install.py,demo.py,package.py,check_codex.py,first-release.sh}
git diff --cached --check
git -c user.name=IT-NuanxinPro -c user.email=105851435+IT-NuanxinPro@users.noreply.github.com commit -m "Publish BeyondPrompt $tag"
gh repo create "$repo" --public --description "$about" --source=. --remote=origin --push
git -c user.name=IT-NuanxinPro -c user.email=105851435+IT-NuanxinPro@users.noreply.github.com tag -a "$tag" -m "BeyondPrompt $tag"
git push origin "refs/tags/$tag"
echo "Release workflow requested. Check https://github.com/$repo/actions and https://github.com/$repo/releases/tag/$tag"
