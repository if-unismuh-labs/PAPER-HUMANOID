# LAPORAN FINAL VERIFIKASI REFERENSI — REF-02

Proyek: HUMAN_ROBOT_ATTRACTION_Q1 · Tanggal: 2026-12-16 (UTC) · Eksekutor: Claude Opus 5.5
Otorisasi: REF-02 (refinement dan verifikasi referensi saja).
**Keputusan akhir: CONDITIONAL_PASS** (lihat §20).

## 1. Ringkasan eksekutif

Bibliografi aktif dikunci pada **50 entri** (maksimum). Ke-50 DOI terverifikasi di Crossref dan OpenAlex; tidak ada retraksi; dua notice koreksi sudah diinvestigasi dan tidak memerlukan slot tersendiri. Seluruh 50 jurnal tercakup dalam **Scopus Source List resmi (Nov 2026) pada tahun terbitnya** (journal-level). Indeksasi artikel (EID) dan kuartil **belum dapat diverifikasi** tanpa akses Scopus/SJR. Celah kritis di Subbab 3.4 (0 → 2 referensi) dan 3.6 (1 → 5) sudah tertutup.

Temuan ilmiah yang paling berdampak:
- **AFFECT-HRI (R08) tidak memuat ukuran attraction atau liking** (audit full text). Status: kandidat dataset untuk afek/konstruk pesaing saja.
- Prior work yang sudah mendahului N02 (Szczuka & Krämer 2017) dan N03 (Crawford & Garthwaite 2007) ditemukan dan dimasukkan.
- Tidak ada kandidat novelty yang berstatus SUPPORTED_CANDIDATE. N03 (HRA-DI) berstatus **REQUIRES_REDESIGN**.

## 2. Jumlah referensi

| Tahap | Jumlah |
|---|---|
| Baseline (REFERENCES_VERIFIED.ris, V3_49) | 49 |
| Eksklusi wajib (§5) | −4 (R12, R13, R34, R37) |
| Penukaran diskresioner untuk relevansi | −6 / +6 |
| Penambahan prioritas A–D | +5 |
| **Bibliografi aktif final** | **50** (39 dari V3_49 + 11 baru) |
| Entri notice koreksi terpisah | 0 (tidak diperlukan, §5) |

## 3. Publikasi yang dikeluarkan (arsip: `references/audit/REFERENCE_EXCLUSION_REGISTRY.csv`)

| ID | Dasar | Alasan singkat |
|---|---|---|
| R12 | Wajib | Pemodelan neuroendokrin sisi robot; tidak ada pengukuran fisiologis manusia |
| R13 | Wajib | Konteks prostetik; tidak relevan langsung dengan attraction–discordance |
| R34 | Wajib | Benchmark generik algoritme tree-based |
| R37 | Wajib | Metode eksplanasi untuk model berantai; tidak dipakai |
| R29 | Diskresioner | Digantikan meta-analisis lanjutan yang lebih baru dari kelompok yang sama (N-R29, 2023) yang memisahkan luaran subjektif dan objektif |
| R22 | Diskresioner | Review robot layanan; slot dipakai untuk validitas konstruk likeability (N-K1) |
| R27 | Diskresioner | Review oksitosin naratif; bukti empiris tetap ada di R10; slot untuk prior work terdekat N02 (N-P1) |
| R49 | Diskresioner | Review ketidakpastian umum; sudah tercakup R48 dan R26; slot untuk N-P2 |
| R23 | Diskresioner | Meta-analisis personality–acceptance; acceptance tetap tercakup R20 dan R02; slot untuk N-P3 |
| R31 | Diskresioner | Eksperimen intimacy n=64; disclosure–liking tetap ada di R07; slot untuk N-P4 |

Keenam penukaran diskresioner adalah keputusan eksekutor yang **ditandai untuk review ChatGPT**. Kondisi pengembalian (reinstatement) dicatat di registry. Semua metadata asli tetap disimpan; file 49 referensi asli tidak dihapus.

## 4. Publikasi baru (semua terverifikasi Crossref + OpenAlex)

