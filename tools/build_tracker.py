# Maintainer tool only. Toolkit users do not need this file.
# Builds tracker/job-search-tracker.xlsx from the tracker text in
# project-instructions.md and skills/lets-apply/SKILL.md, so the sheet's
# columns and dropdown values cannot drift from the instructions.
# It stops with a FAIL message if it cannot find the column line or the
# value lists, or if the two files disagree. It removes personal metadata
# and scans the finished file. Never re-save the committed file in a
# spreadsheet app: that writes metadata back. Rebuild it with this script.
# No frozen panes: they take too much space in Google Sheets.
# Needs openpyxl (pip install openpyxl).
# Usage, from the repository root:
#   python3 tools/build_tracker.py            parse, compare, build, scan
#   python3 tools/build_tracker.py --check    parse, compare, check the committed file; changes nothing
import sys, re, io, zipfile, difflib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILES = [ROOT / "project-instructions.md", ROOT / "skills/lets-apply/SKILL.md"]
OUT = ROOT / "tracker/job-search-tracker.xlsx"
FIRST, LAST = "offer a one-row table", "Put the next action in Notes"
SKIP_LINE = "- If I decide to Skip, Status is Closed and Outcome stays blank."
NEEDED = ["Company", "Position", "Career lane", "AI recommendation", "My decision",
          "Application date", "First interview date", "Status", "Outcome"]
FIRST_ROW, LAST_ROW, LANE_SLOTS = 10, 509, 6   # 500 entry rows under the header in row 9
HEADER_ONE_LINE = ["First interview date"]      # headers whose column must fit the text on one line
FORBIDDEN = ["openpyxl", "claude", "anthropic", "/home/", "/root", "/tmp", "\\users\\",
             "dc:creator", "lastmodifiedby", "dcterms:created", "dcterms:modified"]

def fail(msg):
    sys.exit(f"FAIL {msg}")

def parse(path):
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except OSError as e:
        fail(f"{path.name}: cannot read file ({e.strerror})")
    s = [i for i, l in enumerate(lines) if FIRST in l]
    e = [i for i, l in enumerate(lines) if LAST in l]
    if len(s) != 1 or len(e) != 1 or e[0] <= s[0]:
        fail(f"{path.name}: could not find the tracker section (one line containing {FIRST!r}, "
             f"then one containing {LAST!r}; found {len(s)} and {len(e)})")
    section = [l.strip() for l in lines[s[0]:e[0] + 1] if l.strip()]
    section[0] = section[0][section[0].index("Once I have"):] if "Once I have" in section[0] else section[0]
    cols = [l for l in section if " · " in l]
    if len(cols) != 1:
        fail(f"{path.name}: could not find the column line (one line with ' · ' separators; found {len(cols)})")
    columns = [c.strip() for c in cols[0].split(" · ")]
    if len(columns) != 12:
        fail(f"{path.name}: column line has {len(columns)} columns, expected 12: {columns}")
    for name in NEEDED:
        if name not in columns:
            fail(f"{path.name}: could not find column {name!r} in the column line")
    def values(label):
        m = [re.match(rf"^- {label} is one of: (.+?)\.(\s|$)", l) for l in section]
        m = [x for x in m if x]
        if len(m) != 1:
            fail(f"{path.name}: could not find the {label} list (a line '- {label} is one of: ...'; found {len(m)})")
        return [v.strip() for v in m[0].group(1).split(",")]
    status, outcome = values("Status"), values("Outcome")
    verdict = [re.match(r"^- \*\*Verdict:\*\* (.+)$", l.strip()) for l in lines]
    verdict = [x for x in verdict if x]
    if len(verdict) != 1:
        fail(f"{path.name}: could not find the verdict values (one line '- **Verdict:** Apply / Maybe / Skip'; found {len(verdict)})")
    verdicts = [v.strip() for v in verdict[0].group(1).split(" / ")]
    if SKIP_LINE not in section:
        fail(f"{path.name}: could not find the line {SKIP_LINE!r} in the tracker section")
    if "Closed" not in status or "Skip" not in verdicts:
        fail(f"{path.name}: the Skip rule needs 'Closed' in Status and 'Skip' in the verdict values")
    return {"section": section, "columns": columns, "status": status,
            "outcome": outcome, "verdicts": verdicts}

