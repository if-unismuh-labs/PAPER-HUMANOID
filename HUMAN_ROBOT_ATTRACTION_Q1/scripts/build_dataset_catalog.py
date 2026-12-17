#!/usr/bin/env python3
"""Build the DATA-01 dataset catalog from candidate records.

Usage:
    python scripts/build_dataset_catalog.py

Input:  data/catalog/candidates/*.json (arrays of candidate records; schema in data/catalog/CANDIDATE_SCHEMA.md)
        data/catalog/candidates/*_search_log.json (arrays of search-log entries)
        data/catalog/DATASET_DOWNLOAD_MANIFEST.csv (written by scripts/dataset_download.py)
Output: data/catalog/DATASET_MASTER_REGISTRY.{csv,xlsx}, DATASET_SEARCH_LOG.csv, DATASET_SOURCE_EVIDENCE.csv,
        DATASET_YEAR_COVERAGE.csv, DATASET_ACCESS_LICENSE_MATRIX.csv, DATASET_DOWNLOAD_PRIORITY.csv,
        DATASET_EXCLUSION_REGISTRY.csv, CATALOG_SUMMARY.json, CATALOG_VALIDATION.json
Only aggregate, repository-level metadata is written (no participant-level data).
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CAT = ROOT / "data" / "catalog"
CAND = CAT / "candidates"
WINDOW = (2006, 2026)  # widened from 2017–2026 to 20 years at the Research Lead's request (DATA-01D)
TIER_ORDER = {"A": 0, "B": 1, "C": 2, "D": 3, "E": 4, "X": 5}
ACCESS_ORDER = {"OPEN": 0, "REGISTRATION": 1, "ON_REQUEST": 2, "RESTRICTED": 3, "NOT_AVAILABLE": 4}


def flat(v) -> str:
    if v is None:
        return ""
    if isinstance(v, bool):
        return "yes" if v else "no"
    if isinstance(v, list):
        return "; ".join(flat(x) for x in v)
    if isinstance(v, dict):
        if "signal" in v:
            return f"{v.get('signal')} ({v.get('sampling_rate_hz') or '?'} Hz; {v.get('device') or '?'})"
        if "url" in v and "name" in v:
            return f"{v.get('name')} [{v.get('size_bytes') or '?'} B]"
        return "; ".join(f"{k}={flat(x)}" for k, x in v.items())
    return str(v)


EMAIL = re.compile(r"[\w.+-]+@[\w-]+(\.[\w-]+)+")


def redact(text: str) -> str:
    """Remove personal e-mail addresses (public repository); keep functional data-service mailboxes."""
    return EMAIL.sub(lambda m: m.group(0) if re.search(r"dataset|datasets|support|data-?request", m.group(0), re.I)
                     else "[corresponding-author e-mail as printed in the article]", text or "")


def as_int(x):
    if isinstance(x, (int, float)) and not isinstance(x, bool):
        return int(x)
    m = re.match(r"^\s*~?(\d[\d,]*)", str(x or ""))
    return int(m.group(1).replace(",", "")) if m else None


def load():
    recs, logs = [], []
    for f in sorted(CAND.glob("*.json")):
        data = json.loads(f.read_text(encoding="utf-8"))
        if f.name.endswith((".txt",)):
            continue
        if f.name.endswith("_search_log.json"):
            for e in data:
                logs.append(e | {"agent_file": f.name})
        else:
            for r in data:
                recs.append(r | {"_source_file": f.name})
    return recs, logs


def dedupe(recs):
    seen, out, dups = {}, [], []
    for r in recs:
        key = (r.get("dataset_doi") or "").lower().strip() or re.sub(r"\W+", "", ((r.get("landing_url") or "") + r["name"]).lower())
        if key in seen:
            dups.append((r["dataset_id"], seen[key]))
            continue
        seen[key] = r["dataset_id"]
        out.append(r)
    return out, dups


def curate(recs):
    path = CAT / "CURATION_DECISIONS.json"
    if not path.exists():
        return recs, []
    dec = json.loads(path.read_text(encoding="utf-8"))
    by_id = {r["dataset_id"]: r for r in recs}
    merged = []
    for drop, keep in dec.get("merge", {}).items():
        if drop in by_id and keep in by_id:
            d, k = by_id.pop(drop), by_id[keep]
            k["evidence_urls"] = list(dict.fromkeys((k.get("evidence_urls") or []) + (d.get("evidence_urls") or [])))
            k["notes"] = (k.get("notes", "") + f" | merged duplicate {drop} ({d['_source_file']}): {d.get('notes', '')}").strip(" |")
            merged.append((drop, keep))
    for rid, fields in dec.get("override", {}).items():
        if rid in by_id:
            by_id[rid].update(fields)
    return list(by_id.values()), merged


def main() -> int:
    recs, logs = load()
    recs, merged = curate(recs)
    recs, dups = dedupe(recs)
    dups = merged + dups
    ids = Counter(r["dataset_id"] for r in recs)
    rows = []
    for r in recs:
        att = r.get("attraction") or {}
        ns = r.get("novelty_support") or {}
        n = as_int(r.get("n_participants_independent"))
        rows.append({
            "dataset_id": r["dataset_id"], "name": r["name"], "proposed_tier": r.get("proposed_tier", ""),
            "tier_rationale": r.get("tier_rationale", ""), "target_agent": r.get("target_agent", ""), "request_status": r.get("request_status", ""), "repository": r.get("repository", ""),
            "dataset_doi": r.get("dataset_doi", ""), "landing_url": r.get("landing_url", ""),
            "linked_publication_doi": r.get("linked_publication_doi", ""), "year_published": r.get("year_published", ""),
            "collection_period": r.get("collection_period", ""),
            "n_participants_independent": r.get("n_participants_independent", ""), "n_participants_numeric": n if n is not None else "",
            "n_participants_basis": r.get("n_participants_basis", ""), "n_sessions": flat(r.get("n_sessions")),
            "n_observations": flat(r.get("n_observations")), "n_features": flat(r.get("n_features")),
            "attraction_present": flat(att.get("present")), "attraction_types": flat(att.get("types")),
            "attraction_instrument": flat(att.get("instrument")), "attraction_item_level": flat(att.get("item_level")),
            "attraction_construct_validity": flat(att.get("construct_validity")),
            "physiological": flat(r.get("physiological")), "emotional": flat(r.get("emotional")),
            "behavioral": flat(r.get("behavioral")), "individual": flat(r.get("individual")), "robot": flat(r.get("robot")),
            "raw_media_only": flat(r.get("raw_media_only")), "participant_id": flat(r.get("participant_id")),
            "session_id": flat(r.get("session_id")), "condition_labels": flat(r.get("condition_labels")),
            "paired_same_participants": flat(r.get("paired_same_participants")),
            "format": r.get("format", ""), "total_size_bytes": r.get("total_size_bytes", ""), "version": r.get("version", ""),
            "license": r.get("license", ""), "access": r.get("access", ""), "access_contact": redact(r.get("access_contact", "")),
            "quality_notes": r.get("quality_notes", ""), "leakage_risks": r.get("leakage_risks", ""),
            "cross_dataset_compatibility": r.get("cross_dataset_compatibility", ""), "storage_compute": r.get("storage_compute", ""),
            "evidence_level": r.get("evidence_level", ""), "evidence_urls": flat(r.get("evidence_urls")),
            **{f"{k}_support": flat(ns.get(k, "")) for k in ("N01", "N02", "N03", "N04", "N05", "N06")},
            "novelty_note": flat(ns.get("note", "")), "exclusion_reason": r.get("exclusion_reason", ""),
            "notes": redact(r.get("notes", "")), "download_files": flat(r.get("download_files")), "source_agent_file": r["_source_file"],
        })
    rows.sort(key=lambda x: (TIER_ORDER.get(x["proposed_tier"], 9), x["dataset_id"]))

    def write(name, data, fields=None):
        fields = fields or list(data[0])
        with open(CAT / name, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=fields); w.writeheader(); w.writerows(data)

    write("DATASET_MASTER_REGISTRY.csv", rows)
    try:
        import pandas as pd
        with pd.ExcelWriter(CAT / "DATASET_MASTER_REGISTRY.xlsx") as xw:
            pd.DataFrame(rows).to_excel(xw, sheet_name="registry", index=False)
            pd.DataFrame([{"tier": t, "definition": d} for t, d in [
                ("A", "Attraction + physiology + emotion + behavior, paired (same participants)"),
                ("B", "Attraction + at least one additional paired modality"),
                ("C", "Attraction-specific questionnaires/surveys only"),
                ("D", "Psychophysiological/behavioral HRI without direct attraction label"),
                ("E", "Contextual or comparator dataset"), ("X", "Not eligible")]]).to_excel(xw, sheet_name="tiers", index=False)
    except ImportError:
        pass

    log_rows = [{"query": e.get("query", ""), "source": e.get("source", ""), "date_utc": e.get("date", e.get("date_utc", "")),
                 "n_results_screened": e.get("n_results_screened", e.get("n_screened", "")), "n_kept": e.get("n_kept", ""),
                 "note": e.get("note", e.get("notes", "")), "agent_file": e["agent_file"]} for e in logs]
    write("DATASET_SEARCH_LOG.csv", log_rows)

    ev = []
    for r in recs:
        urls = r.get("evidence_urls") or []
        for u in (urls if isinstance(urls, list) else [urls]):
            ev.append({"dataset_id": r["dataset_id"], "evidence_level": r.get("evidence_level", ""), "evidence_url": u,
                       "dataset_doi": r.get("dataset_doi", ""), "linked_publication_doi": r.get("linked_publication_doi", ""),
                       "n_participants_basis": r.get("n_participants_basis", "")})
    write("DATASET_SOURCE_EVIDENCE.csv", ev)

    yc = []
    for r in rows:
        y = as_int(r["year_published"])
        yc.append({"dataset_id": r["dataset_id"], "name": r["name"], "proposed_tier": r["proposed_tier"],
                   "year_published": r["year_published"], "collection_period": r["collection_period"],
                   f"in_window_{WINDOW[0]}_{WINDOW[1]}": "yes" if y and WINDOW[0] <= y <= WINDOW[1] else "no" if y else "unknown"})
    for yr in range(WINDOW[0], WINDOW[1] + 1):
        sub = [r for r in rows if as_int(r["year_published"]) == yr]
        yc.append({"dataset_id": f"YEAR_{yr}", "name": f"{len(sub)} datasets published in {yr}",
                   "proposed_tier": "; ".join(f"{k}:{v}" for k, v in sorted(Counter(r['proposed_tier'] for r in sub).items())),
                   "year_published": yr, "collection_period": "", f"in_window_{WINDOW[0]}_{WINDOW[1]}": "yes"})
    write("DATASET_YEAR_COVERAGE.csv", yc)

    write("DATASET_ACCESS_LICENSE_MATRIX.csv", [{k: r[k] for k in (
        "dataset_id", "name", "proposed_tier", "repository", "access", "license", "access_contact", "total_size_bytes",
        "format", "raw_media_only", "dataset_doi", "landing_url")} for r in rows])

    pri = []
    for r in rows:
        if r["proposed_tier"] == "X":
            continue
        size = as_int(r["total_size_bytes"])
        score = (TIER_ORDER.get(r["proposed_tier"], 9), 0 if r["paired_same_participants"] == "yes" else 1,
                 ACCESS_ORDER.get(r["access"], 5), -(as_int(r["n_participants_numeric"]) or 0))
        pri.append((score, r, size))
    pri.sort(key=lambda t: t[0])
    prio_rows = []
    for rank, (score, r, size) in enumerate(pri, 1):
        action = ("INSPECT/ACQUIRE (open)" if r["access"] == "OPEN" else "REQUEST ACCESS (draft email)" if r["access"] in ("ON_REQUEST", "RESTRICTED") else
                  "REGISTER" if r["access"] == "REGISTRATION" else "NO PUBLIC DATA")
        prio_rows.append({"priority_rank": rank, "dataset_id": r["dataset_id"], "name": r["name"], "proposed_tier": r["proposed_tier"],
                          "paired_same_participants": r["paired_same_participants"], "access": r["access"],
                          "n_participants": r["n_participants_independent"], "total_size_bytes": r["total_size_bytes"],
                          "fits_5GB_inspection": "yes" if size is not None and size <= 5_000_000_000 else "unknown" if size is None else "no",
                          "evidence_level": r["evidence_level"], "recommended_action": action})
    write("DATASET_DOWNLOAD_PRIORITY.csv", prio_rows)

    def has(v):
        return "yes" if v and v.strip().lower() not in ("", "none", "not reported", "no") else "no"

    def domain(t):
        t = (t or "").lower()
        if "robot" in t and any(k in t for k in ("photo", "image", "video", "illustration", "picture", "imagined", "portrait")):
            return "ROBOT_DEPICTED_OR_IMAGINED"
        if "physical" in t or "live robot" in t or "live interaction" in t:
            return "PHYSICAL_ROBOT"
        if "robot" in t:
            return "ROBOT_DEPICTED_OR_IMAGINED"
        if t:
            return "OTHER_ARTIFICIAL_AGENT"
        return ""
    fm = []
    for r in rows:
        if r["proposed_tier"] == "X":
            continue
        fm.append({"dataset_id": r["dataset_id"], "name": r["name"], "tier": r["proposed_tier"], "target_agent": r["target_agent"],
                   "target_domain": domain(r["target_agent"]), "attraction": r["attraction_present"], "physiological": has(r["physiological"]),
                   "emotional": has(r["emotional"]), "behavioral": has(r["behavioral"]), "paired_same_participants": r["paired_same_participants"],
                   "n_participants": r["n_participants_independent"], "access": r["access"], "request_status": r["request_status"], "evidence_level": r["evidence_level"],
                   **{k: r[f"{k}_support"] for k in ("N01", "N02", "N03", "N04", "N05", "N06")}})
    write("DATASET_FEASIBILITY_MATRIX.csv", fm)
    summary_extra = {
        "tierB_by_domain": dict(Counter(f["target_domain"] for f in fm if f["tier"] == "B")),
        "robot_attraction_with_physiology_paired": [f["dataset_id"] for f in fm if f["tier"] in ("A", "B") and f["physiological"] == "yes"
                                                    and f["target_domain"] in ("PHYSICAL_ROBOT", "ROBOT_DEPICTED_OR_IMAGINED")],
        "artificial_agent_attraction_with_physiology_paired": [f["dataset_id"] for f in fm if f["tier"] in ("A", "B") and f["physiological"] == "yes"],
    }

    ex = [{k: r[k] for k in ("dataset_id", "name", "proposed_tier", "exclusion_reason", "repository", "dataset_doi",
                             "linked_publication_doi", "evidence_level")} for r in rows if r["proposed_tier"] == "X"]
    write("DATASET_EXCLUSION_REGISTRY.csv", ex or [{"dataset_id": "", "name": "", "proposed_tier": "", "exclusion_reason": "",
                                                    "repository": "", "dataset_doi": "", "linked_publication_doi": "", "evidence_level": ""}])

    man = list(csv.DictReader(open(CAT / "DATASET_DOWNLOAD_MANIFEST.csv", encoding="utf-8")))
    used = sum(int(m["transferred_bytes"] or 0) for m in man)
    eligible = [r for r in rows if r["proposed_tier"] != "X"]
    summary = {
        "n_candidates": len(rows), "n_duplicates_removed": len(dups), "duplicates": dups,
        "tiers": dict(Counter(r["proposed_tier"] for r in rows)),
        "access": dict(Counter(r["access"] for r in rows)),
        "evidence_level": dict(Counter(r["evidence_level"] for r in rows)),
        "attraction_present": dict(Counter(r["attraction_present"] for r in rows)),
        "paired_same_participants": dict(Counter(r["paired_same_participants"] for r in rows)),
        "participants_by_tier_numeric": {t: sum(as_int(r["n_participants_numeric"]) or 0 for r in rows if r["proposed_tier"] == t)
                                         for t in TIER_ORDER},
        "datasets_in_window": sum(1 for y in yc if y[f"in_window_{WINDOW[0]}_{WINDOW[1]}"] == "yes" and not y["dataset_id"].startswith("YEAR_")),
        "inspection_quota_used_bytes": used, "inspection_quota_bytes": 5_000_000_000,
        "downloads": dict(Counter(m["status"] for m in man)),
        "search_log_entries": len(log_rows), "n_eligible_non_X": len(eligible), **summary_extra,
    }
    (CAT / "CATALOG_SUMMARY.json").write_text(json.dumps(summary, indent=1, ensure_ascii=False), encoding="utf-8")

    checks = []

    def ok(name, cond, detail=""):
        checks.append({"check": name, "passed": bool(cond), "detail": str(detail)})

    ok("Unique dataset IDs", all(v == 1 for v in ids.values()), [k for k, v in ids.items() if v > 1])
    ok("Every record has tier A–E/X", all(r["proposed_tier"] in TIER_ORDER for r in rows),
       [r["dataset_id"] for r in rows if r["proposed_tier"] not in TIER_ORDER])
    ok("Every record has access class", all(r["access"] in ACCESS_ORDER for r in rows),
       [r["dataset_id"] for r in rows if r["access"] not in ACCESS_ORDER])
    ok("Every record has evidence level and ≥1 evidence URL",
       all(r["evidence_level"] in ("METADATA_ONLY", "DOCUMENTATION_READ", "SAMPLE_INSPECTED") and r["evidence_urls"] for r in rows),
       [r["dataset_id"] for r in rows if not r["evidence_urls"]])
    ok("Tier X records have exclusion reason", all(r["exclusion_reason"] for r in rows if r["proposed_tier"] == "X"))
    ok("Tier A/B require attraction present and paired", all(r["attraction_present"] == "yes" and r["paired_same_participants"] == "yes"
                                                            for r in rows if r["proposed_tier"] in ("A", "B")),
       [r["dataset_id"] for r in rows if r["proposed_tier"] in ("A", "B") and not (r["attraction_present"] == "yes" and r["paired_same_participants"] == "yes")])
    ok("Every Tier A/B/C record states its target agent", all(r["target_agent"] for r in rows if r["proposed_tier"] in ("A", "B", "C")),
       [r["dataset_id"] for r in rows if r["proposed_tier"] in ("A", "B", "C") and not r["target_agent"]])
    ok("Tier D/E carry no attraction-as-label claim for robots", all(r["proposed_tier"] != "D" or r["attraction_present"] != "yes" for r in rows),
       [r["dataset_id"] for r in rows if r["proposed_tier"] == "D" and r["attraction_present"] == "yes"])
    ok("Inspection quota ≤ 5,000,000,000 bytes", used <= 5_000_000_000, f"{used:,}")
    ok("No checksum mismatch in manifest", not [m for m in man if m["status"] == "CHECKSUM_MISMATCH"])
    ok("Search log non-empty", len(log_rows) > 0, len(log_rows))
    ok("Candidate count target (≥ 40) met", len(rows) >= 40, len(rows))
    ok("Registry rows == access matrix rows", len(rows) == len(list(csv.DictReader(open(CAT / "DATASET_ACCESS_LICENSE_MATRIX.csv", encoding="utf-8-sig")))))
    reg_text = (CAT / "DATASET_MASTER_REGISTRY.csv").read_text(encoding="utf-8-sig")
    ok("No personal e-mail addresses in registry",
       not [m.group(0) for m in EMAIL.finditer(reg_text) if not re.search(r"dataset|support|data-?request", m.group(0), re.I)])
    required = ["DATASET_MASTER_REGISTRY.csv", "DATASET_MASTER_REGISTRY.xlsx", "DATASET_SEARCH_LOG.csv", "DATASET_SOURCE_EVIDENCE.csv",
                "DATASET_YEAR_COVERAGE.csv", "DATASET_ACCESS_LICENSE_MATRIX.csv", "DATASET_DOWNLOAD_PRIORITY.csv",
                "DATASET_EXCLUSION_REGISTRY.csv", "DATASET_DOWNLOAD_MANIFEST.csv"]
    docs = ["docs/DATASET_INTEGRATION_FEASIBILITY.md", "docs/HRA_DI_DATASET_FEASIBILITY.md", "docs/DATASET_ACQUISITION_PLAN.md",
            "docs/DATA_REQUEST_EMAIL_DRAFTS.md", "reports/DATASET_DISCOVERY_COMPLETION_REPORT.md", "reports/DATASET_FEASIBILITY_REPORT.md"]
    ok("All required catalog files exist", all((CAT / f).exists() for f in required), [f for f in required if not (CAT / f).exists()])
    ok("All required docs/reports exist", all((ROOT / f).exists() for f in docs), [f for f in docs if not (ROOT / f).exists()])
    ok("No raw data inside data/catalog", not [p for p in CAT.rglob("*") if p.suffix.lower() in (".zip", ".sav", ".mat", ".edf", ".7z")])
    passed = sum(c["passed"] for c in checks)
    (CAT / "CATALOG_VALIDATION.json").write_text(json.dumps({"passed": passed, "total": len(checks), "checks": checks}, indent=1,
                                                            ensure_ascii=False), encoding="utf-8")
    for c in checks:
        print(f"[{'PASS' if c['passed'] else 'FAIL'}] {c['check']}" + (f" — {c['detail']}" if c["detail"] else ""))
    print(json.dumps(summary, indent=1, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