| ID | DOI | Tahun | Jurnal | Peran |
|---|---|---|---|---|
| N-A1 | 10.1111/psyp.14604 | 2024 | Psychophysiology | A — pedoman SPR untuk HR/HRV (3.4) |
| N-A2 | 10.1088/1361-6579/ac5007 | 2022 | Physiological Measurement | A — metodologi EDA: pemrosesan, kualitas sinyal (3.4) |
| N-B1 | 10.1111/psyp.14262 | 2023 | Psychophysiology | B — koherensi/divergensi multivariat berbasis kovarians (3.6) |
| N-C1 | 10.1111/psyp.13762 | 2021 | Psychophysiology | C — reliabilitas difference score dan residualized score (3.3, 3.6) |
| N-D1 | 10.1016/j.ijmedinf.2023.105026 | 2023 | Int. J. Medical Informatics | D — generalisasi ML fisiologis, validasi subject-independent (3.5, 3.8) |
| N-R29 | 10.1145/3555812 | 2023 | ACM Trans. Human-Robot Interaction | Pengganti R29; perbedaan efek pada luaran subjektif vs objektif |
| N-K1 | 10.1027/2151-2604/a000486 | 2022 | Zeitschrift für Psychologie | C2 — meta-analisis Godspeed likeability |
| N-P1 | 10.3390/mti1010003 | 2017 | Multimodal Technologies and Interaction | Prior work terdekat N02 (eksplisit vs implisit atraktivitas sex robot) |
| N-P2 | 10.1007/s10508-009-9556-9 | 2010 | Archives of Sexual Behavior | Fondasi konkordansi subjektif–fisiologis |
| N-P3 | 10.1080/02643290701290146 | 2007 | Cognitive Neuropsychology | Preseden metodologis terdekat HRA-DI (interval Bayesian diskrepansi individu) |
| N-P4 | 10.1037/bul0000128 | 2018 | Psychological Bulletin | Bukti kontra utama untuk N05 |

Pool kandidat: 69 entri (34 dari pencarian A–E, 6 dari pencarian padanan terbaru, sisanya prior work dari pencarian novelty). Search log mencatat 188 query (`references/audit/REFERENCE_SEARCH_LOG.csv`).

## 5. Temuan koreksi dan erratum (`references/audit/CORRECTION_ERRATUM_REPORT.md`)

- **R06** — corrigendum 10.1177/02654075241246043 (tipe `correction`, dari publisher). Isinya menambahkan acknowledgement dan author's note (riset berasal dari tesis master). Tidak memengaruhi data, hasil, atau kesimpulan. **Tidak perlu entri terpisah.**
- **R40** — corrigendum 10.1016/j.techfore.2024.123804 (tipe `erratum`). Bagian yang terbaca mengoreksi wording item dehumanization di Studi 2 ("desire" menggantikan "intent"); ada koreksi lain yang tidak terbaca. Manuskrip hanya memakai R40 untuk peran social connectedness, jadi **tidak perlu entri terpisah**. Syarat: jika ukuran atau hasil Studi 2 dibahas, corrigendum wajib dibaca penuh dan dikutip.
- Teks notice hanya terbaca **sebagian** (lewat snippet indeks pencarian), karena halaman publisher mengembalikan HTTP 403.

## 6. Statistik verifikasi metadata (diulang untuk 50 entri final)

| Pemeriksaan | Hasil |
|---|---|
| DOI ditemukan di Crossref | 50/50 |
| Sumber independen (OpenAlex): judul, tahun, penulis pertama | 50/50 ditemukan; 1 selisih tahun (R18: OpenAlex 2023, Crossref issue 2024-01; dipakai tahun issue) |
| Status | 47 VERIFIED · 3 VERIFIED_WITH_CORRECTIONS (R06, R40: ada notice; R18: selisih tahun) · 0 FAIL |
| Daftar penulis lengkap dan berurutan | Diambil dari Crossref (versi of record); diakritik dipertahankan |
| Judul dinormalisasi ke Crossref | 8 record (tanda hubung/en dash; subtitle Mara et al. dilengkapi dari field `subtitle` Crossref) |
| DOI unik setelah normalisasi | 50/50 |

## 7. Verifikasi Scopus tingkat artikel

**0/50 terverifikasi — semua PENDING.** EID Scopus membutuhkan akses Scopus (institusi/API key). Crossref, OpenAlex, dan coverage jurnal **tidak** dipakai sebagai pengganti bukti indeksasi artikel.

## 8. Cakupan Scopus tingkat jurnal

Sumber: Scopus Source List resmi Elsevier (`ext_list_Nov_2026.xlsx`, unduhan publik, sha256 `93a7d14b…e712`). Dicocokkan lewat ISSN/eISSN dari Crossref.
- **50/50 jurnal terdaftar, berstatus Active, dan tahun terbit artikel berada dalam rentang coverage** (`JOURNAL_COVERED_IN_PUB_YEAR`).
- Tidak ada yang muncul di sheet *Discontinued Titles*.
- Source ID, rentang coverage, dan tanggal verifikasi ada di `references/audit/SCOPUS_VERIFICATION_MATRIX.csv`.

