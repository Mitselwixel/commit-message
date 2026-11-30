#!/usr/bin/env python3
"""Entry program: write the Monday-morning commit message to /output/entry.txt.

One sentence, 103 characters (verified by local test, 30 Nov 2026),
in the voice of a git commit message, explaining why production broke
on Monday morning: Friday's hotfix carried a TODO that said 'fix
before Monday' — and Monday arrived first. Standard library only,
no network, fully deterministic.
"""
import os

LINE = (
    "fix(prod): production broke Monday because Friday's hotfix "
    "carried a TODO that said 'fix before Monday'"
)


def main():
    assert "\n" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    path = os.path.join("/output", "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
