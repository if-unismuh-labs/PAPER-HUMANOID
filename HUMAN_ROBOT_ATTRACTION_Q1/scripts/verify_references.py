#!/usr/bin/env python3
"""Verify RIS reference metadata against Crossref and OpenAlex.

Usage:
    python scripts/verify_references.py PATH/TO/file.ris [--out references/verification]

For every record: resolves the DOI in Crossref (authoritative registration metadata) and
OpenAlex (second source; retraction flag, abstract), compares title, first author, year,
venue, volume, issue, and pages, and checks Crossref for retraction/correction notices.
Scopus indexing and quartile are NOT verifiable through open APIs and are reported as pending.

Outputs (in --out): metadata_check.csv, metadata_check.json, abstracts.json.
Responses are cached in references/.cache/ so reruns are offline-reproducible.
"""
from __future__ import annotations

import argparse
import csv
import difflib
import hashlib
import json
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / "references" / ".cache"
UA = "HUMAN_ROBOT_ATTRACTION_Q1-refcheck/1.0 (mailto:research-bot@example.org)"


def parse_ris(path: Path) -> list[dict]:
    recs, cur = [], None
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        m = re.match(r"^([A-Z][A-Z0-9])  -\s?(.*)$", line)
        if not m:
            continue
        tag, val = m.group(1), m.group(2).strip()
        if tag == "TY":
            cur = {"TY": val, "AU": []}
        elif tag == "ER":
            if cur is not None:
                recs.append(cur)
            cur = None
        elif cur is not None:
            if tag == "AU":
                cur["AU"].append(val)
            else:
                cur[tag] = val
    for i, r in enumerate(recs, 1):
        n1 = r.get("N1", "")
        m = re.match(r"^(R\d+|N-[A-Z0-9]+)", n1)
        r["ID"] = m.group(1) if m else f"R{i:02d}"
    return recs


def fetch_json(url: str):
    CACHE.mkdir(parents=True, exist_ok=True)
    f = CACHE / (hashlib.sha1(url.encode()).hexdigest() + ".json")
    if f.exists():
        return json.loads(f.read_text())
    for attempt in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=30) as resp:
                data = json.loads(resp.read().decode())
            f.write_text(json.dumps(data))
            return data
        except urllib.error.HTTPError as e:
            if e.code == 404:
                f.write_text(json.dumps(None))
                return None
            time.sleep(2 * (attempt + 1))
        except Exception:
            time.sleep(2 * (attempt + 1))
    return {"_error": "unreachable"}


def norm(s: str | None) -> str:
    s = unicodedata.normalize("NFKD", s or "")
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = re.sub(r"<[^>]+>", " ", s)
    s = s.replace("’", "'").replace("–", "-").replace("—", "-")
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


def sim(a, b) -> float:
    return difflib.SequenceMatcher(None, norm(a), norm(b), autojunk=False).ratio()


def family(au: str) -> str:
    return norm(au.split(",")[0]) if "," in au else norm(au.split()[-1] if au.split() else au)


def cr_year(msg: dict):
    for k in ("published-print", "published-online", "issued", "published"):
        dp = (msg.get(k) or {}).get("date-parts") or [[None]]
        if dp and dp[0] and dp[0][0]:
            return dp[0][0]
    return None


def abstract_from_openalex(w: dict) -> str:
    inv = (w or {}).get("abstract_inverted_index")
    if not inv:
        return ""
    pos = sorted((p, word) for word, ps in inv.items() for p in ps)
    return " ".join(word for _, word in pos)