## 9. Verifikasi kuartil

**0/50 — PENDING.**
- SJR: scimagojr.com memblokir akses otomatis (HTTP 403, Cloudflare) dan tidak saya akali.
- CiteScore: membutuhkan Scopus.
- Tidak ada nilai kuartil yang dicantumkan atau diperkirakan.

## 10. Integritas publikasi (`references/audit/PUBLICATION_INTEGRITY_MATRIX.csv`)

| Status | Jumlah |
|---|---|
| RETRACTED / WITHDRAWN / EXPRESSION_OF_CONCERN | 0 |
| CORRECTED | 1 (R06) |
| ERRATUM | 1 (R40) |
| NO_NOTICE_FOUND | 48 |

Sumber yang dicek: relasi update Crossref dan flag `is_retracted` OpenAlex. Yang **tidak** dicek: situs publisher (diblokir), widget Crossmark, dan antarmuka Retraction Watch. NO_NOTICE_FOUND **bukan** jaminan bebas masalah integritas.

## 11. Screening full text

| Level bukti | Jumlah |
|---|---|
| FULL_TEXT (salinan OA legal: Europe PMC / publisher OA / repositori) | 24 |
| ABSTRACT_ONLY | 23 |
| METADATA_ONLY (tanpa abstrak di Crossref/OpenAlex/Europe PMC) | 3 (R18, R36, R40) |

Dari daftar prioritas §13, yang sudah full text: R08, R28, R44, R45, R46, dan 9 dari 11 referensi baru. R01, R03, R04, R09, R15–R18, R29 (digantikan), R32, R41, R42, R47, R48 hanya bisa dibaca sebatas abstrak atau metadata, karena publisher memblokir akses otomatis (403/bot challenge; tidak saya akali).
Sejumlah teks full text adalah versi *submitted/accepted/preprint* (dicatat per entri). R19 adalah terjemahan bahasa Spanyol dari artikel aslinya.
Full text disimpan lokal di `references/.fulltext/` (di-gitignore) dan **tidak di-commit**.

## 12. Cakupan sebelum vs sesudah

| Kategori | V3_49 (sebelum) | Final | Target REF-02 |
|---|---|---|---|
| C1 Attraction & interaksi sosial | 15 | 13 | 12 |
| C2 Instrumen & validitas konstruk | 2 | 4 | 4 |
| C3 Pengukuran & pemrosesan fisiologis | 6 | 7 | 8 |
| C4 Respons emosi & perilaku | 6 | 4 | 5 |
| C5 Discordance, reliabilitas, measurement error | 8 | 12 | 9 |
| C6 Multimodal ML & subject-independent | 4 | 4 | 5 |
| C7 XAI, statistik, ketidakpastian | 6 | 4 | 5 |
| C8 Dataset & etika | 2 | 2 | 2 |
| **Total** | **49** | **50** | **50** |

Catatan: kategori di atas adalah kategori utama (satu per referensi); satu referensi bisa mendukung banyak subbab. Kategori C2 dan C3 di tabel V3_49 memakai definisi lama.
Rentang tahun: 43/50 (86%) terbit 2022–2026. Tujuh yang lebih lama dipertahankan dengan justifikasi: R28 dan R44 (konstruk unik), N-C1 (metode langsung), N-P1–N-P4 (prior work terdekat atau bukti kontra).

Cakupan subbab final: 2.1=16 · 2.2=15 · 2.3=12 · 2.4=4 · 3.1=1 · 3.2=2 · 3.3=12 · **3.4=2** · 3.5=3 · **3.6=5** · 3.7=3 · 3.8=4. Tidak ada subbab kunci yang kosong.

## 13. Perbaikan Subbab 3.4 dan 3.6

- **3.4** (sebelumnya 0): N-A1 (pedoman HR/HRV dari SPR: perekaman, derivasi, artefak, pelaporan) dan N-A2 (EDA: pemrosesan, dekomposisi, kualitas sinyal wearable).
  Sisa celah: belum ada toolkit pemrosesan sinyal *peer-reviewed* yang dikutip (misalnya toolbox open-source); bisa ditambahkan hanya dengan menukar entri lain.
