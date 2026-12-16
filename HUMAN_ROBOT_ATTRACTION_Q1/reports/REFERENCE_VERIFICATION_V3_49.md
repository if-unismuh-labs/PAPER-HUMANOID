# LAPORAN VERIFIKASI REFERENSI — HUMAN_ROBOT_REFERENCES_V3_49.ris

Tanggal: 2026-12-16 (UTC) · Pelaksana: Claude Opus 5.5 · Diminta oleh: Muh Khaidir Nur
Sumber: `HUMAN_ROBOT_REFERENCES_V3_49.ris` (49 record, root repositori; file asli tidak diubah)

## 1. Ringkasan

| Aspek | Hasil |
|---|---|
| DOI terdaftar di Crossref | **49/49** |
| Ditemukan di OpenAlex | 49/49 |
| Judul cocok (similarity ≥ 0,90) | 49/49 (R35 hanya beda entitas HTML `&amp;`) |
| Penulis pertama cocok | 49/49 |
| Tahun cocok (cetak atau online) | 49/49 |
| Notice retraksi / withdrawal | **0** |
| Notice koreksi/erratum | 2 (R06 correction, R40 erratum) — sitasi wajib disertai notice |
| Metadata status | 26 VERIFIED · 23 VERIFIED_WITH_CORRECTIONS · 0 FAIL |
| Rentang 5 tahun (≥ 2022) | 46/49; di luar rentang: R28 (2019), R29 (2021), R44 (2021) |
| Indeksasi Scopus & kuartil | **Belum terverifikasi** — tidak ada akses Scopus/SJR dari Codespace |
| Keputusan | 43 INCLUDE · 6 OPTIONAL · 0 EXCLUDE |

Koreksi yang diterapkan pada RIS terverifikasi: melengkapi volume/issue/halaman yang kosong (21 record), memperbaiki daftar penulis R19 (Kühne **& Peter**, sebelumnya hanya satu penulis), menambah ISSN. Judul dipertahankan dari sumber.

Catatan R48: Crossref memberi nomor artikel `25152459251380452` (format eLocator SAGE), bukan rentang halaman.

## 2. Metode

1. `scripts/verify_references.py` — membaca RIS, mengambil metadata DOI dari **Crossref** (registrasi resmi) dan **OpenAlex** (sumber kedua + flag retraksi), membandingkan judul, penulis pertama, jumlah penulis, tahun, jurnal, volume, issue, halaman, serta mencari notice `updates:` (retraksi/koreksi) di Crossref. Respons di-cache di `references/.cache/` (di-*gitignore*).
2. `references/relevance_assessment_v3_49.csv` — penilaian relevansi manual per referensi berdasarkan judul dan abstrak (OpenAlex) terhadap outline STEP 01: kategori referensi (C1–C8), subbab, RQ, kandidat novelty, tier, jenis bukti, dan keterbatasan.
3. `scripts/build_reference_audit.py` — menggabungkan keduanya menjadi tabel audit dan RIS terkoreksi.

Tier: **CORE** = mendukung langsung klaim/metode inti outline · **SUPPORTING** = konteks/metode pendukung · **PERIPHERAL** = kecocokan lemah, bisa dibuang bila halaman terbatas.

Batasan: penilaian relevansi berbasis judul + abstrak, **belum full-text screening**. Abstrak R15, R18, R36, R40 tidak tersedia di OpenAlex (dinilai dari judul dan venue).

## 3. Keputusan per referensi

