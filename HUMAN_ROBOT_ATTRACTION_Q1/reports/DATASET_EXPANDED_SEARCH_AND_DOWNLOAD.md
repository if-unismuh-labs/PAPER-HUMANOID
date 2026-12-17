# DATASET EXPANDED SEARCH AND DOWNLOAD (DATA-01C)

Tanggal: 2026-12-16 (UTC) · Eksekutor: Claude Opus 5.5 · Repositori publik: hanya metadata agregat yang di-commit; data peserta tetap di `data/raw/` (git-ignored).

## Jawaban langsung

**1. Dataset yang sudah ada di disk** (33 folder di `data/raw/`; 2.246 file; 3,52 GB setelah ekstraksi).
- Dataset berpasangan yang relevan: DS001 AFFECT-HRI, DS002 Hot for Robots, DS005 Robot Touch, DS203 Five Minutes to Love, DS300 Flirting Voice Assistant, DS301 Uncanny VR sIgA, DS303 Sexual Attraction VR AAT, DS401 Falling in Love with AI Agents, DS550 Virtual Viewing Time.
- Survei, pembanding, dan dokumentasi: DS003, DS004, DS013 (hanya file HR), DS014 (dokumen), DS015 (dokumen), DS020, DS021, DS204, DS205, DS206, DS207, DS208, **DS217 Mathur & Reichling 2016 (baru)**, DS400, DS500 (suplemen saja), DS501 (kuesioner saja), dan sisa dokumentasi lain.

**2. File yang bisa dibuka:** **2.246 dari 2.246** (100%), diuji per format (CSV/TXT/XLSX/XLS/SAV/ZIP/PDF/R image).
- 112 `tags.csv` Empatica di DS203 berukuran 0 byte karena memang tidak ada penanda event.
- Dua XLSX DS004 hanya terbaca dengan engine `calamine`.
- 56 file lama juga cocok SHA-256 dengan manifest.
- Satu file sengaja tidak diunduh ulang: ekspor Qualtrics DS013 yang memuat identitas.
- Rincian per dataset: `data/catalog/RAW_INVENTORY.json`.

**3. Peserta berpasangan yang terverifikasi dari file** (attraction + modalitas lain pada orang yang sama; dihitung dari data):

| Dataset | Target yang dilihat | Pasangan pengukuran | Berpasangan / total |
|---|---|---|---|
| DS005 | Robot NAO langsung | Interpersonal Attraction Scale (sosial/fisik/tugas) + kepatuhan/menolong | **47 / 48** |
| DS002 | Robot generik (dibayangkan, tanpa stimulus) | Kesediaan seks dengan robot pra & pasca + arousal self-report | **316 / 321** |
| DS300 | Asisten suara (130) vs manusia (127) | Sexual attractiveness 4 item + minat pesan lanjutan | **257 / 257** |
| DS301 | Agen virtual dalam VR | Attractiveness per kategori agen + sIgA pra/pasca + STAI | **66 / 66** (inklusi; 70/74 semua baris) |
| DS303 | Avatar manusia virtual dalam VR | Sexual attractiveness 1–5 per trial + RT approach dan jarak | **72 / 72** |
| DS401 | Agen virtual AI (layar) | Skala romantis parasosial + kecemasan + beta fNIRS | **41 / 41** |
| DS550 | Manusia virtual CG (2D/3D/HMD) | Sexual attraction 0–5 per trial + viewing time | **45 / 45** |
| DS203 *(pembanding manusia)* | Pasangan kencan manusia | Attraction per kencan + EDA/BVP Empatica | 136 dengan fisiologi |

- Attraction terhadap **robot** dengan data berpasangan dari file: **363 peserta** (DS005 47, DS002 316). Robot fisik hanya **47** (DS005).
- Attraction terhadap **robot** + **fisiologi** yang terverifikasi dari file: **0**. Satu-satunya kandidat adalah DS500 Reuten (pupil + attractiveness 0–100, 40 peserta). Datanya belum publik.

**4. Dataset yang masih menunggu akses**

