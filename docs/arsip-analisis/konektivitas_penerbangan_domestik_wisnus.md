# Konektivitas Penerbangan Domestik untuk Pencocokan Pasar–Produk Wisnus (AN-B3-30 dan AN-B3-31)

**Disusun:** 26 Desember 2026 (WIB)  
**Status:** bahan kerja untuk disandingkan ke Subbab 3.3; belum ditulis ke Teable. Teable dan Google Drive hanya dibaca.  
**Cakupan:** 16 bandara asal/hub wisnus × 18 destinasi (13 Destinasi Prioritas + 5 Destinasi Tambahan sebagai masukan kepada Kementerian Pariwisata).

## 1. Sumber dan periode data

| Sumber | Isi yang dipakai | Periode tersedia | Peran |
|---|---|---|---|
| Kementerian Perhubungan, *Statistik Angkutan Udara* 2020–2025, tabel jumlah penumpang per rute dalam negeri (PP); arsip `/workspace/dok-t508/_backup_3_tabel_besar_2026-12-23/udara_penumpang_per_rute__records.csv` (39.531 baris) | Penumpang per rute PP, bulanan dan tahunan; jumlah penerbangan, kapasitas kursi, faktor muat per rute (tahunan) | Tahunan 2020, 2021, 2022, 2023, 2024, 2025; bulanan Januari 2020–Desember 2025 | **Sumber utama** volume dan kesinambungan rute |
| Teable `gerbang_kapasitas_realisasi` | Penumpang domestik datang/berangkat per bandara | 2023, 2024, 2025 | Pembanding total bandara kecil (WNI, OTI, RJM, SIW) |
| Teable `gerbang_jadwal_rute_terdaftar` | Rute domestik terdaftar Ditjen Hubud per bandara (770 baris domestik) dan jadwal WhatFliesWhere (50 baris domestik) | Hubud diakses 27 November 2026; jadwal 23 November–3 Desember 2026 | Pembanding keberadaan dan frekuensi rute saat ini |
| Teable `gerbang_master_spesifikasi` dan `gerbang_waktu_tempuh_dtw` | Peran gerbang, sambungan laut, waktu tempuh bandara ke daya tarik | 2024–2026 | Sambungan lanjutan setelah bandara |
| Halaman jadwal WhatFliesWhere `/workspace/df/from/*.html` | Rute nonstop domestik dan frekuensi per hari/minggu | Jadwal 27 November–3 Desember 2026 | Pembanding kondisi akhir 2026 |
| `/workspace/df/fc/*.html` | – | – | Kesepuluh berkas berukuran 0 byte, tidak dapat dipakai |
| `/workspace/jawaban-per-butir/butir-02-penerbangan-kapasitas.md` | Kapasitas rute luar negeri vs wisman | 2025 | Tidak memuat rute domestik; tidak dipakai untuk matriks ini |

**Pemeriksaan konsistensi sumber utama.** Untuk setiap tahun 2020–2025, jumlah 12 bulan sama persis dengan total tahunan yang tercetak (seluruh rute), dan total pada bagian bulanan sama persis dengan total pada bagian tahunan (1.934 pasangan rute–tahun, seluruhnya sama). Setiap pasangan bandara hanya tercatat satu kali per tahun (PP, dua arah digabung). Angka 2020–2021 dipakai hanya sebagai konteks karena masa pandemi.

**Batasan angka.**
- Penumpang rute PP mencakup semua penumpang (wisatawan, pelaku usaha, perjalanan dinas, dan lain-lain), bukan hanya wisnus, dan menjumlahkan dua arah.
- Tidak ada data tujuan akhir penumpang transit. Karena itu, jumlah penumpang rute menuju bandara penghubung (misalnya CGK–UPG untuk Toraja atau CGK–KDI untuk Wakatobi) **tidak** boleh dibaca sebagai jumlah wisatawan ke destinasi tersebut.
- Kode bandara Toraja pada data Kemenhub adalah **TRT** (Buntu Kunik), bukan TTR.
- Frekuensi rute terdaftar Hubud tidak konsisten antara halaman bandara asal dan bandara tujuan (misalnya CGK–DPS tercatat 376 per minggu dari sisi CGK, tetapi 96 dari sisi DPS). Karena itu frekuensi utama memakai jumlah penerbangan PP realisasi 2025 dibagi 52, dan jadwal WhatFliesWhere akhir 2026 dipakai sebagai pembanding.

## 2. Kaidah pengelompokan

Kaidah kerja (usulan analisis, bukan keputusan tim):