- **3.6** (sebelumnya 1, R47): N-B1, N-C1, N-P2, N-P3, dan R47. Kelimanya mencakup koherensi multivariat, reliabilitas difference/residual score, konkordansi subjektif–fisiologis, interval Bayesian diskrepansi individu, dan model agreement.

## 14. Penilaian ulang enam kandidat novelty (`docs/NOVELTY_REASSESSMENT_MATRIX.md`)

| ID | Status | Inti alasan |
|---|---|---|
| N01 | PARTIALLY_SUPPORTED | Pemodelan multimodal preferensi robot sudah ada; yang tersisa: attraction tervalidasi + evaluasi subject-independent |
| N02 | PARTIALLY_SUPPORTED | Disosiasi eksplisit–implisit atraktivitas sex robot sudah terdokumentasi (N-P1); celah sempit: kanal fisiologis + perilaku di HRI |
| N03 | **REQUIRES_REDESIGN** | Semua komponen HRA-DI sudah punya preseden; novelty hanya mungkin pada integrasi + validasi |
| N04 | PARTIALLY_SUPPORTED | SHAP/EBM standar; kontribusi bersifat aplikatif |
| N05 | DATASET_DEPENDENT | Butuh ukuran konstruk pesaing; meta-analisis N-P4 memprediksi spesifisitas lemah |
| N06 | DATASET_DEPENDENT | Butuh ≥ 2 studi dengan ukuran attraction yang sepadan |

Prior work terdekat yang masih berstatus *reserve* karena batas 50 (terutama 10.3390/informatics7030028 untuk N01) wajib dikutip bila kandidat tersebut dipertahankan.

## 15. Implikasi untuk kelayakan HRA-DI (`docs/HRA_DI_METHODOLOGICAL_REQUIREMENTS.md`)

- Belum ada rumus final, dan memang tidak dirumuskan pada tugas ini.
- Dokumen persyaratan berisi:
  - 10 persyaratan desain (R1–R10): reference out-of-fold, komponen arah dan magnitudo, reliabilitas, kovarians, interval tingkat partisipan, alignment temporal, kontrol konstruk pesaing, unit partisipan, larangan klaim "hidden attraction").
  - 7 uji validasi (V1–V7) dengan baseline wajib: Crawford–Garthwaite, Mahalanobis abnormality, residual/latent difference.
  - Aturan keputusan untuk mempertahankan atau menggugurkan HRA-DI.
- Karena R08 tidak berisi attraction, **HRA-DI pada attraction belum punya dataset terkonfirmasi**. Isu kelayakan judul dan metodologi tetap terbuka untuk tahap akuisisi dataset.

## 16. Keterbatasan ilmiah dan akses yang belum terselesaikan

1. EID Scopus tingkat artikel: 0/50 (butuh akses Scopus).
2. Kuartil SJR dan CiteScore: 0/50 (SCImago diblokir; CiteScore butuh Scopus).
3. Full text: 26/50 belum terbaca penuh (23 abstrak, 3 metadata).
4. Teks notice koreksi R06/R40 hanya terbaca sebagian.
5. Crossmark dan Retraction Watch tidak dicek langsung.
6. Tidak ada dataset publik terkonfirmasi yang memasangkan self-report attraction dengan fisiologi (R08 tidak memenuhi).
7. Enam penukaran diskresioner menunggu review ChatGPT.
8. Uji impor di Zotero/Mendeley/EndNote **tidak dilakukan** (aplikasi tidak tersedia). Yang dilakukan: parsing dengan `rispy` dan `bibtexparser`.
9. Kategori C3, C4, C6, dan C7 masing-masing kurang 1 dari target fleksibel; C5 lebih 3.

## 17. Hasil validasi aktual

- `scripts/build_final_bibliography.py`: **22/22 pemeriksaan lulus** (`references/audit/FINAL_VALIDATION.json`). Mencakup:
  - ≤ 50 entri, jumlah TY = ER.
  - Jumlah konsisten di RIS, BibTeX, CSV, crosswalk, JSON, dan config.
  - DOI unik; 4 eksklusi wajib tidak ada di RIS dan tercatat di registry.
  - 0 FAIL metadata; 0 retraksi; semua field inti terisi; UTF-8 dan diakritik utuh.
  - ≥ 80% referensi terbit 2022–2026.
  - 3.4 dan 3.6 masing-masing punya ≥ 2 referensi; tidak ada subbab kunci yang kosong.
  - Setiap entri punya relevansi; referensi baru tercatat di pool; setiap entri punya level bukti screening.
  - Tidak ada klaim EID; baseline 49 entri dan file RIS asli tetap ada.
