# Analisis Pangsa Pasar 4 Kompetitor ASEAN: Singapura, Malaysia, Thailand, dan Vietnam

**Pertanyaan Galih (25 Desember 2026):** negara asal mana yang banyak berkunjung ke Singapura, Malaysia, Thailand, dan Vietnam, dan negara mana yang pangsa pasarnya paling potensial diambil oleh Indonesia?

**Status:** analisis kerja untuk ditinjau, bukan keputusan tim. Semua data Teable hanya dibaca. Tidak ada baris Teable yang ditambah, diubah, atau dihapus.

**Berkas pendukung di folder ini:**
- \`hitung_pangsa.py\`: skrip perhitungan.
- \`hasil_hitung.md\` dan \`hasil_hitung.json\`: keluaran lengkap skrip.
- \`matriks_5_negara_asean.csv\`: matriks 5 negara tujuan, 2024 dan 2025, untuk 15 pasar prioritas dan pasar di luar 15.
- \`raw/\`: ekspor read-only dari Teable.

---

## 1. Ringkasan eksekutif

1. **Kolam kunjungan 5 negara ASEAN ini besar, tetapi porsi Indonesia kecil.** Pada 2025, total kunjungan yang tercatat di kelima negara tujuan mencapai 128.638.710. Porsi Indonesia hanya **11,96%**, sedangkan Malaysia 32,80%, Thailand 25,63%, Vietnam 16,46%, dan Singapura 13,15%. Angka Malaysia mencakup pelintas batas harian (*excursionist*), sehingga porsi Malaysia tampak lebih besar (lihat bagian 2).
2. **Di dalam 15 pasar prioritas, peluang merebut pangsa terbesar ada pada Tiongkok, Korea Selatan, India, dan Rusia.** Pada 2025, pangsa Indonesia di antara 5 tujuan hanya 7,13% (Tiongkok), 6,60% (Korea Selatan), 10,90% (India), dan 7,27% (Rusia). Selisih terhadap pemimpin ASEAN masing-masing 3,94 juta, 3,83 juta, 1,75 juta, dan 1,68 juta kunjungan. Jepang menyusul dengan pangsa 11,42% dan selisih 0,71 juta.
3. **Singapura sebagai pasar asal memiliki kolam terbesar, tetapi angkanya didominasi pelintas batas harian ke Malaysia.** Warga Singapura tercatat 21,08 juta kali sebagai *visitor* di Malaysia pada 2025, dan 55,7% di antaranya adalah pelintas harian. Jika Malaysia dihitung hanya untuk wisatawan menginap (perkiraan 9,34 juta), pangsa Indonesia naik dari 6,37% menjadi sekitar 12,48%. Pasar ini lebih tepat dibaca sebagai peluang kunjungan singkat atau gabungan dua destinasi, bukan pasar yang bisa direbut langsung dalam jumlah sebesar angka *visitor*.
4. **Australia adalah satu-satunya pasar prioritas yang dipimpin Indonesia** (pangsa 35,99% pada 2025). Belanda turun dari peringkat 1 pada 2024 menjadi peringkat 2 pada 2025 karena kunjungan Belanda ke Indonesia turun 18,7%.
5. **Di luar 15 target, kandidat pasar baru yang paling menonjol adalah Filipina dan Taiwan.** Filipina tercatat 2,53 juta kunjungan di 4 kompetitor pada 2025, sedangkan ke Indonesia hanya 246.728 (pangsa 8,89%). Taiwan tercatat 3,09 juta di 4 kompetitor, tetapi BPS tidak lagi merinci Taiwan sejak publikasi 2025. Sebagai pembanding, publikasi BPS 2024 mencatat Taiwan 183.341 kunjungan pada 2024 (versi awal). Kanada, Italia, Swiss, dan Spanyol juga merupakan pasar udara dengan pangsa Indonesia yang masih rendah sampai sedang.
6. **Pelintas batas darat tidak realistis dikejar langsung.** Brunei (ke Malaysia), Laos, dan Kamboja (ke Thailand dan Vietnam) sebagian besar bergerak lewat darat. Kunjungan mereka ke Indonesia kecil atau tidak dirinci BPS.

---

## 2. Sumber data dan catatan definisi

| Negara tujuan | Ukuran yang dipakai | 2024 penuh | 2025 penuh | Sumber di Teable |
|---|---|---:|---:|---|
| Singapura | *International Visitor Arrivals* (IVA) menurut tempat tinggal | 16.526.344 | 16.912.560 | \`stat_wisman_kompetitor_asean\` (STB), dataset \`stb-2026-kunjungan-wisman-singapura-04\` |
| Malaysia | *Visitor arrivals* = wisatawan menginap (*tourist*) + pelintas harian (*excursionist*) | 37.961.485 | 42.196.892 | \`stat_wisman_kompetitor_asean\` (Tourism Malaysia), dataset \`tourism-malaysia-2026-kunjungan-wisman-04\` dan \`-05\` |
| Thailand | Kedatangan wisatawan internasional (*international tourist arrivals*, angka sementara/P) | 35.545.714 | 32.974.321 | \`stat_wisman_kompetitor_asean\` (MOTS), dataset \`mots-2026-kunjungan-wisman-thailand-04\` |
| Vietnam | *International visitors*; pada 2025: udara 17.840.142, darat 3.053.902, laut 273.947 | 17.583.901 | 21.168.291 | \`stat_wisman_kompetitor_asean\` (VNAT), dataset \`vnat-2026-kunjungan-wisman-04\` |
| Indonesia | Kunjungan wisman menurut kebangsaan | 13.886.678 (2024 revisi) | 15.386.646 | \`stat_wisman\`, BPS *Statistik Kunjungan Wisatawan Mancanegara 2025*, Lampiran 5, hlm. 76 |

Catatan definisi yang wajib dibaca bersama tabel:

- **Malaysia mencampur wisatawan menginap dan pelintas harian.** Pada 2025, dari 42.196.892 *visitor*, sebanyak 26.613.597 (63,1%) adalah wisatawan menginap dan 15.583.295 (36,9%) pelintas harian. Pangsa pelintas harian per pasar asal hanya dipublikasikan untuk 5 pasar: Singapura 55,7%, Brunei 35,2%, Thailand 31,2%, Tiongkok 14,9%, dan Indonesia 12,0%. Untuk pasar lain, pemisahan ini tidak tersedia, sehingga angka Malaysia dipakai apa adanya dan diberi catatan.
- **Satuan hitung adalah kunjungan, bukan orang.** Satu wisatawan yang mengunjungi dua negara ASEAN dalam satu perjalanan tercatat di kedua negara. Karena itu, "total 5 negara" adalah jumlah kunjungan tercatat, bukan jumlah wisatawan unik.
- **Pangsa Indonesia** = kunjungan ke Indonesia ÷ jumlah kunjungan tercatat di negara tujuan yang dibandingkan. Angka ini **bukan** pangsa dari seluruh perjalanan keluar negeri (*outbound*) negara asal tersebut.
- **Cakupan negara asal berbeda antarnegara tujuan.** Thailand merinci 91 negara, Singapura 42 pasar bernama, Malaysia 45, dan Vietnam hanya 29 negara bernama. Jika suatu negara asal tidak dirinci, sel ditulis **t.d.** (tidak dirinci), bukan nol. Total dan pangsa untuk baris seperti itu hanya mencakup tujuan yang datanya ada.
- **Periode dipisahkan tegas.** Tabel utama memakai tahun penuh 2024 dan tahun penuh 2025. Data 2026 yang masih parsial (Januari–September atau Januari–Oktober) tidak dipakai dalam perhitungan.
- **Indonesia 2024 memakai angka revisi**, yaitu kolom 2024 pada publikasi BPS 2025 (total 13.886.678). Publikasi BPS 2024 mencatat total 13.902.420 (versi awal).
- **Taiwan dan Hong Kong** dirinci pada publikasi BPS 2024 (Taiwan 183.341; Hong Kong 56.302 untuk tahun 2024, versi awal), tetapi **tidak dirinci** pada publikasi BPS 2025, baik untuk 2024 revisi maupun 2025. Karena itu, pangsa Indonesia untuk Taiwan dan Hong Kong tidak dihitung pada basis 2025.
- **Polandia, Kazakhstan, Laos, dan Kamboja** tidak dirinci BPS sebagai kebangsaan tersendiri. Polandia kemungkinan tercakup dalam "Eropa Timur Lainnya", sedangkan Laos dan Kamboja dalam "Asean Lainnya". Angka Indonesia untuk pasar-pasar ini ditulis t.d.
- **Pemeriksaan silang:** tabel ringkas \`kompetitor_pasar_utama_v1\` hanya memuat 2024 (Singapura 30, Malaysia 30, Thailand 30, Vietnam 29 baris), dengan angka 2025 di kolom catatan. Seluruh 119 baris untuk 4 kompetitor cocok dengan data rinci 2024 dan 2025. Tidak ada duplikat pada 4 kompetitor tersebut. Dataset rinci versi \`-01\`/\`-02\` dan \`-04\` juga identik untuk tahun penuh.

---

## 3. Bagian A — Negara asal wisatawan terbanyak per kompetitor

Pangsa dihitung terhadap total resmi masing-masing negara tujuan. Kolom Indonesia memakai BPS 2024 revisi dan BPS 2025.

### 3.1 Singapura (IVA menurut tempat tinggal)

| Peringkat | 2024 | Kunjungan | Pangsa (%) | 2025 | Kunjungan | Pangsa (%) |
|---:|---|---:|---:|---|---:|---:|
| 1 | Tiongkok | 3.080.054 | 18,64 | Tiongkok | 3.100.156 | 18,33 |
| 2 | Indonesia | 2.489.630 | 15,06 | Indonesia | 2.439.845 | 14,43 |
| 3 | India | 1.196.600 | 7,24 | Malaysia | 1.275.394 | 7,54 |
| 4 | Malaysia | 1.185.894 | 7,18 | Australia | 1.267.460 | 7,49 |
| 5 | Australia | 1.174.372 | 7,11 | India | 1.207.200 | 7,14 |
| 6 | Filipina | 778.819 | 4,71 | Filipina | 726.091 | 4,29 |
| 7 | Amerika Serikat | 692.434 | 4,19 | Amerika Serikat | 716.973 | 4,24 |
| 8 | Korea Selatan | 594.752 | 3,60 | Jepang | 627.513 | 3,71 |
| 9 | Inggris | 579.516 | 3,51 | Inggris | 587.359 | 3,47 |
| 10 | Jepang | 572.961 | 3,47 | Korea Selatan | 587.010 | 3,47 |
| 11 | Taiwan | 403.380 | 2,44 | Taiwan | 422.688 | 2,50 |
| 12 | Thailand | 395.497 | 2,39 | Thailand | 386.490 | 2,29 |
| 13 | Vietnam | 393.233 | 2,38 | Jerman | 356.381 | 2,11 |
| 14 | Jerman | 339.954 | 2,06 | Vietnam | 344.288 | 2,04 |
| 15 | Hong Kong | 331.728 | 2,01 | Hong Kong | 337.652 | 2,00 |

### 3.2 Malaysia (*visitor* = wisatawan menginap + pelintas harian)

| Peringkat | 2024 | Kunjungan | Pangsa (%) | 2025 | Kunjungan | Pangsa (%) |
|---:|---|---:|---:|---|---:|---:|
| 1 | Singapura | 18.855.680 | 49,67 | Singapura | 21.076.783 | 49,95 |
| 2 | Indonesia | 4.145.127 | 10,92 | Tiongkok | 4.661.878 | 11,05 |
| 3 | Tiongkok | 3.725.894 | 9,81 | Indonesia | 4.266.358 | 10,11 |
| 4 | Thailand | 2.268.182 | 5,97 | Thailand | 2.501.009 | 5,93 |
| 5 | Brunei | 1.732.119 | 4,56 | Brunei | 1.588.615 | 3,76 |
| 6 | India | 1.365.387 | 3,60 | India | 1.565.194 | 3,71 |
| 7 | Filipina | 571.533 | 1,51 | Filipina | 616.338 | 1,46 |
| 8 | Korea Selatan | 553.165 | 1,46 | Korea Selatan | 558.503 | 1,32 |
| 9 | Australia | 447.785 | 1,18 | Australia | 496.940 | 1,18 |
| 10 | Taiwan | 423.117 | 1,11 | Taiwan | 445.635 | 1,06 |
| 11 | Inggris | 390.035 | 1,03 | Inggris | 429.974 | 1,02 |
| 12 | Jepang | 367.182 | 0,97 | Jepang | 416.492 | 0,99 |
| 13 | Vietnam | 366.525 | 0,97 | Vietnam | 331.074 | 0,78 |
| 14 | Amerika Serikat | 304.880 | 0,80 | Amerika Serikat | 330.149 | 0,78 |
| 15 | Prancis | 183.872 | 0,48 | Bangladesh | 281.492 | 0,67 |

Catatan: Singapura menyumbang sekitar separuh *visitor* Malaysia, dan 55,7% dari *visitor* Singapura pada 2025 adalah pelintas harian.

### 3.3 Thailand (kedatangan wisatawan internasional, P)

| Peringkat | 2024 | Kunjungan | Pangsa (%) | 2025 | Kunjungan | Pangsa (%) |
|---:|---|---:|---:|---|---:|---:|
| 1 | Tiongkok | 6.733.162 | 18,94 | Malaysia | 4.520.856 | 13,71 |
| 2 | Malaysia | 4.952.078 | 13,93 | Tiongkok | 4.473.992 | 13,57 |
| 3 | India | 2.129.149 | 5,99 | India | 2.487.319 | 7,54 |
| 4 | Korea Selatan | 1.868.945 | 5,26 | Rusia | 1.898.837 | 5,76 |
| 5 | Rusia | 1.745.327 | 4,91 | Korea Selatan | 1.555.227 | 4,72 |
| 6 | Laos | 1.124.202 | 3,16 | Jepang | 1.091.227 | 3,31 |
| 7 | Taiwan | 1.089.910 | 3,07 | Inggris | 1.083.162 | 3,28 |
| 8 | Jepang | 1.050.904 | 2,96 | Amerika Serikat | 1.081.929 | 3,28 |
| 9 | Amerika Serikat | 1.030.733 | 2,90 | Taiwan | 987.633 | 3,00 |
| 10 | Singapura | 1.009.640 | 2,84 | Singapura | 967.341 | 2,93 |
| 11 | Vietnam | 984.248 | 2,77 | Jerman | 965.898 | 2,93 |
| 12 | Inggris | 965.862 | 2,72 | Laos | 868.368 | 2,63 |
| 13 | Indonesia | 876.610 | 2,47 | Prancis | 816.935 | 2,48 |
| 14 | Hong Kong | 876.076 | 2,46 | Australia | 808.682 | 2,45 |
| 15 | Jerman | 873.364 | 2,46 | Indonesia | 787.524 | 2,39 |

Catatan: kunjungan Tiongkok ke Thailand turun 33,6% dari 2024 ke 2025, sehingga Malaysia menjadi pasar asal terbesar Thailand pada 2025.

### 3.4 Vietnam (*international visitors*)

| Peringkat | 2024 | Kunjungan | Pangsa (%) | 2025 | Kunjungan | Pangsa (%) |
|---:|---|---:|---:|---|---:|---:|
| 1 | Korea Selatan | 4.568.941 | 25,98 | Tiongkok | 5.282.002 | 24,95 |
| 2 | Tiongkok | 3.738.126 | 21,26 | Korea Selatan | 4.331.411 | 20,46 |
| 3 | Taiwan | 1.288.861 | 7,33 | Taiwan | 1.231.510 | 5,82 |
| 4 | Amerika Serikat | 779.795 | 4,43 | Amerika Serikat | 848.727 | 4,01 |
| 5 | Jepang | 711.464 | 4,05 | Jepang | 814.169 | 3,85 |
| 6 | India | 501.427 | 2,85 | India | 746.480 | 3,53 |
| 7 | Malaysia | 495.383 | 2,82 | Rusia | 689.714 | 3,26 |
| 8 | Australia | 490.880 | 2,79 | Kamboja | 687.132 | 3,25 |
| 9 | Kamboja | 474.580 | 2,70 | Malaysia | 573.716 | 2,71 |
| 10 | Thailand | 418.054 | 2,38 | Australia | 548.471 | 2,59 |
| 11 | Singapura | 347.495 | 1,98 | Filipina | 482.173 | 2,28 |
| 12 | Inggris | 306.194 | 1,74 | Thailand | 457.775 | 2,16 |
| 13 | Prancis | 278.943 | 1,59 | Singapura | 401.420 | 1,90 |
| 14 | Filipina | 265.947 | 1,51 | Inggris | 368.318 | 1,74 |
| 15 | Jerman | 249.517 | 1,42 | Prancis | 337.729 | 1,60 |

Catatan: VNAT hanya merinci 29 negara asal. Hong Kong, Arab Saudi, dan Uni Emirat Arab tidak dirinci.

---

## 4. Bagian B — Matriks 5 negara ASEAN, Kelompok 1: 15 pasar prioritas Indonesia

Daftar 15 pasar prioritas mengikuti \`m03_negara\` (negara sasaran): Malaysia, Australia, Singapura, Tiongkok, India, Korea Selatan, Inggris, Amerika Serikat, Jepang, Prancis, Jerman, Belanda, Rusia, Arab Saudi, dan Uni Emirat Arab.

**Catatan khusus lintas batas:** Malaysia dan Singapura adalah pasar asal sekaligus kompetitor dan tetangga. Untuk pasar asal Singapura, tujuan Singapura tidak dihitung. Untuk pasar asal Malaysia, tujuan Malaysia tidak dihitung. Arus Singapura–Malaysia didominasi pelintas batas darat.

### 4.1 Tahun 2025 (tahun penuh), diurutkan menurut selisih terhadap pemimpin

| Pasar asal | Singapura | Malaysia | Thailand | Vietnam | Indonesia | Total tercatat | Pangsa Indonesia (%) | Pemimpin | Selisih terhadap pemimpin | Peringkat Indonesia |
|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---|
| Singapura | — (asal) | 21.076.783 | 967.341 | 401.420 | 1.526.438 | 23.971.982 | 6,37 | Malaysia | 19.550.345 | 2 dari 4 |
| Tiongkok | 3.100.156 | 4.661.878 | 4.473.992 | 5.282.002 | 1.344.074 | 18.862.102 | 7,13 | Vietnam | 3.937.928 | 5 dari 5 |
| Korea Selatan | 587.010 | 558.503 | 1.555.227 | 4.331.411 | 496.862 | 7.529.013 | 6,60 | Vietnam | 3.834.549 | 5 dari 5 |
| Malaysia | 1.275.394 | — (asal) | 4.520.856 | 573.716 | 2.639.749 | 9.009.715 | 29,30 | Thailand | 1.881.107 | 2 dari 4 |
| India | 1.207.200 | 1.565.194 | 2.487.319 | 746.480 | 734.490 | 6.740.683 | 10,90 | Thailand | 1.752.829 | 5 dari 5 |
| Rusia | 69.167 | 139.733 | 1.898.837 | 689.714 | 219.162 | 3.016.613 | 7,27 | Thailand | 1.679.675 | 3 dari 5 |
| Jepang | 627.513 | 416.492 | 1.091.227 | 814.169 | 380.079 | 3.329.480 | 11,42 | Thailand | 711.148 | 5 dari 5 |
| Jerman | 356.381 | 188.928 | 965.898 | 291.039 | 287.596 | 2.089.842 | 13,76 | Thailand | 678.302 | 4 dari 5 |
| Inggris | 587.359 | 429.974 | 1.083.162 | 368.318 | 412.902 | 2.881.715 | 14,33 | Thailand | 670.260 | 4 dari 5 |
| Amerika Serikat | 716.973 | 330.149 | 1.081.929 | 848.727 | 412.115 | 3.389.893 | 12,16 | Thailand | 669.814 | 4 dari 5 |
| Prancis | 196.657 | 228.173 | 816.935 | 337.729 | 367.904 | 1.947.398 | 18,89 | Thailand | 449.031 | 2 dari 5 |
| Uni Emirat Arab | 102.537 | 7.682 | 172.979 | t.d. | 11.293 | 294.491 | 3,83 | Thailand | 161.686 | 3 dari 4 |
| Arab Saudi | 30.935 | 59.080 | 213.055 | t.d. | 156.318 | 459.388 | 34,03 | Thailand | 56.737 | 2 dari 4 |
| Belanda | 97.509 | 99.267 | 284.343 | 91.709 | 251.941 | 824.769 | 30,55 | Thailand | 32.402 | 2 dari 5 |
| Australia | 1.267.460 | 496.940 | 808.682 | 548.471 | 1.754.791 | 4.876.344 | 35,99 | **Indonesia** | 0 | 1 dari 5 |

Catatan: untuk Uni Emirat Arab dan Arab Saudi, Vietnam tidak merinci negara tersebut, sehingga total dan pangsa hanya mencakup 4 tujuan.

**Uji kepekaan Malaysia (hanya wisatawan menginap, 2025):**
- Pasar asal Singapura: perkiraan wisatawan menginap Singapura ke Malaysia = 21.076.783 × 44,3% = 9.337.015. Dengan angka ini, total tercatat menjadi 12.232.214 dan pangsa Indonesia menjadi sekitar **12,48%**. Selisih terhadap Malaysia masih sekitar 7,81 juta.
- Pasar asal Tiongkok: perkiraan wisatawan menginap Tiongkok ke Malaysia = 4.661.878 × 85,1% = 3.967.258. Pangsa Indonesia menjadi sekitar **7,40%**, hampir sama dengan basis *visitor* (7,13%). Pemimpin tetap Vietnam.

### 4.2 Tahun 2024 (tahun penuh; Indonesia = BPS 2024 revisi)

| Pasar asal | Singapura | Malaysia | Thailand | Vietnam | Indonesia | Total tercatat | Pangsa Indonesia (%) | Pemimpin | Selisih terhadap pemimpin | Peringkat Indonesia |
|---|---:|---:|---:|---:|---:|---:|---:|---|---:|---|
| Singapura | — (asal) | 18.855.680 | 1.009.640 | 347.495 | 1.405.298 | 21.618.113 | 6,50 | Malaysia | 17.450.382 | 2 dari 4 |
| Tiongkok | 3.080.054 | 3.725.894 | 6.733.162 | 3.738.126 | 1.197.534 | 18.474.770 | 6,48 | Thailand | 5.535.628 | 5 dari 5 |
| Korea Selatan | 594.752 | 553.165 | 1.868.945 | 4.568.941 | 435.975 | 8.021.778 | 5,43 | Vietnam | 4.132.966 | 5 dari 5 |
| Malaysia | 1.185.894 | — (asal) | 4.952.078 | 495.383 | 2.270.556 | 8.903.911 | 25,50 | Thailand | 2.681.522 | 2 dari 4 |
| Rusia | 60.811 | 130.998 | 1.745.327 | 232.300 | 180.125 | 2.349.561 | 7,67 | Thailand | 1.565.202 | 3 dari 5 |
| India | 1.196.600 | 1.365.387 | 2.129.149 | 501.427 | 710.207 | 5.902.770 | 12,03 | Thailand | 1.418.942 | 4 dari 5 |
| Jepang | 572.961 | 367.182 | 1.050.904 | 711.464 | 338.900 | 3.041.411 | 11,14 | Thailand | 712.004 | 5 dari 5 |
| Amerika Serikat | 692.434 | 304.880 | 1.030.733 | 779.795 | 415.883 | 3.223.725 | 12,90 | Thailand | 614.850 | 4 dari 5 |
| Jerman | 339.954 | 170.712 | 873.364 | 249.517 | 280.997 | 1.914.544 | 14,68 | Thailand | 592.367 | 3 dari 5 |
| Inggris | 579.516 | 390.035 | 965.862 | 306.194 | 391.806 | 2.633.413 | 14,88 | Thailand | 574.056 | 3 dari 5 |
| Prancis | 189.163 | 183.872 | 720.806 | 278.943 | 346.436 | 1.719.220 | 20,15 | Thailand | 374.370 | 2 dari 5 |
| Uni Emirat Arab | 92.528 | 7.089 | 169.927 | t.d. | 9.038 | 278.582 | 3,24 | Thailand | 160.889 | 3 dari 4 |
| Arab Saudi | 28.396 | 68.382 | 228.032 | t.d. | 135.560 | 460.370 | 29,45 | Thailand | 92.472 | 2 dari 4 |
| Australia | 1.174.372 | 447.785 | 775.010 | 490.880 | 1.671.166 | 4.559.213 | 36,65 | **Indonesia** | 0 | 1 dari 5 |
| Belanda | 95.517 | 92.594 | 261.467 | 78.043 | 309.805 | 837.426 | 36,99 | **Indonesia** | 0 | 1 dari 5 |

### 4.3 Perubahan 2024 ke 2025 per pasar prioritas

| Pasar asal | Singapura | Malaysia | Thailand | Vietnam | Indonesia |
|---|---:|---:|---:|---:|---:|
| Malaysia | +7,5% | — (asal) | −8,7% | +15,8% | +16,3% |
| Australia | +7,9% | +11,0% | +4,3% | +11,7% | +5,0% |
| Singapura | — (asal) | +11,8% | −4,2% | +15,5% | +8,6% |
| Tiongkok | +0,7% | +25,1% | −33,6% | +41,3% | +12,2% |
| India | +0,9% | +14,6% | +16,8% | +48,9% | +3,4% |
| Korea Selatan | −1,3% | +1,0% | −16,8% | −5,2% | +14,0% |
| Inggris | +1,4% | +10,2% | +12,1% | +20,3% | +5,4% |
| Amerika Serikat | +3,5% | +8,3% | +5,0% | +8,8% | −0,9% |
| Jepang | +9,5% | +13,4% | +3,8% | +14,4% | +12,2% |
| Prancis | +4,0% | +24,1% | +13,3% | +21,1% | +6,2% |
| Jerman | +4,8% | +10,7% | +10,6% | +16,6% | +2,3% |
| Belanda | +2,1% | +7,2% | +8,7% | +17,5% | −18,7% |
| Rusia | +13,7% | +6,7% | +8,8% | +196,9% | +21,7% |
| Arab Saudi | +8,9% | −13,6% | −6,6% | t.d. | +15,3% |
| Uni Emirat Arab | +10,8% | +8,4% | +1,8% | t.d. | +25,0% |

Pembacaan: Indonesia tumbuh lebih cepat daripada beberapa kompetitor untuk Korea Selatan, Malaysia, Arab Saudi, dan Uni Emirat Arab. Sebaliknya, untuk India, Jerman, Inggris, Prancis, Amerika Serikat, dan Belanda, pertumbuhan Indonesia tertinggal dari sebagian besar kompetitor. Vietnam melonjak untuk Rusia (+196,9%), India (+48,9%), dan Tiongkok (+41,3%).

---

## 5. Bagian C — Matriks Kelompok 2: pasar besar di luar 15 target

### 5.1 Tahun 2025

| Pasar asal | Singapura | Malaysia | Thailand | Vietnam | Jumlah 4 kompetitor (tercatat) | Jumlah kompetitor yang merinci | Indonesia | Pangsa Indonesia (%) | Jenis arus |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Thailand | 386.490 | 2.501.009 | — (asal) | 457.775 | 3.345.274 | 3 | 112.137 | 3,24 | ASEAN; sebagian lintas darat ke Malaysia (31,2% pelintas harian) |
| Taiwan | 422.688 | 445.635 | 987.633 | 1.231.510 | 3.087.466 | 4 | t.d. | t.d. | Udara, jarak menengah |
| Filipina | 726.091 | 616.338 | 704.575 | 482.173 | 2.529.177 | 4 | 246.728 | 8,89 | Udara, ASEAN |
| Brunei | 56.125 | 1.588.615 | 15.116 | t.d. | 1.659.856 | 3 | 31.797 | 1,88 | Lintas batas darat ke Malaysia (35,2% pelintas harian) |
| Vietnam | 344.288 | 331.074 | 660.386 | — (asal) | 1.335.748 | 3 | 87.398 | 6,14 | ASEAN, terutama udara |
| Myanmar | 169.655 | 235.490 | 688.678 | t.d. | 1.093.823 | 3 | 57.147 | 4,97 | Sebagian darat ke Thailand |
| Laos | t.d. | 31.759 | 868.368 | 179.340 | 1.079.467 | 3 | t.d. | t.d. | Lintas batas darat |
| Kamboja | t.d. | 78.246 | 253.557 | 687.132 | 1.018.935 | 3 | t.d. | t.d. | Lintas batas darat |
| Hong Kong | 337.652 | t.d. | 643.158 | t.d. | 980.810 | 2 | t.d. | t.d. | Udara, jarak menengah |
| Kanada | 153.800 | 112.432 | 263.954 | 173.391 | 703.577 | 4 | 97.558 | 12,18 | Udara, jarak jauh |
| Italia | 99.866 | 89.255 | 311.852 | 107.358 | 608.331 | 4 | 146.360 | 19,39 | Udara, jarak jauh |
| Bangladesh | 156.959 | 281.492 | 144.333 | t.d. | 582.784 | 3 | 19.329 | 3,21 | Udara, jarak menengah |
| Spanyol | 77.999 | 90.054 | 216.249 | 97.442 | 481.744 | 4 | 140.245 | 22,55 | Udara, jarak jauh |
| Israel | 23.825 | t.d. | 410.125 | t.d. | 433.950 | 2 | t.d. | t.d. | Udara; hubungan diplomatik perlu dicek |
| Selandia Baru | 165.082 | 62.305 | 101.137 | 57.128 | 385.652 | 4 | 181.081 | 31,95 | Udara; Indonesia pemimpin |
| Swiss | 95.812 | 35.928 | 194.911 | 39.875 | 366.526 | 4 | 60.616 | 14,19 | Udara, jarak jauh |
| Polandia | t.d. | 53.227 | 237.570 | 72.928 | 363.725 | 3 | t.d. | t.d. | Udara, jarak jauh |
| Swedia | 33.360 | 25.658 | 236.833 | 39.499 | 335.350 | 4 | 38.719 | 10,35 | Udara, jarak jauh |
| Pakistan | 22.591 | 135.867 | 94.055 | t.d. | 252.513 | 3 | 36.348 | 12,58 | Udara, jarak menengah |
| Kazakhstan | t.d. | 43.645 | 166.620 | t.d. | 210.265 | 2 | t.d. | t.d. | Udara, jarak menengah–jauh |

Pangsa Indonesia untuk Thailand, Vietnam, Brunei, dan Myanmar dihitung dari tujuan yang tercatat (negara asal tidak dihitung sebagai tujuan bagi dirinya sendiri).

### 5.2 Tahun 2024 (Indonesia = BPS 2024 revisi, kecuali disebut lain)

| Pasar asal | Singapura | Malaysia | Thailand | Vietnam | Jumlah 4 kompetitor (tercatat) | Indonesia | Pangsa Indonesia (%) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Taiwan | 403.380 | 423.117 | 1.089.910 | 1.288.861 | 3.205.268 | 183.341* | 5,41* |
| Thailand | 395.497 | 2.268.182 | — (asal) | 418.054 | 3.081.733 | 118.193 | 3,69 |
| Filipina | 778.819 | 571.533 | 598.124 | 265.947 | 2.214.423 | 238.410 | 9,72 |
| Brunei | 58.020 | 1.732.119 | 16.188 | t.d. | 1.806.327 | 19.811 | 1,08 |
| Vietnam | 393.233 | 366.525 | 984.248 | — (asal) | 1.744.006 | 104.901 | 5,67 |
| Laos | t.d. | 26.085 | 1.124.202 | 148.655 | 1.298.942 | t.d. | t.d. |
| Hong Kong | 331.728 | t.d. | 876.076 | t.d. | 1.207.804 | 56.302* | 4,45* |
| Kamboja | t.d. | 77.342 | 553.060 | 474.580 | 1.104.982 | t.d. | t.d. |
| Myanmar | 149.279 | 147.133 | 546.629 | t.d. | 843.041 | 49.218 | 5,52 |
| Kanada | 138.526 | 98.887 | 251.336 | 152.527 | 641.276 | 87.881 | 12,05 |
| Italia | 91.016 | 79.501 | 267.474 | 88.912 | 526.903 | 131.151 | 19,93 |
| Spanyol | 68.574 | 70.580 | 207.710 | 91.370 | 438.234 | 141.400 | 24,39 |
| Selandia Baru | 157.459 | 57.026 | 96.733 | 47.963 | 359.181 | 159.205 | 30,71 |
| Swiss | 89.967 | 31.169 | 184.046 | 33.584 | 338.766 | 58.128 | 14,65 |
| Polandia | t.d. | 40.129 | 180.722 | 51.157 | 272.008 | t.d. | t.d. |
| Kazakhstan | t.d. | 39.159 | 195.089 | t.d. | 234.248 | t.d. | t.d. |

\* Angka Indonesia untuk Taiwan dan Hong Kong berasal dari publikasi BPS 2024 (versi awal), karena publikasi BPS 2025 tidak merinci keduanya. Angka ini hanya pembanding kasar dan tidak dicampur dengan basis revisi. Untuk Hong Kong, pangsa hanya dihitung atas Singapura, Thailand, dan Indonesia.

---

## 6. Bagian D — Alasan wisatawan memilih kompetitor dan celah bagi Indonesia

Sumber: \`kompetitor_minat_alasan_v1\` (KMA-SG-01 s.d. 06, KMA-MY-01 s.d. 06, KMA-TH-01 s.d. 07, KMA-VN-01 s.d. 05).

| Kompetitor | Alasan dan daya tarik utama (data tercatat) | Celah bagi Indonesia |
|---|---|---|
| Singapura | Pertumbuhan belanja tercepat pada kategori *sightseeing, entertainment & gaming* (+25% Jan–Sep 2024; +15% Jan–Sep 2025). Kuliner tumbuh +15% pada Jan–Sep 2025. Konser global, Formula 1, dan Singapore Art Week. Atraksi keluarga (Gardens by the Bay, Sentosa, Mandai). Hub MICE dan pelabuhan awal kapal pesiar. Pasar penyumbang penerimaan terbesar Jan–Sep 2025: Tiongkok S$3,68 miliar, Indonesia S$2,09 miliar, Australia S$1,54 miliar. | Singapura adalah hub udara utama kawasan. Indonesia dapat menawarkan paket gabungan dua destinasi: kota-hub ditambah alam, bahari, dan resor. Celah ini paling relevan untuk pasar yang banyak singgah di Singapura, seperti Tiongkok, India, Filipina, dan Australia. |
| Malaysia | Struktur belanja wisman 2024: belanja 37,4%, akomodasi 18,1%, kuliner 16,1%, wisata medis 4,7%. Kuliner tumbuh +52,5%. Bebas visa untuk Tiongkok dan India serta kapasitas kursi mingguan naik 10,9% mendorong total belanja ke RM106,8 miliar. | Kuliner halal multikultural dan wisata medis adalah kekuatan khas Malaysia, terutama bagi wisatawan Indonesia sendiri. Bagi pasar udara seperti Tiongkok dan India, Indonesia dapat bersaing lewat alam, bahari, dan budaya, serta paket gabungan melalui Kuala Lumpur. |
| Thailand | Struktur belanja wisman 2025: akomodasi dan resor 35,0%, kuliner 21,6%, belanja 18,2%, transportasi lokal 10,5%. Lama tinggal rata-rata 9,89 hari. Pilar TAT: kuliner, belanja, olahraga dan kesehatan (*wellness*), kota sekunder, festival, dan wisata lokasi syuting. | Thailand unggul pada resor pantai, kuliner, dan paket bernilai. Indonesia memiliki produk sejenis (Bali dan destinasi bahari lain) dan dapat menonjolkan pengalaman alam, budaya, dan *wellness* yang berbeda. Thailand adalah pemimpin ASEAN untuk India, Rusia, Jepang, Jerman, Inggris, Amerika Serikat, Prancis, Belanda, Arab Saudi, dan Uni Emirat Arab. |
| Vietnam | Sekitar 60% kunjungan bertujuan liburan, 25% bisnis, 10% mengunjungi keluarga atau kerabat. Penghargaan destinasi warisan dunia 2025 (keenam kalinya) dan destinasi kuliner terbaik Asia 2025. Pantai dan resor dengan harga terjangkau disebut sebagai alasan dominasi Korea Selatan dan lonjakan Rusia. E-visa dan perluasan bebas visa mendorong kenaikan 20,4% ke 21,17 juta pada 2025, dengan 84,3% masuk lewat udara. | Vietnam adalah pemimpin untuk Korea Selatan dan Tiongkok pada 2025. Celah Indonesia ada pada nilai pengalaman bahari dan budaya, serta kemudahan akses. Catatan Vietnam soal tujuan kunjungan adalah perkiraan dari data dasar terakhir yang tersedia, bukan tabel tahunan rinci. |

Catatan: celah di atas adalah tafsiran dari data alasan dan struktur belanja. Data ini tidak mengukur perpindahan wisatawan antarnegara, sehingga tidak dapat dibaca sebagai bukti bahwa wisatawan akan berpindah.

---

## 7. Bagian E — Klasifikasi prioritas: siapa yang paling realistis direbut pangsanya

Klasifikasi ini adalah usulan analisis berdasarkan volume kolam, pangsa Indonesia, dan jenis arus. Klasifikasi ini belum mempertimbangkan belanja per wisatawan, konektivitas, atau kebijakan visa, dan bukan keputusan tim.

### 7.1 Tier 1 — Rebut pangsa di dalam 15 pasar prioritas

| Urutan usulan | Pasar | Kolam 5 tujuan 2025 | Pangsa Indonesia 2025 | Selisih terhadap pemimpin | Alasan |
|---:|---|---:|---:|---:|---|
| 1 | Tiongkok | 18.862.102 | 7,13% | 3.937.928 (Vietnam) | Kolam terbesar di luar lintas batas; Indonesia peringkat terakhir dari 5 |
| 2 | Korea Selatan | 7.529.013 | 6,60% | 3.834.549 (Vietnam) | Pangsa terendah di antara pasar non-lintas batas; Indonesia tumbuh +14,0% pada 2025 |
| 3 | India | 6.740.683 | 10,90% | 1.752.829 (Thailand) | Indonesia peringkat terakhir dari 5; pertumbuhan Indonesia hanya +3,4% |
| 4 | Rusia | 3.016.613 | 7,27% | 1.679.675 (Thailand) | Kolam besar, tetapi ada catatan kehati-hatian tinggal lama dan aktivitas usaha di Bali |
| 5 | Jepang | 3.329.480 | 11,42% | 711.148 (Thailand) | Indonesia peringkat terakhir dari 5 |
| 6 | Amerika Serikat, Jerman, Inggris | 2,09–3,39 juta | 12,16–14,33% | 0,67–0,68 juta (Thailand) | Selisih menengah; pertumbuhan Indonesia tertinggal atau negatif |
| 7 | Prancis | 1.947.398 | 18,89% | 449.031 (Thailand) | Indonesia peringkat 2 dari 5 |
| Khusus | Singapura | 23.971.982 (*visitor*) | 6,37% (*visitor*); sekitar 12,48% (wisatawan menginap di Malaysia) | 19.550.345 (*visitor*) | Didominasi pelintas harian ke Malaysia; lebih cocok untuk kunjungan singkat atau gabungan destinasi |
| Khusus | Malaysia | 9.009.715 | 29,30% | 1.881.107 (Thailand) | Tetangga; Indonesia sudah peringkat 2 dan tumbuh +16,3% |
| Pertahankan | Australia | 4.876.344 | 35,99% | 0 | Indonesia pemimpin |
| Pertahankan | Belanda, Arab Saudi | 824.769; 459.388 | 30,55%; 34,03% | 32.402; 56.737 | Indonesia dekat dengan pemimpin; Belanda turun 18,7% pada 2025 |
| Pantau | Uni Emirat Arab | 294.491 (tanpa Vietnam) | 3,83% | 161.686 (Thailand) | Pangsa rendah, tetapi kolam kecil; Indonesia tumbuh +25,0% |

### 7.2 Tier 2 — Kandidat pasar baru di luar 15 target (pasar udara)

| Urutan usulan | Pasar | Jumlah 4 kompetitor 2025 | Indonesia 2025 | Pangsa Indonesia | Catatan |
|---:|---|---:|---:|---:|---|
| 1 | Filipina | 2.529.177 | 246.728 | 8,89% | Kolam besar, jarak dekat, sudah tercatat BPS; pangsa rendah |
| 2 | Taiwan | 3.087.466 | t.d. (2024 versi awal: 183.341) | t.d. (2024 versi awal: 5,41%) | Kolam terbesar di luar 15; data Indonesia 2025 tidak dirinci BPS |
| 3 | Hong Kong | 980.810 (hanya Singapura + Thailand) | t.d. (2024 versi awal: 56.302) | t.d. | Kolam sebenarnya lebih besar karena Malaysia dan Vietnam tidak merinci |
| 4 | Kanada | 703.577 | 97.558 | 12,18% | Pasar jarak jauh |
| 5 | Italia | 608.331 | 146.360 | 19,39% | Pasar jarak jauh |
| 6 | Swiss | 366.526 | 60.616 | 14,19% | Pasar jarak jauh |
| 7 | Spanyol | 481.744 | 140.245 | 22,55% | Pangsa sudah menengah |
| Lanjutan | Bangladesh, Swedia, Polandia, Kazakhstan, Pakistan | 210 ribu–583 ribu | Bangladesh 19.329; Swedia 38.719; Pakistan 36.348; Polandia dan Kazakhstan t.d. | Bangladesh 3,21%; Swedia 10,35%; Pakistan 12,58% | Kolam lebih kecil atau data Indonesia tidak tersedia |
| Sudah unggul | Selandia Baru | 385.652 | 181.081 | 31,95% | Indonesia pemimpin; lebih tepat dipertahankan |
| Regional | Thailand, Vietnam (sebagai pasar asal) | 3.345.274; 1.335.748 | 112.137; 87.398 | 3,24%; 6,14% | Pangsa rendah, tetapi sebagian arus Thailand ke Malaysia adalah lintas darat; perlu dicek porsi udaranya |

### 7.3 Pasar yang tidak realistis direbut langsung

| Pasar | Jumlah 4 kompetitor 2025 | Indonesia 2025 | Alasan |
|---|---:|---:|---|
| Brunei | 1.659.856 | 31.797 | Sekitar 1,59 juta dari jumlah tersebut adalah kunjungan ke Malaysia, dan 35,2% di antaranya pelintas harian lintas batas |
| Laos | 1.079.467 | t.d. | Sebagian besar ke Thailand (868.368) dan Vietnam (179.340), yang berbatasan darat |
| Kamboja | 1.018.935 | t.d. | Sebagian besar ke Vietnam (687.132) dan Thailand (253.557), yang berbatasan darat |
| Myanmar | 1.093.823 | 57.147 | Arus terbesar ke Thailand (688.678); sebagian lintas darat. Dapat dipantau, tetapi bukan prioritas rebut langsung |

Catatan: pembagian "lintas darat" didasarkan pada kedekatan geografis dan data pelintas harian Malaysia untuk Brunei. Data Teable tidak memecah kedatangan Laos, Kamboja, dan Myanmar menurut moda transportasi per negara asal.

---

## 8. Keterbatasan

- Definisi kunjungan berbeda antarnegara tujuan, terutama Malaysia yang memasukkan pelintas harian. Perbandingan pangsa bersifat indikatif.
- Satu perjalanan yang mengunjungi beberapa negara ASEAN tercatat beberapa kali, sehingga total 5 negara bukan jumlah wisatawan unik.
- Pangsa dihitung hanya di antara 5 negara tujuan ini, tidak termasuk Filipina atau tujuan lain di luar kawasan.
- Taiwan, Hong Kong, Polandia, Kazakhstan, Laos, dan Kamboja tidak memiliki angka Indonesia yang sebanding pada 2025.
- Analisis ini hanya memakai volume kunjungan. Nilai belanja per pasar belum dimasukkan.

## 9. Rujukan sumber resmi (dari Teable)

- Singapore Tourism Board (STB), *International Visitor Arrivals 2024 & 2025*: https://www.stb.gov.sg/about-stb/media-publications/media-centre/singapore-achieves-historical-high-in-tourism-receipts-in-2024/
- Tourism Malaysia, *Visitor Arrivals to Malaysia 2024 & 2025 (incl. excursionists)*: https://data.tourism.gov.my/frontend/pdf/New_Final_Malaysia%20Tourism%20Statistics%20in%20Brief%202024.pdf
- Ministry of Tourism and Sports (MOTS) Thailand, *International Tourist Arrivals 2024 & 2025 (P)*: https://www.mots.go.th/news/category/805
- Vietnam National Authority of Tourism (VNAT), *International Visitors 2024 & 2025*: https://vietnamtourism.gov.vn/statistic/international
- BPS, *Statistik Kunjungan Wisatawan Mancanegara 2025*, Lampiran 5, hlm. 76 (2024 revisi dan 2025); BPS, *Statistik Kunjungan Wisatawan Mancanegara 2024*, Lampiran 5, hlm. 72 (Taiwan dan Hong Kong 2024 versi awal).
- Alasan dan minat: \`kompetitor_minat_alasan_v1\`, sumber per baris tercantum di tabel tersebut (STB, Tourism Malaysia, MOTS/TAT, VNAT).
