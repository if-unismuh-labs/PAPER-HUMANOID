#!/usr/bin/env python3
"""Quota-enforced, resumable, checksummed dataset download for inspection (DATA-01).

Usage:
    python scripts/dataset_download.py URL --dataset DS_ID [--name FILE] [--md5 HEX] [--size BYTES]
                                       [--purpose TEXT] [--max-file-bytes N]
    python scripts/dataset_download.py --status

Rules enforced:
- Cumulative inspection quota: 5,000,000,000 bytes (counted as bytes actually transferred).
- A download is refused if (used + expected size) would exceed the quota, or if free disk would drop below 20 %.
- Files are stored under data/raw/<DS_ID>/ (git-ignored). Existing files with a matching size/checksum are reused
  and not re-counted. Interrupted downloads resume with HTTP range requests (curl -C -).
- Every attempt is appended to data/catalog/DATASET_DOWNLOAD_MANIFEST.csv (file-locked, safe for parallel use).
"""
from __future__ import annotations

import argparse
import csv
import fcntl
import hashlib
import os
import shutil
import subprocess
import sys
import urllib.parse
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
MANIFEST = ROOT / "data" / "catalog" / "DATASET_DOWNLOAD_MANIFEST.csv"
LOCK = ROOT / "data" / "catalog" / ".download.lock"
QUOTA = 5_000_000_000
MIN_FREE_FRACTION = 0.20
FIELDS = ["timestamp_utc", "dataset_id", "file", "url", "purpose", "expected_bytes", "transferred_bytes",
          "file_bytes", "sha256", "md5", "md5_expected", "checksum_status", "status", "cumulative_quota_bytes",
          "quota_remaining_bytes", "extracted_bytes", "note"]
UA = "HUMAN_ROBOT_ATTRACTION_Q1-datacheck/1.0"


