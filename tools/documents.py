"""Render or verify the catalog's checked-in root documents."""

import argparse
from pathlib import Path

from jinja2 import Environment, FileSystemLoader, StrictUndefined

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    """Compare UTF-8 output byte-for-byte; check mode never writes files."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="fail on drift instead of writing")
    args = parser.parse_args()
    env = Environment(
        loader=FileSystemLoader(ROOT / "gh-templates"),
        undefined=StrictUndefined, keep_trailing_newline=True,
    )
    stale = []
    for name in ("README.md", "AGENTS.md"):
        template = name + ".j2"
        data = env.get_template(template).render(
            notice=f"<!-- Generated from gh-templates/{template}; edit the template instead. -->",
            render_command="pixi run --locked crossgrain run documents",
        ).encode("utf-8")
        target = ROOT / name
        if not target.exists() or target.read_bytes() != data:
            stale.append(name)
            if not args.check:
                target.write_bytes(data)
    if args.check and stale:
        raise ValueError("Stale documents: " + ", ".join(stale) + "; run the documents task")


if __name__ == "__main__":
    main()
