#!/usr/bin/env python3
"""List files of a Zenodo / Figshare / Dataverse / Mendeley Data / GitHub dataset and fetch missing analysis files
through the quota-enforced downloader (scripts/dataset_download.py).

Usage:
    python scripts/repo_sync.py zenodo RECORD_ID --dataset DS_ID [--dry-run] [--max-file-bytes N]
    python scripts/repo_sync.py figshare ARTICLE_ID --dataset DS_ID
    python scripts/repo_sync.py dataverse HOST|DOI --dataset DS_ID        (e.g. dataverse.harvard.edu|doi:10.7910/DVN/X)
    python scripts/repo_sync.py mendeley DATASET_ID[:VERSION] --dataset DS_ID
    python scripts/repo_sync.py github OWNER/REPO[@BRANCH] --dataset DS_ID

Same selection rules as scripts/osf_sync.py: only analysis-relevant files (tabular, statistical, signal, codebook,
script, archive); image, video, audio and stimulus files are skipped. Files already present locally with matching
size are reused. Writes data/catalog/repo_listings/<DS_ID>.json (repository metadata only).
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
import urllib.parse
import urllib.error
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from osf_sync import KEEP, SKIP_HINT  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
UA = "HUMAN_ROBOT_ATTRACTION_Q1-reposync/1.0"


def get(url, headers=None, tries=4):
    import time
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json", **(headers or {})})
    for i in range(tries):
        try:
            with urllib.request.urlopen(req, timeout=90) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code < 500 or i == tries - 1:
                raise
            time.sleep(15 * (i + 1))


def zenodo(rid):
    d = get(f"https://zenodo.org/api/records/{rid}")
    return [{"path": f["key"], "size": f["size"], "md5": f.get("checksum", "").replace("md5:", ""),
             "url": f["links"]["self"]} for f in d["files"]]


def figshare(aid):
    d = get(f"https://api.figshare.com/v2/articles/{aid}")
    return [{"path": f["name"], "size": f["size"], "md5": f.get("computed_md5") or "", "url": f["download_url"]}
            for f in d["files"]]


def dataverse(spec):
    host, pid = spec.split("|", 1)
    d = get(f"https://{host}/api/datasets/:persistentId/?persistentId={urllib.parse.quote(pid, safe=':/')}")
    out = []
    for f in d["data"]["latestVersion"]["files"]:
        df = f["dataFile"]
        orig = df.get("originalFileName")
        out.append({"path": (f.get("directoryLabel", "") + "/" if f.get("directoryLabel") else "") + (orig or df["filename"]),
                    "size": df.get("originalFileSize") or df["filesize"],
                    "md5": "" if orig else (df.get("md5") or ""),
                    "url": f"https://{host}/api/access/datafile/{df['id']}" + ("?format=original" if orig else "")})
    return out


def mendeley(spec):
    did, _, ver = spec.partition(":")
    ver = ver or "1"
    out = []

    def folder(fid, prefix):
        for f in get(f"https://data.mendeley.com/public-api/datasets/{did}/files?folder_id={fid}&version={ver}"):
            cd = f.get("content_details", {})
            out.append({"path": prefix + f["filename"], "size": f.get("size") or cd.get("size"), "md5": "",
                        "url": cd.get("download_url")})
        for sub in get(f"https://data.mendeley.com/public-api/datasets/{did}/folders/{ver}"):
            if sub.get("parent_id") == fid:
                folder(sub["id"], prefix + sub["name"] + "/")
    folder("root", "")
    return out


def github(spec):
    repo, _, branch = spec.partition("@")
    branch = branch or get(f"https://api.github.com/repos/{repo}")["default_branch"]
    tree = get(f"https://api.github.com/repos/{repo}/git/trees/{branch}?recursive=1")["tree"]
    return [{"path": t["path"], "size": t["size"], "md5": "",
             "url": f"https://raw.githubusercontent.com/{repo}/{branch}/{urllib.parse.quote(t['path'])}"}
            for t in tree if t["type"] == "blob"]


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("repo", choices=["zenodo", "figshare", "dataverse", "mendeley", "github"])
    ap.add_argument("ident")
    ap.add_argument("--dataset", required=True)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--max-file-bytes", type=int, default=500_000_000)
    a = ap.parse_args()
    files = globals()[a.repo](a.ident)
    lst = ROOT / "data" / "catalog" / "repo_listings"
    lst.mkdir(parents=True, exist_ok=True)
    (lst / f"{a.dataset}.json").write_text(json.dumps({"repo": a.repo, "ident": a.ident, "dataset": a.dataset, "files": [
        {k: f[k] for k in ("path", "size", "md5")} for f in files]}, indent=1, ensure_ascii=False), encoding="utf-8")
    local = ROOT / "data" / "raw" / a.dataset
    for f in files:
        ext = Path(f["path"]).suffix.lower() or Path(f["path"]).name.lower()
        name = f["path"].replace("/", "__").replace(" ", "_")
        keep = ext in KEEP and not any(h in f["path"].lower() for h in SKIP_HINT)
        have = (local / name).exists() and (local / name).stat().st_size == f["size"]
        tag = "HAVE" if have else ("GET" if keep else "SKIP")
        if tag == "GET" and f["size"] and f["size"] > a.max_file_bytes:
            tag = "TOO_LARGE"
        if tag == "GET" and not f["url"]:
            tag = "NO_URL"
        print(f"{tag:9s} {f['size'] or 0:>14,}  {f['path']}")
        if tag == "GET" and not a.dry_run:
            cmd = [sys.executable, str(ROOT / "scripts" / "dataset_download.py"), f["url"], "--dataset", a.dataset,
                   "--name", name, "--purpose", f"{a.repo} {a.ident} analysis file", "--max-file-bytes", str(a.max_file_bytes)]
            if f["size"]:
                cmd += ["--size", str(f["size"])]
            if f["md5"]:
                cmd += ["--md5", f["md5"]]
            print("   ", subprocess.run(cmd, capture_output=True, text=True).stdout.strip()[-170:])
    return 0


if __name__ == "__main__":
    sys.exit(main())
