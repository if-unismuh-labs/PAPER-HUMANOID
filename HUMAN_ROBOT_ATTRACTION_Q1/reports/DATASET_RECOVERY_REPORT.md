# LAPORAN DATA-01B — TARGETED DATASET RECOVERY

Proyek: HUMAN_ROBOT_ATTRACTION_Q1 · Tanggal: 2026-12-16 (UTC) · Eksekutor: Claude Opus 5.5
Status: selesai, menunggu audit ChatGPT dan persetujuan Research Lead.

**Keputusan: CONDITIONAL GO (ruang lingkup parsial)**
- **GO bersyarat** untuk attraction terhadap robot × emosi × perilaku/gaze.
- **NO-GO tetap** untuk attraction terhadap robot × fisiologi: 0 dataset ditemukan (§6).

## 1. Ringkasan

| Item | DATA-01 | DATA-01B |
|---|---|---|
| Kandidat unik | 93 | **134** (+41 baru) |
| Tier A / B / C / D / E / X | 0 / 3 / 9 / 49 / 15 / 17 | **0 / 9 / 14 / 66 / 19 / 26** |
| Entri log pencarian | 213 | **940** (+727) |
| Studi yang diskrining (literatur) | — | 38 studi + 3 dataset repositori |
| Dataset attraction **robot** + **fisiologi** berpasangan | 0 | **0** |
| Dataset attraction **robot** + perilaku/gaze/emosi berpasangan | 2 (DS005, DS006) | **5** (DS002, DS005, DS006, DS010, DS302) |
| Dataset attraction **agen buatan non-robot** + fisiologi berpasangan | 0 | **2** (DS301 sIgA; DS401 fNIRS) |
| Kuota inspeksi kumulatif | 883.042.254 B | **885.433.117 B** (17,7%; DATA-01B menambah 2.390.863 B dalam 13 unduhan) |

## 2. Pemeriksaan prioritas DS101, DS008, DS006

| ID | Bukti yang diperiksa | Temuan | Tier |
|---|---|---|---|
| DS006 Szczuka & Krämer 2019 (*Front. Psychol.* 10:693) | Full text PMC6491769 (XML) | 49 direkrut, 45 dianalisis (15 pria heteroseksual, 12 pria homoseksual, 18 wanita heteroseksual). Eye tracking SMI RED 500 (dwell time per AOI) dan satu item 5 poin *"I find the appearance of the [woman][robot] to be appealing"* dari partisipan yang sama. Tidak ada pernyataan ketersediaan data. Suplemen *Data Sheet 1* hanya dirujuk sebagai "details" analisis. | **B**, ON_REQUEST (draf B) |
| DS008 Strathearn & Ma 2020 (*Informatics* 7:28) | Full text (OA) | 20 partisipan; GSR, analisis ekspresi wajah, dan kuesioner 15 item bipolar (like/dislike, friendly, pleasant, human-like, dll.). **Tidak ada item attraction.** Suplemen S1–S5 berisi tabel agregat. | **D** (tetap), NOT_AVAILABLE |
| DS101 Zhang 2026 (figshare 10.6084/m9.figshare.32769570) | Rekaman DataCite; pencarian artikel di OpenAlex, Crossref, Europe PMC, web | 49 partisipan, desain within-subject; pupil pengamat terhadap isyarat pupil dinamis/statis agen manusia vs robot; enam item evaluasi sosial skala 7 poin yang **tidak disebutkan di sumber mana pun**. CC-BY-4.0, 284,6 MB. Figshare 403 dan tidak diakali. | **D** (tetap); naik ke B hanya jika cek browser menemukan item attractiveness |

Temuan tambahan dari audit langsung:
- **DS010** (Szczuka & Krämer 2017) naik dari C ke **B**. Ke-41 peserta Study 1b mengerjakan affective priming (RT implisit) **lalu** survei rating attractiveness eksplisit, sehingga data eksplisit dan implisit berasal dari orang yang sama. Status ON_REQUEST.
- **DS305** (Koike, Loughnan & Stanton 2022) tetap **C provisional**. Proyek OSF-nya privat, jadi pasangan data dan N tidak bisa diverifikasi.

## 3. Kandidat Tier B setelah DATA-01B (semua diverifikasi pada file data atau full text)

