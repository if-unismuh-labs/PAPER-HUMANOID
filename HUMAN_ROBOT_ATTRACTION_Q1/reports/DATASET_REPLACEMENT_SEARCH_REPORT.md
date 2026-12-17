# DATASET REPLACEMENT SEARCH (DATA-01D)

Tanggal: 2026-12-17 (UTC) · Eksekutor: Claude Opus 5.5 · Permintaan Research Lead: cari pengganti dataset attraction robot × fisiologi/perilaku, rentang hingga 20 tahun (2006–2026). Repositori publik: hanya metadata agregat yang di-commit; file peserta tetap di `data/raw/` (git-ignored).

## Jawaban langsung

1. **Pengganti setara Tier A/B tidak ditemukan.** Tidak ada dataset baru yang memasangkan *attraction* terhadap robot dengan fisiologi atau gaze pada peserta yang sama dan dapat diunduh.
2. **Kandidat terbaik yang baru: DS600 Onnasch et al. 2022** (OSF ecta9, terbuka).
   - 184 peserta menilai gambar robot Sawyer dengan **indeks attractiveness 5 item**: unattraktiv–attraktiv, hässlich–schön, abstoßend–angenehm, grob–stilvoll, unordentlich–elegant.
   - Peserta yang sama juga menjalani tugas gaze-cueing dengan reaction time.
   - **Kendala:** file kuesioner tidak memuat ID peserta, sehingga tidak bisa ditautkan dengan file RT secara sah. Saat ini Tier **C**. Bisa naik ke **Tier B** kalau penulis memberi kunci penghubung (draf J, belum dikirim).
3. **Tujuh kandidat lain hanya mengukur liking/likeability** (Tier D) atau berupa pembanding agen virtual (Tier E). Semuanya dicatat, tetapi tidak menggantikan kebutuhan inti.
4. **Kebutuhan minimal masih sama:** minimal 1 dataset robot + fisiologi/gaze. Jalur paling realistis tetap DS302, DS006, dan DS010 (menunggu balasan), DS500 (draf I belum dikirim), dan sekarang DS600 (draf J).
5. **Kuota:** baru diunduh **2.143.431 byte**; total **921.830.934 / 5.000.000.000 byte**; sisa **4.078.169.066 byte**.

## 1. Cara pencarian

| Jalur | Cakupan | Disaring | Disimpan |
|---|---|---|---|
| Agen riset gaze/pupil | Eye tracking, pupil, viewing time, RT; rantai sitasi Szczuka & Krämer 2019, Reuten 2018, Schwind & Jäger 2016, Oh & Ju 2020 | ±25 | 2 |
| Agen riset fisiologi | EDA, ECG/HRV, EEG, fNIRS, fMRI, EMG, hormon, genital; rantai sitasi Li/Ju/Reeves 2017, Hoffmann & Krämer 2021, Strait 2015, Wei 2024 | ±25 | 2 |
| Agen sapu repositori | OSF, Zenodo, figshare, Mendeley, Dataverse, ICPSR, PsychArchives, OpenNeuro, Kaggle, GitHub, HuggingFace | ±25 | 3 |
| Web search eksekutor | Sex doll/robot × viewing time/genital/SC; IAS × HR/SC/EEG; android Geminoid/Erica; robot speed dating | 10 | 2 |
| API OSF SHARE + Zenodo | 10 kata kunci (attractiveness, sex robot, sex doll, android, skin conductance, EEG, dll.) | ±160 | 0 |

- 156 kandidat lama dikecualikan dari setiap jalur sehingga tidak terhitung ulang.
- Rentang tahun katalog diperlebar dari 2017–2026 menjadi **2006–2026**. Di katalog sekarang ada 14 kandidat terbitan 2006–2016.
- Semua DOI baru diverifikasi lewat Crossref.

## 2. Kandidat baru

| ID | Studi | Target | Ukuran "attraction" | Respons berpasangan | Peserta | Akses | Tier |
|---|---|---|---|---|---|---|---|
| DS600 | Onnasch et al. 2022, 10.3389/frobt.2022.848295 | Gambar robot Sawyer (8 desain mata) | **Indeks attractiveness 5 item (1–5)** | RT gaze-cueing; hit/false/miss | 184 (23 × 8 kondisi) | OPEN (OSF ecta9; lisensi tidak dicantumkan) | **C** (→ B jika ada kunci) |
| DS601 | Fitzpatrick et al. 2025, 10.1371/journal.pone.0311714 | Gambar robot, android, manusia | Liking (Dislike–Like) | EEG/ERP | 29 (24 dianalisis EEG) | OPEN, CC BY 4.0 | D |
| DS602 | Willemse et al. 2018, 10.3389/fpsyg.2018.00070 | Gambar iCub | Godspeed likeability | Latensi sakade, RT | 32 (ID tertaut) | OPEN (GitHub) | D |
| DS603 | Willemse & Wykowska 2019, 10.1098/rstb.2018.0036 | iCub fisik | Godspeed likeability | Eye tracking mobile | 37 (25 berpasangan) | OPEN, CC BY 4.0, arsip 1,4 GB | D |
| DS604 | Perugia et al. 2021, 10.3389/frobt.2021.645956 | Furhat fisik, 3 sesi | Likability | Eye tracking wearable | 52 | ON_REQUEST | D |
| DS605 | Pérez-Arenas et al. 2025, 10.3390/brainsci16010009 | Gambar wajah robot SIMA | Liking 1–10 | EEG/ERP | 46 | Mendeley (login, belum terverifikasi) | D |
| DS606 | Riddoch et al. 2023, 10.12688/openreseurope.15003.1 | Pepper fisik | Liking/prosocial | Heart rate (sebagai manipulasi) | tidak dilaporkan | belum dicek | D |
| DS607 | IJHCI 2026, 10.1080/10447318.2026.2701602 | Virtual human AI (iklan) | Sexual appeal (belum terverifikasi) | fNIRS, eye tracking | tidak dilaporkan | belum dicek | E |
| DS608 | Hsieh et al. 2026, 10.1016/j.chbr.2026.101378 | Robot (gaze timing) | Belum terverifikasi | — | tidak dilaporkan | belum dicek | D |

