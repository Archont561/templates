"""Lint the catalog's Python automation, layout, and prose."""

import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CHECK = "check"
DOCS = ("README.md", "AGENTS.md", "CONTRIBUTING.md", "backlog", "docs/content/docs")
TOOLS = (
    ("rude", CHECK, "--max-line-length", "110", "tools"),
    ("alint", CHECK),
    ("rumdl", CHECK, *DOCS),
    ("vale", *DOCS),
)


def main() -> None:
    """Run the offline checks used by template CI."""
    for cmd in TOOLS:
        print("$", " ".join(cmd), flush=True)
        subprocess.run(cmd, cwd=ROOT, check=True)


if __name__ == "__main__":
    main()