1. **Langsung, frekuensi/volume tinggi:** ada rute langsung dari Jakarta (CGK) yang beroperasi 12 bulan pada 2025 dengan penumpang PP ≥ 100.000, dan bandara tujuan berada di destinasi atau dapat dilanjutkan dengan perjalanan darat.
2. **Langsung terbatas:** rute langsung dari Jakarta/Surabaya ada dan rutin, tetapi volumenya di bawah 100.000 penumpang PP pada 2025, atau hanya tersedia dari sebagian kota asal.
3. **Langsung terbatas/musiman atau perlu transit dan/atau sambungan laut/darat:** tidak ada rute langsung yang rutin dari Jakarta ke bandara destinasi pada 2025, atau bandara tujuan hanya dilayani rute pengumpan kecil/tidak sepanjang tahun, sehingga perjalanan memerlukan transit 1–2 kali dan/atau sambungan laut atau darat.

“Bulan aktif” adalah jumlah bulan pada 2025 dengan penumpang lebih dari nol.

## 3. Angka kunci rute dari Jakarta dan Surabaya (penumpang PP)

| Rute | 2022 | 2023 | 2024 | 2025 | Penerbangan PP 2025 (rata-rata per minggu) | Faktor muat 2025 |
|---|---:|---:|---:|---:|---:|---:|
| Jakarta CGK–Bali DPS | 4.342.921 | 4.961.724 | 4.722.720 | 4.186.690 | 27.055 (520,3) | 86,0% |
| Jakarta HLP–Bali DPS | 127.507 | 401.982 | 309.459 | 368.083 | 2.595 (49,9) | 85,0% |
| Surabaya SUB–Bali DPS | 1.090.217 | 1.350.740 | 1.404.534 | 1.305.676 | 7.948 (152,8) | 88,0% |
| Jakarta CGK–Lombok LOP | 882.803 | 895.052 | 896.619 | 954.186 | 6.409 (123,2) | 85,0% |
| Surabaya SUB–Lombok LOP | 585.733 | 695.979 | 597.772 | 584.643 | 3.487 (67,1) | 86,0% |
| Jakarta CGK–Labuan Bajo LBJ | 208.438 | 249.981 | 293.297 | 246.709 | 1.798 (34,6) | 83,0% |
| Surabaya SUB–Labuan Bajo LBJ | 89.816 | 92.087 | 81.919 | 83.622 | 562 (10,8) | 83,0% |
| Bali DPS–Labuan Bajo LBJ | 247.853 | 443.917 | 504.090 | 583.418 | 4.246 (81,7) | 83,0% |
| Jakarta CGK–Sorong SOQ (Raja Ampat) | 144.836 | 201.560 | 265.465 | 235.585 | 1.847 (35,5) | 78,0% |
| Makassar UPG–Sorong SOQ | 404.346 | 403.380 | 255.714 | 279.377 | 1.888 (36,3) | 81,0% |
| Jakarta CGK–Kendari KDI (penghubung Wakatobi) | 260.571 | 322.092 | 334.862 | 367.279 | 2.612 (50,2) | 81,0% |
| Kendari KDI–Wakatobi WNI | – | 8.825 | 577 | 3.732 | 86 (1,7) | 61,0% |
| Jakarta CGK–Ternate TTE (penghubung Morotai) | 151.581 | 173.103 | 215.638 | 219.693 | 1.688 (32,5) | 79,0% |
| Ternate TTE–Morotai OTI | – | 8.244 | 3.910 | 3.129 | 90 (1,7) | 48,0% |
| Jakarta CGK–Silangit DTB (Danau Toba) | 277.860 | 343.129 | 398.290 | 413.802 | 2.635 (50,7) | 87,0% |
| Jakarta CGK–Kualanamu KNO (Medan/Danau Toba) | 3.246.059 | 3.414.822 | 2.962.631 | 2.980.590 | 18.400 (353,8) | 86,0% |
| Jakarta CGK–Manado MDC | 470.562 | 552.702 | 586.525 | 640.908 | 4.874 (93,7) | 80,0% |
| Jakarta CGK–Banda Aceh BTJ (Pulau Weh) | 228.739 | 300.484 | 445.540 | 423.115 | 3.090 (59,4) | 81,0% |
| Jakarta CGK–Berau BEJ (Derawan) | – | 18.633 | 73.045 | 87.322 | 668 (12,8) | 83,0% |
| Surabaya SUB–Berau BEJ | – | 23.601 | 117.248 | 113.762 | 883 (17,0) | 79,0% |
| Balikpapan BPN–Berau BEJ | 218.537 | 234.692 | 153.774 | 181.229 | 2.639 (50,8) | 73,0% |
| Jakarta CGK–Yogyakarta YIA | 1.333.009 | 1.476.684 | 1.356.579 | 1.328.416 | 10.288 (197,8) | 78,0% |
| Jakarta CGK–Surabaya SUB | 2.594.148 | 3.065.045 | 2.982.389 | 2.819.453 | 20.659 (397,3) | 80,0% |
| Jakarta CGK–Malang MLG | 249.532 | 176.563 | 247.050 | 178.329 | 1.446 (27,8) | 77,0% |
| Jakarta HLP–Malang MLG | 97.575 | 286.699 | 262.420 | 258.043 | 1.936 (37,2) | 81,0% |