def compare():
    a, b = parse(FILES[0]), parse(FILES[1])
    if a["section"] != b["section"]:
        print("".join(difflib.unified_diff([l + "\n" for l in a["section"]], [l + "\n" for l in b["section"]],
                                           FILES[0].name, FILES[1].name)))
        fail("tracker sections differ between the two files")
    print(f"PASS: tracker sections identical ({len(a['section'])} lines); "
          f"{len(a['columns'])} columns; Status {a['status']}; Outcome {a['outcome']}; verdicts {a['verdicts']}")
    return a

def letter(spec, name):
    return "ABCDEFGHIJKL"[spec["columns"].index(name)]

def style(ws):
    # Looks only: no values read by formulas, no validation, no row or column positions.
    from copy import copy
    from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
    green, grey = PatternFill("solid", fgColor="D9EAD3"), PatternFill("solid", fgColor="D9D9D9")
    thin = Side(style="thin", color="999999")
    for r in range(4, 9):
        for c in "ABCDEFGHI":
            cell = ws[f"{c}{r}"]
            cell.border = Border(left=thin, right=thin, top=thin, bottom=thin)
            cell.alignment = Alignment(horizontal="left" if c == "A" else "center", vertical="center",
                                       wrap_text=True)
            if r >= 5 and c != "A":   # calculated cells
                cell.fill = green
    ws["H4"].fill, ws["I4"].fill = grey, green
    for c in "ABCDEFGHIJKL":
        ws[f"{c}9"].alignment = Alignment(vertical="center", wrap_text=True)

    ws["G3"] = "Green cells calculate automatically: do not type or paste in them."
    ws.merge_cells("G3:I3")
    ws["G3"].font = Font(bold=True)
    ws["G3"].alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    edge = Side(style="medium", color="E06666")
    for c in "GHI":
        ws[f"{c}3"].fill = PatternFill("solid", fgColor="F4B6B0")
        ws[f"{c}3"].border = Border(top=edge, bottom=edge, left=edge if c == "G" else None,
                                    right=edge if c == "I" else None)

    for row in ws.iter_rows(min_row=1, max_row=LAST_ROW, max_col=12):
        for cell in row:
            font = copy(cell.font)
            font.name, font.scheme, font.size = "Arial", None, 18 if cell.coordinate == "A1" else 10
            cell.font = font