- Parser pihak ketiga: `rispy` membaca 50 entri JOUR (0 tanpa DOI, 0 tanpa penulis); `bibtexparser` membaca 50 entri dengan 50 kunci dan 50 DOI unik.
- Outline: dibangun ulang dengan target referensi baru (maks. 50); `validate_outline.py` **61/61 lulus**; render 15 halaman.

## 18. File output

| Path (relatif `HUMAN_ROBOT_ATTRACTION_Q1/`) | Isi |
|---|---|
| `references/final/HUMAN_ROBOT_REFERENCES_FINAL.ris` | Bibliografi final, 50 entri |
| `references/final/REFERENCE_MASTER_FINAL.csv` | Master metadata + status + relevansi |
| `references/final/REFERENCE_MASTER_FINAL.bib` | BibTeX |
| `references/final/REFERENCE_ID_CROSSWALK.csv` | ID stabil ↔ DOI ↔ kunci BibTeX (nomor IEEE ditetapkan saat drafting) |
| `references/final/SELECTION_CONFIG.csv` | Konfigurasi seleksi (input build) |
| `references/audit/REFERENCE_EXCLUSION_REGISTRY.csv` | 10 eksklusi dengan metadata asli |
| `references/audit/REPLACEMENT_CANDIDATE_POOL.csv` | 69 kandidat |
| `references/audit/REFERENCE_SEARCH_LOG.csv` | 188 query |
| `references/audit/SCOPUS_VERIFICATION_MATRIX.csv` | Coverage jurnal; EID/kuartil PENDING |
| `references/audit/PUBLICATION_INTEGRITY_MATRIX.csv` | Status integritas |
| `references/audit/FULLTEXT_SCREENING_MATRIX.csv` | Screening 50 entri |
| `references/audit/CONSTRUCT_EVIDENCE_MATRIX.csv` | 16 konstruk × 50 entri |
| `references/audit/CORRECTION_ERRATUM_REPORT.md` | Investigasi notice |
| `references/audit/REFERENCE_COVERAGE_FINAL.json` | Cakupan kategori/subbab/RQ/novelty |
| `references/audit/FINAL_VALIDATION.json` | Hasil 22 pemeriksaan |
| `references/audit/screening/*.json`, `references/audit/novelty_evidence.json`, `references/audit/metadata_recheck_final.json` | Data mentah (parafrase) |
| `docs/NOVELTY_REASSESSMENT_MATRIX.md` | Penilaian ulang N01–N06 |
| `docs/HRA_DI_METHODOLOGICAL_REQUIREMENTS.md` | Persyaratan HRA-DI |
| `reports/REFERENCE_FINAL_VERIFICATION_REPORT.md` | Laporan ini |
| `scripts/verify_references.py` (diperbarui), `fetch_open_fulltext.py`, `verify_scopus_coverage.py`, `build_screening_matrices.py`, `build_final_bibliography.py` | Script yang dapat direproduksi |

Reproduksi:
```bash
cd HUMAN_ROBOT_ATTRACTION_Q1
python scripts/fetch_open_fulltext.py --ris references/final/HUMAN_ROBOT_REFERENCES_FINAL.ris   # opsional, lokal
python scripts/build_final_bibliography.py          # membangun RIS/BIB/CSV + validasi
python scripts/verify_scopus_coverage.py references/final/HUMAN_ROBOT_REFERENCES_FINAL.ris
python scripts/build_screening_matrices.py
python scripts/build_final_bibliography.py          # rebuild setelah matriks Scopus/screening diperbarui
```

## 19. Git

- Repositori berstatus **PUBLIC**.
- Yang di-commit: metadata referensi, matriks audit, ringkasan screening hasil parafrase, dokumen, dan script.
- Yang **tidak** di-commit: PDF/teks full text (`references/.fulltext/`), cache API dan file Scopus Source List (`references/.cache/`), serta abstrak pihak ketiga (`references/verification/abstracts.json`).
- Push mengikuti aturan tetap Research Lead (setiap perubahan langsung di-commit dan di-push). Catatan risiko: dokumen novelty dan persyaratan HRA-DI kini terbuka untuk publik. Pertimbangkan menjadikan repositori private bila ada kekhawatiran soal kekayaan intelektual; visibilitas tidak saya ubah.

## 20. Keputusan

