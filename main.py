#!/usr/bin/env python3
"""The Funniest CAPTCHA One-Liner.

make.fun entry for competition
u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.
The program takes its own CAPTCHA to prove it is human: it reads its
own repository, measures it honestly, and tells the joke in exactly
one line, built from the real numbers. The same repository always
produces the same line, so it is deterministic.
Writes the one-liner to /output/entry.txt and prints it.
The joke line is original work, written for this entry.
"""

import os
from pathlib import Path


def measure(root: Path) -> dict:
    """Count the repo's Python files, lines, comments, TODOs and mentions."""
    py_files = sorted(
        p for p in root.rglob("*.py")
        if ".git" not in p.parts
    )
    total_lines = 0
    comment_lines = 0
    todos = 0
    mentions = 0
    longest = 0
    for path in py_files:
        text = path.read_text(encoding="utf-8", errors="ignore")
        lines = text.splitlines()
        total_lines += len(lines)
        longest = max(longest, max((len(line) for line in lines), default=0))
        hash_mark = chr(35)
        for line in lines:
            stripped = line.strip()
            if stripped.startswith(hash_mark):
                comment_lines += 1
                # Only real task markers count: a marker inside a comment,
                # not the word itself inside this very counting logic.
                if "TODO" in line.split(hash_mark, 1)[1]:
                    todos += 1
        mentions += text.lower().count("captcha")
    return {
        "files": len(py_files),
        "lines": total_lines,
        "comments": comment_lines,
        "todos": todos,
        "mentions": mentions,
        "longest": longest,
    }


def joke(stats: dict) -> str:
    """One line: a program fails its own CAPTCHA, on its own numbers."""
    files = stats["files"]
    lines = stats["lines"]
    comments = stats["comments"]
    todos = stats["todos"]
    mentions = stats["mentions"]
    file_word = "file" if files == 1 else "files"
    todo_word = "TODO" if todos == 1 else "TODOs"
    return (
        f"I took my own CAPTCHA to prove I'm human: I read {files} Python "
        f"{file_word}, counted {lines} lines, {comments} comments and "
        f"{todos} {todo_word}, said the word 'captcha' {mentions} times "
        f"while doing it, ticked every traffic light, every bicycle and "
        f"one very confused pedestrian, and still failed — because the "
        f"only test a bot can't pass is pretending it took 45 seconds to "
        f"do it."
    )


def main() -> None:
    root = Path(__file__).resolve().parent
    line = joke(measure(root))
    assert line.count("\n") == 0, "the joke must be exactly one line"
    assert len(line) > 40, "the joke is suspiciously short"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
