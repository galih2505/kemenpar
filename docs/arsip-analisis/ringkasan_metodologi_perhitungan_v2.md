# Metodologi & Rumus Perhitungan Angka Utama

Bagian ini merangkum rumus, bobot, sumber data, dan batas interpretasi perhitungan utama dalam Laporan Versi 2. Wisman = wisatawan mancanegara; wisnus = wisatawan nusantara; DTW = daya tarik wisata.

## 1. Skor Kecocokan Produk dan Pasar (V-38a, V-38e)

Skor (0–100) = 100 × Σ (pᵢ × sᵢ) / Σ pᵢ = 100 × Σ [(pᵢ / Σ pᵢ) × sᵢ]

| Unsur | V-38a — Wisman | V-38e — Wisnus |
|---| ---| ---| 
| Cakupan | 15 negara × 15 destinasi | 11 provinsi × 16 destinasi |
| Data minat (pᵢ) | Tujuh minat pada V-38; BPS, Statistik Pengeluaran Wisatawan Mancanegara 2025 | Sebelas minat per provinsi yang mendasari V-38; BPS, Statistik Wisatawan Nusantara 2025 |
| Kekuatan daya tarik (sᵢ) | V-36 | V-37 |
| Skala kekuatan | Utama = 1; Pendukung = 0,5; Tidak ada = 0 | Utama = 1; Pendukung = 0,5; Tidak ada = 0 |
| Contoh | Malaysia – Kepulauan Riau: 100 × 173,38 / 247,06 = 70,2 | Jawa Barat – Borobudur–Yogyakarta–Prambanan: 100 × 98,615 / 153,90 = 64,1 |
| Penanda | Garis tegas: destinasi utama pada matriks DTW Versi 2. Garis putus-putus: destinasi tambahan atau perjalanan lanjutan. | Garis tegas: destinasi jarak dekat atau di wilayah asal dan sekitarnya. Garis putus-putus: pasangan lain yang tercatat pada V-38c. |

Rincian perhitungan tersedia tepat di bawah V-38a dan V-38e pada Subbab 3.3. Skor menunjukkan kesesuaian antara kegiatan wisatawan dan daya tarik destinasi, bukan peluang kunjungan atau perkiraan jumlah wisatawan. Destinasi dengan beragam kegiatan cenderung memperoleh skor lebih tinggi, sedangkan destinasi khusus dapat memperoleh skor lebih rendah meskipun sangat sesuai bagi segmen tertentu. Skor dapat dibaca bersama keunikan daya tarik, jarak, biaya, daya beli, akses, dan kesiapan destinasi. Secara nasional, 71,3% perjalanan wisatawan nusantara (wisnus) berlangsung di dalam provinsi asal, dan hanya 2,76% perjalanan dari lima Pasar Utama Jawa menuju luar Pulau Jawa, termasuk Bali. Oleh karena itu, skor tinggi untuk destinasi yang jauh belum tentu berarti banyak wisatawan akan berkunjung ke sana.

## 2. Lama Tinggal dan Pengeluaran per Malam (V-11)

Pengeluaran per malam = rata-rata pengeluaran per kunjungan / rata-rata lama tinggal. Lama tinggal 14 negara berasal dari BPS, Statistik Kunjungan Wisatawan Mancanegara 2025, Lampiran 12; lama tinggal Uni Emirat Arab (9,69 malam) berasal dari BPS, Statistik Pengeluaran Wisatawan Mancanegara 2025, Lampiran 27. Pengeluaran per kunjungan seluruh negara berasal dari publikasi pengeluaran yang sama, Lampiran 14.

| Model | Rumus | Keterangan |
|---| ---| ---| 
| Kurva deskriptif | S(L) = 314,24 × L^(−0,344); Total(L) = 314,24 × L^0,656 | L = lama tinggal (malam); S = pengeluaran per malam (US$). Diestimasi dengan kuadrat terkecil nonlinier; setiap negara dari 15 negara memiliki bobot yang sama. R² = 0,520. |
| Skenario per negara | Total(L) = K₀ × (L / L₀)^b | K₀ = pengeluaran per kunjungan tahun acuan; L₀ = lama tinggal tahun acuan; b = elastisitas total pengeluaran terhadap lama tinggal. |
| Pengeluaran per malam skenario | S(L) = (K₀ / L₀) × (L / L₀)^(b − 1) | Ketika L = L₀, hasilnya sama dengan data aktual negara tersebut. |
| Galat prediksi | MAPE = (100 / n) × Σ |aktual − prediksi| / aktual | MAPE adalah rata-rata persentase kesalahan absolut; n = jumlah pengamatan. |

| Skenario | Elastisitas b | MAPE di Luar Sampel | Singapura: 4,29 Malam |
|---| ---| ---| ---| 
| Konservatif | 0,0 | 19,76% | US$623,75 per kunjungan; US$145,40 per malam |
| Tengah | 0,2 | 18,48% | US$657,75 per kunjungan; US$153,32 per malam |
| Optimistis | 0,5 | 19,99% | US$712,26 per kunjungan; US$166,03 per malam |
| Pembanding linear | 1,0 | 30,29% | Tidak disimulasikan pada tabel contoh |

