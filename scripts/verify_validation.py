"""Reproduce the Figure 8 table and check its CSV and Excel records."""
from collections import Counter
import csv
import hashlib
import json
import math
from pathlib import Path
import re
from xml.etree import ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parents[1]
NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
RID = "{http://schemas.openxmlformats.org/officeDocument/2006/relationships}id"
STATES = ("Reported", "Absent", "Unclear")
# Values printed in the survey chart, read from left to right.
INDICATORS = (
    ("physical_test", "Physical tests", (72, 92, 3)),
    ("execution_simulation", "Execution simulation", (70, 76, 21)),
    ("runtime_reported", "Runtime reporting", (101, 35, 31)),
    ("repeated_trials", "Repeated trials", (82, 47, 38)),
)


def load(name):
    with (ROOT / "narrative" / name).open(encoding="utf-8-sig", newline="") as src:
        rows = list(csv.DictReader(src))
    by_id = {r["id"]: r for r in rows}
    assert len(rows) == len(by_id) == 167, name
    return by_id


def worksheet(book, n, strings):
    sheet = ET.fromstring(book.read(f"xl/worksheets/sheet{n}.xml"))
    cells, formulas = {}, {}
    for cell in sheet.iter(NS + "c"):
        address = cell.attrib["r"]
        kind = cell.get("t")
        value = cell.findtext(NS + "v", "")
        assert kind != "e", address
        if kind == "s":
            value = strings[int(value)]
        if kind == "inlineStr":
            value = "".join(t.text or "" for t in cell.iter(NS + "t"))
        cells[address] = value
        if cell.find(NS + "f") is not None:
            formulas[address] = cell.findtext(NS + "f")
    return sheet, cells, formulas


def main():
    if not __debug__:
        raise RuntimeError("Run this verifier without the Python optimization flag.")
    studies = load("validation167.csv")
    roster = load("selected167.csv")
    assert studies.keys() == roster.keys(), "Study IDs"
    fields = [key for key, _, _ in INDICATORS]
    for sid, row in studies.items():
        assert all(row[field] == roster[sid][field] for field in ("year", "title", "official_url")), sid
        assert all(row[field] in STATES for field in fields), sid
        assert re.fullmatch(r"[1-9]\d*(; [1-9]\d*)*", row["evidence_pages"]), sid
        assert row["evidence_scope"].strip(), sid

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    figure = readme.split("\n## Figure 8\n", 1)[1].split("\n## ", 1)[0]
    with zipfile.ZipFile(ROOT / "workbooks/validation167.xlsx") as book:
        strings = []
        if "xl/sharedStrings.xml" in book.namelist():
            strings = ["".join(t.text or "" for t in si.iter(NS + "t"))
                       for si in ET.fromstring(book.read("xl/sharedStrings.xml"))]
        _, summary, formulas = worksheet(book, 1, strings)
        sheet, details, detail_formulas = worksheet(book, 2, strings)
        assert not detail_formulas
        rels = ET.fromstring(book.read("xl/worksheets/_rels/sheet2.xml.rels"))
        urls = {e.attrib["Id"]: e.attrib["Target"] for e in rels if e.get("TargetMode") == "External"}
        links = {e.attrib["ref"]: urls[e.attrib[RID]] for e in sheet.iter(NS + "hyperlink")}
    assert len(links) == len(studies)
    assert tuple(details[f"{c}5"] for c in "FGHI") == tuple(t[1] for t in INDICATORS)
    refs = {}
    for i in range(6, 6 + len(studies)):
        sid = details[f"B{i}"]
        row = studies[sid]
        refs[sid] = int(details[f"C{i}"])
        for col, field in zip("DEFGHIJK", ["year", "title", *fields, "evidence_pages", "evidence_scope"]):
            assert details[f"{col}{i}"] == row[field], (sid, field)
        assert links[f"L{i}"] == row["official_url"], sid
    assert refs.keys() == studies.keys() and len(set(refs.values())) == len(studies)
    audit = json.loads((ROOT / "audit/verification.json").read_text(encoding="utf-8"))
    pairs = "".join(f"{sid},{refs[sid]}\n" for sid in sorted(refs))
    assert hashlib.sha256(pairs.encode("utf-8")).hexdigest() == audit["figure8_reference_map_sha256"]

    assert tuple(summary[f"{c}5"] for c in "CDE") == STATES
    print("| Indicator | Reported | Absent | Unclear |")
    print("|---|---:|---:|---:|")
    for i, (field, name, printed) in enumerate(INDICATORS, 6):
        counts = Counter(r[field] for r in studies.values())
        values = tuple(counts[k] for k in STATES)
        assert values == printed and sum(values) == len(studies), field
        assert summary[f"B{i}"] == name
        assert int(summary[f"F{i}"]) == len(studies) and formulas[f"F{i}"] == f"SUM(C{i}:E{i})"
        col = "FGHI"[i - 6]
        for c, p, count in zip("CDE", "GHI", values):
            assert formulas[f"{c}{i}"] == f"COUNTIF(Studies!${col}$6:${col}$172,{c}$5)"
            assert int(summary[f"{c}{i}"]) == count, (name, c)
            assert f"{c}{i}/$F{i}" in formulas[f"{p}{i}"]
            assert math.isclose(float(summary[f"{p}{i}"]), count / len(studies), abs_tol=1e-12)
        line = "| " + name + " | " + " | ".join(f"{n} ({n/len(studies):.1%})" for n in values) + " |"
        assert line in figure.splitlines(), name
        print(line)


if __name__ == "__main__":
    main()