| ID | Studi | Target | N independen | Attraction | Modalitas berpasangan | Akses | Ukuran | Bukti |
|---|---|---|---|---|---|---|---|---|
| DS005 | Hoffmann & Krämer 2021 (*PLOS ONE*) | Robot fisik NAO, interaksi langsung | 48 | Interpersonal Attraction Scale (sosial/fisik/tugas), tingkat item | SAM, PANAS, robot anxiety; kepatuhan, menolong, tertawa | OPEN | 49 KB | File diinspeksi (48 × 202) |
| DS302 | Oh & Ju 2020 (*Sensors*, 10.3390/s20133807) | Mockup robot pendamping fisik (beruang) | 62 (31 lansia + 31 muda) | BEHAVE physical attractiveness (4 item, berbasis McCroskey) | Gaze (Tobii Pro Glasses 2, 50 Hz, 15 detik) | ON_REQUEST (draf G) | ? | Full text |
| DS006 | Szczuka & Krämer 2019 | Gambar gynoid robot | 45 | Item tunggal *appealing* | Eye tracking (SMI RED 500) | ON_REQUEST (draf B) | ? | Full text |
| DS010 | Szczuka & Krämer 2017 (*MTI*) | Gambar robot perempuan | 41 berpasangan (+229 hanya eksplisit) | Rating attractiveness (seksual) eksplisit | RT affective priming | ON_REQUEST (draf B) | ? | Full text |
| DS002 | Dubé et al. 2022 (*J. Sex Res.*) | Robot generik (dibayangkan) | 321 | Item tunggal kesediaan seks/cinta/relasi dengan robot | Arousal dan valensi self-report (pra/pasca) | OPEN | 24 KB | File diinspeksi |
| DS300 | Szczuka 2022 (*Front. Psychol.* 10.3389/fpsyg.2022.719008) | Asisten suara | 257 | Sexual attractiveness 4 item (α .96) | Minat mendengar pesan lanjutan (perilaku) | OPEN (OSF df79m) | 15 KB | File diinspeksi (257 × 12, skor agregat) |
| DS301 | Diekhof et al. 2025 (*Sci. Rep.* 10.1038/s41598-025-15579-4) | Agen virtual dalam VR | 66 (74 baris; 8 dieksklusi) | Rating attractiveness per kategori agen | **sIgA saliva** pra/pasca VR, STAI | OPEN (OSF 7uq6r) | 16 KB | File diinspeksi (74 × 41) |
| DS303 | Welsch et al. 2020 (*PLOS ONE* 10.1371/journal.pone.0231539) | Avatar manusia virtual dalam VR | 72 | Sexual attractiveness 1–5 per trial | RT approach–avoidance, jarak interpersonal, kecepatan; 2.871 + 11.499 trial | OPEN (S1 Data) | 0,67 MB | File diinspeksi (R workspace) |
| DS401 | Jin et al. 2026 (*HSSC* 10.1057/s41599-026-06613-5) | Agen virtual AI (layar) | 41 (fNIRS) dari total 117 | Skala hubungan romantis parasosial (11 item); attractiveness fisik dimanipulasi | Beta **fNIRS** 42 kanal × 2 kondisi, kecemasan | OPEN (OSF kgq67) | 80 KB | File diinspeksi (41 × 88) |

Total N independen Tier B: data terbuka 805 (DS002, DS005, DS300, DS301, DS303, DS401 Studi 2), on-request 148. Ini **jumlah dari studi-studi terpisah** dan tidak boleh digabung menjadi satu sampel.

Kandidat baru lain:
- C: DS307, DS308, DS309, DS310, DS400, dan DS305 (provisional).
- D: 17 studi fisiologi/perilaku tanpa attraction, misalnya oksitosin pada mimikri android (DS314), SCR saat menyentuh robot (DS319, DS320), EEG preferensi desain robot (DS318), dan UEQ "Attractiveness" + eye tracking (DS313), yang mengukur daya tarik produk, bukan attraction.
- E: 4.
- X: 9 (tanpa ukuran attraction yang valid atau tanpa data).

## 4. Validitas konstruk yang diterapkan

- Tidak dihitung sebagai attraction: liking, likeability, trust, preference, arousal, eeriness, cuteness/kawaii, atau "Attractiveness" UEQ.
- **Diterima dengan catatan:**
  - Item tunggal *appealing* (DS006).
  - Item kesediaan relasi seksual/romantis (DS002).
  - Skala hubungan romantis parasosial (DS401) — konstruk relasional, bukan rating attraction. Attractiveness pada DS401 adalah faktor yang dimanipulasi, bukan diukur.
- Hanya **DS005** (IAS) dan **DS302** (BEHAVE, berbasis McCroskey) yang memakai instrumen interpersonal attraction tervalidasi terhadap robot.

## 5. Akses, keterbatasan, dan perlindungan data

- Pembatasan yang tidak diakali: Figshare (403: DS101, DS126), PMC (reCAPTCHA: suplemen DS006), Nature (406: full text DS401), DataverseNL (DS210, DS220), Zenodo API (metadata lewat `web_fetch`), dan publisher yang memblokir (DS304, DS310).
- DS303 memuat quasi-identifier (tanggal lahir, tempat, kewarganegaraan). File itu hanya ada di `data/raw/` (git-ignored) dan tidak boleh diunggah atau didistribusikan.
- Fisiologi yang ada tergolong kasar:
  - DS301: hanya 2 sampel sIgA (pra/pasca) per orang.
  - DS401: beta GLM turunan, bukan sinyal mentah.
  - Keduanya bukan sinyal otonom kontinu seperti EDA/HRV.