| ID | Tahun | Kategori | Subbab | RQ | Novelty | Tier | Keputusan |
|---|---|---|---|---|---|---|---|
| R01 | 2024 | C1 | 2.1, 2.2, 5.4 | RQ1, RQ3 | N02, N05 | CORE | INCLUDE |
| R02 | 2024 | C1 | 2.1 | RQ1 | N01 | SUPPORTING | INCLUDE |
| R03 | 2025 | C2 | 2.1, 3.3 | RQ1 | N01, N05 | CORE | INCLUDE |
| R04 | 2024 | C1 | 2.1, 3.3 | RQ1, RQ5 | N01, N04 | CORE | INCLUDE |
| R05 | 2026 | C1 | 2.1 | RQ1, RQ5 | N04 | SUPPORTING | INCLUDE |
| R06 | 2024 | C1 | 2.1 | RQ1, RQ5 | N04 | SUPPORTING | INCLUDE (+ correction) |
| R07 | 2024 | C1 | 2.1, 2.2 | RQ1 | N01 | CORE | INCLUDE |
| R08 | 2024 | C8 | 2.2, 3.2 | RQ1–RQ3 | N01, N02 | CORE | INCLUDE — **kandidat dataset utama** |
| R09 | 2026 | C3 | 2.2, 2.3 | RQ1, RQ3 | N02 | CORE | INCLUDE |
| R10 | 2023 | C3 | 2.2 | RQ1 | N01 | CORE | INCLUDE |
| R11 | 2026 | C3 | 2.2 | RQ1, RQ5 | N05 | SUPPORTING | INCLUDE |
| R12 | 2024 | C3 | 2.2 | RQ1 | — | PERIPHERAL | OPTIONAL |
| R13 | 2024 | C4 | 2.2 | RQ1 | — | PERIPHERAL | OPTIONAL |
| R14 | 2025 | C4 | 2.2 | RQ1 | N01 | SUPPORTING | INCLUDE |
| R15 | 2024 | C5 | 2.3 | RQ3, RQ4 | N02, N03 | CORE | INCLUDE |
| R16 | 2023 | C5 | 2.3 | RQ3 | N02 | CORE | INCLUDE |
| R17 | 2024 | C5 | 2.3 | RQ3, RQ5 | N02, N04 | CORE | INCLUDE |
| R18 | 2024 | C5 | 2.3 | RQ3 | N02 | CORE | INCLUDE |
| R19 | 2023 | C1 | 2.1, 3.3 | RQ1 | N05 | SUPPORTING | INCLUDE (penulis dikoreksi) |
| R20 | 2024 | C1 | 2.1, 3.3 | RQ1 | N05 | SUPPORTING | INCLUDE |
| R21 | 2025 | C2 | 3.3 | RQ1 | N05 | SUPPORTING | INCLUDE |
| R22 | 2024 | C1 | 2.1 | RQ1 | — | SUPPORTING | INCLUDE |
| R23 | 2022 | C1 | 2.1 | RQ1, RQ5 | N04 | SUPPORTING | INCLUDE |
| R24 | 2023 | C6 | 2.4, 3.8 | RQ6 | N06 | CORE | INCLUDE |
| R25 | 2024 | C6 | 3.5 | RQ2, RQ6 | — | SUPPORTING | INCLUDE |
| R26 | 2024 | C7 | 3.8, 4.8 | RQ4, RQ6 | N03 | SUPPORTING | INCLUDE |
| R27 | 2026 | C3 | 2.2 | RQ1 | — | SUPPORTING | INCLUDE |
| R28 | 2019 | C4 | 2.2 | RQ1, RQ3 | N01 | SUPPORTING | OPTIONAL (pra-2022) |
| R29 | 2021 | C1 | 2.1 | RQ1 | N04 | CORE | INCLUDE — pengecualian pra-2022 (meta-analisis Science Robotics) |
| R30 | 2025 | C1 | 2.1, 3.1 | RQ1 | N01 | CORE | INCLUDE |
| R31 | 2025 | C1 | 2.1 | RQ1, RQ5 | N04 | SUPPORTING | INCLUDE |
| R32 | 2024 | C4 | 2.2, 3.3 | RQ1, RQ3 | N05 | CORE | INCLUDE |
| R33 | 2025 | C1 | 2.1, 3.3 | RQ5, RQ6 | N06 | SUPPORTING | INCLUDE |
| R34 | 2024 | C6 | 3.5 | RQ2 | — | PERIPHERAL | OPTIONAL |
| R35 | 2024 | C6 | 2.4, 3.5 | RQ2 | N01 | CORE | INCLUDE |
| R36 | 2024 | C7 | 2.4, 3.7 | RQ5 | N04 | CORE | INCLUDE |
| R37 | 2022 | C7 | 3.7 | RQ5 | — | PERIPHERAL | OPTIONAL |
| R38 | 2024 | C7 | 3.7 | RQ5 | N04 | SUPPORTING | INCLUDE — prioritaskan cek indeksasi jurnal |
| R39 | 2025 | C8 | 5.4 | RQ3 | N02 | SUPPORTING | INCLUDE |
| R40 | 2024 | C1 | 2.1 | RQ5 | N04 | SUPPORTING | INCLUDE (+ erratum) |
| R41 | 2024 | C3 | 2.2, 2.3 | RQ3 | N02 | CORE | INCLUDE |
| R42 | 2024 | C5 | 2.3 | RQ3 | N02 | CORE | INCLUDE |
| R43 | 2023 | C4 | 2.2 | RQ1 | N01 | SUPPORTING | INCLUDE |
| R44 | 2021 | C4 | 2.2 | RQ1 | — | SUPPORTING | OPTIONAL (pra-2022) |
| R45 | 2023 | C5 | 3.3 | RQ6 | N06 | CORE | INCLUDE |
| R46 | 2024 | C5 | 3.3 | RQ4 | N03 | CORE | INCLUDE |
| R47 | 2024 | C5 | 2.3, 3.6 | RQ3, RQ4 | N02, N03 | CORE | INCLUDE |
| R48 | 2025 | C7 | 3.8, 4.8 | RQ4, RQ6 | N03 | CORE | INCLUDE |
| R49 | 2024 | C7 | 3.8, 4.8 | RQ4, RQ6 | N03 | SUPPORTING | INCLUDE |