def build(spec):
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment
    from openpyxl.worksheet.datavalidation import DataValidation
    wb = Workbook()
    ws = wb.active
    ws.title = "Tracker"
    bold, wrap = Font(bold=True), Alignment(wrap_text=True, vertical="top")
    grey, dark = PatternFill("solid", fgColor="D9D9D9"), PatternFill("solid", fgColor="BFBFBF")
    entry = PatternFill("solid", fgColor="FFF2CC")
    widths = [28, 28, 30, 18, 14, 21, 16, 19, 22, 14, 18, 40]
    for i, w in enumerate(widths):
        ws.column_dimensions["ABCDEFGHIJKL"[i]].width = w

    ws["A1"] = "Job search tracker"
    ws["A1"].font = Font(bold=True, size=14)
    ws["A2"] = ("Use a private copy for real data; never publish or share it. Only Company and Position are "
                "required. Add an Application date only after you submit. If you Skip, set Status to Closed and "
                "leave Outcome blank.")
    ws["A3"] = (f"The summary counts rows {FIRST_ROW} to {LAST_ROW} only. Pasting can bypass or remove dropdowns. "
                "A lane that does not match row 4 counts under Other or no lane. Any entry in a date column "
                "counts as a date.")
    for r in (2, 3):
        ws.merge_cells(f"A{r}:F{r}")
        ws[f"A{r}"].alignment = wrap
        ws.row_dimensions[r].height = 30

    lanes_first, lanes_last = "B", "ABCDEFGHIJKL"[LANE_SLOTS]   # B..G
    other, total = "ABCDEFGHIJKL"[LANE_SLOTS + 1], "ABCDEFGHIJKL"[LANE_SLOTS + 2]  # H, I
    ws["A4"] = ("Type your lane names (from career-strategy.md) in the yellow cells. If you have only one lane, "
                "leave the other yellow cells empty.")
    ws["A4"].font, ws["A4"].alignment = bold, wrap
    ws.row_dimensions[4].height = 72
    for i in range(LANE_SLOTS):
        ws.cell(row=4, column=2 + i).fill = entry
    ws[f"{other}4"], ws[f"{total}4"] = "Other or no lane", "Total"
    for c in (other, total):
        ws[f"{c}4"].font, ws[f"{c}4"].alignment = bold, wrap

    rng = lambda name: f"${letter(spec, name)}${FIRST_ROW}:${letter(spec, name)}${LAST_ROW}"
    D, H, I = rng("Career lane"), rng("Application date"), rng("First interview date")
    J, K = rng("Status"), rng("Outcome")
    lanes = f"${lanes_first}$4:${lanes_last}$4"
    unlisted = f"(1-({D}<>\"\")*ISNUMBER(MATCH({D},{lanes},0)))"
    offer = f"((({J}=\"Offer\")+({K}=\"Accepted\")+({K}=\"Offer declined\"))>0)"
    both = f"({H}<>\"\")*({I}<>\"\")"
    rows = {5: ("Applications", f"({H}<>\"\")"), 6: ("Interviews", f"({I}<>\"\")"),
            7: ("Offers", offer)}
    for r, (label, cond) in rows.items():
        ws[f"A{r}"] = label
        ws[f"A{r}"].font = bold
        for i in range(LANE_SLOTS):
            c = "ABCDEFGHIJKL"[1 + i]
            ws[f"{c}{r}"] = f"=IF({c}$4=\"\",\"\",SUMPRODUCT(({D}={c}$4)*{cond}))"
        ws[f"{other}{r}"] = f"=SUMPRODUCT({unlisted}*{cond})"
        ws[f"{total}{r}"] = f"=SUMPRODUCT({cond}*1)"
    ws["A8"] = "Interview rate"
    ws["A8"].font = bold
    for i in range(LANE_SLOTS):
        c = "ABCDEFGHIJKL"[1 + i]
        ws[f"{c}8"] = f"=IF(N({c}5)=0,\"\",SUMPRODUCT(({D}={c}$4)*{both})/{c}5)"
    ws[f"{other}8"] = f"=IF({other}5=0,\"\",SUMPRODUCT({unlisted}*{both})/{other}5)"
    ws[f"{total}8"] = f"=IF({total}5=0,\"\",SUMPRODUCT({both})/{total}5)"
    for c in "BCDEFGHI":
        ws[f"{c}8"].number_format = "0%"
    ws["J4"] = "Calculation notes"
    ws["J4"].font, ws["J4"].alignment = bold, Alignment(vertical="bottom", indent=1)
    ws["J5"] = ("Applications: rows with an application date. Interviews: rows with a first interview date, "
                "whatever the status. Offers: Status Offer, or Outcome Accepted or Offer declined.")
    ws["J8"] = ("Interview rate: rows with both an application date and a first interview date, divided by "
                "applications. Small numbers are unreliable.")
    note = Font(italic=True, color="595959")
    for r in (5, 8):
        ws[f"J{r}"].alignment, ws[f"J{r}"].font = Alignment(wrap_text=True, vertical="top", indent=1), note
    for area in ("J4:L4", "J5:L7", "J8:L8"):
        ws.merge_cells(area)
    for r in (5, 6, 7):
        ws.row_dimensions[r].height = 20
    ws.row_dimensions[8].height = 32
    for r in range(4, 9):
        ws[f"{total}{r}"].font = bold

    for i, name in enumerate(spec["columns"]):
        cell = ws.cell(row=9, column=1 + i, value=name)
        cell.font, cell.alignment = bold, wrap
        cell.fill = dark if name in ("Company", "Position") else grey
    ws.row_dimensions[9].height = 32
    for name in ("Application date", "First interview date"):
        for r in range(FIRST_ROW, LAST_ROW + 1):
            ws[f"{letter(spec, name)}{r}"].number_format = "yyyy-mm-dd"
    ws.auto_filter.ref = f"A9:L{LAST_ROW}"

    def dv(name, formula, style, message):
        v = DataValidation(type="list", formula1=formula, allow_blank=True, errorStyle=style,
                           showErrorMessage=True, error=message, errorTitle="Not in the list")
        v.add(f"{letter(spec, name)}{FIRST_ROW}:{letter(spec, name)}{LAST_ROW}")
        ws.add_data_validation(v)
    dv("Career lane", lanes, "warning",
       "This lane is not in your lane list in row 4. It will count under Other or no lane.")
    for name, vals in (("AI recommendation", spec["verdicts"]), ("My decision", spec["verdicts"]),
                       ("Status", spec["status"]), ("Outcome", spec["outcome"])):
        dv(name, '"' + ",".join(vals) + '"', "stop", "Choose a value from the list.")
    style(ws)
    wb._fonts[0] = Font(name="Arial", size=10)   # default font for cells with no style of their own
    wb.calculation.fullCalcOnLoad = True

    raw = io.BytesIO()
    wb.save(raw)
    return strip(raw.getvalue())