Contoh Singapura: pada 2025, K₀ = US$623,75 dan L₀ = 3,29 malam. Untuk skenario tengah dengan lama tinggal 4,29 malam, Total = 623,75 × (4,29 / 3,29)^0,2 = US$657,75.

Validasi di luar sampel menggunakan 437 pasangan pengamatan panel BPS 2009–2025. Data satu tahun dan lama tinggal aktual tahun berikutnya digunakan untuk memperkirakan pengeluaran tahun berikutnya. Skenario tengah memiliki galat terendah di antara ketiga skenario, tetapi pada 2022–2025 elastisitas dengan kesalahan terkecil lebih dekat ke 0,0–0,1.

Menurut kurva deskriptif, lama tinggal 10% lebih panjang berkaitan dengan pengeluaran per malam sekitar 3,2% lebih rendah dan total pengeluaran per kunjungan sekitar 6,5% lebih tinggi. Korelasi Pearson antara lama tinggal dan pengeluaran per malam adalah −0,875, sedangkan dengan total pengeluaran per kunjungan +0,610. Garis iso-belanja pada V-11 mengikuti S = C / L untuk C sebesar US$600, US$1.200, dan US$1.800.

Sesuai Sun dan Stynes (2006), rasio rata-rata pengeluaran dan rata-rata lama tinggal menggambarkan rata-rata seluruh perjalanan, bukan pengeluaran pada malam tertentu. Thrane (2015) menunjukkan bahwa lama tinggal bersifat endogen, yaitu dipengaruhi faktor lain yang juga memengaruhi pengeluaran. Hasil ini merupakan asosiasi dan simulasi, bukan bukti sebab-akibat atau ramalan. Ketiga skenario dapat dipertimbangkan sebagai rentang untuk perubahan lama tinggal yang tidak terlalu jauh dari tahun acuan.

## 3. Matriks Volume–Nilai dan Pangsa Belanja (V-10, V-19, V-20)

Sumber: BPS, Statistik Kunjungan Wisatawan Mancanegara 2024 (revisi) dan 2025 untuk jumlah kunjungan; BPS, Statistik Pengeluaran Wisatawan Mancanegara, Lampiran 14, untuk pengeluaran per kunjungan. Seluruh nilai belanja pada bagian ini merupakan hasil perhitungan, berbeda dari angka devisa pariwisata resmi (US$18,28 miliar pada 2025).

| Indikator | Rumus | Contoh dan Keterangan |
|---| ---| ---| 
| Nilai belanja | Nilai = jumlah kunjungan × pengeluaran rata-rata per kunjungan | Malaysia 2025: 2.639.749 × US$594,34 = US$1.568,91 juta. |
| Pangsa nilai | Pangsa nilai = nilai belanja negara / total nilai belanja nasional × 100% | Total nilai belanja nasional 2025 = US$15.890,20 juta. Lima belas negara: US$12.760,58 juta / US$15.890,20 juta = 80,30%. |
| Pangsa kunjungan | Pangsa kunjungan = kunjungan negara atau kelompok / kunjungan nasional × 100% | Lima belas negara 2025: 10.995.714 / 15.386.646 = 71,46%. |
| Kuadran V-10 | Perbandingan dengan median 15 negara pada setiap sumbu | Median 2025: 412.115 kunjungan dan US$1.774,41 per kunjungan. Median adalah nilai tengah dari 15 negara yang diurutkan. |
| Kelompok pasar | Pasar Utama: pangsa nilai ≥ 5%; Pasar Potensial: < 5% | Tujuh Pasar Utama dan delapan Pasar Potensial. Pasar Potensial juga memiliki pertumbuhan kunjungan di atas rata-rata nasional atau pengeluaran per kunjungan di atas rata-rata nasional. |
| Pertumbuhan pasar | Pertumbuhan = (nilai 2025 − nilai 2024) / nilai 2024 × 100% | Kunjungan Malaysia: (2.639.749 − 2.270.556) / 2.270.556 = 16,26%. |
| Kontribusi pertumbuhan kunjungan | Kontribusi = (kunjungan negara 2025 − 2024) / (kunjungan nasional 2025 − 2024) × 100% | Malaysia: 369.193 / 1.499.968 = 24,61%. Lima belas negara: 896.428 / 1.499.968 = 59,76%. |
| Kontribusi perubahan nilai | Kontribusi = perubahan nilai belanja negara / perubahan nilai belanja kelompok pembanding × 100% | Malaysia: US$1.568,91 juta − US$1.573,65 juta = −US$4,74 juta. Nilai gabungan 15 negara turun dari US$12.895,37 juta menjadi US$12.760,58 juta, atau −US$134,79 juta; bagian Malaysia = −4,74 / −134,79 = 3,52% dari penurunan tersebut. |

