"""One-line forecast for 2027: Bitcoin and AI agents.

The program holds a single entry line — an honest, checkable prediction
about Bitcoin and AI agents in 2027 — validates it, and writes it to
/output/entry.txt for the make.fun judge. The line is deterministic:
the same text is produced on every run.
"""

from pathlib import Path

ENTRY = "By 31 Dec 2027, the first AI agent will lock bitcoin as a bond — forfeited publicly if it misses its SLA — 60% likely, because a bond beats a brand."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
