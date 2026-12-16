# DATASET ACQUISITION PLAN (DATA-01 → DATA-02, pending approval)

Status: proposal only. Option numbering O1–O4 follows `reports/DATASET_FEASIBILITY_REPORT.md` §9 (corrected in DATA-01B: O3 = primary data collection, O4 = data requests). No bulk download is authorized until the Research Lead approves a scope (see `reports/DATASET_FEASIBILITY_REPORT.md` §9). Inspection quota used in DATA-01: 883,042,254 / 5,000,000,000 bytes.

## 1. Already acquired (local, git-ignored, verified checksums)

| Dataset | Files | Bytes | Status |
|---|---|---|---|
| DS001 AFFECT-HRI | readme + full archive | 498,573,445 | Full structural audit done |
| DS203 Five Minutes to Love | survey .sav, session table, raw + processed Empatica archives | 372,264,595 (incl. small files) | Structural audit done |
| DS002, DS003, DS005, DS020, DS021 and other small survey/codebook files | various | ≈ 12 MB | Variable-level inspection done |

## 2. Next acquisitions by scope option

| Option (see feasibility report §9) | Datasets | Access | Est. size | Action |
|---|---|---|---|---|
| O1 Self-report + behavior robot attraction | DS005, DS002, DS021, DS003, DS020 | OPEN | < 10 MB (already local) | None needed |
| O1 | DS006 eye tracking + appeal item | ON_REQUEST (supplement is analysis details only; DATA-01B) | small | Email request (draft B); optional browser check of Data Sheet 1 |
| O1 | DS126 chat-agent romantic attractiveness | OPEN (figshare blocked) | 0.9 MB | Browser download by Research Lead |
| O1 / N06 | DS012 RIRS original, DS010, DS025 | NOT_AVAILABLE | small | Email requests (drafts A, B, C) |
| O2 Methodological testbed for HRA-DI | DS203 (done), DS210 | OPEN (DS210 bot-protected) | 0.37 GB | Browser download of DS210 by Research Lead |
| O2 | DS211, DS009 | ON_REQUEST | unknown | Email requests (drafts D, E) |
| O2 (supplement) Competing constructs / Tier D robot physiology | DS100 (0.32 GB), DS114 (0.05 GB), DS014 (15.7 GB), DS015 (2.0 GB), DS016 (3.6 GB) | OPEN | 21.7 GB total | Only DS100 and DS114 fit within the remaining quota; DS014/DS015/DS016 need explicit approval beyond 5 GB |
| O3 Primary data collection | — | — | — | Ethics approval + protocol (outside DATA scope) |
| O4 Data requests (parallel to O1/O2) | DS010, DS012, DS025, DS009, DS211, DS212, DS006 + DATA-01B owners | ON_REQUEST / RESTRICTED | small | Email drafts in `docs/DATA_REQUEST_EMAIL_DRAFTS.md` (not sent) |

## 3. Controls for DATA-02

- Downloads only through `scripts/dataset_download.py` (quota, checksums, manifest, resume).
- Keep ≥ 20 % free disk (currently 114 GB free of 135 GB).
- Do not redistribute raw or participant-level data. DS013's Qualtrics export contained IP addresses, student IDs, and birth day/month; it was securely deleted after inspection and must not be re-downloaded without a data-protection plan.
- Licences: DS001 CC-BY-4.0; DS003 CC-BY; DS210 CC0; DS016 CC-BY-NC (non-commercial). DS203 and several OSF nodes state no licence, so ask the authors before any redistribution of derived data.