- Agen virtual (DS300, DS301, DS303, DS401) **bukan robot**. Menurut judul, data ini hanya bisa berperan sebagai pembanding atau analisis pendukung, bukan bukti utama tentang robot.
- Inkonsistensi O3/O4 sudah diperbaiki: `docs/DATASET_ACQUISITION_PLAN.md` kini mengikuti laporan kelayakan (O3 = data primer, O4 = permintaan data).

## 6. Keputusan dan syaratnya

**CONDITIONAL GO — ruang lingkup parsial.**

| Komponen | Status | Syarat |
|---|---|---|
| Attraction robot × emosi × perilaku (RQ1, RQ5, sebagian RQ3/N02) | **GO bersyarat** | Data terbuka DS005 (n=48) dan DS002 (n=321) tersedia sekarang. Analisis perilaku/gaze yang memadai butuh **DS302 dan/atau DS006/DS010** lewat permintaan (draf B dan G). |
| HRA-DI (N03) pada robot: attraction vs perilaku/gaze | **Bersyarat** | Hanya jika DS302, DS010, atau DS006 diperoleh; N per studi 41–62, sehingga presisi interval individual terbatas. |
| Attraction robot × fisiologi (inti judul, N02 fisiologis) | **NO-GO** | 0 dataset. Hanya bisa dipenuhi lewat pengumpulan data primer (O3). |
| Attraction agen buatan × fisiologi (pembanding) | GO (data terbuka) | DS301 dan DS401. Butuh keputusan Research Lead apakah domain agen virtual boleh dipakai sebagai analisis pembanding tanpa mengubah judul. |
| N06 lintas studi | Parsial | Harmonisasi tingkat studi: DS002 dan DS300 (paradigma terkait), DS005 dan DS302 (instrumen keluarga McCroskey). Tanpa menggabungkan partisipan. |

## 7. Tindakan yang menunggu persetujuan

1. Kirim draf **B** (Szczuka & Krämer: DS006 + DS010) dan **G** (Oh & Ju: DS302). Ini prioritas tertinggi untuk komponen perilaku/gaze pada robot. Draf A, C, D, E, H bersifat opsional; F membutuhkan tanda tangan institusi. Semua draf atas nama Muh Khaidir Nur di `docs/DATA_REQUEST_EMAIL_DRAFTS.md` dan **belum dikirim**.
2. Cek DS101 di browser untuk melihat apakah ada item attractiveness.
3. Putuskan peran data agen virtual (DS301, DS401, DS303, DS300).
4. Putuskan perlu tidaknya pengumpulan data primer (O3) untuk komponen fisiologis robot.

## 8. File yang diperbarui

| Path (relatif `HUMAN_ROBOT_ATTRACTION_Q1/`) | Perubahan |
|---|---|
| `data/catalog/DATASET_MASTER_REGISTRY.csv` / `.xlsx` | 134 kandidat; kolom baru `target_agent` |
| `data/catalog/DATASET_FEASIBILITY_MATRIX.csv` | Baru: domain target × modalitas × N01–N06 |
| `data/catalog/DATASET_SEARCH_LOG.csv`, `DATASET_SOURCE_EVIDENCE.csv`, `DATASET_YEAR_COVERAGE.csv`, `DATASET_ACCESS_LICENSE_MATRIX.csv`, `DATASET_DOWNLOAD_PRIORITY.csv`, `DATASET_EXCLUSION_REGISTRY.csv`, `DATASET_DOWNLOAD_MANIFEST.csv`, `CATALOG_SUMMARY.json`, `CATALOG_VALIDATION.json` | Dibangun ulang |
| `data/catalog/CURATION_DECISIONS.json` | Override hasil verifikasi DATA-01B |
| `data/catalog/candidates/recovery_*.json`, `recovery_*_updates.txt` | Record dan log agen DATA-01B (email pribadi disamarkan) |
| `docs/DATA_REQUEST_EMAIL_DRAFTS.md` | Atas nama Muh Khaidir Nur; draf G dan H baru |
| `docs/DATASET_INTEGRATION_FEASIBILITY.md`, `docs/HRA_DI_DATASET_FEASIBILITY.md` | Addendum DATA-01B |
| `docs/DATASET_ACQUISITION_PLAN.md`, `reports/DATASET_FEASIBILITY_REPORT.md` | Perbaikan penomoran O3/O4 |
| `scripts/build_dataset_catalog.py` | Kolom `target_agent`, matriks kelayakan, pemeriksaan baru |

Validasi: `python scripts/build_dataset_catalog.py` → **17/17 pemeriksaan lulus**.
