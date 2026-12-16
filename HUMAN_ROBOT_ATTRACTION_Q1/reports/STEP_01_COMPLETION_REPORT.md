# LAPORAN PENYELESAIAN STEP 01 — PENGEMBANGAN OUTLINE PAPER

Proyek: **HUMAN_ROBOT_ATTRACTION_Q1**
Judul kerja: *Decoding the Physiological, Emotional, and Behavioral Foundations of Human Attraction to Robots through Explainable Machine Learning*
Eksekutor teknis: Claude Opus 5.5 · Tanggal: 2026-12-16 (UTC)
Status: **STEP 01 selesai — menunggu review ilmiah (ChatGPT) dan persetujuan (Muh Khaidir Nur).**

---

## 1. Inspeksi workspace dan sumber daya

| Item | Hasil |
|---|---|
| Repositori | `if-unismuh-labs/PAPER-HUMANOID`, branch `main`, 1 commit awal; hanya berisi `README.md` (tidak diubah) |
| CPU / RAM / Disk | 16 vCPU · 62 GiB RAM · ±109 GB disk kosong |
| GPU | Tidak terdeteksi (`nvidia-smi` tidak ada) |
| Python | 3.14.2 |
| Paket dipasang (pip) | `python-docx 1.1.2`, `lxml`, `matplotlib` |
| Paket dipasang (apt) | LibreOffice Writer 24.2.7, `poppler-utils`, `fonts-liberation` |
| Font | Times New Roman **tidak tersedia**; instalasi `ttf-mscorefonts-installer` gagal karena EULA tidak saya setujui atas nama Anda. Render memakai Liberation Serif (metrik-kompatibel). DOCX tetap menetapkan Times New Roman. |

## 2. File yang dibuat (semua path relatif terhadap root repositori)

Tidak ada file pengguna yang dihapus atau ditimpa.

| # | Path | Keterangan |
|---|---|---|
| 1 | `HUMAN_ROBOT_ATTRACTION_Q1/AGENTS.md` | Aturan operasional agen, governance, integritas ilmiah |
| 2 | `HUMAN_ROBOT_ATTRACTION_Q1/README.md` | Ringkasan proyek & perintah reproduksi |
| 3 | `HUMAN_ROBOT_ATTRACTION_Q1/MASTER_RESEARCH_PLAN.md` | RQ, novelty, page budget, feasibility gate, roadmap |
| 4 | `HUMAN_ROBOT_ATTRACTION_Q1/RESEARCH_PROTOCOL.md` | Konstruk, eligibility, safeguard leakage, etika |
| 5 | `HUMAN_ROBOT_ATTRACTION_Q1/PROGRESS.md` | Log tahap |
| 6 | `HUMAN_ROBOT_ATTRACTION_Q1/manuscripts/01_PAPER_OUTLINE.docx` | **Deliverable utama** |
| 6a | `HUMAN_ROBOT_ATTRACTION_Q1/manuscripts/01_PAPER_OUTLINE.pdf` | Render LibreOffice |
| 7 | `HUMAN_ROBOT_ATTRACTION_Q1/docs/NOVELTY_CANDIDATE_MATRIX.md` | N01–N06 + kriteria verifikasi |
| 8 | `HUMAN_ROBOT_ATTRACTION_Q1/docs/RESEARCH_QUESTION_MAPPING.md` | RQ → metodologi → bukti → hasil |
| 9 | `HUMAN_ROBOT_ATTRACTION_Q1/docs/EQUATION_REGISTRY.md` | 23 persamaan terencana (E01–E23) |
| 10 | `HUMAN_ROBOT_ATTRACTION_Q1/docs/FIGURE_TABLE_REGISTRY.md` | F01–F14, T01–T14 |
| 11 | `HUMAN_ROBOT_ATTRACTION_Q1/docs/EXPERIMENT_PLAN.md` | Eksperimen X01–X14, kontrol leakage, metrik |
| 12 | `HUMAN_ROBOT_ATTRACTION_Q1/scripts/build_outline.py` | Generator DOCX + diagram konseptual (reproducible) |
| 13 | `HUMAN_ROBOT_ATTRACTION_Q1/scripts/validate_outline.py` | 61 pemeriksaan QC + render PDF/PNG |
| 14 | `HUMAN_ROBOT_ATTRACTION_Q1/reports/STEP_01_COMPLETION_REPORT.md` | Laporan ini |
| + | `HUMAN_ROBOT_ATTRACTION_Q1/.gitignore`, `requirements.txt` | Pengecualian data/kredensial/model; dependensi |
| + | `HUMAN_ROBOT_ATTRACTION_Q1/figures/conceptual/F01_workflow.png`, `F02_framework.png` | Diagram konseptual (tanpa data) |
| + | `HUMAN_ROBOT_ATTRACTION_Q1/reports/STEP_01_VALIDATION.json`, `logs/validate_step01.txt` | Hasil validasi |
| + | `.gitkeep` di `references/`, `data/{raw,interim,processed}/`, `configs/`, `experiments/`, `models/`, `checkpoints/`, `results/`, `tables/`, `logs/` | Mempertahankan struktur |

