#!/usr/bin/env python3
"""Fetch lawful open-access full texts for local screening (never committed).

Usage:
    python scripts/fetch_open_fulltext.py DOI [DOI ...]
    python scripts/fetch_open_fulltext.py --ris references/final/HUMAN_ROBOT_REFERENCES_FINAL.ris

Sources, in order: Europe PMC open-access XML (via PMCID or DOI search), then OpenAlex and
Unpaywall open-access locations (publisher OA, green repository copies). No authentication, paywall bypass, or scraping of
restricted content. Output: references/.fulltext/<doi-slug>.txt (git-ignored) and a status table
references/.fulltext/_status.json listing the source and version for each DOI.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_references import UA, fetch_json, parse_ris  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "references" / ".fulltext"


def slug(doi: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", doi.lower())


def get(url: str, timeout=60) -> tuple[bytes, str]:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "*/*"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read(), r.headers.get("Content-Type", "")


def xml_to_text(xml: bytes) -> str:
    from lxml import etree
    root = etree.fromstring(xml)
    for tag in ("ref-list", "table-wrap-foot"):
        for el in root.iter(tag):
            el.getparent().remove(el)
    body = root.find(".//body")
    abstract = root.find(".//abstract")
    parts = []
    if abstract is not None:
        parts.append("ABSTRACT\n" + " ".join(abstract.itertext()))
    if body is not None:
        for sec in body.iter("title", "p", "table-wrap"):
            t = " ".join(sec.itertext()).strip()
            if t:
                parts.append(("\n## " + t) if sec.tag == "title" else t)
    return "\n".join(parts)


def pdf_to_text(data: bytes) -> str:
    if not shutil.which("pdftotext"):
        return ""
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "a.pdf"
        p.write_bytes(data)
        subprocess.run(["pdftotext", "-layout", str(p), str(Path(d) / "a.txt")], capture_output=True, timeout=120)
        t = Path(d) / "a.txt"
        return t.read_text(errors="ignore") if t.exists() else ""


def html_to_text(data: bytes) -> str:
    from lxml import html as lh
    doc = lh.fromstring(data)
    for bad in doc.xpath("//script|//style|//nav|//header|//footer"):
        bad.getparent().remove(bad)
    return re.sub(r"\n\s*\n+", "\n\n", doc.text_content())


def fetch(doi: str) -> dict:
    OUT.mkdir(parents=True, exist_ok=True)
    target = OUT / (slug(doi) + ".txt")
    status = {"doi": doi, "file": target.name}
    if target.exists() and target.stat().st_size > 5000:
        status.update(json.loads((OUT / (slug(doi) + ".meta.json")).read_text()))
        return status
    oa = fetch_json(f"https://api.openalex.org/works/doi:{urllib.parse.quote(doi, safe='')}") or {}
    pmcid = (oa.get("ids") or {}).get("pmcid", "")
    attempts = []
    if pmcid:
        pmc = "PMC" + pmcid.rstrip("/").split("/")[-1].replace("PMC", "")
        attempts.append(("EuropePMC_OA_XML", f"https://www.ebi.ac.uk/europepmc/webservices/rest/{pmc}/fullTextXML", "version_of_record"))
    if not pmcid:
        epmc = fetch_json("https://www.ebi.ac.uk/europepmc/webservices/rest/search?format=json&resultType=lite&query=DOI:"
                          + urllib.parse.quote(f'"{doi}"')) or {}
        for hit in ((epmc.get("resultList") or {}).get("result") or []):
            if hit.get("pmcid") and hit.get("isOpenAccess") == "Y":
                attempts.append(("EuropePMC_OA_XML", f"https://www.ebi.ac.uk/europepmc/webservices/rest/{hit['pmcid']}/fullTextXML", "version_of_record"))
                break
    upw = fetch_json(f"https://api.unpaywall.org/v2/{urllib.parse.quote(doi, safe='/')}?email=research-bot@example.org") or {}
    upw_locs = [{"pdf_url": l.get("url_for_pdf"), "landing_page_url": l.get("url_for_landing_page"), "is_oa": True,
                 "version": l.get("version"), "_host": l.get("host_type")} for l in (upw.get("oa_locations") or [])]
    upw_locs.sort(key=lambda l: l["_host"] != "repository")
    for loc in [oa.get("best_oa_location") or {}] + (oa.get("locations") or []) + upw_locs:
        for key in ("pdf_url", "landing_page_url"):
            if loc.get(key) and loc.get("is_oa"):
                attempts.append((f"OpenAlex_{key}", loc[key], loc.get("version") or "unknown"))
    text, used = "", None
    for src, url, version in attempts:
        try:
            data, ctype = get(url)
        except Exception as e:  # noqa: BLE001
            continue
        if src == "EuropePMC_OA_XML":
            text = xml_to_text(data)
        elif data[:4] == b"%PDF" or "pdf" in ctype:
            text = pdf_to_text(data)
        elif "html" in ctype:
            text = html_to_text(data)
        if len(text) > 15000:
            used = (src, url, version)
            break
    if used:
        target.write_text(text, encoding="utf-8")
        meta = {"source": used[0], "url": used[1], "version": used[2], "chars": len(text), "access": "FULL_TEXT"}
    else:
        meta = {"source": None, "url": None, "version": None, "chars": 0, "access": "NOT_RETRIEVED"}
    (OUT / (slug(doi) + ".meta.json")).write_text(json.dumps(meta))
    status.update(meta)
    return status


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("dois", nargs="*")
    ap.add_argument("--ris", type=Path)
    a = ap.parse_args()
    dois = [d.lower() for d in a.dois]
    if a.ris:
        dois += [r["DO"].lower() for r in parse_ris(a.ris) if r.get("DO")]
    with ThreadPoolExecutor(max_workers=8) as ex:
        res = list(ex.map(fetch, dict.fromkeys(dois)))
    st_path = OUT / "_status.json"
    old = json.loads(st_path.read_text()) if st_path.exists() else {}
    old.update({r["doi"]: r for r in res})
    st_path.write_text(json.dumps(old, indent=1))
    for r in res:
        print(f"{r['doi']:45s} {r['access']:14s} {r.get('source') or '-'} {r.get('version') or ''} {r['chars']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