def check(rec: dict) -> dict:
    doi = rec.get("DO", "").strip().lower()
    doi = re.sub(r"^https?://(dx\.)?doi\.org/", "", doi)
    out = {"ID": rec["ID"], "DOI": doi, "RIS_title": rec.get("TI", ""), "RIS_year": rec.get("PY", ""),
           "RIS_journal": rec.get("JO", ""), "RIS_first_author": rec["AU"][0] if rec["AU"] else "",
           "RIS_n_authors": len(rec["AU"])}
    q = urllib.parse.quote(doi, safe="")
    cr = fetch_json(f"https://api.crossref.org/works/{q}")
    oa = fetch_json(f"https://api.openalex.org/works/doi:{q}")
    upd = fetch_json(f"https://api.crossref.org/works?filter=updates:{q}&rows=20")
    issues = []
    if not cr or "_error" in cr:
        out["crossref_found"] = False
        issues.append("DOI not found in Crossref" if cr is None else "Crossref unreachable")
        msg = {}
    else:
        out["crossref_found"] = True
        msg = cr["message"]
    if msg:
        t = (msg.get("title") or [""])[0]
        sub = (msg.get("subtitle") or [""])
        t_full = t + (": " + sub[0] if sub and sub[0] else "")
        s = max(sim(rec.get("TI"), t), sim(rec.get("TI"), t_full))
        out.update({"CR_title": t_full, "title_similarity": round(s, 3)})
        if s < 0.90:
            issues.append(f"title mismatch (sim={s:.2f})")
        auth = msg.get("author") or []
        out["CR_first_author"] = (auth[0].get("family", "") + ", " + auth[0].get("given", "")) if auth else ""
        out["CR_n_authors"] = len(auth)
        if auth and rec["AU"] and family(rec["AU"][0]) != norm(auth[0].get("family", "")):
            issues.append(f"first author mismatch (CR: {auth[0].get('family')})")
        if auth and len(auth) != len(rec["AU"]):
            issues.append(f"author count RIS={len(rec['AU'])} vs CR={len(auth)}")
        y = cr_year(msg)
        out["CR_year"] = y
        yo = ((msg.get("published-online") or {}).get("date-parts") or [[None]])[0][0]
        out["CR_year_online"] = yo
        if y and str(y) != rec.get("PY", "").strip()[:4] and str(yo) != rec.get("PY", "").strip()[:4]:
            issues.append(f"year RIS={rec.get('PY')} vs CR={y}")
        j = (msg.get("container-title") or [""])[0]
        out["CR_journal"] = j
        out["CR_type"] = msg.get("type")
        out["CR_publisher"] = msg.get("publisher")
        out["CR_ISSN"] = ";".join(msg.get("ISSN") or [])
        if j and sim(rec.get("JO"), j) < 0.85 and norm(rec.get("JO")) not in norm(j) and norm(j) not in norm(rec.get("JO")):
            issues.append(f"journal RIS='{rec.get('JO')}' vs CR='{j}'")
        for tag, key in (("VL", "volume"), ("IS", "issue")):
            cv = str(msg.get(key, "") or "")
            out[f"CR_{key}"] = cv
            if rec.get(tag) and cv and norm(rec[tag]) != norm(cv):
                issues.append(f"{key} RIS={rec[tag]} vs CR={cv}")
            if not rec.get(tag) and cv:
                issues.append(f"{key} missing in RIS (CR={cv})")
        page = str(msg.get("page", "") or msg.get("article-number", "") or "")
        out["CR_page"] = page
        rp = rec.get("SP", "") + (("-" + rec["EP"]) if rec.get("EP") else "")
        if page and rp and norm(page.split("-")[0]) != norm(rec.get("SP", "")):
            issues.append(f"pages RIS={rp} vs CR={page}")
        if page and not rp:
            issues.append(f"pages missing in RIS (CR={page})")
        out["RIS_pages"] = rp
    notices = []
    for it in ((upd or {}).get("message") or {}).get("items", []) if isinstance(upd, dict) else []:
        for u in it.get("update-to", []):
            if u.get("DOI", "").lower() == doi:
                notices.append(f"{u.get('type')}:{it.get('DOI')}")
    out["crossref_update_notices"] = "; ".join(notices)
    if any(n.startswith(("retraction", "withdrawal", "removal")) for n in notices):
        issues.append("RETRACTION/WITHDRAWAL notice in Crossref")
    elif notices:
        issues.append("correction/update notice exists")
    if oa and "_error" not in oa:
        out["OA_found"] = True
        out["OA_is_retracted"] = oa.get("is_retracted")
        out["OA_cited_by"] = oa.get("cited_by_count")
        src = ((oa.get("primary_location") or {}).get("source") or {})
        out["OA_source"] = src.get("display_name")
        out["OA_source_type"] = src.get("type")
        if oa.get("is_retracted"):
            issues.append("OpenAlex flags retracted")
        oa_sim = sim(rec.get("TI"), oa.get("title") or oa.get("display_name") or "")
        out["OA_title_similarity"] = round(oa_sim, 3)
        out["OA_year"] = oa.get("publication_year")
        auths = oa.get("authorships") or []
        oa_first = ((auths[0].get("author") or {}).get("display_name", "") if auths else "")
        out["OA_first_author"] = oa_first
        if oa_sim < 0.85:
            issues.append(f"OpenAlex title differs (sim={oa_sim:.2f})")
        if oa.get("publication_year") and str(oa["publication_year"]) not in {rec.get("PY", "")[:4], str(out.get("CR_year")),
                                                                               str(out.get("CR_year_online"))}:
            issues.append(f"OpenAlex year {oa['publication_year']} differs")
        if oa_first and rec["AU"] and family(rec["AU"][0]) not in norm(oa_first):
            issues.append(f"OpenAlex first author '{oa_first}' differs")
        out["_abstract"] = abstract_from_openalex(oa)
    else:
        out["OA_found"] = False
        out["_abstract"] = ""
    out["issues"] = " | ".join(issues)
    crit = [i for i in issues if i.startswith(("DOI not found", "title mismatch", "first author", "RETRACTION", "OpenAlex flags"))]
    out["metadata_status"] = ("FAIL" if crit else "VERIFIED_WITH_CORRECTIONS" if issues else "VERIFIED")
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("ris", type=Path)
    ap.add_argument("--out", type=Path, default=ROOT / "references" / "verification")
    a = ap.parse_args()
    recs = parse_ris(a.ris)
    with ThreadPoolExecutor(max_workers=8) as ex:
        rows = list(ex.map(check, recs))
    a.out.mkdir(parents=True, exist_ok=True)
    abstracts = {r["ID"]: r.pop("_abstract") for r in rows}
    (a.out / "abstracts.json").write_text(json.dumps(abstracts, indent=1, ensure_ascii=False), encoding="utf-8")
    (a.out / "metadata_check.json").write_text(json.dumps(rows, indent=1, ensure_ascii=False), encoding="utf-8")
    keys = list(dict.fromkeys(k for r in rows for k in r))
    with open(a.out / "metadata_check.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); w.writerows(rows)
    from collections import Counter
    print(f"{len(rows)} records:", dict(Counter(r["metadata_status"] for r in rows)))
    for r in rows:
        if r["issues"]:
            print(f"{r['ID']} [{r['metadata_status']}] {r['issues']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