| Dataset | Status |
|---|---|
| DS006 Szczuka & Krämer 2019 (gaze + appeal, 45) | **Permintaan sudah dikirim, menunggu balasan** (draf B) |
| DS010 Szczuka & Krämer 2017 (eksplisit + RT implisit, 41) | **Permintaan sudah dikirim, menunggu balasan** (draf B) |
| DS302 Oh & Ju 2020 (robot fisik + gaze + physical attractiveness, 62) | **Permintaan sudah dikirim, menunggu balasan** (draf G) |
| DS500 Reuten et al. 2018 (pupil + attractiveness 0–100, 40) | Draf I untuk Dr. Marnix Naber siap, **belum dikirim** |
| DS551 Lisi et al. 2026 (attractiveness 0–100 + SCR + HR + jarak, 96, agen VR) | Tautan figshare di artikel; skrip hanya mendapat halaman bot-check kosong. Perlu cek lewat browser |
| DS101 (pupil, 49) | Figshare 403; perlu cek item lewat browser |
| DS552 Schwind & Jäger 2016 (rating 1–10 + eye tracking, 53) | Tidak ada deposit data; perlu permintaan (belum ada draf) |
| DS502 Green 2008 (*"This figure looks sexy"*, 208) | Tidak ada data publik; jalur lewat Prof. K. MacDorman |

---

## 1. Pemeriksaan kelengkapan file analisis

| Dataset | Sudah lengkap? | Yang ditambahkan sesi ini |
|---|---|---|
| DS005 | Ya: S2 dataset + S1 teks instruksi (S3/S4 tidak ada, 404) | `journal.pone.0249554.s001.pdf` |
| DS002 | Ya: OSF htzny hanya berisi satu file .SAV | — |
| DS300 | Ya: data .sav + kuesioner (video stimulus dilewati) | — |
| DS301 | Ya: data .sav + preregistrasi | preregistrasi PDF |
| DS303 | Ya: S1 (R workspace) + S2 (skrip R) + S3 (docx) | — |
| DS401 | Ya: 3 file .xlsx + 3 file .sav | 3 file .sav |
| DS003, DS207, DS400, DS203 | Dilengkapi output/kode/codebook kecil | 16 file |
| DS206 | Skrip R + data + artikel. Tiga arsip yang ternyata berisi **gambar stimulus** dihapus | (lihat §4) |

## 2. Empat petunjuk prioritas

| Petunjuk | Bukti artikel | Ketersediaan arsip | Inspeksi file | Status |
|---|---|---|---|---|
| **Reuten, van Dam & Naber 2018** (10.3389/fpsyg.2018.00774), DS500 | 40 peserta; pupil EyeLink 1000 Hz saat melihat foto wajah 8 robot (dan manusia) dengan ekspresi emosional/netral; lalu rating wajah robot netral: *"How attractive is the robot's appearance?"* 0 = unattractive … 100 = attractive. Peserta dan sesi sama. Analisis dilakukan per peserta × robot | Tidak ada pernyataan ketersediaan data dan tidak ada repositori | Suplemen 1,79 MB diunduh: **tidak berisi data peserta** | **Tier B, ON_REQUEST.** Tautan per ID peserta dan ID robot untuk wajah netral **masuk akal tetapi belum bisa diverifikasi**. Draf I siap |
| **Mathur & Reichling 2016** (OSF 3rjnk), DS217 | 80 foto wajah robot nyata; likeability −100…100 dan perilaku kepercayaan (taruhan 0–100) | Publik, di add-on Dropbox OSF | **Diunduh dan diinspeksi**: 51 file (data prepped, codebook, kuesioner .qsf/.docx, kode R). Exp 1A 66 peserta (human-/mechanical-likeness), Exp 1B 342 (likeability), Exp 1C 334 (trust), replikasi 105; sampel 1B dan 1C tidak tumpang tindih | **Tier E pembanding.** Tidak ada item attraction; berguna sebagai pembanding likability → perilaku trust dan norma stimulus wajah robot |
| **Destephe et al. 2015** (10.3389/fpsyg.2015.00204), DS501 | 69 peserta, video online robot WABIAN-2R berjalan; indeks attractiveness Ho & MacDorman (5 item) | Suplemen hanya berisi kuesioner | Kuesioner diunduh: **tidak ada data per peserta** | Tier C, NOT_AVAILABLE |
| **Green et al. 2008** (10.1016/j.chb.2008.02.019), DS502 | 208 peserta web; foto robot dan wajah gambar; *"This figure looks sexy"* / *"looks ugly"* (7 poin) + pilihan proporsi wajah (preferensi eksplisit, bukan fisiologi) | Tidak ada data, suplemen, atau arsip | — | Tier C; jalur lewat Prof. K. MacDorman |

## 3. Kandidat baru dari pencarian diperluas (tanpa batas tahun awal)

- Sitasi maju/mundur: 642 karya untuk enam studi benih.
- Pencarian luas: ±990 judul dari 138 query, ditambah ±40 pemeriksaan abstrak/full text.
- Hambatan: kuota harian OpenAlex habis di tengah pencarian, Semantic Scholar dan Crossref terkena rate limit, Europe PMC error (diganti PMC NCBI). Query yang terpotong tercatat di log dan layak diulang.