Pertumbuhan nasional 2024–2025 berdasarkan data 2024 revisi adalah (15.386.646 − 13.886.678) / 13.886.678 = 10,80%. Kontribusi pertumbuhan berbeda dari laju pertumbuhan: kontribusi menunjukkan bagian suatu pasar dalam perubahan total, sedangkan laju pertumbuhan menunjukkan perubahan pasar itu sendiri. Kontribusi bernilai negatif apabila perubahan suatu pasar berlawanan arah dengan perubahan total. Lama tinggal tidak diberi bobot tambahan karena pengaruhnya sudah tercermin dalam pengeluaran per kunjungan. Selisih kecil pada penjumlahan dapat terjadi akibat pembulatan.

## 4. Skor Kesiapan 4A Destinasi (V-15, V-27, V-28, V-29)

Skor 4A menggabungkan 39 indikator ke dalam empat aspek: Atraksi (daya tarik wisata), Aksesibilitas (kemudahan mencapai dan bergerak di destinasi), Amenitas (fasilitas wisata), dan Ancillary (layanan pendukung). Setiap aspek berada pada skala relatif 0–100 antar kawasan.

| Tahap | Rumus atau Aturan |
|---| ---| 
| Normalisasi indikator | Indikator positif: (x − minimum) / (maksimum − minimum). Indikator negatif: (maksimum − x) / (maksimum − minimum). Indikator dengan rentang nilai yang lebar ditransformasikan secara logaritmik. |
| Skor aspek | Rata-rata dari rata-rata subaspek dalam aspek tersebut. |
| Skor total | 0,25 × Atraksi + 0,25 × Aksesibilitas + 0,25 × Amenitas + 0,25 × Ancillary. Greater Jakarta: (48,7 + 88,8 + 47,4 + 50,3) / 4 = 58,8. |

Rincian normalisasi dan bobot di atas direkonstruksi dari kertas kerja tim dan telah dicocokkan dengan skor yang tercatat. Skor ini bersifat deskriptif sebagai pembanding, bukan penilaian resmi Kementerian Pariwisata.

| Klasifikasi | Kriteria | Destinasi |
|---| ---| ---| 
| Level 1 – Siap Jual | Skor total di atas 55 dan tidak ada aspek di bawah 45 | 3 destinasi: Bali (72,2), Borobudur–Yogyakarta–Prambanan (61,0), Greater Jakarta (58,8) |
| Level 2 – Berkembang | Penilaian berdasarkan ciri produk utama, akses internasional, dan kelembagaan | 7 destinasi, skor 36,7–54,4 |
| Level 3 – Bertumbuh / Rintisan | Penilaian berdasarkan ciri produk utama, akses internasional, dan kelembagaan | 3 destinasi: Raja Ampat (37,4), Wakatobi (34,4), Morotai (29,3) |

Tidak ada satu ambang angka yang memisahkan Level 2 dan Level 3. Raja Ampat (37,4), misalnya, berada pada Level 3, sedangkan Danau Toba (36,7) berada pada Level 2. Lima destinasi tambahan belum memiliki skor 4A.

V-29 menyandingkan skor 4A dengan jumlah volume pencarian bulanan nama destinasi di 14 pasar wisman dan Indonesia. Garis pemisahnya adalah median 13 destinasi: skor 4A 42,3 dan 156.830 pencarian per bulan. Volume Kepulauan Riau merupakan jumlah pencarian Batam dan Bintan.

Sumber: BPS; Kementerian Pariwisata, Pedoman Strategi Pemasaran Pariwisata 2025 (hlm. 42–44); Renstra Kementerian Pariwisata 2025–2029; ulasan daring wisatawan; Semrush untuk volume pencarian V-29.

## 5. Peta Sebaran dan Kepadatan 475 DTW (V-30)

Peta menggunakan koordinat 475 daya tarik wisata (DTW) tercatat: 208 alam, 112 budaya, 55 buatan, dan 100 lainnya. Kepadatan dihitung dengan estimasi kepadatan kernel (KDE), yaitu metode yang menghaluskan sebaran titik menjadi gradasi warna. Kernel yang digunakan adalah kernel Gauss.

| Unsur | Rumus atau Parameter |
|---| ---| 
| Kepadatan | D(x, y) = Σ wᵢ × exp{−0,5 × [((x − xᵢ) / h)² + ((y − yᵢ) / h)²]} |
| Koordinat dan bobot | x, y = bujur dan lintang; i = setiap DTW. Pada V-30, wᵢ = 1 untuk setiap lokasi. |
| Jangkauan penghalusan (h) | Peta nasional: 0,85 derajat; inset DI Yogyakarta dan sekitarnya: 0,045 derajat; inset Bali: 0,055 derajat. |
| Skala warna | q = D / D maksimum pada peta atau inset yang sama; t = ln(1 + 45q) / ln(46). Transformasi ini membuat kelompok lokasi yang lebih kecil tetap terlihat. |
| Peta pembanding ulasan | wᵢ = log10(1 + jumlah ulasan). Jumlah ulasan adalah nilai terbesar di antara catatan Google, Tripadvisor, dan situs wisata lainnya untuk lokasi yang sama. |

Inset Bali (103 DTW) dan DI Yogyakarta serta sekitarnya (99 DTW) mencakup 202 DTW: 202 / 475 = 42,5%. Setiap inset memiliki skala warna relatif tersendiri, sehingga warnanya tidak dapat dibandingkan langsung dengan peta nasional.

