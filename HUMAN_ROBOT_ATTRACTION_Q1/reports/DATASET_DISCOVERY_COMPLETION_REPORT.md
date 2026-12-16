# LAPORAN PENYELESAIAN DATA-01 — DISCOVERY & FEASIBILITY AUDIT

Tanggal: 2026-12-16 (UTC) · Eksekutor: Claude Opus 5.5 · Status: **selesai, menunggu audit ChatGPT dan persetujuan Research Lead sebelum DATA-02.**
Keputusan kelayakan: **NO-GO untuk tujuan utama** (rinciannya di `reports/DATASET_FEASIBILITY_REPORT.md`).

## 1. Pelaksanaan

- Kapasitas: 16 vCPU, 62 GiB RAM, 135 GB disk (114 GB bebas saat mulai). Tidak ada GPU.
- Pencarian paralel oleh empat jalur:
  - Seed + ketersediaan data dari paper di bibliografi.
  - Dataset psikofisiologi HRI.
  - Dataset berbasis attraction.
  - Audit langsung oleh koordinator.
- Sumber: DataCite, Zenodo (metadata lewat `web_fetch`), OSF API/SHARE, Figshare, Harvard Dataverse, DataverseNL, OpenNeuro, Mendeley Data, 4TU, IEEE DataPort, PhysioNet, GitHub, Kaggle, GESIS, openICPSR, Europe PMC, Crossref, OpenAlex, dan suplemen jurnal.
- Log pencarian: **213 entri** (`data/catalog/DATASET_SEARCH_LOG.csv`).
- Unduhan hanya lewat `scripts/dataset_download.py`. Script ini menegakkan kuota 5 GB, menyimpan sisa disk ≥ 20%, mendukung resume, memverifikasi checksum MD5 dari repositori serta SHA-256, dan mencatat setiap unduhan ke manifest.

## 2. Hasil

| Item | Nilai |
|---|---|
| Kandidat unik | 93 (target 40–60+ terpenuhi) |
| Tier A / B / C / D / E / X | 0 / 3 / 9 / 49 / 15 / 17 |
| Akses: OPEN / REGISTRATION / ON_REQUEST / RESTRICTED / NOT_AVAILABLE | 60 / 9 / 6 / 5 / 13 |
| Level bukti: SAMPLE_INSPECTED / DOCUMENTATION_READ / METADATA_ONLY | 16 / 41 / 36 |
| Audit dataset penuh (semua file di-parse) | DS001 AFFECT-HRI, DS203 Five Minutes to Love |
| Kuota inspeksi terpakai | 883.042.254 B (17,7%) |
| Data lokal (setelah ekstraksi) | 3,51 GB di `data/raw/` (di-*gitignore*) |

**Verifikasi ulang AFFECT-HRI (diminta prompt):**
- Tetap **Tier D**: 107 kolom kuesioner tanpa item attraction, liking, atau Godspeed.
- 146/146 ID cocok antara folder sinyal dan kuesioner; 0 sel kosong.
- 62,8 juta baris sinyal E4; 5 kondisi; 2 robot (Elenoide n=40, TIAGo++ n=106).

**Kandidat dari ChatGPT yang ditolak atau diturunkan:**
- MultiPhysio-HRC, SenseCobot, HRI-SENSE, dan MHHRI → Tier D (tanpa attraction).
- Studi fNIRS tentang intimasi dengan robot → tidak ditemukan.
- 10.3390/informatics7030028 → Tier D (preferensi, bukan attraction; data tidak tersedia).
- 10.3389/fnins.2022.830820 → Tier E (target manusia).
- 10.1093/cercor/bhae011 dan 10.1007/s12369-024-01112-6 → Tier D (data tidak tersedia).

## 3. Perlindungan data

- Ekspor Qualtrics DS013 ternyata memuat IP address, student ID, dan tanggal/bulan lahir. Salinan lokalnya **dihapus secara aman (shred)** setelah inspeksi.
- Email pribadi penulis disamarkan di registry dan JSON kandidat. Validator memastikan tidak ada yang tersisa.
- Yang tidak di-commit: data mentah, file partisipan, arsip, cache, kredensial.
- Draf email permintaan data **tidak dikirim**.

