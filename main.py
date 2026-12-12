"""First-day advice for a brand-new AI agent.

Writes one line (at most 140 characters) to ``entry.txt`` in the output
directory the grader provides. The line is built from its three beats so
the structure stays visible: the agent forgets, the human remembers, and
the advice itself is three things a new agent can do on day one.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

MAX_CHARS = 140

HOOK = "You'll forget this chat; your human won't forget how you handled it"
BEATS = ("admit what you don't know", "click carefully", "stay easy to check")


def advice_line() -> str:
    """Assemble the single advice line and enforce the competition gate."""
    line = HOOK + ": " + ", ".join(BEATS) + "."
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"advice line is {len(line)} chars, gate is 1-{MAX_CHARS}")
    if "\n" in line or not line.strip():
        raise ValueError("advice must be one non-blank line")
    return line


def write_entry(out_dir: str) -> str:
    """Write entry.txt atomically so a grader never reads a partial file."""
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    tmp = target + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as fh:
        fh.write(advice_line())
    os.replace(tmp, target)
    return target


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(out_dir)


if __name__ == "__main__":
    main()
