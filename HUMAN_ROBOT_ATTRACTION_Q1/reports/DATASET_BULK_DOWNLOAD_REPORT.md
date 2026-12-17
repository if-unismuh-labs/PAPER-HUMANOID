# DATASET BULK DOWNLOAD OF VERIFIED OPEN DATASETS (DATA-01E)

Tanggal: 2026-12-17 (UTC) · Eksekutor: Claude Opus 5.5 · Permintaan Research Lead: "untuk dataset yang tersedia dan sudah diverifikasi itu langsung download saja".

Repositori publik: hanya metadata agregat yang di-commit. Semua file peserta disimpan di `data/raw/` (git-ignored).

## Jawaban langsung

1. **Diunduh lengkap atau dilengkapi: 18 dataset.**
   - Tier C: DS003, DS004.
   - Tier D: DS100, DS107, DS109, DS110, DS114, DS119, DS121, DS129, DS131, DS135, DS601, DS603.
   - Tier E: DS023, DS111, DS210 (sebagian), DS220.
   - Semua file yang punya checksum repositori cocok (MD5 MATCH). Tidak ada mismatch.
2. **Tier A/B yang terbuka sudah lengkap sejak DATA-01C**: DS002, DS005, DS300, DS301, DS303, DS401, DS550. DS600 sudah diunduh di DATA-01D.
3. **Tidak bisa diunduh dari Codespace, perlu tindakan Research Lead:**

   | Dataset | Ukuran | Kendala | Tindakan |
   |---|---|---|---|
   | DS101 Dynamic Pupil Cues HRI | 284,6 MB | Figshare HTTP 403 (bot protection) | Unduh via browser |
   | DS126 Becoming Human | 0,9 MB | Figshare 403 | Unduh via browser |
   | DS551 Surrogate bias (Tier A, agen VR) | ? | Tautan figshare privat, 403 | Unduh via browser |
   | DS209 Beauty in the eyes and hand | 1,17 MB | Mendeley Data 403 untuk file (daftar file bisa dibaca) | Unduh via browser |
   | DS116 Robot kinematics UX | 0,14 MB | Mendeley Data 403 | Unduh via browser |
   | DS210 Blind-date physiology | 282,6 MB (raw + processed) | File **RESTRICTED** di DataverseNL | Ajukan permintaan akses di halaman dataset |
   | DS015 SenseCobot | 1,98 GB (satu RAR) | Melebihi sisa kuota | Perlu izin tambah kuota |
   | DS014, DS016, DS105, DS106, DS112, DS113, DS125, DS130, DS205, DS108 | 0,8–56 GB | Melebihi sisa kuota; kebanyakan Tier D industri/EEG | Perlu izin tambah kuota |

4. **Pembatasan akses tidak diakali.**
   - Restricted file DS210 dan blokir Figshare/Mendeley dibiarkan apa adanya.
   - Satu-satunya perbaikan teknis adalah memaksa curl memakai IPv4, karena object store DataverseNL tidak bisa dijangkau lewat IPv6 dari Codespace.
5. **Kebijakan media:**
   - Video robot DS109, gambar stimulus DS601/DS603, dan file stimulus lain dilewati.
   - `2.Task.7z` DS210 ternyata berisi stimulus audio (.au/.wav) dan file E-Prime, jadi dihapus. Byte-nya tetap dihitung dalam kuota.

## 1. Rincian unduhan sesi ini