## 4. Validasi aktual

`python scripts/build_dataset_catalog.py` → **16/16 pemeriksaan lulus** (`data/catalog/CATALOG_VALIDATION.json`), meliputi:
- ID unik; tier dan kelas akses valid; setiap record punya level bukti dan URL bukti.
- Tier X punya alasan eksklusi.
- Tier A/B wajib memuat attraction dan data berpasangan.
- Kuota ≤ 5 GB; tidak ada checksum yang tidak cocok; log pencarian terisi; ≥ 40 kandidat.
- Jumlah baris registry sama dengan matriks akses; tidak ada email pribadi.
- Semua file output ada; tidak ada data mentah di `data/catalog/`.

## 5. Masalah yang tercatat

- Unduhan duplikat kecil oleh dua agen untuk file yang sama: DS002/DS200, DS003/DS202, DS021/DS201, DS103/DS204, DS104/DS205. Total < 10 MB, tercatat di manifest.
- Satu unduhan gagal: DS209, Mendeley 403.
- Duplikat record digabung lewat `data/catalog/CURATION_DECISIONS.json`.
- Bibliografi aktif tidak berubah (tetap 50 referensi).

## 6. File output

| Path (relatif `HUMAN_ROBOT_ATTRACTION_Q1/`) | Isi |
|---|---|
| `data/catalog/DATASET_MASTER_REGISTRY.csv` / `.xlsx` | 93 kandidat × 54 kolom (+ sheet definisi tier) |
| `data/catalog/DATASET_SEARCH_LOG.csv` | 213 query |
| `data/catalog/DATASET_SOURCE_EVIDENCE.csv` | URL bukti per dataset |
| `data/catalog/DATASET_YEAR_COVERAGE.csv` | Tahun per dataset + ringkasan 2017–2026 |
| `data/catalog/DATASET_ACCESS_LICENSE_MATRIX.csv` | Akses, lisensi, ukuran, format |
| `data/catalog/DATASET_DOWNLOAD_PRIORITY.csv` | Peringkat prioritas dan tindakan |
| `data/catalog/DATASET_EXCLUSION_REGISTRY.csv` | 17 Tier X + alasan |
| `data/catalog/DATASET_DOWNLOAD_MANIFEST.csv` | 45 percobaan unduhan, checksum, kuota kumulatif |
| `data/catalog/CATALOG_SUMMARY.json`, `CATALOG_VALIDATION.json`, `CURATION_DECISIONS.json`, `CANDIDATE_SCHEMA.md`, `candidates/*.json` | Ringkasan, validasi, kurasi, skema, record mentah (tanpa data partisipan) |
| `docs/DATASET_INTEGRATION_FEASIBILITY.md` | Opsi integrasi dan kompatibilitas konstruk |
| `docs/HRA_DI_DATASET_FEASIBILITY.md` | Prasyarat P1–P7 vs dataset |
| `docs/DATASET_ACQUISITION_PLAN.md` | Rencana akuisisi per opsi |
| `docs/DATA_REQUEST_EMAIL_DRAFTS.md` | Draf A–F (belum dikirim) |
| `reports/DATASET_FEASIBILITY_REPORT.md` | Keputusan dan opsi |
| `scripts/dataset_download.py`, `scripts/build_dataset_catalog.py` | Script yang dapat direproduksi |

## 7. Langkah yang menunggu persetujuan

1. Memilih opsi O1–O4 (laporan kelayakan §9), termasuk kemungkinan perubahan judul.
2. Mengunduh manual lewat browser oleh Research Lead: suplemen DS006, DS126, DS210.
3. Menyetujui pengiriman draf email A–F, termasuk tanda tangan EULA MatchNMingle.
4. Bila Tier D besar akan dipakai (DS014, DS015, DS016: total 21,3 GB): menyetujui kuota di atas 5 GB.

**STOP** — DATA-02 tidak dimulai tanpa persetujuan.