Warna V-30 menunjukkan kepadatan lokasi tercatat, bukan jumlah kunjungan atau popularitas. Sebagian catatan merupakan lokasi berdekatan, bagian dari satu kompleks, atau penyedia paket wisata. Pada peta pembanding, data ulasan tersedia untuk 474 DTW; satu DTW tanpa data ulasan ditampilkan sebagai titik abu-abu.

Sumber: Badan Informasi Geospasial 2026; Kementerian Pariwisata; direktori daya tarik wisata dan platform ulasan daring.

## 6. Indeks Popularitas DTW (V-16, V-32, V-33, V-34)

Indeks popularitas Versi 2 = volume pencarian bulanan DTW / volume pencarian DTW tertinggi pada pasar yang sama × 100. Indeks dihitung terpisah untuk wisman (jumlah 14 pasar wisman) dan wisnus (Indonesia). Jumlah ulasan, rating, dan kunjungan menjadi konteks tambahan dan tidak masuk dalam rumus indeks Versi 2.

| Kelas | Ambang Indeks | Wisman | Wisnus |
|---| ---| ---| ---| 
| DTW acuan (indeks 100) | Volume tertinggi | Ubud: 124.290 | Dieng: 301.000 |
| Populer | ≥ 10 | ≥ 12.429 | ≥ 30.100 |
| Dikenal | 1 sampai < 10 | ≥ 1.243 sampai < 12.429 | ≥ 3.010 sampai < 30.100 |
| Tumbuh | < 1 | < 1.243 | < 3.010 |

Contoh: Nusa Penida memiliki 83.280 pencarian bulanan di pasar wisman, sehingga indeksnya 83.280 / 124.290 × 100 = 67,00 (Populer). Di pasar wisnus, 60.500 / 301.000 × 100 = 20,10 (Populer). V-16 membandingkan kelas kedua pasar dalam bentuk kuadran. V-32 menggunakan skala akar kuadrat agar volume pencarian kecil tetap terbaca.

Versi sebelumnya menggunakan indeks lain yang menggabungkan ulasan dan kunjungan. Indeks tersebut hanya menjadi pembanding historis: indeks dikenal = 0,5 posisi TripAdvisor + 0,5 penghargaan; indeks dipilih wisman = 0,5 kunjungan wisman + 0,5 ulasan TripAdvisor; indeks dipilih wisnus = 0,5 kunjungan wisnus + 0,5 ulasan Google Maps. Bobot versi sebelumnya ini direkonstruksi dari kertas kerja tim.

Ambang 10% dan 1% merupakan kriteria analisis tim, bukan ambang resmi Kementerian. Volume pencarian menunjukkan minat mencari informasi, bukan jumlah kunjungan. Data Semrush tidak mencakup Tiongkok daratan. Kata kunci "pulau gili" di pasar wisnus (590 pencarian) merupakan anomali, tetapi tetap dihitung sesuai data tercatat. Korelasi peringkat Spearman antara popularitas wisman dan wisnus adalah 0,54.

Sumber: Semrush, rata-rata volume pencarian bulanan, diambil 12 Desember 2026; Kementerian Pariwisata, Pedoman Strategi Pemasaran Pariwisata 2025, hlm. 47–48.

## 7. Kelayakan Media Luar Ruang dan Tahap Funnel (V-39, V-40, V-42, V-43)

Funnel adalah tahapan perjalanan wisatawan: Inspirasi, Pertimbangan, Konversi, dan Advokasi. Tahap final 15 negara ditetapkan pada 26 Desember 2026 berdasarkan pertimbangan bersama atas Brand Awareness Index (BAI, indeks kesadaran merek), volume kunjungan, nilai belanja, minat, dan akses. Tidak ada satu rumus atau bobot gabungan yang secara otomatis menghasilkan tahap final.

| Indikator Diagnosis | Kuat | Sedang | Lemah |
|---| ---| ---| ---| 
| Ingatan merek | ≥ 1,9 | 1,5 sampai < 1,9 | < 1,5 |
| Persepsi | ≥ 3,8 | 3,4 sampai < 3,8 | < 3,4 |
| Niat berkunjung | ≥ 70% | 50% sampai < 70% | < 50% |
| Konversi | ≥ 100% | 85% sampai < 100% | < 85% |

Ambang diagnosis tersebut berasal dari laporan sebelumnya dan digunakan sebagai bahan pembanding. Pada laporan 15 Desember 2026, konversi diukur dari kunjungan 2024 terhadap batas bawah target 2025. Contoh dasar penetapan Versi 2: Malaysia berada pada Konversi & Advokasi karena memiliki kunjungan terbesar (2,64 juta pada 2025) serta ingatan merek dan persepsi yang kuat; India berada pada tahap yang sama dengan BAI tertinggi (3,08) dan niat berkunjung 85%.

