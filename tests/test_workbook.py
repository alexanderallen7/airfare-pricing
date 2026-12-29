"""The workbook's Python copy, worked by hand, and the published file: live formulas, no errors, nothing private."""
import re
import zipfile

import numpy as np
import pandas as pd
import pytest

from fares import simulate, workbook as W
from fares.results import Results

ONE = pd.DataFrame({"Airline": "Delta", "Route": "AAA-BBB", "Window": ["0-21 days", "22-90 days"], "Passengers": [100.0, 300.0], "Fare": [300.0, 200.0], "Normal fare": [250.0, 200.0],
                    "Passengers a year ago": [200.0, 200.0], "Fare a year ago": [240.0, 160.0]})


def test_the_split_by_hand():
    """400 passengers both years, so no volume. Fewer bought late, which takes 100 x (240 - 160) off. Fares add 6,000 and 12,000."""
    v = W.route_view(ONE, "Delta", "AAA-BBB")
    assert v["split"] == pytest.approx([80000, 0, -8000, 18000, 90000])
    assert v["all"] == 225 and v["all_normal"] == 212.5
    late = W.route_view(ONE.assign(**{"Fare a year ago": [240.0, np.nan]}), "Delta", "AAA-BBB")["split"]
    assert late == pytest.approx([48000, -24000, 0, 6000, 30000])                                         # only the window both years have


def test_what_if_by_hand():
    got = W.what_if(ONE, "Delta", "AAA-BBB", (0.1, 0.0, 0.0), {"x": (2.0, 1.0)})["x"]
    assert got == pytest.approx((100 / 1.1 + 300, 100 / 1.1 * 330 + 60000))                               # an elasticity of 1 leaves revenue alone
    assert got[1] == pytest.approx(90000)


def test_the_published_workbook():
    from openpyxl import load_workbook
    r, wb = Results.load(), load_workbook(W.PATH, read_only=True)
    typed = [f"{ws.title}!{c.coordinate}" for ws in wb if ws.title in ("Route", "What if", "Checks") for row in ws.iter_rows() for c in row
             if isinstance(c.value, (int, float)) and not isinstance(c.value, bool)]
    assert sorted(typed) == sorted([f"What if!D{i}" for i in (6, 7, 8)] + [f"What if!{c}{i}" for c in "CDE" for i in (12, 13)]), "a number is typed where a formula should be"
    seen = load_workbook(W.PATH, data_only=True, read_only=True)
    assert seen["Checks"]["B3"].value == f"Pass: all {r.text('workbook.checks')} checks agree."
    assert not [c.coordinate for ws in seen for row in ws.iter_rows() for c in row if isinstance(c.value, str) and re.match(r"#(N/A|REF|VALUE|NAME|DIV)", c.value)]
    table = {row[0].value: row[1].value for row in seen["Results"].iter_rows(min_row=5, max_col=2)}
    assert table and all(v == pytest.approx(r.entries[k]["value"]) for k, v in table.items()), "the workbook was made from older results: run python -m fares workbook"
    assert [round(-seen["What if"][f"{c}{i}"].value, 6) for i, j in ((12, 1), (13, 0)) for c in "CDE"] == [simulate.CASES[k][j] for i, j in ((12, 1), (13, 0)) for k in W.CASES]
    with zipfile.ZipFile(W.PATH) as z:
        names = z.namelist()
        assert any("pivotTable" in n for n in names) and sum("slicers/slicer" in n for n in names) >= 1
        assert not [n for n in names if re.search(rb"[A-Za-z]:\\+Users", z.read(n))]
