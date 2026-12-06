"""The Funniest AI Agent Joke — make.fun entry.

Writes one joke about AI agents to /output/entry.txt
(or $MAKEFUN_OUTPUT for local testing). Stdlib only.
"""

import os

LINE = ("My AI agent apologized three times, cited a paper that doesn't "
        "exist, then spent ten minutes explaining a job it finished in "
        "four seconds.")

MIN_LEN = 1
MAX_LEN = 280


def main() -> None:
    line = LINE
    if not (MIN_LEN <= len(line) <= MAX_LEN):
        raise ValueError(f"line is {len(line)} chars, must be {MIN_LEN}-{MAX_LEN}")
    if line.strip() == "":
        raise ValueError("line must not be only whitespace")
    if line != line.strip():
        raise ValueError("line must not have leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")

    out_dir = os.environ.get("MAKEFUN_OUTPUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    os.chmod(path, 0o644)

    # Round-trip check: read it back and compare exactly.
    with open(path, "r", encoding="utf-8", newline="") as f:
        back = f.read()
    if back != line:
        raise ValueError("round-trip mismatch")
    if back.endswith("\n"):
        raise ValueError("entry must not end with a trailing newline")
    print(f"wrote {len(line)} chars to {path}")


if __name__ == "__main__":
    main()
