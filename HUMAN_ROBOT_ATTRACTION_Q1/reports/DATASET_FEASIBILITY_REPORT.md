# LAPORAN KELAYAKAN DATASET — DATA-01

Proyek: HUMAN_ROBOT_ATTRACTION_Q1 · Tanggal: 2026-12-16 (UTC) · Eksekutor: Claude Opus 5.5
**Keputusan: NO-GO untuk tujuan utama sebagaimana dirumuskan** (fondasi fisiologis attraction terhadap robot). Ada opsi ruang lingkup parsial yang memerlukan keputusan Research Lead (§9).

## 1. Ringkasan bukti

| Kriteria | Hasil |
|---|---|
| Kandidat unik terverifikasi | **93** (103 record mentah; 10 duplikat lintas agen digabung) |
| Tier A (attraction + fisiologi + emosi + perilaku, berpasangan) | **0** |
| Tier B (attraction + ≥ 1 modalitas tambahan, berpasangan) | **3** — DS002 (n=321), DS005 (n=48), DS006 (n≈45–49; akses suplemen belum terverifikasi) |
| Tier C (kuesioner/survei attraction) | 9 (4 terbuka; total N terbuka 1.135) |
| Tier D (psikofisiologi/perilaku HRI tanpa attraction) | 49 (36 terbuka; ±1.586 partisipan dengan N tercatat) |
| Tier E (pembanding/kontekstual) | 15 — termasuk attraction antarmanusia dengan fisiologi |
| Tier X (tidak layak) | 17 |
| Dataset dengan attraction **terhadap robot** dan **fisiologi** dari partisipan yang sama | **0** |
| Dataset dengan attraction dan fisiologi berpasangan (target **manusia**) | DS203 (diinspeksi: 136 partisipan dengan EDA/BVP/HR), DS210 (142; terhalang bot protection), DS207 (48; hanya fitur turunan), DS211 (on request) |

## 2. Dataset yang lolos (Tier B–E) beserta karakteristik utama

| ID | Dataset | Tier | N independen | Attraction | Modalitas lain | Akses | Ukuran | Bukti |
|---|---|---|---|---|---|---|---|---|
| DS005 | Robot touch (NAO), PLOS ONE 2021 | B | 48 | Interpersonal Attraction Scale (sosial/fisik/tugas), tingkat item | SAM, PANAS, robot anxiety, NARS, kesepian; kepatuhan, menolong, tertawa | OPEN | 49 KB | SAMPLE_INSPECTED (48 × 202 kolom) |
| DS002 | Hot for Robots! (OSF htzny) | B | 321 | Item tunggal: kesediaan berhubungan seks / mencintai / berelasi dengan robot (pra/pasca) | arousal & valensi self-report, arousal seksual self-report | OPEN | 24 KB | SAMPLE_INSPECTED |
| DS006 | Gaze terhadap gynoid robot (Front. Psychol. 2019) | B (provisional) | 45–49 | Item tunggal *appealing* | eye tracking | OPEN tetapi diblokir dari Codespace | ? | DOCUMENTATION_READ |
| DS021 | Sex robots & personality (OSF x3pna) | C | 492 | Kesediaan seks/cinta/menikah dengan robot | kepribadian | OPEN | 0,25 MB | SAMPLE_INSPECTED |
| DS020 | RIRS bahasa Arab (OSF 9qnct) | C | 421 | RIRS 11 item (*intimacy receptivity*) | demografi | OPEN | 24 KB | SAMPLE_INSPECTED |
| DS003 | Technically in Love (OSF rv8xg) | C | 222 | 7 item minat seksual dengan robot | perbedaan individu | OPEN (CC-BY) | 4,3 MB | SAMPLE_INSPECTED |
| DS001 | AFFECT-HRI (Zenodo) | D | 146 | Tidak ada | EDA, BVP, IBI, suhu, ACC; SAM per adegan; trust, enjoyment | OPEN (CC-BY-4.0) | 0,50 GB | Audit penuh |
| DS203 | Five Minutes to Love (OSF 9dhfm) | E | 316 (136 dengan fisiologi) | Attraction per kencan (item tunggal), kedua pasangan | EDA 4 Hz, BVP 64 Hz, HR, IBI, ACC | OPEN (lisensi tidak dinyatakan) | 0,37 GB | Audit struktur penuh |
| DS210 | Blind dates (DataverseNL) | E | 142 | Attraction berulang | ECG, EDA 1000 Hz, gaze | OPEN (CC0), terblokir | 0,37 GB | DOCUMENTATION_READ |