Sumber: Kementerian Perhubungan, *Statistik Angkutan Udara* Tahun 2022, 2023, 2024, dan 2025, tabel jumlah penumpang, penerbangan, dan faktor muat per rute dalam negeri (PP); diolah.¹ ² ³ ⁴

**Catatan angka kunci.**
- **Jakarta–Wakatobi dan Jakarta–Morotai:** tidak ada rute langsung yang tercatat pada 2020–2025. Akses udara langsung hanya sampai bandara penghubung (Kendari untuk Wakatobi; Ternate untuk Morotai).
- **Jakarta–Toraja:** tidak ada rute langsung. Rute Makassar–Toraja hanya 3.984 penumpang PP pada 2025 (8 bulan aktif), dan rute Balikpapan–Toraja 4.858 (9 bulan aktif).
- **Jakarta–Manokwari:** hanya 203 penumpang PP pada 2025 (April–Mei). Tidak ada rute langsung Jakarta ke Biak atau Nabire.
- **Jakarta–Raja Ampat:** penerbangan langsung hanya sampai Sorong. Dari Sorong dilanjutkan kapal ke Waisai. Bandara Marinda (RJM) di Waisai hanya mencatat 1.726 penumpang domestik (datang + berangkat) pada 2025, dan tidak ada rute RJM pada tabel rute Kemenhub 2020–2025.⁵ ⁶
- Total penumpang domestik bandara Matahora Wakatobi 3.771 dan Pitu Morotai 3.169 (datang + berangkat, 2025), sejalan dengan kecilnya rute pengumpan.⁵

## 4. Matriks penumpang rute dalam negeri PP, 2025

Angka adalah penumpang PP 2025. Tanda “–” berarti rute tidak tercatat pada 2024 maupun 2025. Angka dalam kurung “(n bln)” berarti rute hanya aktif n bulan pada 2025. Baris bandara penghubung (KDI, BUW, TTE, UPG untuk Toraja, BPN untuk Derawan, KNO untuk Danau Toba, SUB untuk Bromo) menunjukkan arus ke bandara penghubung, bukan arus ke destinasi akhir.

### 4.1 Dari bandara asal Jawa

| Destinasi (bandara) | CGK | HLP | SUB | SRG | YIA | SOC | JOG | KJT | BDO |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Bali (DPS) | 4.186.690 | 368.083 | 1.305.676 | 153.988 | 352.588 | 158.179 | – | 18.377 (6 bln) | – |
| Borobudur–Yogyakarta–Prambanan (YIA) | 1.328.416 | 123.623 (7 bln) | – | – | – | – | – | – | – |
| Borobudur–Yogyakarta–Prambanan (JOG) | – | 130.779 | 186 (2 bln) | – | – | – | – | – | 59 (4 bln) |
| Borobudur–Yogyakarta–Prambanan (SOC) | 676.362 | 65.236 (7 bln) | 143 (1 bln) | – | – | – | – | – | 99 (1 bln) |
| Borobudur–Yogyakarta–Prambanan (SRG) | 1.090.892 | 117.551 (10 bln) | 8.984 (4 bln) | – | – | – | – | – | 161 (1 bln) |
| Greater Jakarta (CGK) | – | – | 2.819.453 | 1.090.892 | 1.328.416 | 676.362 | – | – | – |
| Greater Jakarta (HLP) | – | – | 901.385 | 117.551 (10 bln) | 123.623 (7 bln) | 65.236 (7 bln) | 130.779 | – | 556 |
| Kepulauan Riau (BTH) | 1.368.178 | – | 330.657 | 71.196 | 103.414 | – | – | – | – |
| Kepulauan Riau (TNJ) | 205.903 | – | – | – | – | – | – | – | – |
| Bangka Belitung (PGK) | 832.953 | – | tidak ada (2024: 170) | 1.416 (2 bln) | 31.388 | – | – | – | – |
| Bangka Belitung (TJQ) | 386.425 | – | – | – | – | – | – | – | – |
| Lombok–Gili Tramena (LOP) | 954.186 | – | 584.643 | 3.546 (5 bln) | 100.965 | – | – | – | – |
| Bromo–Tengger–Semeru (MLG) | 178.329 | 258.043 | – | – | – | – | – | – | – |
| Bromo–Tengger–Semeru (SUB) | 2.819.453 | 901.385 | – | 8.984 (4 bln) | – | 143 (1 bln) | 186 (2 bln) | – | – |
| Labuan Bajo (LBJ) | 246.709 | – | 83.622 | – | – | – | – | – | – |
| Manado–Likupang (MDC) | 640.908 | – | 89.777 | – | – | – | – | – | – |
| Danau Toba (DTB) | 413.802 | 48.163 (9 bln) | – | – | – | – | – | – | – |
| Danau Toba (KNO) | 2.980.590 | 194.582 (11 bln) | 33.041 | 6.193 (6 bln) | 58.307 | tidak ada (2024: 360) | – | tidak ada (2024: 56.068) | – |
| Raja Ampat (SOQ) | 235.585 | – | – | – | – | – | – | – | – |
| Wakatobi (KDI) | 367.279 | – | 75.903 | – | – | – | – | – | – |
| Morotai (TTE) | 219.693 | – | 67.297 | – | – | – | – | – | – |
| Toraja (UPG) | 2.597.131 | 0 | 1.042.817 | 92.385 | 345.748 | – | 9 (1 bln) | – | – |
| Taman Nasional Teluk Cenderawasih (MKW) | 203 (2 bln) | – | – | – | – | – | – | – | – |
| Pulau Weh (BTJ) | 423.115 | – | – | – | – | – | – | – | – |
| Derawan (BEJ) | 87.322 | – | 113.762 | – | 1.801 (1 bln) | – | – | – | – |
| Derawan (BPN) | 1.669.645 | 6.554 (3 bln) | 930.897 | 166.572 | 458.291 | 2.979 (2 bln) | – | 20.729 (5 bln) | – |
| Medan (KNO) | 2.980.590 | 194.582 (11 bln) | 33.041 | 6.193 (6 bln) | 58.307 | tidak ada (2024: 360) | – | tidak ada (2024: 56.068) | – |

