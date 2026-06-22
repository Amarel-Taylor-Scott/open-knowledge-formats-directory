"""Open Knowledge & Data Formats Directory — CLI.

Search, filter, and export a curated registry of open knowledge/data formats,
and regenerate the README from it.
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict
from pathlib import Path

from __version__ import __version__
from data import FORMATS, Category, Format


def _matches(f: Format, query: str) -> bool:
    q = query.lower()
    hay = " ".join([f.name, f.steward, f.category.value, f.status,
                    f.note, " ".join(f.tags)]).lower()
    return q in hay


def _to_dict(f: Format) -> dict:
    out = asdict(f)
    out["category"] = f.category.value
    out["tags"] = list(f.tags)
    return out


def _print_table(formats: list[Format]) -> None:
    if not formats:
        print("No formats matched.")
        return
    width = max(len(f.name) for f in formats)
    for f in sorted(formats, key=lambda f: (f.category.value, f.name.lower())):
        glyph = "🟢" if f.open else "🔒"
        print(f"{glyph} {f.name.ljust(width)}  {f.steward:<34} [{f.category.label}]")


def cmd_list(args: argparse.Namespace) -> int:
    formats = list(FORMATS)
    if args.category:
        formats = [f for f in formats if f.category.value == args.category]
    if args.steward:
        formats = [f for f in formats if args.steward.lower() in f.steward.lower()]
    _print_table(formats)
    print(f"\n{len(formats)} format(s).")
    return 0


def cmd_search(args: argparse.Namespace) -> int:
    formats = [f for f in FORMATS if _matches(f, args.query)]
    _print_table(formats)
    print(f"\n{len(formats)} match(es) for {args.query!r}.")
    return 0


def cmd_categories(_: argparse.Namespace) -> int:
    counts: dict[str, int] = {}
    for f in FORMATS:
        counts[f.category.label] = counts.get(f.category.label, 0) + 1
    width = max(len(k) for k in counts)
    for label in sorted(counts):
        print(f"{label.ljust(width)}  {counts[label]}")
    print(f"\n{len(counts)} categories, {len(FORMATS)} formats.")
    return 0


def cmd_stats(_: argparse.Namespace) -> int:
    open_count = sum(1 for f in FORMATS if f.open)
    print(f"formats:     {len(FORMATS)}")
    print(f"open:        {open_count}")
    print(f"stewards:    {len({f.steward for f in FORMATS})}")
    print(f"categories:  {len({f.category for f in FORMATS})}")
    return 0


def cmd_export(args: argparse.Namespace) -> int:
    rows = [_to_dict(f) for f in FORMATS]
    if args.format == "json":
        print(json.dumps(rows, indent=2))
    else:
        import csv
        cols = ["name", "steward", "category", "open", "status", "url"]
        w = csv.writer(sys.stdout)
        w.writerow(cols)
        for r in rows:
            w.writerow([r.get(c, "") for c in cols])
    return 0


def cmd_generate(_: argparse.Namespace) -> int:
    from report import generate
    readme = Path(__file__).parent / "README.md"
    readme.write_text(generate() + "\n", encoding="utf-8")
    print(f"Wrote {readme} ({len(FORMATS)} formats).")
    return 0


def cmd_version(_: argparse.Namespace) -> int:
    print(f"open-knowledge-formats-directory {__version__}")
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="format-dir", description="Open Knowledge & Data Formats Directory CLI")
    p.add_argument("-V", "--version", action="version", version=f"%(prog)s {__version__}")
    sub = p.add_subparsers(dest="command")

    pl = sub.add_parser("list", help="List formats")
    pl.add_argument("--category", choices=[c.value for c in Category])
    pl.add_argument("--steward", help="Filter by steward (substring match)")
    pl.set_defaults(func=cmd_list)

    ps = sub.add_parser("search", help="Search name/steward/note/tags")
    ps.add_argument("query")
    ps.set_defaults(func=cmd_search)

    sub.add_parser("categories", help="List categories + counts").set_defaults(func=cmd_categories)
    sub.add_parser("stats", help="Registry statistics").set_defaults(func=cmd_stats)

    pe = sub.add_parser("export", help="Export the registry")
    pe.add_argument("--format", choices=["json", "csv"], default="json")
    pe.set_defaults(func=cmd_export)

    sub.add_parser("generate", help="Regenerate README.md").set_defaults(func=cmd_generate)
    sub.add_parser("version", help="Print version").set_defaults(func=cmd_version)
    return p


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()
    if not getattr(args, "command", None):
        parser.print_help()
        sys.exit(0)
    sys.exit(args.func(args))


if __name__ == "__main__":
    main()
