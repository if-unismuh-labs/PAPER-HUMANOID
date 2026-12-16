#!/usr/bin/env python3
"""Build the locked final bibliography (≤ 50 entries) and its audit artefacts.

Usage:
    python scripts/build_final_bibliography.py

Inputs (versioned, human-edited):
    references/final/SELECTION_CONFIG.csv        one row per ACTIVE reference (stable ID, DOI, relevance mapping)
    references/audit/REFERENCE_EXCLUSION_REGISTRY.csv   archived exclusions (must not appear in the active set)
Inputs (generated earlier): Crossref/OpenAlex cache (references/.cache), screening matrices in references/audit/.

Outputs:
    references/final/HUMAN_ROBOT_REFERENCES_FINAL.ris, REFERENCE_MASTER_FINAL.csv, REFERENCE_MASTER_FINAL.bib,
    REFERENCE_ID_CROSSWALK.csv
    references/audit/PUBLICATION_INTEGRITY_MATRIX.csv, REFERENCE_COVERAGE_FINAL.json, FINAL_VALIDATION.json

Bibliographic metadata are taken from Crossref (version of record registration); nothing is invented:
missing fields stay empty and are reported.
"""
from __future__ import annotations

import csv
import html
import json
import re
import sys
import unicodedata
import urllib.parse
from collections import Counter
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_references import check, cr_year, fetch_json, parse_ris  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
FINAL = ROOT / "references" / "final"
AUDIT = ROOT / "references" / "audit"
MAX_REFS = 50
CATEGORIES = {
    "C1": ("Human–robot attraction and social interaction", 12),
    "C2": ("Attraction instruments and construct validity", 4),
    "C3": ("Human physiological measurement and processing", 8),
    "C4": ("Emotional and behavioral responses", 5),
    "C5": ("Discordance, reliability, and measurement error", 9),
    "C6": ("Multimodal ML and subject-independent evaluation", 5),
    "C7": ("XAI, statistical methods, and uncertainty", 5),
    "C8": ("Dataset evidence and ethical considerations", 2),
}
KEY_SECTIONS = ["2.1", "2.2", "2.3", "2.4", "3.2", "3.3", "3.4", "3.5", "3.6", "3.7", "3.8"]
RIS_TYPE = {"journal-article": "JOUR", "proceedings-article": "CONF", "book-chapter": "CHAP", "posted-content": "UNPB"}
BIB_TYPE = {"journal-article": "article", "proceedings-article": "inproceedings", "book-chapter": "incollection"}


def ndoi(d: str) -> str:
    return re.sub(r"^https?://(dx\.)?doi\.org/", "", (d or "").strip().lower())