Sumber: Kementerian Perhubungan, *Statistik Angkutan Udara* Tahun 2024 dan 2025, tabel jumlah penumpang per rute dalam negeri (PP); diolah.³ ⁴

### 4.2 Dari hub penopang luar Jawa dan Bali

| Destinasi (bandara) | KNO | UPG | BPN | PLM | PDG | PKU | DPS |
|---|---:|---:|---:|---:|---:|---:|---:|
| Bali (DPS) | 28.919 (10 bln) | 477.295 | 196.082 | 528 (1 bln) | – | – | – |
| Borobudur–Yogyakarta–Prambanan (YIA) | 58.307 | 345.748 | 458.291 | 108.153 | 33.753 | 147.867 | 352.588 |
| Borobudur–Yogyakarta–Prambanan (JOG) | – | 9 (1 bln) | – | – | – | – | – |
| Borobudur–Yogyakarta–Prambanan (SOC) | tidak ada (2024: 360) | – | 2.979 (2 bln) | – | – | – | 158.179 |
| Borobudur–Yogyakarta–Prambanan (SRG) | 6.193 (6 bln) | 92.385 | 166.572 | tidak ada (2024: 1.726) | tidak ada (2024: 102) | tidak ada (2024: 473) | 153.988 |
| Greater Jakarta (CGK) | 2.980.590 | 2.597.131 | 1.669.645 | 1.619.424 | 1.329.237 | 1.540.030 | 4.186.690 |
| Greater Jakarta (HLP) | 194.582 (11 bln) | 0 | 6.554 (3 bln) | 363.398 | 123.876 (10 bln) | 81.276 (10 bln) | 368.083 |
| Kepulauan Riau (BTH) | 539.681 | – | 40.214 | 247.002 | 238.729 | 425.326 | – |
| Bangka Belitung (PGK) | – | – | – | 124.295 | – | – | – |
| Lombok–Gili Tramena (LOP) | – | 36.614 | 42.394 | – | – | – | 180.388 |
| Bromo–Tengger–Semeru (SUB) | 33.041 | 1.042.817 | 930.897 | 84.406 | tidak ada (2024: 1.936) | 63.282 | 1.305.676 |
| Labuan Bajo (LBJ) | – | – | – | – | – | – | 583.418 |
| Manado–Likupang (MDC) | – | 302.020 | 49.158 | – | – | – | 84.266 |
| Danau Toba (KNO) | – | – | 213 (1 bln) | 112.050 | 98.361 | 139.842 | 28.919 (10 bln) |
| Raja Ampat (SOQ) | – | 279.377 | – | – | – | – | 22.717 (9 bln) |
| Wakatobi (WNI) | – | tidak ada (2024: 1.223) | – | – | – | – | – |
| Wakatobi (KDI) | – | 687.314 | – | – | – | – | – |
| Wakatobi (BUW) | – | 107.459 | – | – | – | – | – |
| Morotai (TTE) | – | 358.406 | – | – | – | – | – |
| Toraja (TRT) | – | 3.984 (8 bln) | 4.858 (9 bln) | – | – | – | – |
| Toraja (UPG) | – | – | 560.457 | – | – | – | 477.295 |
| Taman Nasional Teluk Cenderawasih (MKW) | – | 95.391 | – | – | – | – | – |
| Taman Nasional Teluk Cenderawasih (BIK) | – | 67.753 | – | – | – | – | – |
| Taman Nasional Teluk Cenderawasih (NBX) | – | 57.576 | – | – | – | – | – |
| Pulau Weh (BTJ) | 87.507 | – | – | – | – | – | – |
| Derawan (BEJ) | – | 27.792 (9 bln) | 181.229 | – | – | – | – |
| Derawan (BPN) | 213 (1 bln) | 560.457 | – | – | – | – | 196.082 |
| Medan (KNO) | – | – | 213 (1 bln) | 112.050 | 98.361 | 139.842 | 28.919 (10 bln) |