## 3. Hasil inspeksi file

**Pembeda tingkat bukti:**
- **Inspeksi file:** DS600, DS601, DS602.
- **Dokumentasi:** DS603, DS604.
- **Metadata saja:** DS605–DS608.

**DS600 (Onnasch 2022)**
- File: `codebook.xlsx`, `questionnaire_data.xlsx` (184 × 75), `experiment_data.xlsx` (184 × 12); semuanya bisa dibuka.
- Codebook memetakan v_GOD_1–19 ke tiga subskala: humanness (6 item), eeriness (8 item), attractiveness (5 item).
- Kedua file berisi 23 peserta per kondisi. Kolom `condition` (faden/mensch/pfeil/pixel × 1/2) sesuai dengan `eye.type × eye.count` (cross/hum/arr/64 × 1/2).
- Tidak ada ID peserta bersama. Urutan baris dalam satu kondisi tidak bisa diverifikasi, jadi **tidak dilakukan penggabungan berdasarkan urutan baris**.

**DS601 (Fitzpatrick 2025)**
- `robotquestionnairelong.csv`: 6.960 baris = 29 peserta × 10 item × 24 gambar.
- Item yang dipakai: Fake–Natural, Dislike–Like, Unfriendly–Friendly, Anxious–Relaxed, dan lainnya. Tidak ada item attraction.
- File EEG kelompok (60–70 MB per file) tidak diunduh karena datasetnya Tier D.

**DS602 (Willemse 2018)**
- Tiga sheet dengan 32 ID peserta yang sama.
- File memuat **tanggal lahir dan tanggal tes**, jadi hanya disimpan lokal dan tidak pernah di-commit.

**DS603 (Willemse & Wykowska 2019)**
- Seluruh data berada dalam satu arsip 1.397.755.077 byte. Tidak diunduh karena kuota tidak sebanding untuk dataset yang hanya mengukur likeability.

## 4. Dampak terhadap kebutuhan dataset

| Kebutuhan | Sebelum DATA-01D | Sesudah DATA-01D |
|---|---|---|
| Attraction robot + fisiologi, data di tangan | 0 | **0** |
| Attraction robot + perilaku, data di tangan | DS005 (47) | DS005 (47); DS600 (184) menunggu kunci penghubung |
| Kandidat yang bergantung pada akses | DS302, DS006, DS010 (dikirim); DS500 (draf I) | + DS600 (draf J) |
| Pembanding liking × fisiologi/gaze (Tier D) | — | + DS601–DS606, DS608 |

**Keputusan: CONDITIONAL GO (cakupan parsial).** Keputusan ini tidak berubah dari DATA-01B/01C. Pencarian 20 tahun tidak menghasilkan dataset publik baru dengan attraction robot × fisiologi. Komponen fisiologis inti tetap bergantung pada balasan permintaan data (DS302, DS006, DS010, DS500) atau pengumpulan data primer (O3).

## 5. Tindakan yang memerlukan persetujuan Research Lead

1. Kirim **draf J** ke tim Onnasch (kunci penghubung DS600). Jika disetujui, DS600 menjadi Tier B dengan 184 peserta.
2. Kirim **draf I** ke Dr. Naber (DS500, pupil + attractiveness).
3. Tentukan scope O1–O4. Tanpa balasan permintaan data, fisiologi untuk robot hanya bisa dipenuhi lewat data primer (O3).

## 6. Artefak

- `data/catalog/candidates/replacement_candidates.json` (9 record) dan `replacement_search_log.json` (5 entri).
- Katalog dibangun ulang: 165 kandidat (A1, B12, C22, D82, E21, X27); validasi **17/17**.
- `scripts/build_dataset_catalog.py`: jendela tahun 2006–2026.
- `docs/DATA_REQUEST_EMAIL_DRAFTS.md`: draf J (tidak dikirim).
- Data lokal (git-ignored): `data/raw/DS600_Onnasch2022/`, `DS601_Fitzpatrick2025/`, `DS602_Willemse2018/`.

**Total byte baru diunduh: 2.143.431. Kuota terpakai: 921.830.934 / 5.000.000.000. Sisa kuota: 4.078.169.066 byte.**