| Tahap Final | Pasar |
|---| ---| 
| Konversi & Advokasi (4) | Malaysia, Singapura, Australia, India |
| Pertimbangan & Konversi (3) | Jepang, Arab Saudi, Uni Emirat Arab |
| Inspirasi & Pertimbangan (8) | Tiongkok, Korea Selatan, Inggris, Belanda, Amerika Serikat, Rusia, Jerman, Prancis |
| Jalur petualang terpisah | Jerman dan Prancis: Pertimbangan & Konversi |
| Pasar Nusantara | Lima Pasar Utama: koridor Jawa–Bali pada Pertimbangan & Konversi; luar Jawa pada Inspirasi & Pertimbangan. Sepuluh Pasar Potensial penopang pada Pertimbangan & Konversi, dengan Advokasi di DI Yogyakarta dan Bali. Dua puluh tiga Pasar Potensial berkembang pada Inspirasi & Pertimbangan. |

Setiap tahap dapat menjangkau segmen yang berbeda. Rusia hanya mencakup wisatawan liburan murni. Survei BAI 2025 mencakup 14 dari 15 negara fokus dan belum mencakup Rusia. Perbandingan BAI 2024–2025 bersifat indikatif karena jumlah sampel dan kriteria responden berbeda.

Media luar ruang (OOH) dinilai melalui empat kriteria berurutan, tanpa penjumlahan skor atau bobot. Negara yang tidak memenuhi satu kriteria tidak dinilai pada kriteria berikutnya.

| Kriteria | Penilaian | Negara yang Memenuhi |
|---| ---| ---| 
| 1. Tahap funnel | Pasar masih memerlukan tahap Inspirasi | 8 dari 15 |
| 2. Daya tarik unggulan | DTW memiliki volume pencarian sekurang-kurangnya 10% dari DTW teratas; terdapat 8 DTW unggulan pada agregat wisman | 8 |
| 3. Pencarian di negara sasaran | Volume pencarian di negara tersebut menunjukkan informasi daring yang berlimpah; dinilai dari volume absolut dan platform pencarian setempat | 5; Tiongkok, Korea Selatan, dan Rusia tidak memenuhi |
| 4. Kesesuaian minat | DTW sangat sesuai dengan minat khusus segmen sasaran | 5: Belanda, Inggris, Jerman (non-petualang), Prancis (non-petualang), Amerika Serikat |

Contoh: Korea Selatan memenuhi kriteria 1 dan 2, tetapi DTW tertingginya, Ubud, hanya memiliki 720 pencarian bulanan di Google karena pencarian di negara tersebut dominan melalui Naver. Penilaian OOH belum memperhitungkan biaya sewa media.

Sumber: BPS 2025; Kementerian Pariwisata, Laporan Brand Awareness Index 2025 dan Pedoman Strategi Pemasaran Pariwisata 2025 (hlm. 56–58); Semrush, data pencarian 12 Desember 2026.

## 8. Pangsa Pasar Indonesia dan Empat Kompetitor ASEAN

Kolam pembanding mencakup Indonesia dan empat kompetitor ASEAN, yaitu Malaysia, Thailand, Vietnam, dan Singapura. Indonesia termasuk dalam penyebut agar jumlah pangsa kelima negara menjadi 100%.

| Negara Tujuan | Kunjungan 2025 | Pangsa | Sumber |
|---| ---| ---| ---| 
| Malaysia | 42.196.892 | 32,80% | Tourism Malaysia |
| Thailand | 32.974.321 | 25,63% | Kementerian Pariwisata dan Olahraga Thailand |
| Vietnam | 21.168.291 | 16,46% | Otoritas Pariwisata Nasional Vietnam |
| Singapura | 16.912.560 | 13,15% | Singapore Tourism Board |
| Indonesia | 15.386.646 | 11,96% | BPS, Statistik Kunjungan Wisatawan Mancanegara 2025 |
| Jumlah | 128.638.710 | 100% | Tahun penuh 2025 |

| Indikator | Rumus | Contoh |
|---| ---| ---| 
| Pangsa Indonesia | Kunjungan ke Indonesia / jumlah kunjungan ke Indonesia dan empat kompetitor × 100% | 15.386.646 / 128.638.710 × 100% = 11,96%. |
| Pangsa per negara asal | Rumus yang sama, hanya untuk wisatawan dari satu negara asal | Tiongkok: 1.344.074 / 18.862.102 × 100% = 7,13%. |
| Selisih dengan pemimpin | Kunjungan ke negara tujuan teratas − kunjungan ke Indonesia | Tiongkok: kunjungan ke Vietnam lebih banyak 3.937.928 dibandingkan ke Indonesia. |

Satuan hitung adalah kunjungan, bukan orang; satu wisatawan dapat tercatat di beberapa negara. Pangsa ini bukan pangsa dari seluruh perjalanan ke luar negeri. Data Malaysia mencakup pelintas harian, dan data Thailand 2025 bersifat sementara. Apabila suatu negara tujuan tidak merinci negara asal, data tersebut tidak dihitung sebagai nol dan penyebut hanya mencakup data yang tersedia.

## 9. Indikator Pasar Nusantara, Minat, dan Evaluasi

