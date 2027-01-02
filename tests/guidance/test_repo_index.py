"""Tests that docs/REPO_INDEX.md matches this repo's folders and that README.md and AGENTS.md link to it.
They can't judge whether a row's description is true."""

from __future__ import annotations

import os
import re
import subprocess
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
INDEX = "docs/REPO_INDEX.md"
# README.md is release content. Empty this when the next release adds the link (.agent-rules/layout.md).
PENDING = ["README.md does not link to docs/REPO_INDEX.md"]


def local_links(text: str) -> list[str]:
    """Return the local Markdown link targets a reader can click, without anchors. Comments and code don't count."""
    visible = re.sub(r"(?s)<!--.*?-->|```.*?```|`[^`\n]*`", "", text)
    targets = re.findall(r"(?<!!)\[[^]]*\]\(([^)\s]+)\)", visible)
    return [os.path.normpath(target.partition("#")[0]) for target in targets if ":" not in target]


def index_problems(root: Path, files: list[str]) -> list[str]:
    """Compare the index with the links to it and the folders that hold the given files.

    Each folder needs its own row or a row for a folder above it. The root row covers only root files.
    """
    problems = [f"{name} does not link to {INDEX}" for name in ("README.md", "AGENTS.md")
                if INDEX not in local_links((root / name).read_text(encoding="utf-8"))]
    folders = {parent for name in files for parent in Path(name).parents}
    listed = set()
    for block in re.split(r"\n\s*\n", (root / INDEX).read_text(encoding="utf-8")):
        lines = [line.strip() for line in block.strip().splitlines()]
        if not lines or not lines[0].startswith("|"):
            problems += [f"text links to missing {target}" for target in local_links(block)
                         if not (root / INDEX).parent.joinpath(target).exists()]
            continue
        if lines[0] != "| Group | Directory | Contents |" or not re.fullmatch(r"\|( *:?-+:? *\|){3}", "".join(lines[1:2])):
            problems.append("table needs Group, Directory and Contents headings: " + lines[0])
        for row in lines[2:]:
            link = re.fullmatch(r"\| *[^|\s][^|]*\| \[`([^`]+/)`\]\(([^)\s]+)\) \| *[^|\s][^|]*\|", row)
            if not link:
                problems.append("row needs a group, one folder link and contents: " + row)
                continue
            listed.add(Path(link[1]))
            if Path(os.path.normpath(Path(INDEX).parent / link[2])) != Path(link[1]):
                problems.append(f"link for {link[1]} goes to {link[2]}")
            if Path(link[1]) not in folders:
                problems.append(f"lists missing {link[1]}")
    for folder in {Path(name).parent for name in files}:
        if folder not in listed and not listed & set(folder.parents) - {Path(".")}:
            problems.append(f"misses {folder.as_posix()}/")
    return sorted(problems)


class RepoIndexTest(unittest.TestCase):
    def test_the_index_matches_the_tracked_folders(self):
        tracked = subprocess.run(["git", "ls-files", "-z"], cwd=REPO, check=True, capture_output=True, text=True)
        self.assertEqual(index_problems(REPO, [name for name in tracked.stdout.split("\0") if name]), PENDING)

    def test_each_problem_is_named(self):
        head = "| Group | Directory | Contents |\n|---|---|---|\n"
        root_row = "| Start | [`./`](../) | Entry points |\n"
        docs_row = "| Guides | [`docs/`](./) | Guides |\n"
        source_row = "| Source | [`src/`](../src/) | Source |\n"
        good = head + root_row + docs_row + source_row
        files = ["README.md", "AGENTS.md", INDEX, "src/app/main.py"]
        link = f"[Repository index]({INDEX})\n"
        cases = (
            ("correct", {}, files, []),
            ("no README link", {"README.md": f"See {INDEX}\n"}, files, [f"README.md does not link to {INDEX}"]),
            ("other AGENTS.md link", {"AGENTS.md": "[map](docs/MAP.md)\n"}, files,
             [f"AGENTS.md does not link to {INDEX}"]),
            ("nested folder without a row", {INDEX: head + root_row + docs_row}, files, ["misses src/app/"]),
            ("root files without a row", {INDEX: head + docs_row + source_row}, files, ["misses ./"]),
            ("new folder", {}, files + ["tools/run.py"], ["misses tools/"]),
            ("removed folder", {}, files[:-1], ["lists missing src/"]),
            ("link not from docs/", {INDEX: good.replace("(../src/)", "(src/)")}, files,
             ["link for src/ goes to src/"]),
            ("row without a link", {INDEX: good + "| Source | src/ | Source |\n"}, files,
             ["row needs a group, one folder link and contents: | Source | src/ | Source |"]),
            ("row without a group", {INDEX: good + "| | [`src/app/`](../src/app/) | App |\n"}, files,
             ["row needs a group, one folder link and contents: | | [`src/app/`](../src/app/) | App |"]),
            ("broken row with a space after it", {INDEX: good + "| Source | [`src/app/`] | App | \n"}, files,
             ["row needs a group, one folder link and contents: | Source | [`src/app/`] | App |"]),
            ("broken line under the headings", {INDEX: good.replace("|---|---|---|", "|broken|")}, files,
             ["table needs Group, Directory and Contents headings: | Group | Directory | Contents |"]),
            ("other headings", {INDEX: good.replace("| Contents |", "| Notes |")}, files,
             ["table needs Group, Directory and Contents headings: | Group | Directory | Notes |"]),
            ("broken link in the text", {INDEX: "See the [guide](gone.md).\n\n" + good}, files,
             ["text links to missing gone.md"]),
            ("two tables", {INDEX: head + root_row + docs_row + "\n## Source\n\n" + head + source_row}, files, []),
            ("same link written another way", {"README.md": "[Index](./docs/REPO_INDEX.md#folders)\n"}, files, []),
            ("hidden link", {"AGENTS.md": f"<!-- {link.strip()} -->\n"}, files,
             [f"AGENTS.md does not link to {INDEX}"]),
        )
        for name, changes, tracked, problems in cases:
            with self.subTest(name), tempfile.TemporaryDirectory() as folder:
                root = Path(folder)
                (root / "docs").mkdir()
                for path, text in {"README.md": link, "AGENTS.md": link, INDEX: good, **changes}.items():
                    (root / path).write_text(text, encoding="utf-8")
                self.assertEqual(index_problems(root, tracked), problems)


if __name__ == "__main__":
    unittest.main()