Sumber: Kementerian Perhubungan, *Statistik Angkutan Udara* Tahun 2024 dan 2025, tabel jumlah penumpang per rute dalam negeri (PP); diolah.³ ⁴

**Pembacaan matriks.**
- **Jakarta (CGK) adalah satu-satunya bandara asal yang terhubung langsung dengan hampir semua gerbang destinasi.** HLP menambah kapasitas terutama ke Bali, Malang, Surabaya, Yogyakarta (JOG), dan Medan.
- **Jawa Barat:** Kertajati (KJT) hanya punya rute KJT–DPS yang aktif 6 bulan pada 2025 (18.377 penumpang PP) dan tidak punya rute KJT–KNO pada 2025 (2024: 56.068). Bandung (BDO) hampir tidak melayani rute domestik pada 2024–2025 (total penumpang domestik BDO 2.800 pada 2024 dan 3.702 pada 2025),⁵ meskipun jadwal akhir 2026 menunjukkan rute domestik BDO kembali dibuka, antara lain ke Bali 4 penerbangan per minggu dan Medan 1–2 penerbangan per hari.⁷ Karena itu, wisnus Jawa Barat yang bepergian dengan pesawat pada dasarnya berangkat dari CGK.
- **Surabaya (SUB)** terhubung langsung dan rutin dengan Bali, Lombok, Batam, Labuan Bajo, Manado, Kendari, Ternate, Berau, dan Medan (SUB–KNO 33.041). Tidak ada rute langsung SUB–Sorong sejak 2023 (2022: 24.475).
- **Jawa Tengah/DIY:** YIA terhubung langsung dengan Bali, Lombok, Batam, Pangkalpinang, dan Medan. SRG dan SOC hanya terhubung rutin dengan Bali dan Batam (SRG).
- **Bali (DPS)** berfungsi sebagai hub transit menuju Indonesia Timur: DPS–LBJ 583.418 (lebih besar daripada CGK–LBJ), DPS–LOP 180.388, DPS–MDC 84.266, dan DPS–SOQ 22.717 (9 bulan).
- **Makassar (UPG)** adalah hub untuk Indonesia Timur: UPG–SOQ 279.377, UPG–KDI 687.314, UPG–TTE 358.406, UPG–MKW 95.391, UPG–BIK 67.753, dan UPG–NBX 57.576 (mulai 2025).
## 5. Rute penghubung dan pengumpan menuju destinasi

| Destinasi | Rute | 2023 | 2024 | 2025 | Bulan aktif 2025 | Penerbangan PP 2025 | Jadwal akhir 2026 | Keterangan |
|---|---|---:|---:|---:|---:|---:|---|---|
| Raja Ampat | Sorong SOQ–Marinda RJM | – | – | – | – | – | – | Tidak ada rute tercatat 2020–2025; sambungan utama kapal Sorong–Waisai |
| Wakatobi | Kendari KDI–Wakatobi WNI | 8.825 | 577 | 3.732 | 6 | 86 | Hubud: FlyJaya 2 per minggu (27 Nov 2026) | Aktif Maret–Mei dan Oktober–Desember 2025 |
| Wakatobi | Makassar UPG–Wakatobi WNI | – | 1.223 | – | – | – | Hubud: Super Air Jet 2 per minggu dari UPG | Tidak ada pada 2025 |
| Wakatobi | Baubau BUW–Wakatobi WNI | – | – | – | – | – | – | Tidak tercatat 2023–2025 |
| Morotai | Ternate TTE–Morotai OTI | 8.244 | 3.910 | 3.129 | 12 | 90 | Wings Air 2 per minggu | Volume kecil, menurun sejak 2023 |
| Morotai | Manado MDC–Morotai OTI | – | – | – | – | – | – | Tidak tercatat sejak 2021 |
| Morotai | Manado MDC–Ternate TTE | 85.899 | 91.316 | 141.940 | 12 | 2.183 | 5–7 per hari | Penghubung antarhub |
| Danau Toba | Kualanamu KNO–Silangit DTB | – | – | – | – | – | Tidak ada nonstop (26 Nov 2026) | Dari KNO lanjut darat |
| Danau Toba | Batam BTH–Silangit DTB | 25.545 | 33.035 | 44.391 | 12 | 330 | 3 per minggu | |
| Bangka Belitung | Pangkalpinang PGK–Tanjung Pandan TJQ | 198.556 | 149.682 | 112.997 | 12 | 728 | 4 per minggu | |
| Labuan Bajo | Lombok LOP–Labuan Bajo LBJ | – | – | 20.285 | 6 | 477 | 1–2 per hari | |
| Toraja | Makassar UPG–Toraja TRT | 13.924 | 8.276 | 3.984 | 8 | 115 | Hubud: Wings Air 3 per minggu dari UPG | Tidak aktif Juni–September 2025 |
| Toraja | Balikpapan BPN–Toraja TRT | 3.835 | 9.833 | 4.858 | 9 | 114 | Hubud: Citilink 2 per minggu dari BPN | |
| TN Teluk Cenderawasih | Sorong SOQ–Manokwari MKW | 308.214 | 224.838 | 197.252 | 12 | 1.381 | 2 per hari | |
| TN Teluk Cenderawasih | Sorong SOQ–Nabire NBX | – | 3.586 | 10.603 | 6 | 136 | Sriwijaya Air harian (19 Nov 2026) | Aktif Januari–Juni 2025 |
| TN Teluk Cenderawasih | Manokwari MKW–Nabire NBX | 21.160 | 18.917 | 8.876 | 12 | 348 | 2–3 per minggu | |
| Derawan | Balikpapan BPN–Berau BEJ | 234.692 | 153.774 | 181.229 | 12 | 2.639 | 6 per minggu | |
| Pulau Weh | Medan KNO–Banda Aceh BTJ | 270.076 | 184.407 | 87.507 | 12 | 571 | 1–2 per hari | |