| Indikator | Rumus atau Aturan | Contoh dan Keterangan |
|---| ---| ---| 
| Pangsa perjalanan wisnus | Perjalanan dari provinsi atau kelompok / total perjalanan 38 provinsi × 100% | Lima Pasar Utama Jawa: 741.769.976 / 1.200.332.559 = 61,80%. |
| Perjalanan per penduduk | Jumlah perjalanan wisnus dari provinsi asal / jumlah penduduk provinsi | Lima Pasar Utama Jawa: 4,81 perjalanan per penduduk; rata-rata nasional 4,22. Satu orang dapat melakukan beberapa perjalanan. |
| Indeks intensitas perjalanan | Pangsa perjalanan nasional / pangsa penduduk nasional | Lima Pasar Utama Jawa: 61,80% / 54,25% = 1,14. Nilai di atas 1 berarti frekuensi perjalanan lebih tinggi daripada rata-rata nasional. |
| Klasifikasi Pasar Nusantara | Lima Pasar Utama di Jawa; 33 Pasar Potensial terdiri atas 10 provinsi penopang (peringkat 6–15) dan 23 provinsi berkembang | Pembagian mengikuti keputusan final 26 Desember 2026, dengan mempertimbangkan jumlah perjalanan, penduduk, dan daya beli. |
| Akses penerbangan wisnus | Rute langsung bervolume tinggi: penumpang pulang-pergi ≥ 100 ribu per tahun | Sumber: Kementerian Perhubungan, Statistik Angkutan Udara 2025. |
| Persentase minat | Jumlah wisatawan atau perjalanan yang melakukan kegiatan / total wisatawan atau perjalanan × 100% | Jumlah persentase 11 kegiatan wisnus = 157,72%, karena satu perjalanan dapat mencakup lebih dari satu kegiatan. |
| Waktu promosi (V-51) | Bulan mulai promosi dihitung mundur dari periode perjalanan sesuai jarak waktu pemesanan | ASEAN 3–8 minggu; jarak menengah 2–4 bulan; jarak jauh 4–6 bulan. |
| Evaluasi (V-59, V-60) | Capaian kumulatif dibandingkan dengan target kumulatif pada periode yang sama | Pembagian target per triwulan dapat mengikuti pola musiman kunjungan 2024 dari BPS. Ambang capaian dan porsi anggaran cadangan belum ditetapkan. |

Sumber: BPS, Statistik Wisatawan Nusantara 2025 dan Statistik Indonesia 2026; Kementerian Perhubungan; Kementerian Pariwisata, Pedoman Strategi Pemasaran Pariwisata 2025 dan Renstra 2025–2029. Produk Domestik Regional Bruto (PDRB) per kapita digunakan sebagai gambaran daya beli daerah, bukan sebagai pengeluaran wisata per orang.

## Rincian V-38a — Metodologi Perhitungan Skor Kecocokan (0–100)

Skor V-38a menggabungkan minat wisatawan mancanegara (wisman) pada V-38 dengan kekuatan daya tarik destinasi bagi wisman pada V-36. Tujuh minat yang digunakan adalah perkotaan, kuliner, bahari, budaya (situs), petualangan, ekowisata, dan kebugaran. Kuliner tetap dihitung sesuai persentasenya, meskipun merupakan minat pendamping.

Sumber: BPS, Statistik Pengeluaran Wisatawan Mancanegara 2025, untuk persentase kegiatan wisman; pemetaan daya tarik destinasi V-36 untuk kekuatan daya tarik.

Skor (0–100) = 100 × Σ (pᵢ × sᵢ) / Σ pᵢ = 100 × Σ [(pᵢ / Σ pᵢ) × sᵢ]

Simbol Σ berarti penjumlahan atas seluruh minat yang digunakan; pᵢ adalah persentase minat ke-i, dan sᵢ adalah skor kekuatan daya tarik destinasi pada minat tersebut. Pembagian dengan Σ pᵢ membuat jumlah bobot relatif menjadi 100%. Hasilnya dikalikan 100 sehingga skor berada pada rentang 0–100: skor 100 berarti seluruh minat tercatat sebagai daya tarik utama, sedangkan skor 0 berarti tidak ada minat yang tercatat sebagai daya tarik. Nilai akhir dibulatkan menjadi satu angka desimal. Warna sel mengikuti rentang < 30, 30–< 45, 45–< 60, 60–< 75, dan ≥ 75; rentang ini tidak menentukan jenis garis.

| Kategori Daya Tarik | Skor Kekuatan | Keterangan |
|---| ---| ---| 
| Utama | 1 | Destinasi tercatat memiliki daya tarik utama untuk minat tersebut. |
| Pendukung | 0,5 | Destinasi tercatat memiliki daya tarik pendukung untuk minat tersebut. |
| Tidak ada | 0 | Destinasi tidak tercatat sebagai daya tarik untuk minat tersebut. |

### Contoh Perhitungan: Malaysia – Kepulauan Riau

