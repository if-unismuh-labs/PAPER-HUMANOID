#!/usr/bin/env python3
"""Merge metadata verification and relevance assessment into an audit table and a corrected RIS.

Usage:
    python scripts/build_reference_audit.py PATH/TO/source.ris \
        --relevance references/relevance_assessment_v3_49.csv \
        --out references/verification

Requires a prior run of scripts/verify_references.py (uses its Crossref cache).
Outputs: REFERENCE_AUDIT_VERIFIED.csv, REFERENCES_VERIFIED.ris, coverage_summary.json.
Corrected RIS fills only fields missing in the source (volume, issue, pages) and replaces the
author list when Crossref lists a different number of authors. Titles are kept from the source.
"""
from __future__ import annotations

import argparse
import csv
import html
import json
import sys
import urllib.parse
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_references import fetch_json, parse_ris  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
CATEGORIES = {
    "C1": ("Human–robot attraction, liking, and social interaction", 10, 14),
    "C2": ("Attraction and interpersonal-appeal measurement instruments", 5, 8),
    "C3": ("Physiological measurement in HRI and affective computing", 8, 12),
    "C4": ("Emotion and behavioral responses to robots", 6, 10),
    "C5": ("Response coherence, discordance, and measurement error", 6, 10),
    "C6": ("Multimodal machine learning and subject-independent evaluation", 6, 10),
    "C7": ("Explainable AI and statistical methods", 5, 8),
    "C8": ("Datasets and ethics of physiological data", 4, 8),
}
WINDOW_START = 2022


def corrected_record(rec: dict, msg: dict) -> list[str]:
    lines = [f"TY  - {rec['TY']}", f"TI  - {rec.get('TI', '')}"]
    authors = rec["AU"]
    cra = msg.get("author") or []
    if cra and len(cra) != len(authors):
        authors = [f"{a.get('family', '')}, {a.get('given', '')}".strip(", ") for a in cra]
    lines += [f"AU  - {a}" for a in authors]
    lines.append(f"PY  - {rec.get('PY', '')}")
    lines.append(f"JO  - {rec.get('JO') or html.unescape((msg.get('container-title') or [''])[0])}")
    vl = rec.get("VL") or str(msg.get("volume", "") or "")
    is_ = rec.get("IS") or str(msg.get("issue", "") or "")
    page = str(msg.get("page", "") or msg.get("article-number", "") or "")
    sp, ep = rec.get("SP", ""), rec.get("EP", "")
    if not sp and page:
        sp, _, ep = page.partition("-")
    for tag, val in (("VL", vl), ("IS", is_), ("SP", sp), ("EP", ep)):
        if val:
            lines.append(f"{tag}  - {val}")
    if msg.get("ISSN"):
        lines.append(f"SN  - {'; '.join(msg['ISSN'])}")
    lines.append(f"DO  - {rec.get('DO', '')}")
    lines.append(f"UR  - {rec.get('UR') or 'https://doi.org/' + rec.get('DO', '')}")
    return lines


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("ris", type=Path)
    ap.add_argument("--relevance", type=Path, required=True)
    ap.add_argument("--out", type=Path, default=ROOT / "references" / "verification")
    a = ap.parse_args()

    recs = {r["ID"]: r for r in parse_ris(a.ris)}
    meta = {m["ID"]: m for m in json.loads((a.out / "metadata_check.json").read_text(encoding="utf-8"))}
    rel = {r["ID"]: r for r in csv.DictReader(open(a.relevance, encoding="utf-8"))}
    missing = set(recs) ^ set(rel)
    if missing:
        sys.exit(f"Relevance table and RIS IDs differ: {sorted(missing)}")

    rows, ris_lines = [], []
    for rid, rec in recs.items():
        m, r = meta[rid], rel[rid]
        cr = fetch_json(f"https://api.crossref.org/works/{urllib.parse.quote(m['DOI'], safe='')}")
        msg = (cr or {}).get("message", {}) if isinstance(cr, dict) else {}
        year = int(str(rec.get("PY", "0"))[:4] or 0)
        recency = "IN_WINDOW" if year >= WINDOW_START else "OUTSIDE_WINDOW"
        if m["metadata_status"] == "FAIL":
            decision = "EXCLUDE — metadata failure"
        elif r["tier"] == "PERIPHERAL":
            decision = "OPTIONAL — low fit; drop if space is constrained"
        elif recency == "OUTSIDE_WINDOW":
            decision = "INCLUDE — justified pre-2022 exception" if r["tier"] == "CORE" else "OPTIONAL — pre-2022"
        else:
            decision = "INCLUDE"
        rows.append({
            "ID": rid, "Title": rec.get("TI", ""), "Year": rec.get("PY", ""), "DOI": m["DOI"],
            "Journal": rec.get("JO", ""), "Crossref match": "yes" if m.get("crossref_found") else "no",
            "OpenAlex match": "yes" if m.get("OA_found") else "no",
            "Title similarity": m.get("title_similarity", ""), "Metadata status": m["metadata_status"],
            "Corrections applied": m.get("issues", ""),
            "Retraction (Crossref notices / OpenAlex)": (m.get("crossref_update_notices") or "none") + f" / retracted={m.get('OA_is_retracted')}",
            "Scopus EID": "PENDING — requires Scopus access", "Quartile": "PENDING — requires Scopus/SJR check",
            "Recency (≥2022)": recency, "Category": f"{r['primary_category']} {CATEGORIES[r['primary_category']][0]}",
            "Outline sections": r["sections"].replace(";", ", "), "RQ": r["RQ"].replace(";", ", "),
            "Novelty": r["novelty"].replace(";", ", "), "Tier": r["tier"], "Evidence type": r["evidence_type"],
            "Relevance": r["relevance_note"], "Limitation": r["limitation"], "Decision": decision,
        })
        if not decision.startswith("EXCLUDE"):
            ris_lines += corrected_record(rec, msg)
            ris_lines.append(f"N1  - {rid} | {m['metadata_status']} (Crossref+OpenAlex, 2026-12-16) | tier={r['tier']} | "
                             f"sections={r['sections']} | Scopus/quartile pending")
            ris_lines += ["ER  - ", ""]

    with open(a.out / "REFERENCE_AUDIT_VERIFIED.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    (a.out / "REFERENCES_VERIFIED.ris").write_text("\n".join(ris_lines), encoding="utf-8")

    cat = Counter(rel[r]["primary_category"] for r in recs)
    summary = {
        "n_records": len(rows),
        "metadata_status": dict(Counter(r["Metadata status"] for r in rows)),
        "tier": dict(Counter(r["Tier"] for r in rows)),
        "decision": dict(Counter(r["Decision"].split(" —")[0] for r in rows)),
        "recency": dict(Counter(r["Recency (≥2022)"] for r in rows)),
        "category_coverage": {k: {"name": v[0], "count": cat.get(k, 0), "target": f"{v[1]}–{v[2]}",
                                  "gap_to_min": max(0, v[1] - cat.get(k, 0))} for k, v in CATEGORIES.items()},
        "section_coverage": dict(sorted(Counter(s for r in rel.values() for s in r["sections"].split(";")).items(),
                                        key=lambda kv: [float(x) for x in kv[0].split(".")])),
        "rq_coverage": dict(sorted(Counter(q for r in rel.values() for q in r["RQ"].split(";")).items())),
        "novelty_coverage": dict(sorted(Counter(n for r in rel.values() for n in r["novelty"].split(";") if n != "—").items())),
    }
    (a.out / "coverage_summary.json").write_text(json.dumps(summary, indent=1, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(summary, indent=1, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