Render PNG per halaman disimpan di `HUMAN_ROBOT_ATTRACTION_Q1/reports/render/` (di-*gitignore*).

Perintah reproduksi:
```bash
cd HUMAN_ROBOT_ATTRACTION_Q1
pip install -r requirements.txt
python scripts/build_outline.py
python scripts/validate_outline.py        # opsi: --no-render, --docx PATH
```

## 3. Karakteristik dokumen outline

| Item | Nilai |
|---|---|
| Jumlah halaman (render LibreOffice, A4) | **15 halaman** (outline; bukan target naskah 38 hlm) |
| Jumlah kata | ±3.450 |
| Heading level 1 | 13 (Author Information, Abstract, Keywords, I–VI, Declarations, Data Availability, Code Availability, References) |
| Bab utama | 6 (I–VI) |
| Subbab | **25** (II: 4 · III: 8 · IV: 8 · V: 5) — tepat batas maksimum |
| Introduction / Conclusion | Tanpa subbab ✔ |
| Persamaan OMML editable | 10 (E02, E03, E06, E08, E09, E14, E17, E18, E20, E23 — semuanya formulasi mapan/adaptasi) |
| Gambar tertanam | 2 diagram konseptual (F01, F02); hasil F03–F14 hanya terdaftar sebagai *pending* |
| Tabel outline | 4 (page budget, RQ, matriks novelty kandidat, kategori referensi) |
| Setiap subbab memuat 7 field | Purpose, planned content, RQ, novelty, required evidence, planned equations/figures/tables, dependencies ✔ |

Page budget naskah final: 1 + 3 + 5 + 9 + 10 + 5 + 1 + 4 = **38 halaman** (plafon 40). Alokasi per subbab dijumlahkan tepat sama dengan alokasi bab (5/9/10/5).

## 4. Hasil validasi (61/61 lulus)

Kategori yang diperiksa oleh `scripts/validate_outline.py`:
- Integritas DOCX (zip, semua XML well-formed, dapat dibuka python-docx).
- Struktur: heading level 1 persis & berurutan; 6 bab utama; 25 subbab persis sesuai judul; tidak ada level heading lain.
- 7 field perencanaan ada di semua subbab + Introduction + Conclusion.
- N01–N06 dan RQ1–RQ6 hadir; setiap RQ terpetakan ke Metodologi dan Results; setiap novelty terpetakan ke Metodologi.
- Page budget = 38 dan ≤ 40.
- Anti-fabrikasi: tanpa DOI, tanpa sitasi bernomor, tanpa sitasi author–year, tanpa angka hasil di Results/Conclusion, tanpa klaim novelty/hasil tak berdasar; HRA-DI ditandai provisional.
- Format: A4, margin 2,54 cm, Normal TNR 12 pt, Title 16 pt bold, Heading 1 14 pt bold, Heading 2 12 pt bold, spasi 1,15, semua run berfont TNR, nomor halaman otomatis (field PAGE/NUMPAGES), caption bergaya *Caption* dengan field SEQ, tanpa page break manual, tanpa paragraf kosong beruntun.
- Konsistensi registri: ID persamaan di DOCX ⊆ registri; F01–F14 & T01–T14 ada di registri dan dirujuk di outline.
- Tidak ada dataset/model/checkpoint/hasil di repositori.
- Render: PDF A4 15 halaman, tanpa halaman kosong.