Sumber: Kementerian Perhubungan, *Statistik Angkutan Udara* Tahun 2023–2025, tabel rute dalam negeri (PP);¹ ³ ⁴ Ditjen Hubud, rute terdaftar (diakses 27 November 2026);⁶ WhatFliesWhere, jadwal 27 November–3 Desember 2026.⁷

**Sambungan setelah bandara (dari Teable):**
- Raja Ampat: Pelabuhan Sorong melayani kapal cepat Sorong–Waisai; KMP Lema lintasan Sorong–Waisai berkapasitas 196 orang, waktu tempuh ±5 jam, jadwal tidak harian (contoh Agustus 2024: 3 keberangkatan dalam satu minggu).⁸
- Lombok–Gili Tramena: Bandara Lombok ke Pelabuhan Bangsal (penyeberangan ke Gili) 66 km, ±102 menit berkendara.⁹
- Danau Toba: Silangit ke Parapat 79,7 km, ±116 menit; Kualanamu ke Parapat 153 km, ±150 menit.⁹
- Bromo–Tengger–Semeru: Juanda ke Lautan Pasir Bromo 132 km, ±151 menit; Malang ke Lautan Pasir Bromo 56,3 km, ±131 menit.⁹
- Toraja: Makassar ke Kete Kesu 297 km, ±459 menit berkendara.⁹
- Waktu penyeberangan ke Wakatobi, Morotai (dari Ternate), Pulau Weh (dari Banda Aceh), dan Derawan (dari Berau) **belum tersedia** di basis data proyek.

## 6. Pengelompokan konektivitas 18 destinasi

