"""Every number on a page comes from the registry, and the pages say what the registry says now."""
import re

import pytest

from fares import cli, config, report
from fares.results import SLOT, Results

r = Results.load()


def test_the_pages_match_the_registry():
    for path, text in cli.pages(r).items():
        assert path.read_text(encoding="utf-8") == text, f"{path.name} is out of date: run python -m fares results"


def test_no_result_is_typed_into_the_readme_by_hand():
    """Outside the slots, a percentage, a dollar amount or a number with a comma or a decimal has to be on this list."""
    typed = SLOT.sub("", cli.TEMPLATE.read_text(encoding="utf-8"))
    typed = re.sub(r"\(https?://[^)]*\)|```.*?```", "", typed, flags=re.S)
    allowed = {"$15", "$1", "$5", "0.7", "0.3", "0.5", "95%", "80%", "40%", "10%", "3.11", "2,000", "2.5"}      # definitions from the plan, not results
    found = set(re.findall(r"\$\d[\d,.]*\d|\$\d|\d[\d,.]*%|\d+,\d{3}|\d+\.\d+", typed))
    assert found <= allowed, found - allowed


def test_the_wording_rules():
    text = cli.README.read_text(encoding="utf-8")
    assert "\u2014" not in text and "goug" not in text.lower()


def test_the_registry_holds_the_whole_test():
    for month in report.BUILDING + report.TEST:
        for m in ("last_month", "regression", "groups"):
            assert f"first.test.{month}.{m}" in r.entries and f"clean.test.{month}.{m}" in r.entries
    assert r.entries["clean.decision.adds"]["source"] == "grade.decide"


@pytest.mark.data
def test_the_registry_matches_the_saved_test_run():
    if not all(p.exists() for p in report.WALKS.values()):
        pytest.skip("needs the full test run")
    import pandas as pd
    from fares import models
    for table, path in report.WALKS.items():
        d = pd.read_parquet(path)
        d = d[d.month.isin(report.TEST)]
        for m in ("last_month", "regression", "trees"):
            assert models.miss(d, m) == pytest.approx(r.entries[f"{table}.test.all.{m}"]["value"], abs=1e-12)
