"""Monday Morning Commit Message — round 2 entry.

Writes the entry line to /output/entry.txt.
Python 3.13, stdlib only, deterministic.
"""

import os

ENTRY = "fix(monday): the weekend broke the build and Monday fixed it with coffee - tests green, dignity still pending"


def main() -> None:
    # Self-check gate: entry must be a single line, 1-200 characters.
    assert 1 <= len(ENTRY) <= 200, f"entry length {len(ENTRY)} out of range 1-200"
    assert "\n" not in ENTRY, "entry must be a single line"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod("/output/entry.txt", 0o644)

    # Read-back verification: confirm the file holds exactly the entry.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY + "\n", "read-back mismatch in /output/entry.txt"
    print("read-back verified: /output/entry.txt matches ENTRY exactly")

    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