| Minat | Persentase Minat | Bobot Relatif | Kekuatan Daya Tarik | Hasil Perkalian |
|---| ---| ---| ---| ---| 
| Perkotaan | 58,48% | 23,67% | Utama (1) | 58,48 |
| Kuliner | 67,74% | 27,42% | Utama (1) | 67,74 |
| Bahari | 38,48% | 15,58% | Pendukung (0,5) | 19,24 |
| Budaya (situs) | 37,52% | 15,19% | Pendukung (0,5) | 18,76 |
| Petualangan | 15,99% | 6,47% | Tidak ada (0) | 0,00 |
| Ekowisata | 19,69% | 7,97% | Tidak ada (0) | 0,00 |
| Kebugaran | 9,16% | 3,71% | Utama (1) | 9,16 |
| Jumlah | 247,06 poin persentase | 100% | – | 173,38 |

Skor Malaysia – Kepulauan Riau = 100 × 173,38 / 247,06 = 70,177, dibulatkan menjadi 70,2. Pasangan ini ditandai dengan garis tegas sehingga merupakan Destinasi Utama bagi Malaysia. Persentase minat melebihi 100% jika dijumlahkan karena satu wisatawan dapat melakukan beberapa kegiatan.

### Penanda Peran Destinasi

| Penanda | Kriteria V-38a |
|---| ---| 
| Garis tegas — Destinasi Utama | Destinasi utama bagi negara tersebut pada matriks daya tarik wisata (DTW) Versi 2. |
| Garis putus-putus — Destinasi Pengembangan | Destinasi tambahan pada konsolidasi final 15 negara, termasuk destinasi yang dicatat sebagai opsi atau perjalanan lanjutan. |
| Tanpa garis — Belum Dipasangkan | Pasangan yang tidak tercatat pada kedua kelompok di atas. Hal ini tidak berarti skornya rendah. |

Penanda mengikuti pemetaan pasar Versi 2, bukan ambang skor. Untuk Belanda, tiga destinasi pada kelompok pertama matriks DTW dicatat sebagai destinasi utama, sedangkan kelompok berikutnya dicatat sebagai destinasi pengembangan. Pasangan Jakarta–Bandung dipetakan ke Greater Jakarta dan Puncak–Bogor–Bandung.

### Batas Interpretasi

Skor menunjukkan kesesuaian antara kegiatan wisatawan dan daya tarik destinasi, bukan peluang kunjungan atau perkiraan jumlah wisatawan. Destinasi dengan beragam kegiatan cenderung memperoleh skor lebih tinggi, sedangkan destinasi khusus dapat memperoleh skor lebih rendah meskipun sangat sesuai bagi segmen tertentu. Skor dapat dibaca bersama keunikan daya tarik, jarak, biaya, daya beli, akses, dan kesiapan destinasi. Secara nasional, 71,3% perjalanan wisatawan nusantara (wisnus) berlangsung di dalam provinsi asal, dan hanya 2,76% perjalanan dari lima Pasar Utama Jawa menuju luar Pulau Jawa, termasuk Bali. Oleh karena itu, skor tinggi untuk destinasi yang jauh belum tentu berarti banyak wisatawan akan berkunjung ke sana. Pada V-38a, Bali memperoleh skor tertinggi bagi seluruh 15 negara (86,2–93,3). Raja Ampat hanya memperoleh 37,9 bagi Australia, tetapi tetap menjadi destinasi utama bagi minat selam di pasar tersebut. Bromo–Tengger–Semeru memperoleh skor rendah karena tujuh minat wisman yang digunakan tidak mencakup kategori pegunungan tersendiri.

## Rincian V-38e — Metodologi Perhitungan Skor Kecocokan (0–100)

Skor V-38e menggabungkan minat wisnus per provinsi asal dengan kekuatan daya tarik destinasi bagi wisnus pada V-37. Data minat merupakan data per provinsi yang mendasari kelompok Pasar Nusantara pada V-38 dan pemetaan pasar provinsi. Sebelas minat yang digunakan adalah perkotaan, pegunungan, olahraga dan kesenian, pedesaan, kuliner, edukasi, petualangan, bisnis (MICE, yaitu pertemuan, perjalanan insentif, konferensi, dan pameran), bahari, ekowisata, serta kesehatan dan kebugaran.

Sumber: BPS, Statistik Wisatawan Nusantara 2025, yaitu persentase perjalanan dari setiap provinsi asal yang mencakup kegiatan tertentu; pemetaan daya tarik destinasi V-37 untuk kekuatan daya tarik; data akses Kementerian Perhubungan, Statistik Angkutan Udara 2025, untuk penentuan pasangan pasar dan destinasi.

Skor (0–100) = 100 × Σ (pᵢ × sᵢ) / Σ pᵢ = 100 × Σ [(pᵢ / Σ pᵢ) × sᵢ]

Simbol Σ berarti penjumlahan atas seluruh minat yang digunakan; pᵢ adalah persentase minat ke-i, dan sᵢ adalah skor kekuatan daya tarik destinasi pada minat tersebut. Pembagian dengan Σ pᵢ membuat jumlah bobot relatif menjadi 100%. Hasilnya dikalikan 100 sehingga skor berada pada rentang 0–100: skor 100 berarti seluruh minat tercatat sebagai daya tarik utama, sedangkan skor 0 berarti tidak ada minat yang tercatat sebagai daya tarik. Nilai akhir dibulatkan menjadi satu angka desimal. Warna sel mengikuti rentang < 30, 30–< 45, 45–< 60, 60–< 75, dan ≥ 75; rentang ini tidak menentukan jenis garis.