Uji negatif validator: DOCX yang disuntik DOI palsu, sitasi `[3]`, klaim "we found accuracy of 0.91 … novel", dan subbab ke-26 → 5 pemeriksaan GAGAL sebagaimana mestinya.

## 5. Masalah format yang ditemukan dan diperbaiki

| Masalah (inspeksi render) | Perbaikan |
|---|---|
| Lebar kolom tabel tidak diterapkan di LibreOffice (kolom RQ sempit) | Menulis `w:tblGrid` + layout tabel `fixed` |
| Heading/label yatim di akhir halaman (mis. "V. DISCUSSION", "Planned content:") | `keep_with_next` pada heading, label, dan catatan pembuka bab |
| Glyph matematika script (𝓜, 𝓕, 𝒟) dan `~` tidak tampil | Diganti `M`, `F`, `D` italic dan `∼` (U+223C) |
| `\` dan `*` di OMML diterjemahkan LibreOffice menjadi "¿" | Notasi diubah ke `F₋ₘ`/`F₋ₖ`, delimiter `{}` native OMML, `∗` (U+2217) |
| Teks kotak "Competing constructs" di F02 meluber & border terpotong | Teks dua baris, kotak diperlebar, batas sumbu diperluas |

## 6. Keterbatasan rendering

- Render diverifikasi dengan LibreOffice 24.2, **bukan Microsoft Word**. Persamaan OMML, field PAGE/NUMPAGES/SEQ, dan gaya heading adalah fitur native Word dan seharusnya tampil benar, tetapi kompatibilitas penuh harus dicek di MS Word.
- Font render: Liberation Serif (metrik identik dengan Times New Roman); simbol matematika memakai OpenSymbol/DejaVu. Di Word akan memakai Times New Roman dan Cambria Math.
- Nomor caption (SEQ) disimpan sebagai nilai cache; di Word tekan *Ctrl+A → F9* untuk memperbarui field. Gambar diberi nomor sesuai urutan kemunculan (F02 = Fig. 1, F01 = Fig. 2); ID registri F01–F14 tidak sama dengan nomor gambar final.

## 7. Konfirmasi aktivitas terlarang

Tidak ada akuisisi literatur, unduhan dataset, preprocessing, pelatihan model, optimasi hyperparameter, maupun eksperimen statistik. Tidak ada referensi, DOI, statistik dataset, atau hasil yang dibuat-buat. Folder `data/`, `models/`, `checkpoints/`, `experiments/`, `results/` hanya berisi `.gitkeep` (diverifikasi otomatis).

## 8. Asumsi ilmiah yang belum terselesaikan

1. **Formula HRA-DI belum ditetapkan** (E11–E13, E15, E16 berstatus PROVISIONAL/PENDING). Hanya persyaratan desain yang dicatat (reference distribution out-of-fold, reliabilitas & kovarians, ketidakpastian tingkat partisipan, validasi vs baseline residual/difference-score; bukan residual prediksi biasa; bukan instrumen psikologis tervalidasi).
2. E13 memakai jarak tipe Mahalanobis hanya sebagai *building block* yang sudah ada — tidak diklaim baru.
3. Definisi operasional "attraction" (sosial, fisik/estetika, tugas, romantis, seksual) bergantung pada instrumen di dataset; subtipe romantis/seksual hanya dianalisis bila diukur eksplisit.
4. Tipe target (kontinu/biner/ordinal) dan keluarga model final bergantung pada N partisipan efektif.
5. Semua RQ dan N01–N06 bersifat kandidat sampai verifikasi literatur STEP 02.
6. Notasi persamaan bersifat sementara dan harus diselaraskan dengan implementasi.

## 9. Risiko metodologi yang bergantung pada dataset

| Risiko | Dampak | Mitigasi terencana |
|---|---|---|
| **Tidak tersedia data berpasangan** (self-report attraction + fisiologis/emosi/perilaku pada partisipan yang sama) | RQ3–RQ4, N02–N03 (flagship) tidak dapat dijawab; judul berisiko | Feasibility gate STEP 02; eskalasi isu judul/metodologi ke Research Lead |
| N partisipan kecil | Model kompleks overfit; heterogeneity (N04) lemah | Model teregularisasi, nested grouped CV, laporan CI |
| Label hanya "acceptance/likeability", bukan attraction | Validitas konstruk | Construct dictionary (T04); tidak menyamakan acceptance dengan attraction |
| Konstruk pesaing (arousal, anxiety, novelty) tidak diukur | N05 tidak layak | N05 diperlakukan kondisional; batasan dilaporkan |
| Hanya satu studi kompatibel | N06/LOSO tidak layak | Generalisasi within-study saja; N06 dikurangi |
| Data item-level tidak tersedia | Reliabilitas (E06/E14) tidak terestimasi → HRA-DI tanpa koreksi reliabilitas | Gunakan reliabilitas terpublikasi bila valid; laporkan keterbatasan |
| Lisensi terbatas | Akses/berbagi data | Hanya data publik atau dengan otorisasi terdokumentasi |

## 10. Blocker tersisa

- Tidak ada blocker teknis untuk STEP 01.
- Blocker ilmiah utama untuk tahap berikut: **ketersediaan dataset berpasangan** (belum diperiksa sesuai cakupan STEP 01).
- Verifikasi di Microsoft Word belum dapat dilakukan di Codespace.

## 11. Status Git

Semua file STEP 01 berada di `HUMAN_ROBOT_ATTRACTION_Q1/` dan berstatus **untracked (belum di-commit)**; `README.md` root tidak berubah. Commit tidak dilakukan agar review ilmiah dapat dilakukan lebih dulu. Artefak render PNG dan semua data/model dikecualikan oleh `.gitignore`. Saran perintah setelah review:
```bash
git add HUMAN_ROBOT_ATTRACTION_Q1 && git commit -m "STEP 01: paper outline, governance, registries, build/validate scripts"
```

## 12. Input yang direkomendasikan untuk STEP 02

1. Keputusan Research Lead atas 25 subbab, page budget, dan 23 entri registri persamaan.
2. Persetujuan untuk menerima EULA Microsoft core fonts (opsional) atau konfirmasi bahwa verifikasi akhir dilakukan di MS Word.
3. Daftar dataset kandidat atau sumber yang diprioritaskan (publik/terbatas) dan status otorisasi data terbatas.
4. Preferensi jurnal target (Q1/Q2) agar format, batas kata abstrak, dan gaya referensi bisa disesuaikan lebih awal.
5. Akses basis data bibliografi (Scopus/IEEE Xplore/WoS) untuk verifikasi metadata & indeksasi referensi.
6. Data penulis dan afiliasi (untuk mengganti placeholder) bila sudah ditetapkan.
7. Kriteria keputusan bila feasibility gate gagal (reframe judul vs. desain studi primer).

---
**STOP.** STEP 02 tidak akan dimulai tanpa persetujuan eksplisit dari Muh Khaidir Nur setelah review ilmiah oleh ChatGPT.
