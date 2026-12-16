#!/usr/bin/env python3
"""Build FULLTEXT_SCREENING_MATRIX.csv and CONSTRUCT_EVIDENCE_MATRIX.csv for the active bibliography.

Usage:
    python scripts/build_screening_matrices.py

Inputs: references/audit/screening/*.json (paraphrased screening records; one object per reference ID,
with evidence_level FULL_TEXT / ABSTRACT_ONLY / METADATA_ONLY) and references/final/SELECTION_CONFIG.csv.
Only IDs in the active selection are written; the evidence level is never upgraded.
"""
from __future__ import annotations

import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCREEN_DIR = ROOT / "references" / "audit" / "screening"
AUDIT = ROOT / "references" / "audit"
CONSTRUCTS = ["social_attraction", "physical_attraction", "emotional_attraction", "romantic_attraction",
              "sexual_attraction", "task_attraction", "robot_acceptance", "trust", "affiliation", "likeability",
              "engagement", "physiological_arousal", "anxiety", "stress", "curiosity", "novelty_response"]
FIELDS = ["research_objective", "study_design", "n_independent_participants", "n_repeated_observations",
          "robot_characteristics", "attraction_or_related_construct", "construct_instruments",
          "physiological_measurements", "emotional_measurements", "behavioral_measurements",
          "statistical_computational_methods", "principal_findings", "limitations", "dataset_availability",
          "relevance_to_manuscript"]


def flat(v) -> str:
    if isinstance(v, (list, tuple)):
        return "; ".join(flat(x) for x in v)
    if isinstance(v, dict):
        return "; ".join(f"{k}: {flat(x)}" for k, x in v.items())
    return "" if v is None else str(v)


def main() -> int:
    recs = {}
    for f in sorted(SCREEN_DIR.glob("*.json")):
        for r in json.loads(f.read_text(encoding="utf-8")):
            recs[r["ID"]] = r | {"_file": f.name}
    sel = list(csv.DictReader(open(ROOT / "references" / "final" / "SELECTION_CONFIG.csv", encoding="utf-8")))
    rows, crows, missing = [], [], []
    for s in sel:
        r = recs.get(s["stable_id"])
        if r is None:
            missing.append(s["stable_id"])
            continue
        row = {"ID": s["stable_id"], "DOI": s["doi"], "Evidence level": r.get("evidence_level", ""),
               "Text version": r.get("text_version", r.get("abstract_source", ""))}
        row |= {k: flat(r.get(k, "")) for k in FIELDS}
        row["Methodological content"] = flat(r.get("methodological_content", ""))
        row["Older-article assessment"] = flat(r.get("older_article_assessment", ""))
        row["Dataset audit"] = flat(r.get("R08_dataset_audit", ""))
        row["Screening source file"] = r["_file"]
        rows.append(row)
        c = r.get("constructs") or {}
        crows.append({"ID": s["stable_id"], "DOI": s["doi"], "Evidence level": r.get("evidence_level", "")}
                     | {k: c.get(k, "NOT_ASSESSED") for k in CONSTRUCTS}
                     | {"Instruments": flat(r.get("construct_instruments", ""))})
    for path, data in ((AUDIT / "FULLTEXT_SCREENING_MATRIX.csv", rows), (AUDIT / "CONSTRUCT_EVIDENCE_MATRIX.csv", crows)):
        with open(path, "w", newline="", encoding="utf-8-sig") as f:
            w = csv.DictWriter(f, fieldnames=list(data[0])); w.writeheader(); w.writerows(data)
    from collections import Counter
    print("screened:", len(rows), dict(Counter(r["Evidence level"] for r in rows)), "missing:", missing)
    measured = {k: [c["ID"] for c in crows if c[k] == "MEASURED"] for k in CONSTRUCTS}
    for k, v in measured.items():
        print(f"{k:22s} MEASURED in {len(v):2d}: {', '.join(v)}")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