def clean(s: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", html.unescape(s or ""))).strip()


def crossref(doi: str) -> dict:
    cr = fetch_json(f"https://api.crossref.org/works/{urllib.parse.quote(doi, safe='')}")
    if not isinstance(cr, dict) or "message" not in cr:
        raise SystemExit(f"Crossref record unavailable for {doi}")
    return cr["message"]


def date_str(msg: dict, key: str) -> str:
    dp = ((msg.get(key) or {}).get("date-parts") or [[None]])[0]
    return "/".join(f"{x:02d}" if i else str(x) for i, x in enumerate(dp) if x) if dp and dp[0] else ""


def record(doi: str) -> dict:
    m = crossref(doi)
    title = clean((m.get("title") or [""])[0])
    sub = clean((m.get("subtitle") or [""])[0]) if m.get("subtitle") else ""
    if sub and not title.endswith(sub):
        title = f"{title}: {sub}"
    authors = []
    for a in m.get("author") or []:
        if a.get("family"):
            authors.append((clean(a["family"]), clean(a.get("given", ""))))
        elif a.get("name"):
            authors.append((clean(a["name"]), ""))
    page = str(m.get("page", "") or "")
    art = str(m.get("article-number", "") or "")
    sp, _, ep = page.partition("-") if page else (art, "", "")
    return {
        "doi": doi, "type": m.get("type", ""), "title": title, "authors": authors,
        "year": cr_year(m), "online": date_str(m, "published-online"), "print": date_str(m, "published-print"),
        "journal": clean((m.get("container-title") or [""])[0]),
        "journal_abbrev": clean((m.get("short-container-title") or [""])[0]),
        "volume": str(m.get("volume", "") or ""), "issue": str(m.get("issue", "") or ""),
        "sp": sp, "ep": ep, "issn": "; ".join(m.get("ISSN") or []), "publisher": clean(m.get("publisher", "")),
        "url": f"https://doi.org/{doi}", "language": m.get("language", ""),
    }


def ris_lines(r: dict, note: str) -> list[str]:
    out = [f"TY  - {RIS_TYPE.get(r['type'], 'GEN')}", f"TI  - {r['title']}"]
    out += [f"AU  - {f}, {g}" if g else f"AU  - {f}" for f, g in r["authors"]]
    out.append(f"PY  - {r['year']}")
    if r["online"]:
        out.append(f"DA  - {r['online']}")
    out.append(f"T2  - {r['journal']}")
    out.append(f"JO  - {r['journal']}")
    if r["journal_abbrev"] and r["journal_abbrev"] != r["journal"]:
        out.append(f"J2  - {r['journal_abbrev']}")
    for tag, k in (("VL", "volume"), ("IS", "issue"), ("SP", "sp"), ("EP", "ep")):
        if r[k]:
            out.append(f"{tag}  - {r[k]}")
    if r["issn"]:
        out.append(f"SN  - {r['issn']}")
    out += [f"PB  - {r['publisher']}", f"DO  - {r['doi']}", f"UR  - {r['url']}", f"N1  - {note}", "ER  - ", ""]
    return out


def bib_escape(s: str) -> str:
    s = s.replace("\\", "\\textbackslash{}")
    for ch in "&%$#_":
        s = s.replace(ch, "\\" + ch)
    return s


def bib_key(r: dict, used: set) -> str:
    fam = r["authors"][0][0] if r["authors"] else "anon"
    fam = "".join(c for c in unicodedata.normalize("NFKD", fam) if c.isalnum() and not unicodedata.combining(c))
    word = next((w for w in re.findall(r"[A-Za-z]+", r["title"]) if len(w) > 3), "ref")
    key = f"{fam}{r['year']}{word}".lower()
    k, i = key, 1
    while k in used:
        i += 1
        k = f"{key}{chr(96 + i)}"
    used.add(k)
    return k


def bib_entry(r: dict, key: str, note: str) -> str:
    f = {"title": "{" + bib_escape(r["title"]) + "}",
         "author": " and ".join(f"{bib_escape(a)}, {bib_escape(b)}" if b else "{" + bib_escape(a) + "}" for a, b in r["authors"]),
         "journal": bib_escape(r["journal"]), "year": str(r["year"]), "volume": r["volume"], "number": r["issue"],
         "pages": f"{r['sp']}--{r['ep']}" if r["ep"] else r["sp"], "issn": r["issn"], "publisher": bib_escape(r["publisher"]),
         "doi": r["doi"], "url": r["url"], "note": bib_escape(note)}
    body = ",\n".join(f"  {k} = {{{v}}}" for k, v in f.items() if v)
    return f"@{BIB_TYPE.get(r['type'], 'misc')}{{{key},\n{body}\n}}\n"


def integrity(doi: str) -> dict:
    q = urllib.parse.quote(doi, safe="")
    upd = fetch_json(f"https://api.crossref.org/works?filter=updates:{q}&rows=20") or {}
    oa = fetch_json(f"https://api.openalex.org/works/doi:{q}") or {}
    notices = []
    for it in (upd.get("message") or {}).get("items", []) if isinstance(upd, dict) else []:
        for u in it.get("update-to", []):
            if ndoi(u.get("DOI", "")) == doi:
                notices.append((u.get("type", "").lower(), it.get("DOI", "").lower(), u.get("source", "")))
    types = {t for t, _, _ in notices}
    if "retraction" in types or oa.get("is_retracted"):
        status = "RETRACTED"
    elif "withdrawal" in types or "removal" in types:
        status = "WITHDRAWN"
    elif "expression_of_concern" in types or "expression-of-concern" in types:
        status = "EXPRESSION_OF_CONCERN"
    elif "correction" in types or "corrigendum" in types:
        status = "CORRECTED"
    elif "erratum" in types:
        status = "ERRATUM"
    elif upd and oa:
        status = "NO_NOTICE_FOUND"
    else:
        status = "NOT_VERIFIED"
    return {"status": status, "notices": "; ".join(f"{t}:{d} (source={s})" for t, d, s in notices),
            "openalex_is_retracted": oa.get("is_retracted")}


def main() -> int:
    sel = list(csv.DictReader(open(FINAL / "SELECTION_CONFIG.csv", encoding="utf-8")))
    excl = list(csv.DictReader(open(AUDIT / "REFERENCE_EXCLUSION_REGISTRY.csv", encoding="utf-8-sig")))
    screen = {r["ID"]: r for r in csv.DictReader(open(AUDIT / "FULLTEXT_SCREENING_MATRIX.csv", encoding="utf-8-sig"))}
    scopus = {r["DOI"]: r for r in csv.DictReader(open(AUDIT / "SCOPUS_VERIFICATION_MATRIX.csv", encoding="utf-8-sig"))} \
        if (AUDIT / "SCOPUS_VERIFICATION_MATRIX.csv").exists() else {}
    baseline = {ndoi(r["DO"]): r for r in parse_ris(ROOT / "references" / "verification" / "REFERENCES_VERIFIED.ris")}

    ris, bib, master, cross, integ, meta_rows = [], [], [], [], [], []
    used = set()
    for row in sel:
        doi = ndoi(row["doi"])
        r = record(doi)
        mc = check({"ID": row["stable_id"], "DO": doi, "TI": r["title"], "AU": [f"{a}, {b}" for a, b in r["authors"]],
                    "PY": str(r["year"]), "JO": r["journal"], "VL": r["volume"], "IS": r["issue"], "SP": r["sp"], "EP": r["ep"]})
        mc.pop("_abstract", None)
        old = baseline.get(doi)
        diffs = []
        if old:
            if len(old["AU"]) != len(r["authors"]):
                diffs.append(f"author count baseline={len(old['AU'])} → Crossref={len(r['authors'])}")
            if clean(old.get("TI", "")).lower() != r["title"].lower():
                diffs.append("title normalized to Crossref version of record")
        ig = integrity(doi)
        note = (f"{row['stable_id']} | {row['category']} | sections {row['sections']} | {row['tier']}"
                + (f" | notice: {ig['notices']}" if ig["notices"] else ""))
        ris += ris_lines(r, note)
        key = bib_key(r, used)
        bib.append(bib_entry(r, key, note))
        sc = scopus.get(doi, {})
        sv = screen.get(row["stable_id"], {})
        master.append({
            "Stable ID": row["stable_id"], "Origin": row["origin"], "BibTeX key": key, "DOI": doi, "Title": r["title"],
            "Authors": "; ".join(f"{a}, {b}".strip(", ") for a, b in r["authors"]), "N authors": len(r["authors"]),
            "Year": r["year"], "Online date": r["online"], "Journal": r["journal"], "Volume": r["volume"], "Issue": r["issue"],
            "Pages/article no.": f"{r['sp']}-{r['ep']}" if r["ep"] else r["sp"], "ISSN": r["issn"], "Publisher": r["publisher"],
            "Crossref type": r["type"], "Metadata status": mc["metadata_status"], "Metadata issues vs Crossref": mc["issues"],
            "Changes vs baseline": "; ".join(diffs), "OpenAlex match": mc.get("OA_found"),
            "Integrity status": ig["status"], "Notices": ig["notices"],
            "Scopus journal-level": sc.get("Journal-level status", "NOT_CHECKED"), "Scopus source ID": sc.get("Scopus source ID", ""),
            "Scopus article EID": "PENDING", "SJR quartile": "PENDING", "CiteScore quartile": "PENDING",
            "Recency": "2022–2026" if r["year"] and int(r["year"]) >= 2022 else f"pre-2022 ({r['year']})",
            "Category": f"{row['category']} {CATEGORIES[row['category']][0]}", "Sections": row["sections"],
            "RQ": row["rq"], "Novelty": row["novelty"], "Tier": row["tier"],
            "Screening evidence level": sv.get("Evidence level", "NOT_SCREENED"),
            "Relevance": row["relevance"], "Limitation": row["limitation"],
        })
        cross.append({"Stable ID": row["stable_id"], "Origin": row["origin"], "V3_49 ID": row["stable_id"] if row["origin"] == "V3_49" else "",
                      "DOI": doi, "BibTeX key": key,
                      "IEEE number": "ASSIGNED AT DRAFTING — order of first citation in manuscript"})
        integ.append({"Stable ID": row["stable_id"], "DOI": doi, "Integrity status": ig["status"], "Notices": ig["notices"],
                      "OpenAlex is_retracted": ig["openalex_is_retracted"],
                      "Sources checked": "Crossref update relations (updates filter); OpenAlex is_retracted",
                      "Not checked": "Publisher site notices (blocked), Crossmark widget, Retraction Watch database UI",
                      "Interpretation": "No notice found in checked sources; this does not guarantee absence of integrity problems"
                      if ig["status"] == "NO_NOTICE_FOUND" else "See CORRECTION_ERRATUM_REPORT.md" if ig["notices"] else "",
                      "Verification date": date.today().isoformat()})
        meta_rows.append(mc)

    FINAL.mkdir(parents=True, exist_ok=True)
    (FINAL / "HUMAN_ROBOT_REFERENCES_FINAL.ris").write_text("\n".join(ris), encoding="utf-8")
    (FINAL / "REFERENCE_MASTER_FINAL.bib").write_text("\n".join(bib), encoding="utf-8")
    for path, rows in ((FINAL / "REFERENCE_MASTER_FINAL.csv", master), (FINAL / "REFERENCE_ID_CROSSWALK.csv", cross),
                       (AUDIT / "PUBLICATION_INTEGRITY_MATRIX.csv", integ)):
        with open(path, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    (AUDIT / "metadata_recheck_final.json").write_text(json.dumps(meta_rows, indent=1, ensure_ascii=False), encoding="utf-8")

    cat = Counter(r["category"] for r in sel)
    secs = Counter(s.strip() for r in sel for s in r["sections"].split(";"))
    cov = {
        "n_active": len(sel), "max_allowed": MAX_REFS,
        "category": {k: {"name": v[0], "planning_target": v[1], "count": cat.get(k, 0)} for k, v in CATEGORIES.items()},
        "sections": {s: secs.get(s, 0) for s in sorted(secs, key=lambda x: [float(p) for p in x.split(".")])},
        "key_sections_unsupported": [s for s in KEY_SECTIONS if secs.get(s, 0) == 0],
        "rq": dict(sorted(Counter(q.strip() for r in sel for q in r["rq"].split(";") if q.strip() != "—").items())),
        "novelty": dict(sorted(Counter(n.strip() for r in sel for n in r["novelty"].split(";") if n.strip() != "—").items())),
        "recency": dict(Counter(m["Recency"].split(" (")[0] for m in master)),
        "tier": dict(Counter(r["tier"] for r in sel)),
        "origin": dict(Counter(r["origin"] for r in sel)),
        "integrity": dict(Counter(i["Integrity status"] for i in integ)),
        "metadata_status": dict(Counter(m["Metadata status"] for m in master)),
        "scopus_journal_level": dict(Counter(m["Scopus journal-level"] for m in master)),
        "screening_evidence": dict(Counter(m["Screening evidence level"] for m in master)),
    }
    (AUDIT / "REFERENCE_COVERAGE_FINAL.json").write_text(json.dumps(cov, indent=1, ensure_ascii=False), encoding="utf-8")

    # ---------------- validation ----------------
    checks = []

    def ok(name, cond, detail=""):
        checks.append({"check": name, "passed": bool(cond), "detail": str(detail)})

    final_recs = parse_ris(FINAL / "HUMAN_ROBOT_REFERENCES_FINAL.ris")
    ris_text = (FINAL / "HUMAN_ROBOT_REFERENCES_FINAL.ris").read_text(encoding="utf-8")
    bib_text = (FINAL / "REFERENCE_MASTER_FINAL.bib").read_text(encoding="utf-8")
    dois = [ndoi(r["DO"]) for r in final_recs]
    ok("Active bibliography ≤ 50", len(final_recs) <= MAX_REFS, len(final_recs))
    ok("RIS TY count == ER count", ris_text.count("\nTY  - ") + ris_text.startswith("TY  - ") == ris_text.count("ER  - "))
    ok("Counts agree (RIS/BibTeX/CSV/crosswalk/JSON/config)",
       len({len(final_recs), bib_text.count("\n@") + bib_text.startswith("@"), len(master), len(cross), cov["n_active"], len(sel)}) == 1,
       f"ris={len(final_recs)} bib={bib_text.count(chr(10)+'@') + bib_text.startswith('@')} csv={len(master)} cw={len(cross)} cfg={len(sel)}")
    ok("DOIs unique after normalization", len(dois) == len(set(dois)))
    excl_dois = {ndoi(e["DOI"]) for e in excl}
    ok("Mandatory exclusions absent from active RIS", not (excl_dois & set(dois)), sorted(excl_dois & set(dois)))
    for need in ("10.1016/j.robot.2024.104687", "10.3389/frobt.2024.1403679", "10.1371/journal.pone.0301541",
                 "10.1038/s41467-022-31384-3"):
        ok(f"Exclusion registered: {need}", need in excl_dois)
    ok("All records Crossref-verified (no FAIL)", all(m["Metadata status"] != "FAIL" for m in master),
       [m["Stable ID"] for m in master if m["Metadata status"] == "FAIL"])
    ok("No retracted/withdrawn records", not [i for i in integ if i["Integrity status"] in ("RETRACTED", "WITHDRAWN")])
    ok("Every record has authors, title, year, journal, DOI",
       all(r.get("AU") and r.get("TI") and r.get("PY") and r.get("JO") and r.get("DO") for r in final_recs))
    ok("UTF-8 with diacritics preserved", "Dubé" in ris_text or "ü" in ris_text or "é" in ris_text)
    ok("Recent literature is primary (≥ 80% from 2022–2026)",
       cov["recency"].get("2022–2026", 0) / len(master) >= 0.8, cov["recency"])
    ok("Sections 3.4 and 3.6 supported by ≥ 2 references each", secs.get("3.4", 0) >= 2 and secs.get("3.6", 0) >= 2,
       f"3.4={secs.get('3.4', 0)}, 3.6={secs.get('3.6', 0)}")
    ok("No key section unsupported", not cov["key_sections_unsupported"], cov["key_sections_unsupported"])
    ok("Every active reference has relevance text and ≥1 section",
       all(r["relevance"].strip() and r["sections"].strip() for r in sel))
    ok("New references documented in candidate pool",
       all(ndoi(r["doi"]) in {ndoi(c["DOI"]) for c in csv.DictReader(open(AUDIT / "REPLACEMENT_CANDIDATE_POOL.csv", encoding="utf-8-sig"))}
           for r in sel if r["origin"] != "V3_49"))
    ok("Every active reference has a screening row with evidence level",
       all(screen.get(r["stable_id"], {}).get("Evidence level") in ("FULL_TEXT", "ABSTRACT_ONLY", "METADATA_ONLY") for r in sel),
       [r["stable_id"] for r in sel if r["stable_id"] not in screen])
    ok("Scopus fields never claim article-level indexing", all(m["Scopus article EID"] == "PENDING" for m in master))
    prev = ROOT / "references" / "verification" / "REFERENCES_VERIFIED.ris"
    ok("Previous 49-record baseline preserved", prev.exists() and len(parse_ris(prev)) == 49)
    ok("Original user RIS preserved", (ROOT.parent / "HUMAN_ROBOT_REFERENCES_V3_49.ris").exists())
    passed = sum(c["passed"] for c in checks)
    (AUDIT / "FINAL_VALIDATION.json").write_text(json.dumps({"passed": passed, "total": len(checks), "checks": checks},
                                                            indent=1, ensure_ascii=False), encoding="utf-8")
    for c in checks:
        print(f"[{'PASS' if c['passed'] else 'FAIL'}] {c['check']}" + (f" — {c['detail']}" if c["detail"] else ""))
    print(f"{passed}/{len(checks)} checks passed")
    print(json.dumps({k: cov[k] for k in ("category", "key_sections_unsupported", "recency", "integrity", "metadata_status")},
                     ensure_ascii=False))
    return 0 if passed == len(checks) else 1


if __name__ == "__main__":
    sys.exit(main())