CORE = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
        '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
        'xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" '
        'xmlns:dcmitype="http://purl.org/dc/dcmitype/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"/>')
APP = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
       '<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties" '
       'xmlns:vt="http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes"/>')

def strip(data):
    src, out = zipfile.ZipFile(io.BytesIO(data)), io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as dst:
        for name in src.namelist():
            body = src.read(name)
            if name == "docProps/core.xml":
                body = CORE.encode()
            elif name == "docProps/app.xml":
                body = APP.encode()
            info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type, info.external_attr = zipfile.ZIP_DEFLATED, 0o644 << 16
            dst.writestr(info, body)
    return out.getvalue()

def scan(path):
    try:
        z = zipfile.ZipFile(path)
    except (OSError, zipfile.BadZipFile) as e:
        fail(f"{path.name}: cannot open as a spreadsheet ({e})")
    for info in z.infolist():
        text = z.read(info.filename).decode("utf-8", "replace").lower()
        for word in FORBIDDEN:
            if word in text:
                fail(f"{path.name}: metadata scan found {word!r} in {info.filename}")
        if info.date_time != (1980, 1, 1, 0, 0, 0):
            fail(f"{path.name}: {info.filename} carries a timestamp {info.date_time}")
    print(f"PASS: metadata scan of {path.name} ({len(z.infolist())} parts, no names, paths, generator or dates)")

def check_file(spec):
    from openpyxl import load_workbook
    scan(OUT)
    wb = load_workbook(OUT)   # read only; never saved
    if wb.sheetnames != ["Tracker"]:
        fail(f"{OUT.name}: expected one sheet 'Tracker', found {wb.sheetnames}")
    ws = wb["Tracker"]
    header = [ws.cell(row=9, column=1 + i).value for i in range(12)]
    if header != spec["columns"]:
        fail(f"{OUT.name}: header row {header} does not match the columns {spec['columns']}")
    lists = {}
    for v in ws.data_validations.dataValidation:
        lists[str(v.sqref).split(":")[0].rstrip("0123456789")] = v.formula1
    for name, vals in (("AI recommendation", spec["verdicts"]), ("My decision", spec["verdicts"]),
                       ("Status", spec["status"]), ("Outcome", spec["outcome"])):
        want = '"' + ",".join(vals) + '"'
        if lists.get(letter(spec, name)) != want:
            fail(f"{OUT.name}: dropdown for {name} is {lists.get(letter(spec, name))}, expected {want}")
    if any(ws.cell(row=r, column=c).value not in (None, "") for r in range(FIRST_ROW, LAST_ROW + 1)
           for c in range(1, 13)):
        fail(f"{OUT.name}: the committed tracker must have no entry rows")
    sheet_xml = zipfile.ZipFile(OUT).read("xl/worksheets/sheet1.xml").decode("utf-8", "replace")
    if ws.freeze_panes or "<pane" in sheet_xml:
        fail(f"{OUT.name}: the sheet has frozen panes; the tracker must not freeze rows")
    if ws.auto_filter.ref != f"A9:L{LAST_ROW}":
        fail(f"{OUT.name}: filter range is {ws.auto_filter.ref!r}, expected 'A9:L{LAST_ROW}'")
    for name in HEADER_ONE_LINE:
        col = letter(spec, name)
        width = ws.column_dimensions[col].width or 0
        if width < len(name) + 2:
            fail(f"{OUT.name}: column {col} ({name}) is {width} wide; it needs at least {len(name) + 2} "
                 f"to show the header on one line")
    print(f"PASS: {OUT.name} has one sheet, the 12 columns in order, matching dropdowns, no entries, "
          f"no frozen panes, filter on A9:L{LAST_ROW}, one-line headers {HEADER_ONE_LINE}")

if __name__ == "__main__":
    spec = compare()
    if "--check" in sys.argv[1:]:
        check_file(spec)
    else:
        OUT.parent.mkdir(exist_ok=True)
        OUT.write_bytes(build(spec))
        print(f"Built {OUT.relative_to(ROOT)}")
        check_file(spec)