| No. | Destinasi | Kelompok konektivitas | Dasar (2025, kecuali disebut lain) |
|---:|---|---|---|
| 1 | Bali (DPS) | **Langsung, frekuensi/volume tinggi** | CGK–DPS 4.186.690; HLP–DPS 368.083; SUB–DPS 1.305.676; langsung juga dari SRG, YIA, SOC, UPG, BPN |
| 2 | Borobudur–Yogyakarta–Prambanan (YIA/JOG/SOC/SRG) | **Langsung, frekuensi/volume tinggi** (ditambah kereta dan jalan dari Jawa) | CGK–YIA 1.328.416; CGK–SRG 1.090.892; CGK–SOC 676.362; HLP–JOG 130.779 |
| 3 | Greater Jakarta (CGK/HLP) | **Langsung, frekuensi/volume tinggi** dari luar Jakarta; di dalam Jawa Barat/Banten dominan darat | SUB–CGK 2.819.453; KNO–CGK 2.980.590; UPG–CGK 2.597.131 |
| 4 | Kepulauan Riau (BTH/TNJ) | **Langsung, frekuensi/volume tinggi** | CGK–BTH 1.368.178; SUB–BTH 330.657; CGK–TNJ 205.903; langsung dari KNO, PKU, PLM, PDG |
| 5 | Bangka Belitung (PGK/TJQ) | **Langsung, frekuensi/volume tinggi dari Jakarta; terbatas dari kota asal lain** | CGK–PGK 832.953; CGK–TJQ 386.425; dari YIA ke PGK 31.388; dari Surabaya tidak ada |
| 6 | Lombok–Gili Tramena (LOP) | **Langsung, frekuensi/volume tinggi**; Gili perlu penyeberangan pendek dari Bangsal | CGK–LOP 954.186; SUB–LOP 584.643; YIA–LOP 100.965 |
| 7 | Bromo–Tengger–Semeru (MLG/SUB) | **Langsung, frekuensi/volume tinggi** ke SUB/MLG, lanjut darat | CGK–SUB 2.819.453; HLP–SUB 901.385; CGK–MLG 178.329; HLP–MLG 258.043 |
| 8 | Labuan Bajo (LBJ) | **Langsung, frekuensi/volume tinggi dari Jakarta; langsung terbatas dari Surabaya; Bali sebagai hub** | CGK–LBJ 246.709 (jadwal akhir 2026: 2–3 per hari); SUB–LBJ 83.622 (4 per minggu); DPS–LBJ 583.418 |
| 9 | Manado–Likupang (MDC) | **Langsung, frekuensi/volume tinggi dari Jakarta; langsung terbatas dari Surabaya** | CGK–MDC 640.908; SUB–MDC 89.777; UPG–MDC 302.020 |
| 10 | Danau Toba (DTB/KNO) | **Langsung, frekuensi/volume tinggi dari Jakarta**; dari kota lain umumnya transit atau lewat KNO lalu darat | CGK–DTB 413.802; HLP–DTB 48.163 (9 bulan); CGK–KNO 2.980.590; SUB–KNO 33.041; tidak ada KNO–DTB |
| 11 | Medan (KNO) — tambahan | **Langsung, frekuensi/volume tinggi dari Jakarta; terbatas dari Surabaya dan YIA** | CGK–KNO 2.980.590; HLP–KNO 194.582; SUB–KNO 33.041; YIA–KNO 58.307 |
| 12 | Pulau Weh (BTJ + penyeberangan) — tambahan | **Langsung tinggi ke Banda Aceh, lalu penyeberangan** | CGK–BTJ 423.115; KNO–BTJ 87.507; waktu penyeberangan belum tersedia |
| 13 | Raja Ampat (SOQ + kapal ke Waisai) | **Langsung tinggi ke Sorong, lalu sambungan laut** | CGK–SOQ 235.585; UPG–SOQ 279.377; DPS–SOQ 22.717 (9 bulan); tidak ada SUB–SOQ sejak 2023; RJM sangat kecil |
| 14 | Derawan (BEJ / via BPN) — tambahan | **Langsung terbatas ke Berau, atau via Balikpapan, lalu sambungan laut** | CGK–BEJ 87.322; SUB–BEJ 113.762; BPN–BEJ 181.229; jadwal akhir 2026 CGK–BEJ 3 per hari |
| 15 | Wakatobi (WNI / via KDI/UPG) | **Perlu transit dan sambungan udara pengumpan terbatas/musiman atau laut** | Tidak ada rute langsung dari Jakarta; CGK–KDI 367.279; KDI–WNI 3.732 (6 bulan) |
| 16 | Morotai (OTI / via TTE/MDC) | **Perlu transit di Ternate/Manado** | Tidak ada rute langsung dari Jakarta; CGK–TTE 219.693; TTE–OTI 3.129; jadwal akhir 2026 TTE–OTI 2 per minggu |
| 17 | Toraja (TRT / via UPG) — tambahan | **Perlu transit di Makassar, lalu darat atau penerbangan pengumpan terbatas** | Tidak ada rute langsung dari Jakarta; CGK–UPG 2.597.131; UPG–TRT 3.984 (8 bulan); Makassar–Kete Kesu ±7,7 jam darat |
| 18 | TN Teluk Cenderawasih (MKW/BIK/NBX) — tambahan | **Perlu transit 1–2 kali (Makassar atau Sorong)** | CGK–MKW 203 (2 bulan); UPG–MKW 95.391; UPG–NBX 57.576; UPG–BIK 67.753; SOQ–MKW 197.252 |

**Ringkasan kelompok:**
- **Langsung, frekuensi/volume tinggi (11 destinasi):** Bali, Borobudur–Yogyakarta–Prambanan, Greater Jakarta, Kepulauan Riau, Bangka Belitung, Lombok–Gili Tramena, Bromo–Tengger–Semeru, Labuan Bajo, Manado–Likupang, Danau Toba, Medan.
- **Langsung ke gerbang, lalu sambungan laut (2 destinasi):** Pulau Weh (langsung tinggi ke Banda Aceh), Raja Ampat (langsung tinggi ke Sorong).
- **Langsung terbatas (1 destinasi):** Derawan (langsung ke Berau dari Jakarta 87.322 dan Surabaya 113.762, atau via Balikpapan).
- **Perlu transit dan/atau sambungan lanjutan (4 destinasi):** Wakatobi, Morotai, Toraja, TN Teluk Cenderawasih.

Labuan Bajo dan Manado–Likupang masuk kelompok pertama karena rute langsung dari Jakarta rutin sepanjang tahun dan di atas 100.000 penumpang PP, tetapi dari Surabaya volumenya terbatas (di bawah 100.000). Bangka Belitung praktis hanya punya rute langsung rutin dari Jakarta.

## 7. Implikasi untuk strategi pemasaran wisnus (AN-B3-30 dan AN-B3-31)

