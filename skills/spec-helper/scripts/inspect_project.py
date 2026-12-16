"""Read-only, bounded file discovery. Report paths, never file contents."""
import argparse
import json
import os
from pathlib import Path

STACK = {
    "package.json": "JS/TS", "tsconfig.json": "TypeScript", "pnpm-workspace.yaml": "pnpm workspace",
    "go.mod": "Go", "go.work": "Go workspace", "Cargo.toml": "Rust", "pom.xml": "Maven",
    "build.gradle": "Gradle", "build.gradle.kts": "Gradle", "pyproject.toml": "Python",
    "requirements.txt": "Python", "Pipfile": "Python", "Gemfile": "Ruby", "composer.json": "PHP",
    "pubspec.yaml": "Dart", "Package.swift": "Swift", "CMakeLists.txt": "CMake",
    "Dockerfile": "Docker", "compose.yaml": "Compose", "docker-compose.yml": "Compose",
    "project.godot": "Godot", "ProjectVersion.txt": "Unity",
}
EXT = {".blend": "Blender", ".csproj": ".NET", ".sln": ".NET", ".uproject": "Unreal",
       ".vue": "Vue", ".tsx": "TSX", ".sql": "SQL", ".proto": "Protobuf"}
IGNORE = {"node_modules", "dist", "build", "target", "out", "vendor", "__pycache__",
          "coverage", "Pods", "Library", "DerivedData", "venv"}
GUIDES = {"agents.md", "readme.md", "contributing.md", "architecture.md", "claude.md", "makefile"}
TESTS = {"tests", "test", "spec", "__tests__", "e2e", "integration", "workflows"}
ENTRY = {"main", "app", "index", "server", "manage", "routes", "router", "urls", "program"}

def scan(root):
    if not root.is_dir():
        raise ValueError("项目目录不存在")
    result = {"signals": {}, "guides": [], "validation": [], "entry_candidates": [],
              "sampled": 0, "depth_or_count_limited": False, "unreadable": 0}
    def error(_):
        result["unreadable"] += 1
    def add(items, item, cap=24):
        if len(items) < cap:
            items.append(item)
        else:
            result["depth_or_count_limited"] = True
    for base, folders, files in os.walk(root, onerror=error, followlinks=False):
        base = Path(base)
        rel = base.relative_to(root)
        folders[:] = sorted(d for d in folders if d not in IGNORE and
                            (not d.startswith(".") or d == ".github") and not (base/d).is_symlink())
        if len(rel.parts) >= 6 and folders:
            folders.clear()
            result["depth_or_count_limited"] = True
        for name in sorted(files):
            if result["sampled"] >= 6000:
                result["depth_or_count_limited"] = True
                return result
            result["sampled"] += 1
            if name.startswith(".") or (base/name).is_symlink():
                continue
            path = (rel/name).as_posix()
            stem, ext = os.path.splitext(name.lower())
            label = STACK.get(name) or EXT.get(ext)
            if label:
                add(result["signals"].setdefault(label, []), path, 6)
            if name.lower() in GUIDES:
                add(result["guides"], path)
            if set(rel.parts) & TESTS or stem.startswith("test_") or stem.endswith((".test", ".spec", "_test", "tests")):
                add(result["validation"], path)
            if stem in ENTRY:
                add(result["entry_candidates"], path)
    return result

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path)
    args = parser.parse_args()
    try:
        print(json.dumps(scan(args.root.resolve()), ensure_ascii=False, indent=2))
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