Alasan relevansi dan keterbatasan per referensi: `references/relevance_assessment_v3_49.csv`.

## 4. Kesesuaian dengan rencana paper

### 4.1 Cakupan kategori (target dari outline, Outline Table 4)

| Kategori | Jumlah | Target | Status |
|---|---|---|---|
| C1 Human–robot attraction, liking, social interaction | 15 | 10–14 | Terpenuhi (sedikit berlebih) |
| C2 Instrumen pengukuran attraction | 2 | 5–8 | **Kurang 3** |
| C3 Pengukuran fisiologis di HRI/affective computing | 6 | 8–12 | **Kurang 2** |
| C4 Respons emosi & perilaku terhadap robot | 6 | 6–10 | Terpenuhi (batas bawah) |
| C5 Coherence, discordance, measurement error | 8 | 6–10 | Terpenuhi |
| C6 Multimodal ML & evaluasi subject-independent | 4 | 6–10 | **Kurang 2** |
| C7 XAI & metode statistik | 6 | 5–8 | Terpenuhi |
| C8 Dataset & etika data fisiologis | 2 | 4–8 | **Kurang 2** |
| **Total** | **49** | **50–80** | Kurang 1 dari batas bawah; minimal **+9** untuk menutup semua kategori |

### 4.2 Cakupan subbab outline

Kuat: 2.1 (16), 2.2 (15), 2.3 (8), 3.3 (9).
**Lemah/kosong:**
- **3.4 Physiological Signal Processing — 0 referensi.** Perlu rujukan toolbox/pedoman EDA, HRV, dan baseline correction (E02, E04).
- **3.6 Discordance Quantification — 1 referensi (R47).** Perlu rujukan metodologis difference score/residual score, jarak Mahalanobis, dan disattenuation (E10–E14). Ini area flagship N02/N03.
- 3.2 Data Sources — 1 (R08); 3.1 — 1; 2.4 — 3; 3.5 — 3.
- 5.2 Comparison with Previous Studies akan bergantung pada C1–C5 (sudah memadai).

### 4.3 Cakupan RQ dan novelty

RQ1 27 · RQ2 **4** · RQ3 13 · RQ4 6 · RQ5 12 · RQ6 7.
N01 11 · N02 11 · N03 6 · N04 10 · N05 7 · N06 **3**.
RQ2 (kontribusi inkremental modalitas) dan N06 (generalisasi lintas-studi) paling tipis.

### 4.4 Temuan substantif untuk perencanaan

