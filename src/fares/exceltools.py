"""What desktop Excel does for the workbook: the PivotTable and its buttons, a full recalculation, and the proof that the
formulas give the Python copy's answers. Windows only. Excel runs as its own hidden copy, so an open workbook is not touched.
"""
from __future__ import annotations

import contextlib
import re
import shutil
import subprocess
import time
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

from . import simulate
from . import workbook as W

DATABASE, ROWS, SUM, TABULAR, DESCENDING, AUTOMATIC, RIGHT = 1, 1, -4157, 1, 2, -4105, -4152
FIELDS = (("Passengers", "Passengers ", "#,##0"), ("Revenue", "Revenue ", "$#,##0"))                     # a caption cannot be the column's own name
RATIOS = (("Average fare", "=Revenue/Passengers", "Fare each way", "$#,##0.00"), ("Average normal", "='Revenue at normal fares'/Passengers", "Normal fare ", "$#,##0.00"), ("Off normal", "=Revenue/'Revenue at normal fares'-1", "Against normal", "+0.0%;-0.0%;0.0%"))
BUTTONS = (("Window", 3, 1), ("Distance", 2, 2), ("Airlines on route", 4, 1), ("Worth a look", 2, 1))
ERRORS = {-2146826281, -2146826246, -2146826259, -2146826288, -2146826252, -2146826265, -2146826273}
BUSY = {-2147418111, -2147417846, -2147352573, -2146827284}
CHANGES = ((0.05, 0.05, 0.05), (0.20, 0.0, -0.10))


def again(what, tries: int = 40):
    """Do something in Excel, and once more a moment later when Excel was busy."""
    import pywintypes
    for left in range(tries - 1, -1, -1):
        try:
            return what()
        except pywintypes.com_error as e:
            if e.hresult not in BUSY or not left:
                raise
            time.sleep(0.5)


@contextlib.contextmanager
def excel():
    import pythoncom
    import win32com.client
    import win32process
    if "EXCEL.EXE" in subprocess.run(["tasklist"], capture_output=True, text=True).stdout.upper():
        raise RuntimeError("Excel is open. Close it, or wait for whoever is using it")
    pythoncom.CoInitialize()
    app = win32com.client.DispatchEx("Excel.Application")
    mine = win32process.GetWindowThreadProcessId(app.Hwnd)[1]
    app.Visible, app.DisplayAlerts, app.ScreenUpdating = False, False, False
    try:
        yield app
    finally:
        again(lambda: [app.Workbooks(1).Close(False) for _ in range(app.Workbooks.Count)])
        again(app.Quit)
        del app
        pythoncom.CoUninitialize()
        _gone(mine)


def _gone(pid: int, wait: float = 15.0) -> None:
    """Make sure the copy of Excel started here has closed. After an error something can still hold on to it."""
    for _ in range(int(wait * 2)):
        if f'"{pid}"' not in subprocess.run(["tasklist", "/FI", f"PID eq {pid}", "/FO", "CSV"], capture_output=True, text=True).stdout:
            return
        time.sleep(0.5)
    subprocess.run(["taskkill", "/PID", str(pid), "/F"], capture_output=True)


def pivot(wb) -> None:
    ws = wb.Worksheets("Airlines")
    t = wb.PivotCaches().Create(DATABASE, "Fares").CreatePivotTable(ws.Range(W.PIVOT_AT), "Airlines_side_by_side")
    t.HasAutoFormat = False
    t.RowAxisLayout(TABULAR)
    t.PivotFields("Airline").Orientation = ROWS
    for source, caption, shape in FIELDS:
        t.AddDataField(t.PivotFields(source), caption, SUM).NumberFormat = shape
    for field, formula, caption, shape in RATIOS:
        t.CalculatedFields().Add(field, formula, True)
        t.AddDataField(t.PivotFields(field), caption, SUM).NumberFormat = shape
    t.PivotFields("Airline").AutoSort(DESCENDING, "Revenue ")
    t.TableStyle2 = "PivotStyleLight1"
    head = ws.Range("C6:G6")
    head.HorizontalAlignment, head.WrapText = RIGHT, True
    left, top = ws.Range("I6").Left, ws.Range("I6").Top
    for field, across, down in BUTTONS:
        b = wb.SlicerCaches.Add2(t, field).Slicers.Add(ws)
        b.Caption, b.Style, b.NumberOfColumns, b.RowHeight = field if field != "Window" else "Bought before the trip", "SlicerStyleLight1", across, 18
        b.Left, b.Top, b.Width, b.Height = left, top, 330, 31 + 21 * down
        top += b.Height + 8


def problems(wb) -> list[str]:
    """Cells that show an error, and formulas Excel marks with an @ because they were stored the old way."""
    found = []
    for ws in wb.Worksheets:
        cells = ws.UsedRange
        for i, row in enumerate(cells.Value2):
            found += [f"{ws.Name} row {i + 1} column {j + 1} shows an error" for j, v in enumerate(row) if isinstance(v, int) and v in ERRORS]
        if ws.Name not in ("Fares", "Routes", "Results"):
            for i, row in enumerate(cells.Formula2):
                found += [f"{ws.Name} {f}" for f in row if isinstance(f, str) and f.startswith("=") and "@" in re.sub(r"\[[^\]]*\]", "", f)]
    return found