def read_manifest() -> list[dict]:
    if not MANIFEST.exists():
        return []
    with open(MANIFEST, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def used_bytes(rows) -> int:
    return sum(int(r["transferred_bytes"] or 0) for r in rows)


def append(row: dict):
    new = not MANIFEST.exists()
    MANIFEST.parent.mkdir(parents=True, exist_ok=True)
    with open(MANIFEST, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        if new:
            w.writeheader()
        w.writerow({k: row.get(k, "") for k in FIELDS})


def remote_size(url: str) -> int | None:
    r = subprocess.run(["curl", "-sIL", "-A", UA, "--max-time", "60", url], capture_output=True, text=True)
    size = None
    for line in r.stdout.splitlines():
        if line.lower().startswith("content-length:"):
            try:
                size = int(line.split(":", 1)[1].strip())
            except ValueError:
                pass
    return size


def digest(path: Path, algo: str) -> str:
    h = hashlib.new(algo)
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("url", nargs="?")
    ap.add_argument("--dataset")
    ap.add_argument("--name")
    ap.add_argument("--md5")
    ap.add_argument("--size", type=int)
    ap.add_argument("--purpose", default="inspection")
    ap.add_argument("--max-file-bytes", type=int, default=1_500_000_000)
    ap.add_argument("--status", action="store_true")
    a = ap.parse_args()
    LOCK.parent.mkdir(parents=True, exist_ok=True)
    with open(LOCK, "w") as lk:
        fcntl.flock(lk, fcntl.LOCK_EX)
        rows = read_manifest()
        used = used_bytes(rows)
        if a.status:
            print(f"quota used {used:,} / {QUOTA:,} bytes ({used / QUOTA:.1%}); remaining {QUOTA - used:,}")
            return 0
        if not (a.url and a.dataset):
            ap.error("URL and --dataset are required")
        name = a.name or Path(urllib.parse.unquote(urllib.parse.urlparse(a.url).path)).name or "download.bin"
        dest_dir = RAW / a.dataset
        dest = dest_dir / name
        base = {"timestamp_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"), "dataset_id": a.dataset,
                "file": f"{a.dataset}/{name}", "url": a.url, "purpose": a.purpose, "md5_expected": a.md5 or ""}
        expected = a.size or remote_size(a.url)
        base["expected_bytes"] = expected or ""
        if dest.exists() and expected and dest.stat().st_size == expected:
            md5 = digest(dest, "md5")
            if not a.md5 or md5 == a.md5:
                append(base | {"transferred_bytes": 0, "file_bytes": dest.stat().st_size, "sha256": digest(dest, "sha256"),
                               "md5": md5, "checksum_status": "MATCH" if a.md5 else "NO_REFERENCE", "status": "REUSED_CACHED",
                               "cumulative_quota_bytes": used, "quota_remaining_bytes": QUOTA - used})
                print(f"reused {dest} ({expected:,} bytes); quota used {used:,}")
                return 0
        have = dest.stat().st_size if dest.exists() else 0
        need = (expected - have) if expected else None
        if expected and expected > a.max_file_bytes:
            append(base | {"transferred_bytes": 0, "status": "REFUSED_FILE_TOO_LARGE", "cumulative_quota_bytes": used,
                           "quota_remaining_bytes": QUOTA - used, "note": f"> max-file-bytes {a.max_file_bytes}"})
            print(f"REFUSED: {expected:,} bytes exceeds per-file cap {a.max_file_bytes:,}")
            return 2
        if need is None:
            append(base | {"transferred_bytes": 0, "status": "REFUSED_UNKNOWN_SIZE", "cumulative_quota_bytes": used,
                           "quota_remaining_bytes": QUOTA - used, "note": "pass --size if known from repository metadata"})
            print("REFUSED: remote size unknown; pass --size from repository metadata")
            return 2
        if used + need > QUOTA:
            append(base | {"transferred_bytes": 0, "status": "REFUSED_QUOTA", "cumulative_quota_bytes": used,
                           "quota_remaining_bytes": QUOTA - used})
            print(f"REFUSED: would exceed quota ({used:,} + {need:,} > {QUOTA:,})")
            return 3
        du = shutil.disk_usage(ROOT)
        if (du.free - need) / du.total < MIN_FREE_FRACTION:
            print("REFUSED: would leave < 20 % free disk")
            return 4
        dest_dir.mkdir(parents=True, exist_ok=True)
        r = subprocess.run(["curl", "-4", "-sSL", "-f", "-C", "-", "-A", UA, "--retry", "3", "--max-time", "3600",
                            "-o", str(dest), a.url], capture_output=True, text=True)
        after = dest.stat().st_size if dest.exists() else 0
        transferred = max(0, after - have)
        used2 = used + transferred
        if r.returncode not in (0,):
            append(base | {"transferred_bytes": transferred, "file_bytes": after, "status": f"FAILED_curl_{r.returncode}",
                           "cumulative_quota_bytes": used2, "quota_remaining_bytes": QUOTA - used2, "note": r.stderr.strip()[:200]})
            print(f"FAILED curl {r.returncode}: {r.stderr.strip()[:200]}")
            return 5
        md5 = digest(dest, "md5")
        cs = "MATCH" if a.md5 and md5 == a.md5 else "MISMATCH" if a.md5 else "NO_REFERENCE"
        append(base | {"transferred_bytes": transferred, "file_bytes": after, "sha256": digest(dest, "sha256"), "md5": md5,
                       "checksum_status": cs, "status": "DOWNLOADED" if cs != "MISMATCH" else "CHECKSUM_MISMATCH",
                       "cumulative_quota_bytes": used2, "quota_remaining_bytes": QUOTA - used2})
        print(f"downloaded {dest} ({after:,} bytes, checksum {cs}); quota used {used2:,} / {QUOTA:,}")
        return 0 if cs != "MISMATCH" else 6


if __name__ == "__main__":
    sys.exit(main())
