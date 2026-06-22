"""Registry integrity + CLI smoke tests (pure stdlib, no network)."""

from __future__ import annotations

import json

import data
import report
import main as cli


def test_registry_nonempty():
    assert len(data.FORMATS) >= 20


def test_unique_names():
    names = [f.name for f in data.FORMATS]
    assert len(names) == len(set(names)), "duplicate names"


def test_every_entry_has_link_and_fields():
    for f in data.FORMATS:
        assert f.url.startswith("http"), f"{f.name} has no url"
        assert isinstance(f.category, data.Category)
        assert f.steward.strip() and f.status.strip() and f.note.strip()


def test_open_not_proprietary():
    for f in data.FORMATS:
        if f.open:
            assert f.status != "Proprietary", f"{f.name} marked open but Proprietary status"


def test_report_generates_markdown():
    md = report.generate()
    assert md.startswith("<!-- AUTO-GENERATED")
    assert "# 📚 Open Knowledge & Data Formats Directory" in md
    for label in {f.category.label for f in data.FORMATS}:
        assert f"### {label}" in md


def test_export_json_roundtrips():
    rows = [cli._to_dict(f) for f in data.FORMATS]
    back = json.loads(json.dumps(rows))
    assert len(back) == len(data.FORMATS)
    assert all("name" in r and "category" in r for r in back)


def test_cli_parser_builds():
    parser = cli.build_parser()
    ns = parser.parse_args(["list", "--category", "semantic_web"])
    assert ns.func is cli.cmd_list and ns.category == "semantic_web"
    ns = parser.parse_args(["list", "--steward", "W3C"])
    assert ns.steward == "W3C"
    ns = parser.parse_args(["search", "parquet"])
    assert ns.func is cli.cmd_search