**CONDITIONAL_PASS** — bibliografi layak untuk drafting awal Bab I–III. Syarat yang belum terpenuhi dan dampaknya:

| Syarat | Dampak |
|---|---|
| EID Scopus tingkat artikel (0/50) | Klaim "semua Scopus-indexed" belum boleh dibuat; risiko rendah karena 50/50 jurnal tercakup pada tahun terbit |
| Kuartil SJR/CiteScore (0/50) | Tidak bisa menyatakan proporsi Q1/Q2 |
| Full text 26/50 belum terbaca | Klaim rinci dari artikel tersebut harus dicek full text sebelum dikutip |
| Teks notice R06/R40 sebagian | Wajib dibaca penuh sebelum membahas detail R40 Studi 2 |
| Penukaran diskresioner (6) | Menunggu persetujuan ChatGPT/Research Lead |
| Dataset berpasangan attraction + fisiologi belum ada | Memengaruhi N01–N03, dan berpotensi isu kelayakan judul |


---

## Addendum REF-03 (2026-12-17) — Pembaruan untuk sitasi sumber dataset

Pemicu: pada tahap DATA-01B/01C ditemukan dataset terbuka yang sudah diverifikasi dari file, tetapi paper sumbernya belum ada di bibliografi. Research Lead memilih "perbarui sekarang" dengan batas tetap ≤ 50.

| Masuk (asal REF-03) | Dataset | Bukti | Keluar (SUPPORTING) |
|---|---|---|---|
| N-D301 Diekhof et al. 2025, *Sci. Rep.* (10.1038/s41598-025-15579-4) | DS301 | FULL_TEXT + file data | R40 (erratum; C1 berlebih) |
| N-D401 Jin et al. 2026, *Humanit. Soc. Sci. Commun.* (10.1057/s41599-026-06613-5) | DS401 | ABSTRACT_ONLY + file data | R33 |
| N-D303 Welsch et al. 2020, *PLOS ONE* (10.1371/journal.pone.0231539) | DS303 | FULL_TEXT + file data | R20 |
| N-D300 Szczuka 2022, *Front. Psychol.* (10.3389/fpsyg.2022.719008) | DS300 | FULL_TEXT + file data | R14 |
| N-D550 Fromberger et al. 2015, *PLOS ONE* (10.1371/journal.pone.0127156) | DS550 | FULL_TEXT + file data | R43 |
| N-D217 Mathur & Reichling 2016, *Cognition* (10.1016/j.cognition.2015.09.008) | DS217 | ABSTRACT_ONLY + file data | R05 |

Yang tidak dimasukkan:
- **DS203** *Five Minutes to Love*: hanya ada sebagai preprint Authorea (10.22541/au.177089775.50810095/v1), tidak peer-reviewed. Disitasi lewat Data Availability bila dipakai.
- **Reuten 2018** (DS500) dan **Oh & Ju 2020** (DS302): datanya belum diperoleh. Keduanya masuk cadangan prioritas bila data tiba; masing-masing harus menggantikan satu entri SUPPORTING.

Hasil setelah REF-03 (diverifikasi ulang):
- **50 entri**; 22/22 pemeriksaan lulus; parser `rispy` dan `bibtexparser` tetap konsisten.
- Metadata: 46 VERIFIED, 4 VERIFIED_WITH_CORRECTIONS (R06 dan N-D303 karena ada notice; R18 dan N-D217 karena selisih tahun di OpenAlex, tahun issue Crossref yang dipakai); 0 FAIL.
- Integritas: 0 retraksi; CORRECTED 2 (R06 corrigendum administratif; N-D303 republikasi Fig. 3 + SI, lihat `CORRECTION_ERRATUM_REPORT.md`).
- Scopus tingkat jurnal: 50/50 tercakup pada tahun terbit. EID artikel dan kuartil tetap PENDING.
- Screening: 26 FULL_TEXT, 22 ABSTRACT_ONLY, 2 METADATA_ONLY.
- Rentang tahun: 40/50 (80%) terbit 2022–2026, tepat di ambang minimum. Menambah referensi pra-2022 lagi akan melanggar ambang ini.
- Kategori: C1 11 · C2 4 · C3 8 · C4 4 · C5 12 · C6 4 · C7 4 · C8 3.

Status keputusan tetap **CONDITIONAL_PASS**. Syarat yang terbuka sama seperti §20, ditambah dua penukaran yang menunggu data (Reuten, Oh & Ju).