Daftar lengkap ada di `data/catalog/DATASET_MASTER_REGISTRY.csv` / `.xlsx`.

## 3. Total partisipan, observasi, ukuran, dan tahun

- Partisipan (jumlah N tercatat, non-X, **per dataset — tidak boleh dijumlahkan sebagai satu sampel**): B 418; C 2.258; D 2.748; E 816.
- Observasi yang benar-benar diinspeksi:
  - DS001: 62.822.308 baris sensor + 1.845 baris label emosi.
  - DS203: 87.799.041 baris sensor; 857 kencan dengan rating attraction; 2.280 baris survei.
  - Jutaan sampel sensor ini berasal dari **146 dan 136 partisipan**, bukan jutaan partisipan.
- Ukuran: 43 dari 76 kandidat non-X mencantumkan ukuran; totalnya 182 GB, didominasi DS205 (56 GB EEG), DS108 (25 GB), DS130 (37 GB), DS113 (18 GB), dan DS014 (15,7 GB).
- Tahun terbit: 2016 (1, di luar jendela), 2017 (3), 2018 (4), 2019 (6), 2020 (6), 2021 (5), 2022 (8), 2023 (9), 2024 (14), 2025 (14), 2026 (23). Sebanyak 92/93 berada dalam 2017–2026.

## 4. Dukungan terhadap kandidat novelty (data saat ini)

| ID | Status sebelumnya (REF-02) | Kelayakan data | Dasar |
|---|---|---|---|
| N01 Multidimensional attraction modelling | PARTIALLY_SUPPORTED | **Lemah** — hanya DS005 (n=48, tanpa fisiologi) | Tidak ada robot-attraction multimodal berskala |
| N02 Subjective–physiological–behavioral discordance | PARTIALLY_SUPPORTED | **Tidak layak untuk fisiologi pada robot**; lemah untuk perilaku (DS005, DS006) | 0 dataset robot-attraction + fisiologi |
| N03 HRA-DI | REQUIRES_REDESIGN | Hanya pengembangan **metodologis** pada DS203 (attraction manusia) dan DS001 (afek robot) | `docs/HRA_DI_DATASET_FEASIBILITY.md` |
| N04 Heterogeneity | PARTIALLY_SUPPORTED | **Layak parsial** pada survei (n=222–492) | DS002, DS021, DS003, DS020 |
| N05 Attraction vs arousal | DATASET_DEPENDENT | Parsial di tingkat self-report (DS002: arousal seksual vs kesediaan; DS005: attraction vs PANAS/anxiety) | Tidak ada fisiologi |
| N06 Cross-study generalization | DATASET_DEPENDENT | Parsial — harmonisasi DS002/DS021/DS003 (kelompok penulis yang sama, item tumpang tindih) | Uji invariance diperlukan |

## 5. Mengapa NO-GO, bukan GO parsial atau CONDITIONAL GO

- Judul dan RQ3/RQ4 bertumpu pada respons **fisiologis** terhadap **robot** yang dipasangkan dengan attraction. Tidak satu pun dari 93 kandidat memenuhinya.
- Permintaan akses juga tidak menyelamatkan tujuan ini: kandidat on-request (DS009, DS211, DS212) adalah attraction antarmanusia. Kandidat robot yang tidak tersedia (DS010, DS012, DS025) tidak memuat fisiologi. DS008 (GSR, n=20) hanya mengukur preferensi.
- Ruang lingkup parsial memang ada (§9), tetapi mengubah tujuan utama dan kontribusi. Itu keputusan ilmiah Research Lead, bukan keputusan eksekutor.