| Kategori Daya Tarik | Skor Kekuatan | Keterangan |
|---| ---| ---| 
| Utama | 1 | Destinasi tercatat memiliki daya tarik utama untuk minat tersebut. |
| Pendukung | 0,5 | Destinasi tercatat memiliki daya tarik pendukung untuk minat tersebut. |
| Tidak ada | 0 | Destinasi tidak tercatat sebagai daya tarik untuk minat tersebut. |

### Contoh Perhitungan: Jawa Barat – Borobudur–Yogyakarta–Prambanan

| Minat | Persentase Minat | Bobot Relatif | Kekuatan Daya Tarik | Hasil Perkalian |
|---| ---| ---| ---| ---| 
| Perkotaan | 16,92% | 10,99% | Pendukung (0,5) | 8,460 |
| Pegunungan | 17,05% | 11,08% | Tidak ada (0) | 0,000 |
| Olahraga dan kesenian | 14,79% | 9,61% | Utama (1) | 14,790 |
| Pedesaan | 13,02% | 8,46% | Utama (1) | 13,020 |
| Kuliner | 43,50% | 28,27% | Utama (1) | 43,500 |
| Edukasi | 3,83% | 2,49% | Utama (1) | 3,830 |
| Petualangan | 12,38% | 8,04% | Pendukung (0,5) | 6,190 |
| Bisnis/MICE | 12,60% | 8,19% | Pendukung (0,5) | 6,300 |
| Bahari | 7,34% | 4,77% | Tidak ada (0) | 0,000 |
| Ekowisata | 7,42% | 4,82% | Tidak ada (0) | 0,000 |
| Kesehatan dan kebugaran | 5,05% | 3,28% | Pendukung (0,5) | 2,525 |
| Jumlah | 153,90 poin persentase | 100% | – | 98,615 |

Skor Jawa Barat – Borobudur–Yogyakarta–Prambanan = 100 × 98,615 / 153,90 = 64,077, dibulatkan menjadi 64,1. Pasangan ini ditandai dengan garis tegas sehingga merupakan Destinasi Utama bagi Jawa Barat. Jumlah persentase melebihi 100% karena satu perjalanan dapat mencakup beberapa kegiatan.

### Penanda Peran Destinasi

| Penanda | Kriteria V-38e |
|---| ---| 
| Garis tegas — Destinasi Utama | Destinasi di koridor jarak dekat Jawa–Bali, di dalam provinsi asal, atau di wilayah sekitarnya, sesuai pemetaan pasar provinsi dan V-38c. Contoh: Bali bagi Jawa Timur dan Danau Toba bagi Sumatera Utara. |
| Garis putus-putus — Destinasi Pengembangan | Pasangan lain yang tercatat pada V-38c, terutama destinasi luar Jawa bagi pasar Jawa dan destinasi yang dijangkau melalui kota transit. Contoh: Labuan Bajo bagi Bali dan Manado–Likupang bagi Sulawesi Selatan. |
| Tanpa garis — Belum Dipasangkan | Pasangan yang belum tercatat pada V-38c. Lampung dan Sumatera Selatan belum memiliki pasangan destinasi tertentu pada matriks ini. |

Penanda tidak ditentukan oleh ambang skor. Secara umum, akses yang dipertimbangkan adalah penerbangan langsung atau paling banyak satu kali transit, selain perjalanan darat. Wakatobi dan Morotai tidak ditandai bagi Jawa Tengah karena memerlukan dua kali transit atau lebih. Pembagian penanda ini dapat ditinjau kembali oleh tim peneliti.

### Batas Interpretasi

Skor menunjukkan kesesuaian antara kegiatan wisatawan dan daya tarik destinasi, bukan peluang kunjungan atau perkiraan jumlah wisatawan. Destinasi dengan beragam kegiatan cenderung memperoleh skor lebih tinggi, sedangkan destinasi khusus dapat memperoleh skor lebih rendah meskipun sangat sesuai bagi segmen tertentu. Skor dapat dibaca bersama keunikan daya tarik, jarak, biaya, daya beli, akses, dan kesiapan destinasi. Secara nasional, 71,3% perjalanan wisatawan nusantara (wisnus) berlangsung di dalam provinsi asal, dan hanya 2,76% perjalanan dari lima Pasar Utama Jawa menuju luar Pulau Jawa, termasuk Bali. Oleh karena itu, skor tinggi untuk destinasi yang jauh belum tentu berarti banyak wisatawan akan berkunjung ke sana. Pada V-38e, Pegunungan Jawa Barat–Jawa Tengah, termasuk Dieng, hanya tercatat pada minat pegunungan sehingga skornya 5,5–12,6, meskipun Dieng populer bagi wisnus. Skor V-38e dan V-38a kurang sesuai untuk dibandingkan langsung karena jumlah dan jenis minat yang digunakan berbeda.