1. **Literatur attraction romantis/seksual yang memakai pengukuran fisiologis sangat jarang.** Studi fisiologis (R08–R11, R41) mengukur trust, affiliation, affect, atau evaluasi — bukan attraction. Ini konsisten dengan research gap kandidat, tetapi juga **menegaskan risiko feasibility gate**: data berpasangan attraction + fisiologi mungkin tidak tersedia secara publik.
2. **R08 (AFFECT-HRI, Scientific Data)** adalah kandidat dataset publik terkuat di daftar ini; perlu diaudit apakah memuat ukuran attraction/liking self-report.
3. **R01 dan R11** mendukung argumen bahwa arousal memengaruhi self-report dan respons fisiologis — basis untuk N05 (attraction vs arousal).
4. **R15–R18, R41, R42, R47** memberi dasar teori dan metode untuk discordance (N02); belum ada rujukan yang mendefinisikan indeks discordance multivariat — konsisten dengan status HRA-DI sebagai kandidat, tetapi novelty belum terverifikasi (perlu pencarian sistematis, bukan hanya daftar ini).
5. **R34** (klaim superioritas tree-based dari PLOS ONE) lemah sebagai justifikasi pemilihan model; sebaiknya tidak dipakai sebagai argumen utama.

## 5. Item yang masih PENDING

| Item | Status | Kebutuhan |
|---|---|---|
| Scopus EID & indeksasi | Pending (49/49) | Akses Scopus (institusi) atau ekspor Scopus dari Research Lead |
| Kuartil (SJR/Scopus) | Pending (49/49) | Data SJR/Scopus CiteScore tahun terbaru |
| Full-text screening | Belum | Akses full text; dilakukan saat drafting Bab II |
| Konfirmasi retraksi via Retraction Watch | Belum (Crossref + OpenAlex: bersih) | Opsional; cek manual di Retraction Watch Database |

## 6. Rekomendasi pencarian tambahan (topik, bukan sitasi)

Tidak ada referensi yang ditambahkan atau dikarang. Topik pencarian yang disarankan untuk menutup gap (≥ 9 referensi):
- C2: instrumen interpersonal/physical/social attraction dan likeability yang diadaptasi untuk robot.
- C3 / 3.4: pedoman pemrosesan EDA dan HRV, toolbox open-source fisiologi, baseline correction.
- C6: evaluasi subject-independent / leave-one-subject-out pada affective computing fisiologis; fusi multimodal pada data fisiologis berukuran kecil.
- 3.6: reliabilitas difference/residual score, jarak Mahalanobis untuk outlier multivariat, koreksi atenuasi.
- C8: dataset publik HRI multimodal lainnya; etika dan privasi data fisiologis/affective computing.

## 7. File yang dihasilkan

| Path | Isi |
|---|---|
| `HUMAN_ROBOT_ATTRACTION_Q1/scripts/verify_references.py` | Verifikasi metadata Crossref + OpenAlex |
| `HUMAN_ROBOT_ATTRACTION_Q1/scripts/build_reference_audit.py` | Gabung audit + RIS terkoreksi + ringkasan cakupan |
| `HUMAN_ROBOT_ATTRACTION_Q1/references/relevance_assessment_v3_49.csv` | Penilaian relevansi manual |
| `HUMAN_ROBOT_ATTRACTION_Q1/references/verification/metadata_check.csv` / `.json` | Hasil perbandingan metadata per field |
| `HUMAN_ROBOT_ATTRACTION_Q1/references/verification/REFERENCE_AUDIT_VERIFIED.csv` | Tabel audit final (metadata + relevansi + keputusan) |
| `HUMAN_ROBOT_ATTRACTION_Q1/references/verification/REFERENCES_VERIFIED.ris` | RIS terkoreksi (49 record; impor ke Zotero/Mendeley/EndNote) |
| `HUMAN_ROBOT_ATTRACTION_Q1/references/verification/coverage_summary.json` | Ringkasan cakupan kategori/subbab/RQ/novelty |

Reproduksi:
```bash
cd HUMAN_ROBOT_ATTRACTION_Q1
python scripts/verify_references.py ../HUMAN_ROBOT_REFERENCES_V3_49.ris
python scripts/build_reference_audit.py ../HUMAN_ROBOT_REFERENCES_V3_49.ris --relevance references/relevance_assessment_v3_49.csv
```
