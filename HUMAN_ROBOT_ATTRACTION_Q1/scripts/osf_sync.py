#!/usr/bin/env python3
"""List OSF project files recursively (all storage providers and nested components) and fetch missing analysis files through the quota-enforced downloader.

Usage:
    python scripts/osf_sync.py NODE_ID --dataset DS_ID [--view-only KEY] [--dry-run] [--max-file-bytes N]

Downloads only analysis-relevant files (tabular data, statistical files, codebooks/questionnaires/readmes, analysis
scripts, archives of those). Image, video, audio and stimulus-presentation files are skipped. Files already present
locally with matching size are reused. Every action is logged by scripts/dataset_download.py in the manifest.
Writes data/catalog/osf_listings/<NODE_ID>.json (file paths, sizes, md5 — repository metadata only).
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KEEP = {".csv", ".tsv", ".txt", ".xlsx", ".xls", ".sav", ".por", ".dta", ".rds", ".rdata", ".rda", ".r", ".rmd", ".qmd",
        ".py", ".ipynb", ".m", ".mat", ".json", ".pdf", ".docx", ".doc", ".md", ".zip", ".7z", ".gz", ".tar", ".omv",
        ".jasp", ".sps", ".spv", ".do", ".log", ".edf", ".bdf", ".xdf", ".h5", ".parquet", ".qsf"}
SKIP_HINT = ("stimul", "video", "image", "photo", "picture", "audio", "faces", "experimental program", "experimental_program")


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": "HUMAN_ROBOT_ATTRACTION_Q1-osfsync/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return json.loads(r.read().decode())


def walk(url, vo, path=""):
    out = []
    while url:
        d = get(url + (("&" if "?" in url else "?") + f"view_only={vo}" if vo else ""))
        for it in d["data"]:
            a = it["attributes"]
            if a["kind"] == "folder":
                out += walk(it["relationships"]["files"]["links"]["related"]["href"], vo, path + a["name"] + "/")
            else:
                out.append({"path": path + a["name"], "size": a.get("size"), "md5": (a.get("extra") or {}).get("hashes", {}).get("md5", ""),
                            "download": it["links"].get("download")})
        url = d["links"].get("next")
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("node")
    ap.add_argument("--dataset", required=True)
    ap.add_argument("--view-only", default="")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--max-file-bytes", type=int, default=300_000_000)
    a = ap.parse_args()
    vo = f"?view_only={a.view_only}" if a.view_only else ""

    def node_files(node, prefix=""):
        out = []
        for prov in get(f"https://api.osf.io/v2/nodes/{node}/files/{vo}")["data"]:
            name = prov["attributes"].get("provider", "osfstorage")
            tag = "" if name == "osfstorage" else f"[{name}]/"
            for f in walk(prov["relationships"]["files"]["links"]["related"]["href"], a.view_only):
                f["path"] = prefix + tag + f["path"]
                out.append(f)
        for c in get(f"https://api.osf.io/v2/nodes/{node}/children/{vo}")["data"]:
            out += node_files(c["id"], prefix + f"[component {c['id']}]/")
        return out
    files = node_files(a.node)
    lst = ROOT / "data" / "catalog" / "osf_listings"
    lst.mkdir(parents=True, exist_ok=True)
    (lst / f"{a.node}.json").write_text(json.dumps({"node": a.node, "dataset": a.dataset, "files": [
        {k: f[k] for k in ("path", "size", "md5")} for f in files]}, indent=1, ensure_ascii=False), encoding="utf-8")
    local = ROOT / "data" / "raw" / a.dataset
    for f in files:
        ext = Path(f["path"]).suffix.lower() or Path(f["path"]).name.lower()
        name = f["path"].replace("/", "__").replace(" ", "_")
        keep = ext in KEEP and not any(h in f["path"].lower() for h in SKIP_HINT)
        have = [p for p in local.glob("*") if p.stat().st_size == f["size"]] if local.exists() else []
        tag = "HAVE" if have else ("GET" if keep else "SKIP")
        if f["size"] and f["size"] > a.max_file_bytes and tag == "GET":
            tag = "TOO_LARGE"
        print(f"{tag:9s} {f['size'] or 0:>12,}  {f['path']}")
        if tag == "GET" and not a.dry_run:
            url = f["download"] + (f"?view_only={a.view_only}" if a.view_only else "")
            cmd = [sys.executable, str(ROOT / "scripts" / "dataset_download.py"), url, "--dataset", a.dataset, "--name", name,
                   "--size", str(f["size"]), "--purpose", f"OSF {a.node} analysis file", "--max-file-bytes", str(a.max_file_bytes)]
            if f["md5"]:
                cmd += ["--md5", f["md5"]]
            print("   ", subprocess.run(cmd, capture_output=True, text=True).stdout.strip()[-160:])
    return 0


if __name__ == "__main__":
    sys.exit(main())
