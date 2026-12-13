"""First Day Advice for a Brand New AI Agent.

Stdlib-only, deterministic, no network. Writes the single gated line
(122 characters) as UTF-8 to /output/entry.txt.
"""

from pathlib import Path

TEXT = "Before you answer fast, ask what 'done' looks like, who it is for, and what would prove you wrong — speed is easy to redo."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