## 6. Keterbatasan

1. Repositori yang memblokir akses dari Codespace:
   - Zenodo API (metadata lewat `web_fetch`; file tetap bisa diunduh).
   - Figshare (DS006, DS101, DS126).
   - DataverseNL (DS210, DS220).
   - Mendeley (DS209).
   - PMC (reCAPTCHA).
   - GESIS, openICPSR, Kaggle (butuh login).

   Tidak satu pun diakali. Akibatnya sebagian record hanya berstatus METADATA_ONLY (36) atau DOCUMENTATION_READ (41).
2. Validitas konstruk: banyak ukuran attraction berupa item tunggal (DS002, DS006, DS203). Hanya DS005 yang memakai skala tervalidasi (α 0,63–0,76).
3. Dataset robot-attraction yang ada umumnya memakai robot generik atau gambar statis, bukan interaksi langsung (kecuali DS005).
4. Ketidakkonsistenan yang tercatat:
   - DS005: kode kondisi 25/23 vs 24/24 di paper.
   - DS014: 58 ID vs 52 partisipan di README.
   - DS203: 137 folder vs 136 tertaut.
5. Lisensi tidak dinyatakan untuk DS203 dan beberapa node OSF.

## 7. Rekomendasi dataset terbaik

| Peran | Dataset |
|---|---|
| Attraction terhadap robot, multimodal non-fisiologis | **DS005** (IAS tervalidasi + emosi + perilaku) |
| Attraction seksual/romantis terhadap robot, N besar | **DS021** (492), **DS002** (321; dengan manipulasi arousal), **DS003** (222) |
| Uji metode HRA-DI dengan attraction yang benar-benar berpasangan dengan fisiologi | **DS203** (manusia–manusia) |
| Afek vs fisiologi pada HRI | **DS001** |

## 8. Penggunaan kuota

883.042.254 dari 5.000.000.000 byte (17,7%), 45 percobaan unduhan (44 berhasil dengan checksum cocok, 1 gagal 403). Data lokal setelah ekstraksi: 3,51 GB (di-*gitignore*). Disk bebas ±110 GB (> 20%).

## 9. Opsi yang perlu diputuskan Research Lead

| Opsi | Isi | Dampak pada judul/kontribusi | Data |
|---|---|---|---|
| O1 | Fokus pada attraction terhadap robot dari self-report + perilaku + faktor individu; fisiologi hanya sebagai keterbatasan atau arah riset lanjutan | Judul perlu diubah (menghapus "Physiological"); N02 menjadi self-report vs perilaku; N03 dibatasi | DS005, DS002, DS021, DS003, DS020 (+ DS006 bila terverifikasi) |
| O2 | O1 + pengembangan/validasi HRA-DI pada data attraction–fisiologi antarmanusia (DS203, DS210) dan afek–fisiologi HRI (DS001) sebagai studi metodologis | Klaim robot-attraction fisiologis tidak boleh dibuat; kontribusi menjadi metodologi lintas-domain | DS203, DS210 (unduh manual), DS001 |
| O3 | Pengumpulan data primer (attraction tervalidasi terhadap robot nyata + EDA/BVP + gaze) | Judul dan N02/N03 tetap utuh; perlu etik, perangkat, dan waktu | — |
| O4 | Kirim permintaan data (draf A–F) sambil menjalankan O1/O2 | Tidak menyelesaikan kebutuhan fisiologi robot | DS010, DS012, DS025, DS009, DS211, DS212 |

Catatan DATA-01B: penomoran opsi ini (O3 = data primer, O4 = permintaan data) kini juga dipakai di `docs/DATASET_ACQUISITION_PLAN.md`, yang sebelumnya keliru memberi label O3/O4 secara terbalik. Status terbaru: `reports/DATASET_RECOVERY_REPORT.md`.

Rekomendasi eksekutor (bukan keputusan): **O2 + O4** bila targetnya publikasi dari data sekunder, atau **O3** bila judul dan kontribusi fisiologis harus dipertahankan.