| ID | Studi | Target | Bunyi item attraction | Sinyal | N | Kedua pengukuran | Akses |
|---|---|---|---|---|---|---|---|
| DS551 | Lisi et al. 2026 (10.1016/j.chbr.2026.101273) | Agen virtual VR (menyentuh avatar peserta) | Attractiveness 0–100 per agen | SCR, HR, rating sentuhan, jarak approach | 96 | 96 menurut artikel; **belum diverifikasi dari file** | Figshare (terblokir); **Tier A menurut artikel** |
| DS550 | Fromberger et al. 2015 (10.1371/journal.pone.0127156) | Manusia virtual CG | Sexual attractiveness 6 poin (0–5) | Viewing time | 45 | **45 (file)** | OPEN, diunduh |
| DS552 | Schwind & Jäger 2016 (10.1515/icom-2016-0001) | Foto robot/android, CGI, figur lilin, manusia | Rating 1–10 | Eye tracking | 53 | 53 menurut artikel | Tidak ada deposit |
| DS503–DS504, DS553–DS555 | Dong 2023 (Milo, langsung); Suzuki & Nomura 2025; Zakreski 2026 (boneka seks, 649); Lee 2006 (AIBO, social attraction); van Houwelingen-Snippe 2017 | Robot langsung/gambar | Bervariasi | Tidak ada modalitas kedua | — | 0 | Tier C |
| DS505/DS559 (digabung), DS506, DS556–DS565 | Strait 2015, Cheetham 2015 (attractiveness dari sampel pilot **lain**), Mumm & Mutlu 2011, Bailenson 2003, dll. | — | Tidak ada attraction berpasangan | EMG/SCR/HR/gaze/jarak | — | 0 | Tier D/E/X |

Tidak ditemukan studi robot/android sebelum 2017 yang mengukur attraction dan fisiologi pada peserta yang sama.

## 4. Perlindungan data dan kebersihan unduhan

- **DS217:** tujuh ekspor Qualtrics mentah memuat IP address dan geolokasi. Semuanya **dihapus aman (shred)**. Data prepped dipertahankan setelah dicek bebas kolom identitas dan pola IP.
- **DS206:** tiga arsip ZIP ternyata berisi gambar stimulus (jpg/png/bmp + skrip Inquisit), 16,1 MB. Dihapus. Filter `osf_sync.py` diperketat.
- **DS217:** 100 file pustaka R `packrat` yang tidak relevan dihapus.
- **DS550:** memuat variabel kesehatan dan perilaku seksual (kategori khusus) dengan kode pseudonim. **DS303:** memuat tanggal lahir. Keduanya hanya lokal dan tidak boleh di-commit.
- Pupil tidak ditafsirkan sebagai ketertarikan tersembunyi. DS500 hanya dicatat sebagai pasangan respons fisiologis dan rating eksplisit.

## 5. Keterbatasan

- Status Tier A untuk DS551 bersumber dari artikel saja, dan targetnya agen virtual, bukan robot.
- Fisiologi yang terbuka sejauh ini hanya untuk agen virtual (DS301 sIgA dua titik; DS401 beta fNIRS turunan) dan manusia (DS203).
- Jumlah peserta di atas berasal dari studi-studi terpisah dan **tidak boleh dijumlahkan menjadi satu sampel**.

## 6. File yang diperbarui

- `data/catalog/DATASET_MASTER_REGISTRY.{csv,xlsx}`: 156 kandidat. Tier A 1 · B 12 · C 21 · D 75 · E 20 · X 27. Kolom baru `request_status`.
- `data/catalog/DATASET_FEASIBILITY_MATRIX.csv`, `DATASET_DOWNLOAD_MANIFEST.csv`, `RAW_INVENTORY.json`, `osf_listings/*.json`, `CURATION_DECISIONS.json`, `candidates/expanded_*`.
- `docs/DATA_REQUEST_EMAIL_DRAFTS.md`: B dan G ditandai terkirim; draf I (Naber) baru, belum dikirim.
- `scripts/osf_sync.py` (baru): sinkronisasi OSF rekursif, semua provider, filter non-gambar.
- Validasi katalog: **17/17 lulus**.

## 7. Kuota

| Item | Byte |
|---|---|
| **Baru diunduh sesi ini** | **34.254.386** (197 percobaan: 193 sukses, 2 ditolak karena ukuran tidak diketahui, 1 gagal 403, ditambah 2 catatan penghapusan). Termasuk 16.075.620 byte gambar stimulus DS206 yang sudah dihapus |
| Kuota terpakai kumulatif | 919.687.503 dari 5.000.000.000 (18,4%) |
| **Sisa kuota** | **4.080.312.497** |