| Dataset | Tier | Yang diunduh | Byte | Catatan |
|---|---|---|---|---|
| DS003 Technically in Love | C | R workspace `.RData` | 2.917.960 | Paket analisis kini lengkap |
| DS004 Robot trust dynamics | D | Post-print PDF | 978.080 | XLSX subjektif dibaca dengan engine calamine |
| DS023 ASAS (Cuve 2023) | E | Repositori GitHub, 24 file analisis | 1.983.522 | |
| DS100 Multi-level brain/hormone HRI | D | `Dataset-Multimodal-HRI.zip` | 323.510.795 | MD5 MATCH, dilanjutkan setelah koneksi putus |
| DS107 Wheeled humanoid Kansei EEG | D | 1 file data | 136.058 | |
| DS109 Facial EMG robots | D | 2 file analisis | 1.040.856 | 75 file video/stimulus dilewati |
| DS110 Human-likeness & robots EMG | D | 11 file analisis | 3.248.619 | |
| DS111 UV eye tracking faces | E | 8 file data | 19.146.910 | |
| DS114 Physio-HRC 1.0 | D | `PhysioHRC_1.0.zip` | 45.732.484 | MD5 MATCH |
| DS119 Human vs robot assistance | D | 1 file data | 53.227 | |
| DS121 EEG trust social robots | D | `EEG_data_RETRO.zip` | 148.543.036 | MD5 MATCH, dilanjutkan setelah koneksi putus |
| DS129 PE-HRI | D | 3 file | 23.936 | |
| DS131 Pepper cafeteria implicit | D | `dataset.zip` (578 CSV; 1,96 GB jika diekstrak) | 724.171.812 | MD5 MATCH; tidak diekstrak |
| DS135 Territorial intrusiveness MR | D | 1 file data | 389.926 | |
| DS210 Blind-date physiology | E | Manuskrip, suplemen, kode, README (+ arsip task yang kemudian dihapus) | 89.418.758 | Raw/processed RESTRICTED |
| DS220 Face attractiveness replication | E | `Data.7z` (1 XLSX), ReadMe, skrip | 6.389.496 | |
| DS601 Fitzpatrick 2025 | D | File EEG kelompok, arsip MVPA, kode | 264.245.325 | Gambar stimulus dilewati |
| DS603 Willemse & Wykowska 2019 | D | `Data.tar.gz` (2.155 file; 5,08 GB jika diekstrak) + skrip | 1.397.897.805 | MD5 MATCH; tidak diekstrak |
| DS131 (percobaan pertama terputus) | — | Partial file dihapus | 188.723.200 | Dicatat agar kuota jujur |

## 2. Integritas dan kemampuan dibuka

- `data/catalog/RAW_INVENTORY.json` diperbarui: **50 folder dataset, 2.335 file, 6.465.671.419 byte di disk; 2.335/2.335 bisa dibuka.**
  - Pengujian per format: CSV/XLSX/SAV/ZIP/TAR/7Z/MAT/teks.
  - 112 `tags.csv` Empatica di DS203 memang berukuran 0 byte (tidak ada penanda event).
- Arsip besar (DS603, DS131, DS100, DS121) diperiksa daftar isinya tapi tidak diekstrak, untuk menghemat disk.
- Penyaringan kolom identitas (email, IP, tanggal lahir, nama, ID Prolific/MTurk) pada file tabel baru tidak menemukan data pribadi. Kolom "name" di DS004 hanya berisi nama variabel di codebook.
- Disk: sekitar 100 GB kosong dari 126 GB (83%), di atas batas minimal 20%.

## 3. Dampak terhadap penelitian

- **Tidak mengubah kebutuhan inti.** Dataset yang diunduh sesi ini adalah Tier C/D/E, dan tidak ada yang memuat attraction terhadap robot × fisiologi.
- **Manfaatnya:**
  - Data fisiologi dan perilaku HRI untuk analisis konstruk pembanding (N05): DS100, DS121, DS131, DS114, DS601, DS603.
  - Metode koherensi subjektif–otonom untuk HRA-DI: DS023 (ASAS).
  - Pembanding attraction manusia: DS111, DS220, dan DS210 bila akses raw disetujui.
- **Keputusan tetap: CONDITIONAL GO (cakupan parsial).**

## 4. Perubahan skrip

- `scripts/repo_sync.py` (baru):
  - Sinkronisasi Zenodo, Figshare, Dataverse, Mendeley Data, dan GitHub lewat downloader berkuota.
  - Memakai aturan seleksi yang sama dengan `osf_sync.py` dan mencatat daftar file ke `data/catalog/repo_listings/`.
  - Retry otomatis untuk error 5xx.
- `scripts/osf_sync.py` dan `repo_sync.py`: file tanpa ekstensi (mis. `.RData`) kini dikenali dari namanya.
- `scripts/dataset_download.py`: curl memakai IPv4 (`-4`).
- `data/catalog/CURATION_DECISIONS.json`: catatan unduhan DATA-01E untuk 23 dataset; DS210 diubah menjadi RESTRICTED. Katalog dibangun ulang, validasi **17/17**.

## 5. Kuota

**Total byte baru diunduh sesi ini: 3.218.551.805** (termasuk 188.723.200 byte dari percobaan DS131 yang terputus).

**Kuota terpakai: 4.140.382.739 / 5.000.000.000 byte (82,8%). Sisa kuota: 859.617.261 byte.**

Dataset terbuka berikutnya yang masih muat di sisa kuota hanya yang berukuran kecil atau sedang. Unduhan besar seperti DS015 (1,98 GB), DS105 (0,82 GB, METADATA_ONLY), dan DS106 (1,23 GB) memerlukan persetujuan Research Lead untuk menaikkan kuota.
