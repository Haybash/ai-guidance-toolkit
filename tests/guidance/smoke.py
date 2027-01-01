"""Offline delivery checks for tracked or untracked native v2.17 layouts."""

import argparse
import json
import os
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "skills/ai-guidance-toolkit/scripts"))
import layout

sys.path.insert(0, str(HERE))
from scenarios import cases

DEFAULTS = dict(code="python.md", testing="testing.md", docs="documentation.md",
                dependencies="dependencies.md", layout="layout.md", features="features.md",
                guidance="ai-guidance/maintenance.md", browser="browser.md")
SKIP = {".git", ".venv", "node_modules", "__pycache__"}


def read(root, name):
    """Reject linked components, non-regular files and paths outside the checkout."""
    path = root
    for part in name.split("/"):
        if part in ("", ".", "..") or "\\" in part or ":" in part:
            raise ValueError("invalid guidance path")
        path = path / part
        if path.is_symlink():
            raise ValueError("linked guidance: " + name)
    if not path.is_file() or path.stat().st_size > 2_000_000:
        raise ValueError("missing or oversized guidance: " + name)
    return path.read_text(encoding="utf-8")


def inventory(root):
    """Collect instruction files only. Never open personal Claude files."""
    files = {}
    for folder, dirs, names in os.walk(root, onerror=raise_error):
        if Path(folder).name == ".claude" and "worktrees" in dirs:
            dirs.remove("worktrees")
        dirs[:] = [d for d in dirs if d not in SKIP]
        for name in names + [d for d in dirs if (Path(folder) / d).is_symlink()]:
            key = (Path(folder) / name).relative_to(root).as_posix()
            if any(d.startswith(key + "/") for d in layout.CLIENT_DIRS) and (root / key).is_symlink():
                raise ValueError("linked client directory: " + key)
            if name == "CLAUDE.local.md":
                files[key] = None
            elif name == "AGENTS.override.md":
                raise ValueError("competing instructions: " + key)
            elif (key in (".agent-rules", *layout.CLIENT_DIRS) or
                  name in ("AGENTS.md", "CLAUDE.md", "ai-guidance.lock.json") or
                  (key.startswith(".agent-rules/") and name.endswith(".md")) or
                  any(key.startswith(d + "/") for d in layout.CLIENT_DIRS)):
                files[key] = read(root, key)
    if layout.LOCK in files:
        rules = json.loads(files[layout.LOCK])["rules"]
        if set(rules) != {f"R{i:02}" for i in range(1, 23)}:
            raise ValueError("expected all 22 rule decisions in lock")
        for rule in rules.values():
            if not rule["owners"] and rule["disposition"] != "excluded":
                raise ValueError("missing rule owner in lock")
            for owner in rule["owners"]:
                key = owner["path"]
                if key not in files and key.endswith(".md") and not key.endswith("CLAUDE.local.md"):
                    files[key] = read(root, key)
    return files


def raise_error(error):
    raise error


def routes(files, profile):
    """Check independent expectations against real targets in the root."""
    problems = layout.layout_problems(files, claude="native")
    if problems:
        raise ValueError("\n".join(problems))
    if not isinstance(profile, dict) or set(profile) - {"language", "topics"}:
        raise ValueError("expected a profile with language and/or topics")
    overrides = profile.get("topics", {})
    language = profile.get("language", "python")
    if language not in ("python", "shell") or not isinstance(overrides, dict) or set(overrides) - DEFAULTS.keys():
        raise ValueError("unsupported language or topic")
    result = {"core": layout.CORE}
    for topic, filename in {**DEFAULTS, "code": language + ".md", **overrides}.items():
        if filename is None and topic not in ("code", "guidance"):
            continue
        if not isinstance(filename, str) or not re.fullmatch(r"(?:[\w-]+/)*[\w-]+\.md", filename):
            raise ValueError("invalid topic path for " + topic)
        path = ".agent-rules/" + filename
        if topic == "browser" and path not in files and topic not in overrides:
            continue
        if path in (layout.CORE, layout.LEDGER) or path not in files:
            raise ValueError(f"unexpected or missing {topic} owner: {path}")
        result[topic] = path
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("repo", type=Path)
    parser.add_argument("--profile", type=Path, help="local JSON topic overrides")
    parser.add_argument("--case", choices=cases("python"), help="preview a single task")
    parser.add_argument("--live", choices=("claude", "codex", "copilot"),
                        help="send approved guidance to a configured model in a disposable fixture")
    parser.add_argument("--ordered", action="store_true", help="explicit read sequence (default on Copilot)")
    parser.add_argument("--allow-model-call", action="store_true")
    args = parser.parse_args()
    if args.ordered and not args.live:
        parser.error("--ordered requires --live")
    if args.live and not (args.case and args.allow_model_call):
        parser.error("--live requires --case and --allow-model-call")
    try:
        profile = json.loads(args.profile.read_text(encoding="utf-8")) if args.profile else {}
        files = inventory(args.repo.resolve(strict=True))
        topics = routes(files, profile)
        print("PASS static | native layout | expected routes only, triggers not checked |", "tracked" if layout.LOCK in files else "untracked")
        for name, case in cases(profile.get("language", "python")).items():
            if args.case and args.case != name:
                continue
            if not set(case.topics) <= topics.keys():
                print("SKIP", name, "no matching owner")
                if args.case:
                    return 2
                continue
            print(name, case.target, "needs", *sorted(case.required(topics)))
            if args.live:
                from clients import run
                return run(args.live, case, files, topics, args.ordered)
        return 0
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        print("FAIL static |", error, file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