def finish(path: Path) -> dict:
    path = Path(path).resolve()
    with excel() as app:
        wb = app.Workbooks.Open(str(path))
        app.Calculation = AUTOMATIC
        pivot(wb)
        app.CalculateFullRebuild()
        bad, verdict = problems(wb), wb.Worksheets("Checks").Range("B3").Value
        for ws in list(wb.Worksheets)[::-1]:
            ws.Activate()
            app.ActiveWindow.ScrollRow = app.ActiveWindow.ScrollColumn = 1
            ws.Range("C5" if ws.Name == "Route" else "A1").Select()
        wb.Save()
    clean(path)
    return {"problems": bad, "checks": verdict}


def clean(path: Path) -> None:
    """The saved file names the folder it was saved in. That doesn't belong in it."""
    new = path.with_suffix(".tmp")
    with zipfile.ZipFile(path) as old, zipfile.ZipFile(new, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as out:
        for item in old.infolist():
            data = old.read(item)
            if item.filename == "xl/workbook.xml":
                data = re.sub(rb'<mc:AlternateContent[^>]*><mc:Choice Requires="x15"><x15ac:absPath.*?</mc:AlternateContent>', b"", data, flags=re.S)
            if item.filename == "docProps/core.xml":
                data = re.sub(rb"(<cp:lastModifiedBy>).*?(</cp:lastModifiedBy>)", rb"\1Alex Allen\2", data, flags=re.S)
            if re.search(rb"[A-Za-z]:\\+Users|x15ac:absPath", data):
                raise ValueError(f"{item.filename} still names a folder on this computer")
            out.writestr(item.filename, data)
    shutil.move(new, path)


def prove(path: Path, fares: pd.DataFrame, routes: pd.DataFrame, picks: int = 400, seed: int = 20261228) -> dict:
    """Pick routes in Excel and compare every number on the two pages with the Python copy. Every airline gets its share."""
    some = routes.groupby("Airline", group_keys=False).apply(lambda g: g.sample(min(len(g), max(10, picks // routes.Airline.nunique())), random_state=seed), include_groups=False).index
    chosen = routes.loc[some, ["Airline", "Route"]].to_numpy().tolist()
    failed, numbers, worst = [], 0, 0.0

    def match(what: str, theirs, ours, near: float) -> None:
        nonlocal numbers, worst
        if ours is None or ours != ours:
            if theirs not in ("", None):
                failed.append(f"{what}: Excel has {theirs}, Python has none")
            return
        numbers += 1
        gap = abs(theirs - ours) if isinstance(theirs, (int, float)) else float("inf")
        worst = max(worst, gap)
        if gap > near:
            failed.append(f"{what}: {theirs} and {ours}")

    with excel() as app:
        wb = again(lambda: app.Workbooks.Open(str(Path(path).resolve()), ReadOnly=True))
        app.Calculation = AUTOMATIC
        one, more, checks = wb.Worksheets("Route"), wb.Worksheets("What if"), wb.Worksheets("Checks")
        for n, (airline, route) in enumerate(chosen):
            change = CHANGES[n % 2]
            again(lambda: setattr(one.Range("C5:C6"), "Value", ((airline,), (route,))))                       # noqa: B023
            again(lambda: setattr(more.Range("D6:D8"), "Value", tuple((x,) for x in change)))                  # noqa: B023
            v, at = W.route_view(fares, airline, route), f"{airline} {route}"
            grid = again(lambda: one.Range("C10:I13").Value2)
            for i in range(3):
                for col, ours in ((0, v["passengers"][i]), (2, v["fare"][i]), (3, v["ago"][i]), (5, v["normal"][i])):
                    match(f"{at} row {i} column {col}", grid[i][col], ours, 1e-6)
            match(f"{at} average", grid[3][2], v["all"], 1e-6), match(f"{at} average normal", grid[3][5], v["all_normal"], 1e-6)
            for (theirs,), ours in zip(again(lambda: one.Range("C18:C22").Value2), v.get("split", [0.0] + [None] * 4)):
                match(f"{at} split", theirs, ours, 1e-3)
            w = W.what_if(fares, airline, route, change, simulate.CASES)
            box = again(lambda: more.Range("C17:E19").Value2)
            for j, case in enumerate(W.CASES):
                match(f"{at} {case} passengers", box[0][j], w[case][0], 1e-5), match(f"{at} {case} revenue", box[2][j], w[case][1], 1e-3)
            if not str(again(lambda: checks.Range("B3").Value)).startswith("Pass"):
                failed.append(f"{at}: the checks page fails")
    return {"routes": len(chosen), "numbers": numbers, "worst": worst, "failed": failed}