1. **Pasar Utama Jawa menuju destinasi luar Jawa yang terhubung langsung.** Bali, Lombok, Labuan Bajo, Danau Toba, Manado, Kepulauan Riau, dan Bangka Belitung dapat dijual sebagai perjalanan langsung dari Jakarta. Untuk mendorong arus yang saat ini kecil (misalnya DKI Jakarta ke Bali 0,60%), kerja sama maskapai dan OTA dapat memakai rute berfrekuensi tinggi ini sebagai produk paket.
2. **Surabaya sebagai pintu kedua.** Surabaya punya rute langsung rutin ke Bali, Lombok, Batam, dan Berau, tetapi terbatas ke Labuan Bajo (83.622) dan Manado (89.777), serta tidak punya rute langsung ke Sorong sejak 2023. Untuk wisnus Jawa Timur, paket Labuan Bajo dan Raja Ampat perlu memperhitungkan transit (Bali atau Makassar).
3. **Jawa Barat berangkat lewat CGK.** Karena Kertajati dan Bandung tidak menjadi pintu domestik yang berarti pada 2025, pesan akses untuk pasar Jawa Barat sebaiknya menyebut keberangkatan dari Jakarta.
4. **Destinasi dengan transit atau sambungan laut** (Wakatobi, Morotai, Toraja, TN Teluk Cenderawasih, Raja Ampat, Derawan, Pulau Weh) perlu informasi akses yang lengkap dalam tahap pertimbangan: kota transit, frekuensi pengumpan, dan sambungan laut. Paket terusan bersama maskapai dan pemda lebih sesuai daripada promosi tiket langsung.
5. **Musiman dan kesinambungan.** Rute pengumpan Wakatobi hanya aktif 6 bulan pada 2025, Toraja 8–9 bulan, dan Sorong–Nabire 6 bulan. Kalender promosi destinasi ini perlu diselaraskan dengan bulan ketika rute pengumpan beroperasi.
6. **Hub penopang luar Jawa.** Makassar menghubungkan Sulawesi, Maluku Utara, dan Papua; Balikpapan menghubungkan Berau; Medan menghubungkan Banda Aceh; Bali menghubungkan Labuan Bajo. Untuk Pasar Potensial di luar Jawa, promosi destinasi di wilayahnya dapat memakai hub ini.
7. **Perjalanan di dalam Jawa.** Untuk koridor Jawa (Borobudur–Yogyakarta–Prambanan, Bromo, Greater Jakarta), kereta dan jalan menjadi alternatif utama bagi wisnus; data penerbangan di sini terutama menunjukkan kapasitas, bukan satu-satunya moda.

## 8. Hal yang belum tersedia atau perlu dicatat

- Waktu dan frekuensi penyeberangan ke Wakatobi, Morotai, Pulau Weh, dan Derawan belum tersedia di basis data proyek.
- Tidak ada data pangsa wisnus dalam penumpang rute; angka rute mencakup semua penumpang.
- Jadwal akhir 2026 (WhatFliesWhere dan Hubud) menunjukkan perubahan dibanding realisasi 2025, misalnya rute domestik Bandung yang kembali dibuka dan CGK–Berau 3 penerbangan per hari. Jadwal ini adalah pembanding, bukan realisasi.
- Folder laporan versi terbaru tim di Google Drive tidak dibuka dalam pekerjaan ini; pencocokan dengan isi laporan tersebut perlu dilakukan saat memadukan ke Subbab 3.3.

## Sumber

1. Kementerian Perhubungan. Statistik Angkutan Udara Tahun 2023. Jakarta: Kementerian Perhubungan. Tabel jumlah penumpang per rute dalam negeri (PP).
2. Kementerian Perhubungan. Statistik Angkutan Udara Tahun 2022. Jakarta: Kementerian Perhubungan. Tabel jumlah penumpang per rute dalam negeri (PP).
3. Kementerian Perhubungan. Statistik Angkutan Udara Tahun 2024. Jakarta: Kementerian Perhubungan. Tabel jumlah penumpang, penerbangan, dan faktor muat per rute dalam negeri (PP).
4. Kementerian Perhubungan. Statistik Angkutan Udara Tahun 2025. Jakarta: Kementerian Perhubungan. Tabel jumlah penumpang, penerbangan, kapasitas kursi, dan faktor muat per rute dalam negeri (PP).
5. Kementerian Perhubungan. Statistik Angkutan Udara Tahun 2025. Jakarta: Kementerian Perhubungan. Penumpang domestik per bandara; disalin pada Teable `gerbang_kapasitas_realisasi`.
6. Direktorat Jenderal Perhubungan Udara. Rute terdaftar per bandara. Diakses 27 November 2026. Teable `gerbang_jadwal_rute_terdaftar`.
7. WhatFliesWhere. Jadwal penerbangan nonstop per bandara, 27 November–3 Desember 2026. Halaman diperbarui 10 September–27 November 2026.
8. ASDP. Siaran pers 22 Agustus 2024. Layanan penyeberangan Sorong–Waisai; dicatat pada Teable `gerbang_master_spesifikasi`.
9. Teable `gerbang_waktu_tempuh_dtw`. Waktu tempuh bandara ke daya tarik wisata (Google Maps, 27 November 2026).
