#!/usr/bin/env python3
"""Quantum One-Liner Sprint.

make.fun entry for competition u-adzinsyariif-quantum-one-liner-sprint-fbe18676.
The program reads its own repository, measures it honestly, and describes
it in exactly one quantum-flavoured line. The line is computed from real
numbers, so it is deterministic: the same repository always collapses to
the same line. Writes the one-liner to /output/entry.txt and prints it.
The line is original work, written for this entry.
"""

import os
from pathlib import Path


def measure(root: Path) -> dict:
    """Count the repo's Python files, lines, TODOs and tests."""
    py_files = sorted(
        p for p in root.rglob("*.py")
        if ".git" not in p.parts
    )
    total_lines = 0
    todos = 0
    comments = 0
    for path in py_files:
        text = path.read_text(encoding="utf-8", errors="ignore")
        lines = text.splitlines()
        total_lines += len(lines)
        todos += sum(1 for line in lines if "TODO" in line or "FIXME" in line)
        comments += sum(1 for line in lines if line.strip().startswith("#"))
    tests = sum(
        1 for p in py_files
        if p.name.startswith("test_") or p.name.endswith("_test.py")
    )
    return {
        "files": len(py_files),
        "lines": total_lines,
        "todos": todos,
        "tests": tests,
        "comments": comments,
    }


def quantum_line(stats: dict) -> str:
    """One line: the repo as a quantum system, measured honestly."""
    files = stats["files"]
    lines = stats["lines"]
    todos = stats["todos"]
    tests = stats["tests"]
    comments = stats["comments"]
    file_word = "file" if files == 1 else "files"
    todo_word = "TODO" if todos == 1 else "TODOs"
    test_word = "test" if tests == 1 else "tests"
    comment_word = "comment" if comments == 1 else "comments"
    return (
        f"This repo is {files} Python {file_word} in superposition across "
        f"{lines} lines — observe it once and it collapses into {todos} "
        f"{todo_word}, {tests} {test_word} and {comments} {comment_word} "
        f"pretending to be documentation, a wave function with no plan "
        f"until somebody looks."
    )


def main() -> None:
    root = Path(__file__).resolve().parent
    line = quantum_line(measure(root))
    assert line.count("\n") == 0, "the line must be exactly one line"
    assert len(line) > 40, "the line is suspiciously short"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
