#!/usr/bin/env python3
"""Journal-level Scopus coverage check against the official Scopus Source List (Elsevier).

Usage:
    python scripts/verify_scopus_coverage.py REFERENCES.ris [--list references/.cache/scopus/ext_list_Nov_2026.xlsx]
        [--out references/audit/SCOPUS_VERIFICATION_MATRIX.csv]

The source list is the public Excel file linked from
https://www.elsevier.com/products/scopus/content/content-policy-and-selection ("Download the Source title list").
Matching uses ISSN/eISSN from Crossref (normalized). The check establishes JOURNAL-LEVEL coverage only:
it cannot confirm article-level indexing (Scopus EID) or quartiles; those columns are written as PENDING.
"""
from __future__ import annotations

import argparse
import csv
import re
import sys
import urllib.parse
from datetime import date
from pathlib import Path

import openpyxl

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_references import fetch_json, parse_ris  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_LIST = ROOT / "references" / ".cache" / "scopus" / "ext_list_Nov_2026.xlsx"
LIST_URL = ("https://downloads.ctfassets.net/o78em1y1w4i4/7xtaTxNiNcWRTeZkV86eNy/"
            "4ef1461c78a8526fda60d56a5ed75b37/ext_list_Nov_2026.xlsx")
LIST_PAGE = "https://www.elsevier.com/products/scopus/content/content-policy-and-selection"


def nissn(x) -> str:
    s = re.sub(r"[^0-9Xx]", "", str(x or "")).upper()
    return s.zfill(8) if s else ""


def in_coverage(cov: str, year: int) -> bool | None:
    if not cov or not year:
        return None
    for a, b in re.findall(r"(\d{4})\s*-\s*(\d{4}|present|ongoing)?", str(cov)):
        hi = int(b) if b and b.isdigit() else 9999
        if int(a) <= year <= hi:
            return True
    for y in re.findall(r"(?<!\d)(\d{4})(?!\s*-)", str(cov)):
        if int(y) == year:
            return True
    return False


def load_list(path: Path):
    wb = openpyxl.load_workbook(path, read_only=True)
    src = {}
    ws = wb[[n for n in wb.sheetnames if n.startswith("Scopus Sources")][0]]
    it = ws.iter_rows(values_only=True)
    h = list(next(it))
    ix = {k: h.index(k) for k in ("Sourcerecord ID", "Source Title", "ISSN", "EISSN", "Active or Inactive",
                                  "Coverage", "Titles Discontinued by Scopus", "Source Type", "Publisher")}
    for r in it:
        rec = {k: r[i] for k, i in ix.items()}
        for key in (nissn(rec["ISSN"]), nissn(rec["EISSN"])):
            if key:
                src.setdefault(key, rec)
    disc = {}
    ws = wb[[n for n in wb.sheetnames if n.startswith("Discontinued")][0]]
    for r in ws.iter_rows(min_row=3, values_only=True):
        for key in (nissn(r[2]), nissn(r[3])):
            if key:
                disc.setdefault(key, {"change": r[5], "year": r[6], "volume": r[7], "issue": r[8]})
    return src, disc, ws.title


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("ris", type=Path)
    ap.add_argument("--list", type=Path, default=DEFAULT_LIST)
    ap.add_argument("--out", type=Path, default=ROOT / "references" / "audit" / "SCOPUS_VERIFICATION_MATRIX.csv")
    a = ap.parse_args()
    if not a.list.exists():
        sys.exit(f"Source list not found: {a.list}. Download from {LIST_URL}")
    src, disc, _ = load_list(a.list)
    rows = []
    for rec in parse_ris(a.ris):
        doi = rec.get("DO", "").lower()
        cr = fetch_json(f"https://api.crossref.org/works/{urllib.parse.quote(doi, safe='')}") or {}
        msg = cr.get("message", {}) if isinstance(cr, dict) else {}
        issns = [nissn(x) for x in (msg.get("ISSN") or [])] + [nissn(x) for x in re.split(r"[;,]", rec.get("SN", ""))]
        issns = [x for x in dict.fromkeys(issns) if x]
        hit = next((src[x] for x in issns if x in src), None)
        dhit = next((disc[x] for x in issns if x in disc), None)
        year = int(str(rec.get("PY", "0"))[:4] or 0)
        if hit:
            cov_ok = in_coverage(hit["Coverage"], year)
            status = ("JOURNAL_COVERED_IN_PUB_YEAR" if cov_ok else
                      "JOURNAL_LISTED_YEAR_OUTSIDE_COVERAGE" if cov_ok is False else "JOURNAL_LISTED_COVERAGE_UNPARSED")
        else:
            status = "JOURNAL_NOT_FOUND_IN_SOURCE_LIST"
        rows.append({
            "ID": rec.get("ID"), "DOI": doi, "Journal title": rec.get("JO", ""),
            "ISSN/eISSN (Crossref)": "; ".join(issns),
            "Scopus source ID": hit["Sourcerecord ID"] if hit else "",
            "Scopus source title": hit["Source Title"] if hit else "",
            "Source type": hit["Source Type"] if hit else "",
            "Coverage (Scopus list)": hit["Coverage"] if hit else "",
            "Publication year": year,
            "Active/Inactive": hit["Active or Inactive"] if hit else "",
            "Discontinued flag (source sheet)": (hit["Titles Discontinued by Scopus"] or "") if hit else "",
            "Discontinued sheet entry": (f"{dhit['change']} {dhit['year']} vol {dhit['volume']} iss {dhit['issue']}" if dhit else ""),
            "Journal-level status": status,
            "Article-level Scopus EID": "PENDING — no Scopus access (article-level indexing not confirmed)",
            "SJR quartile": "PENDING — scimagojr.com blocks automated access from this environment",
            "SJR year / category": "PENDING",
            "CiteScore quartile/percentile": "PENDING — requires Scopus access",
            "CiteScore year / category": "PENDING",
            "Evidence URL": f"{LIST_PAGE} (file: {a.list.name})",
            "Verification date": date.today().isoformat(),
        })
    a.out.parent.mkdir(parents=True, exist_ok=True)
    with open(a.out, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    from collections import Counter
    print(dict(Counter(r["Journal-level status"] for r in rows)))
    for r in rows:
        if r["Journal-level status"] != "JOURNAL_COVERED_IN_PUB_YEAR" or r["Active/Inactive"] != "Active" or r["Discontinued sheet entry"]:
            print(r["ID"], r["Journal title"], "|", r["Journal-level status"], "|", r["Coverage (Scopus list)"], "|",
                  r["Active/Inactive"], "|", r["Discontinued sheet entry"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
