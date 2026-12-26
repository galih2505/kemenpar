# Matriks DTW Flagship dan Kelayakan Media Luar Ruang (OOH) — 15 Negara Target

**Disusun:** 26 Desember 2026 (WIB). **Status:** bahan analisis untuk ditinjau Galih; **belum disimpan ke Teable** (Teable hanya dibaca, tidak diubah).
**Dasar arahan Galih (26 Desember 2026):** (1) media luar ruang harus menonjolkan **DTW flagship** yang informasinya berlimpah ketika calon wisatawan mencarinya di internet/AI; (2) DTW yang tidak flagship masih dapat dipertimbangkan bila **sangat erat dengan minat khusus** segmen. Arahan ini melanjutkan pengetatan ATL pada AN-B3-33: efektivitas ATL konvensional menurun, iklan TV dihindari, dan OOH hanya dipakai sangat selektif.

## 1. Ringkasan sumber dan metode penentuan DTW flagship

**Sumber data (Teable base bsemLeX4HiUacV4SzTO, dibaca 26 Desember 2026):**

| Tabel | Isi yang dipakai | Catatan |
|---|---|---|
| `semrush_volume_entitas_v1` | 648 baris; ditarik 12 Desember 2026; volume pencarian bulanan Google per basis data Semrush | 15 basis data: 14 pasar wisman (Australia, Singapura, Malaysia, Jepang, Amerika Serikat, Inggris, India, Korea Selatan, Prancis, Jerman, Belanda, Rusia, Uni Emirat Arab, Arab Saudi) dan Indonesia (Nusantara). **Tiongkok daratan tidak tersedia di Semrush.** |
| `ref_dtw_v1` | Nama baku, destinasi, dan jenis DTW untuk padanan kategori daya tarik | Baris anomali `DTW-011` (Parkir mobil Tamansari) dan `DTW-598` (Hamzah Batik Malioboro) dikeluarkan dari analisis, tidak dihapus dari Teable. |
| `dtw_minat_v1` | Kaitan DTW dengan minat | Dipakai untuk membaca keterkaitan minat dan daya tarik. |
| `klasifikasi_popularitas_dtw_v1` | – | **Masih kosong (0 baris)**; klasifikasi yang berlaku adalah yang tercatat di naskah AN-B3-24 s.d. AN-B3-28. |
| Tabel Semrush lain | Diperiksa untuk mencari kata kunci DTW tambahan | Tidak memuat volume entitas DTW tambahan untuk destinasi yang belum tercakup; hanya frasa turunan (misalnya "tempat menarik di medan indonesia", Malaysia, 260) yang tidak sebanding dengan volume entitas. |

**Cakupan kata kunci.** Ada **18 konsep kata kunci DTW**: Ubud, Nusa Penida, Uluwatu, Seminyak, Canggu, Komodo Island, Borobudur, Gili Islands, Kawah Ijen, Prambanan, Belitung, Dieng, Mentawai, Karimunjawa, Mandalika, Bunaken, Tana Toraja, dan Derawan. Empat di antaranya berada di luar 18 destinasi (Kawah Ijen, Dieng, Mentawai, Karimunjawa). Selain itu ada **15 konsep kata kunci destinasi**; untuk beberapa destinasi, nama destinasi sekaligus menjadi nama daya tariknya (Raja Ampat, Danau Toba, Gunung Bromo, Wakatobi, Morotai).

**Ambang kelas yang dipakai proyek (AN-B3-24, selaras AN-B2-08; usulan tim, bukan ambang resmi Kementerian).** Kelas dihitung relatif terhadap DTW dengan volume tertinggi pada pasar yang sama.
- **Populer:** volume paling sedikit 10% dari DTW teratas.
- **Dikenal:** volume paling sedikit 1% dan kurang dari 10% dari DTW teratas.
- **Tumbuh:** volume kurang dari 1% dari DTW teratas.
- Agregat 14 pasar wisman: DTW teratas Ubud (124.290), batas Populer 12.429, batas Dikenal 1.243.
- Wisnus: DTW teratas Dieng (301.000), batas Populer 30.100, batas Dikenal 3.010.

**Definisi kerja DTW flagship untuk uji OOH (usulan analisis ini):**
1. **Kunci 1 — flagship:** DTW berlabel **Populer** pada agregat wisman, yaitu **Ubud, Nusa Penida, Uluwatu, Seminyak, Canggu, Komodo Island, Borobudur, dan Gili Islands** (8 DTW). Label ini juga diperiksa ulang pada basis data negara yang bersangkutan.
2. **Syarat tambahan kelimpahan informasi di negara sasaran:** ambang relatif membuat hampir semua DTW berlabel Populer di negara yang volumenya kecil. Karena itu, volume absolut di negara tersebut ikut dibaca. Bila DTW tertinggi di suatu negara hanya ratusan pencarian per bulan (Korea Selatan 720; Rusia 210), informasinya tidak dinilai berlimpah.
3. **Kunci 2 — minat khusus erat:** DTW berlabel Dikenal, atau nama destinasi yang sekaligus menjadi nama daya tarik (misalnya Raja Ampat), hanya dicantumkan bila sangat erat dengan minat khas segmen. DTW tanpa data Semrush tidak dipakai sebagai dasar OOH.
4. **Syarat tahap funnel:** sesuai AN-B3-33, OOH sebagai pendukung jangkauan luas paling relevan bagi 8 pasar **Inspirasi & Pertimbangan**. Pasar Konversi & Advokasi serta Pertimbangan & Konversi dinilai **Tidak disarankan** untuk OOH meskipun memiliki DTW flagship.

**Keputusan yang diselaraskan:** funnel final 15 negara (AN-B3-32); minat dan kesesuaian destinasi per negara (profil pasar sasaran AN-B3-01/AN-B3-02); pencocokan minat dan destinasi wisnus (AN-B3-30/AN-B3-31); pengetatan ATL (AN-B3-33). Catatan: AN-B3-30 berisi matriks pencocokan untuk pasar provinsi wisnus; pencocokan pasar negara dengan destinasi diambil dari profil pasar sasaran 15 negara.

## 2. Daftar DTW flagship teratas per destinasi (13 destinasi prioritas + 5 destinasi tambahan)

SV = volume pencarian bulanan Semrush. Label wisman memakai ambang agregat 14 pasar; label wisnus memakai ambang basis Indonesia.

| Destinasi | Level kesiapan | Kata kunci Semrush | Jenis kata kunci | Kategori daya tarik | SV 14 pasar wisman | Label wisman (agregat) | SV wisnus | Label wisnus | Padanan di `ref_dtw_v1` |
|---|---|---|---|---|---:|---|---:|---|---|
| Borobudur–Yogyakarta–Prambanan | Level 1 – Siap Jual | Borobudur | DTW | Budaya (heritage, religi) | 36.320 | Populer | 74.000 | Populer | DTW-001 Candi Borobudur |
| Borobudur–Yogyakarta–Prambanan | Level 1 – Siap Jual | Prambanan | DTW | Budaya (heritage, religi) | 8.670 | Dikenal | 74.000 | Populer | DTW-008 Candi Prambanan |
| Borobudur–Yogyakarta–Prambanan | Level 1 – Siap Jual | yogyakarta (proksi destinasi) | Destinasi | – | 46.770 | – | 368.000 | – | – |
| Lombok–Gili Tramena | Level 2 – Berkembang | Gili Islands / Pulau Gili | DTW | Alam – bahari | 35.910 | Populer | 590 | Tumbuh (anomali kata kunci) | DTW-184 Gili Islands; DTW-020 Gili Trawangan |
| Lombok–Gili Tramena | Level 2 – Berkembang | Mandalika | DTW | Buatan – olahraga (sirkuit) | 2.930 | Dikenal | 40.500 | Populer | DTW-016 Sirkuit Internasional Pertamina Mandalika |
| Lombok–Gili Tramena | Level 2 – Berkembang | lombok (destinasi) | Destinasi | – | 129.000 | – | 110.000 | – | – |
| Danau Toba | Level 2 – Berkembang | Danau Toba / Lake Toba (destinasi, sekaligus nama daya tarik) | Destinasi | Alam – danau, geopark | 17.080 | – | 40.500 | – | DTW-188 Lake Toba |
| Labuan Bajo | Level 2 – Berkembang | Komodo Island / Pulau Komodo | DTW | Alam – bahari dan ekowisata | 41.170 | Populer | 27.100 | Dikenal | DTW-038 Pulau Komodo; DTW-034 Taman Nasional Komodo |
| Labuan Bajo | Level 2 – Berkembang | labuan bajo (destinasi) | Destinasi | – | 51.000 | – | 110.000 | – | – |
| Manado–Likupang | Level 2 – Berkembang | Bunaken | DTW | Alam – bahari (taman laut) | 2.540 | Dikenal | 14.800 | Dikenal | DTW-049 Taman Nasional Bunaken |
| Manado–Likupang | Level 2 – Berkembang | manado (proksi destinasi) | Destinasi | – | 11.330 | – | 110.000 | – | – |
| Bangka Belitung | Level 2 – Berkembang | Belitung | DTW | Alam – pantai dan pulau | 8.310 | Dikenal | 18.100 | Dikenal | kawasan Belitung (DST-06) |
| Bangka Belitung | Level 2 – Berkembang | bangka belitung (destinasi) | Destinasi | – | 1.840 | – | 49.500 | – | – |
| Raja Ampat | Level 3 – Bertumbuh / Rintisan | Raja Ampat (destinasi, sekaligus nama daya tarik) | Destinasi | Alam – bahari dan selam | 80.410 | – | 60.500 | – | DTW-1051 Raja Ampat Islands |
| Bromo–Tengger–Semeru | Level 2 – Berkembang | Gunung Bromo / Mount Bromo (destinasi, sekaligus nama daya tarik) | Destinasi | Alam – pegunungan, petualangan | 46.830 | – | 110.000 | – | DTW-077 Gn. Bromo |
| Wakatobi | Level 3 – Bertumbuh / Rintisan | Wakatobi (destinasi, sekaligus nama daya tarik) | Destinasi | Alam – bahari dan selam | 3.500 | – | 18.100 | – | DTW-089 Taman Nasional Wakatobi |
| Morotai | Level 3 – Bertumbuh / Rintisan | Morotai (destinasi, sekaligus nama daya tarik) | Destinasi | Bahari; sejarah Perang Dunia II | 1.860 | – | 8.100 | – | DTW-1191 Museum Perang Dunia II Morotai |
| Bali | Level 1 – Siap Jual | Ubud | DTW | Budaya dan alam – desa, seni, wellness | 124.290 | Populer | 246.000 | Populer | DTW-338 Ubud Palace |
| Bali | Level 1 – Siap Jual | Nusa Penida | DTW | Alam – bahari | 83.280 | Populer | 60.500 | Populer | DTW-261 Kawasan Nusa Penida |
| Bali | Level 1 – Siap Jual | Uluwatu | DTW | Budaya – pura, pantai, selancar | 66.790 | Populer | 135.000 | Populer | DTW-122 Pura Luhur Uluwatu |
| Bali | Level 1 – Siap Jual | Seminyak | DTW | Alam – pantai, gaya hidup | 48.810 | Populer | 90.500 | Populer | DTW-754 Seminyak Beach |
| Bali | Level 1 – Siap Jual | Canggu | DTW | Alam – pantai, selancar, gaya hidup | 48.760 | Populer | 165.000 | Populer | kawasan Canggu (DST-11) |
| Bali | Level 1 – Siap Jual | bali (destinasi) | Destinasi | – | 1.176.700 | – | 246.000 | – | – |
| Greater Jakarta | Level 1 – Siap Jual | jakarta (proksi destinasi) | Destinasi | – | 328.000 | – | 450.000 | – | – |
| Kepulauan Riau | Level 2 – Berkembang | batam (proksi destinasi) | Destinasi | – | 82.180 | – | 110.000 | – | – |
| Kepulauan Riau | Level 2 – Berkembang | bintan (proksi destinasi) | Destinasi | – | 30.900 | – | 18.100 | – | – |
| Toraja (Kete Kesu) — tambahan | Di luar 13 destinasi prioritas | Tana Toraja | DTW | Budaya – heritage dan tradisi | 2.200 | Dikenal | 5.400 | Dikenal | DTW-732 Ke'te' Kesu' Toraja |
| Taman Nasional Teluk Cenderawasih — tambahan | Di luar 13 destinasi prioritas | tidak ada | – | – | belum tersedia | belum dapat dikelas | belum tersedia | belum dapat dikelas | – |
| Pulau Weh — tambahan | Di luar 13 destinasi prioritas | tidak ada | – | – | belum tersedia | belum dapat dikelas | belum tersedia | belum dapat dikelas | – |
| Derawan — tambahan | Di luar 13 destinasi prioritas | Derawan | DTW | Alam – bahari dan pulau | 500 | Tumbuh | 8.100 | Dikenal | belum ada objek DTW tercatat di DST-K04 |
| Medan — tambahan | Di luar 13 destinasi prioritas | tidak ada | – | – | belum tersedia | belum dapat dikelas | belum tersedia | belum dapat dikelas | – |

**Pembacaan per destinasi:**
- **Punya DTW flagship (Populer bagi wisman):** Bali (Ubud, Nusa Penida, Uluwatu, Seminyak, Canggu), Labuan Bajo (Komodo Island), Borobudur–Yogyakarta–Prambanan (Borobudur), dan Lombok–Gili Tramena (Gili Islands).
- **Punya DTW atau nama daya tarik berlabel Dikenal bagi wisman, tetapi bukan flagship:** Prambanan (8.670), Belitung (8.310), Bunaken (2.540), Mandalika (2.930), Tana Toraja (2.200), serta nama destinasi Raja Ampat (80.410), Gunung Bromo (46.830), dan Danau Toba (17.080) yang berlabel Dikenal pada daftar destinasi.
- **Belum punya kata kunci DTW Semrush:** Greater Jakarta (DTW seperti Monas, Kota Tua, dan TMII tercatat di master DTW, tetapi volumenya tidak ada), Kepulauan Riau (hanya kata kunci destinasi batam 82.180 dan bintan 30.900), Taman Nasional Teluk Cenderawasih, Pulau Weh, dan Medan. Destinasi-destinasi ini **belum dapat dinilai flagship berbasis Semrush**.
- **Lemah bagi wisman:** Wakatobi (3.500), Morotai (1.860), dan Derawan (500).
- **Catatan wisnus:** kata kunci "pulau gili" pada basis Indonesia (590) adalah anomali kata kunci. Dieng (301.000), Karimunjawa (110.000), Kawah Ijen (74.000), Prambanan (74.000), dan Mandalika (40.500) Populer bagi wisnus.

## 3. Matriks kesesuaian 15 negara target

Volume pada kolom Kunci 1 dan Kunci 2 adalah volume pencarian bulanan Semrush **pada basis data negara tersebut**, kecuali bila disebut lain.

| Negara | Tahap funnel final | Minat utama segmen | Destinasi utama yang cocok | DTW flagship terverifikasi (Kunci 1, + volume Semrush di negara tersebut) | DTW minat khusus erat (Kunci 2) | Penilaian kelayakan OOH | Alasan singkat |
|---|---|---|---|---|---|---|---|
| Malaysia | Konversi & Advokasi | Gastronomi/kuliner halal (67,74%), perkotaan/belanja (58,48%), budaya (37,52%), religi (29,02%); liburan akhir pekan keluarga, teman, dan pasangan | Kepulauan Riau/Batam, Greater Jakarta–Bandung, Medan (tambahan), Danau Toba, Bangka Belitung | Borobudur (4.400); DTW Bali: Ubud dan Nusa Penida (masing-masing 5.400), Canggu, Seminyak, Uluwatu (masing-masing 3.600); Komodo Island (5.400) dan Gili Islands (1.000) — semuanya berlabel Populer di Malaysia, tetapi berada di luar destinasi utama Malaysia | Belitung (1.300; Populer di Malaysia) untuk minat bahari/pantai keluarga; Danau Toba (kata kunci destinasi 5.400) untuk alam | Tidak disarankan | Pasar ini sudah pada tahap Konversi & Advokasi sehingga tidak membutuhkan jangkauan luas, dan destinasi utamanya belum punya DTW flagship yang terverifikasi Semrush (Kepulauan Riau, Jakarta, dan Medan tanpa kata kunci DTW; Danau Toba hanya kata kunci destinasi 5.400; Belitung 1.300); cukup iklan digital bertarget dan OTA. |
| Singapura | Konversi & Advokasi (fokus utama) | Perkotaan/belanja (62,48%), gastronomi (50,71%), wellness (30,48%); wisatawan matang dan keluarga mapan untuk liburan singkat | Kepulauan Riau (Batam–Bintan), Bali (wellness), Greater Jakarta–Bandung, Labuan Bajo, Lombok–Gili Tramena | DTW Bali: Ubud (6.600), Nusa Penida, Canggu, Uluwatu (masing-masing 4.400), Seminyak (3.600); Komodo Island (4.400); Borobudur (3.600); Gili Islands (1.900) — semuanya Populer di Singapura | Belitung (4.400; Populer di Singapura) untuk liburan pantai jarak dekat, tetapi Bangka Belitung bukan destinasi utama Singapura | Tidak disarankan | Fokus pasar adalah konversi lewat promo last-minute dan advokasi repeater melalui kanal digital/OTA, dan DTW di Kepulauan Riau belum punya kata kunci Semrush, sehingga OOH tidak diperlukan. |
| Australia | Konversi & Advokasi | Bahari (69,48%), gastronomi (53,64%), budaya (39,27%), petualangan (38,57%), ekowisata (34,69%), wellness (33,38%); selancar dan selam; wisatawan matang–senior dan keluarga matang | Bali (gerbang), Lombok–Gili Tramena, Labuan Bajo, Raja Ampat | Uluwatu dan Ubud (masing-masing 18.100), Seminyak (14.800), Nusa Penida dan Canggu (masing-masing 9.900), Gili Islands dan Komodo Island (masing-masing 5.400) — Populer di Australia | Raja Ampat (kata kunci destinasi 9.900) untuk selam bernilai tinggi, dipromosikan terkendali; Mentawai (880; Dikenal) untuk selancar | Tidak disarankan | Meskipun pasangan Bali–Gili–Komodo sangat kuat, pasar ini sudah matang pada tahap Konversi & Advokasi sehingga cukup didorong lewat kemitraan maskapai/OTA dan konten digital bertarget. |
| India | Konversi & Advokasi | Perkotaan (58,17%), gastronomi (56,24%), bahari (49,39%), budaya (43,18%), religi (18,81%), MICE (14,36%); bleisure, wedding/honeymoon, keluarga | Bali; Greater Jakarta dan Borobudur–Yogyakarta–Prambanan (bleisure) | Ubud (40.500), Nusa Penida (27.100), Gili Islands dan Seminyak (masing-masing 9.900), Uluwatu (8.100), Canggu (5.400), Borobudur dan Komodo Island (masing-masing 4.400) — Populer di India | Prambanan (720; Dikenal di India) sebagai pendamping Borobudur untuk budaya | Tidak disarankan | Tahap pasar adalah Konversi & Advokasi dan pencarian DTW flagship-nya tinggi, sehingga konversi lebih tepat lewat OTA India, YouTube, dan konten ramah pencarian AI daripada OOH. |
| Jepang | Pertimbangan & Konversi | Gastronomi (58,58%), perkotaan (58,52%), budaya (40,95%), MICE (25,14%), wellness (20,71%); korporat dan senior, serta Joshi Tabi di Bali | Bali, Greater Jakarta, Borobudur–Yogyakarta–Prambanan (klaster Japan-ready) | Canggu (2.900), Borobudur (1.900), Ubud (1.600), Nusa Penida (1.300), Uluwatu (1.000) — Populer di Jepang | Prambanan (590; Populer di Jepang) sebagai pendamping Borobudur untuk budaya | Tidak disarankan | Jepang tidak termasuk pasar Inspirasi, dan pertimbangannya lebih efektif dibangun lewat mitra H.I.S./JTB serta konten digital yang menonjolkan standar kebersihan dan layanan. |
| Arab Saudi | Pertimbangan & Konversi | Gastronomi (61,92%), perkotaan (57,01%), bahari (48,98%), budaya (41,51%), ekowisata/alam sejuk (36,35%), wellness (25,35%); keluarga muda ramah Muslim | Greater Jakarta dan Puncak–Bogor–Bandung, Bali, Borobudur–Yogyakarta–Prambanan | DTW Bali: Ubud (1.300), Seminyak (1.000), Canggu (880), Uluwatu (720), Nusa Penida (590); Borobudur (170) — Populer di Arab Saudi | Belum ada DTW minat khusus yang terverifikasi: Puncak–Bogor–Bandung (alam sejuk) tidak punya kata kunci DTW Semrush; Prambanan hanya 20 | Tidak disarankan | Tahap pasar adalah Pertimbangan & Konversi, dan daya tarik yang paling khas bagi minatnya (alam sejuk Puncak–Bogor–Bandung) belum punya data Semrush, sehingga OOH belum dapat dipertanggungjawabkan. |
| Uni Emirat Arab | Pertimbangan & Konversi | Gastronomi (59,96%), perkotaan (57,66%), bahari (53,38%), budaya (45,93%), ekowisata (34,90%), wellness (28,26%); keluarga premium | Bali; Lombok–Gili Tramena dan Labuan Bajo sebagai opsi | DTW Bali: Ubud (2.400), Uluwatu (1.900), Nusa Penida, Canggu, Seminyak (masing-masing 1.300); Gili Islands dan Komodo Island (masing-masing 590); Borobudur (320) — Populer di UEA | Ubud/Bali untuk wellness keluarga premium (minat wellness 28,26%) | Tidak disarankan | Meskipun UEA mencatat iklan ruang publik sebagai sumber informasi (31%), tahap pasarnya Pertimbangan & Konversi dan pesan premium lebih terukur lewat video pendek serta paket operator, sehingga OOH tidak diprioritaskan. |
| Tiongkok | Inspirasi & Pertimbangan | Perkotaan (63,23%), gastronomi (60,70%), bahari (55,08%), budaya (40,19%), petualangan (39,12%); MICE; banyak datang lewat hub regional | Bali, Greater Jakarta, Kepulauan Riau, Manado–Likupang, Labuan Bajo | Tidak dapat diverifikasi per negara: Tiongkok daratan tidak tersedia di Semrush. Sebagai konteks agregat 14 pasar wisman: Ubud (124.290), Nusa Penida (83.280), Komodo Island (41.170) — Populer | Bunaken (2.540 agregat; Dikenal) untuk bahari di Manado–Likupang | Tidak disarankan | Kunci 1 tidak dapat diuji dengan data pencarian Tiongkok sendiri dan calon wisatawan Tiongkok mencari lewat platform lokal (Xiaohongshu, Douyin), sehingga inspirasi lebih tepat lewat konten platform tersebut. |
| Korea Selatan | Inspirasi & Pertimbangan | Perkotaan (61,33%), gastronomi (60,35%), bahari (55,21%), budaya (42,60%), wellness (29,55%); MICE; pasangan bulan madu, keluarga kecil, profesional | Bali; Lombok–Gili Tramena, Labuan Bajo, Manado–Likupang; Greater Jakarta dan Kepulauan Riau untuk MICE/golf | DTW Bali: Ubud (720), Canggu (590), Nusa Penida dan Uluwatu (masing-masing 480), Seminyak (210); Borobudur (390); Komodo Island (320); Gili Islands (170) — berlabel Populer secara relatif, tetapi volumenya kecil | Bunaken (20) terlalu kecil untuk dijadikan andalan | Tidak disarankan | Volume pencarian DTW tertinggi di Korea Selatan hanya 720 per bulan sehingga jejak informasi publik berbahasa Korea belum dapat disebut berlimpah; inspirasi lebih tepat lewat Naver, YouTube, dan Instagram. |
| Inggris | Inspirasi & Pertimbangan | Bahari (63,57%), gastronomi (54,35%), petualangan (48,23%), budaya (43,98%), ekowisata (38,38%); pasangan dan kelompok kecil yang berlibur lama 10–14 malam | Bali, Lombok–Gili Tramena, Labuan Bajo, Raja Ampat | Ubud (8.100), Nusa Penida, Gili Islands, Uluwatu (masing-masing 5.400), Komodo Island dan Canggu (masing-masing 4.400), Seminyak (4.400), Borobudur (2.400) — Populer di Inggris | Raja Ampat (kata kunci destinasi 6.600) untuk bahari, selam, dan ekowisata multi-destinasi | Layak selektif | Gili Islands dan Komodo Island adalah DTW flagship yang sangat erat dengan minat bahari dan petualangan Inggris, sehingga OOH dapat dipertimbangkan hanya di titik terbatas dengan kode QR ke panduan rute. |
| Belanda | Inspirasi & Pertimbangan | Gastronomi (63,02%), bahari (61,44%), petualangan (52,00%), budaya (50,02%), ekowisata (42,31%), geopark (afinitas 2,00); sejarah dan jejak leluhur | Borobudur–Yogyakarta–Prambanan, Bali, Lombok–Gili Tramena; Danau Toba, Bromo–Tengger–Semeru, Raja Ampat, Labuan Bajo; Greater Jakarta sebagai pintu masuk | Borobudur (4.400); DTW Bali: Ubud (6.600), Nusa Penida dan Uluwatu (masing-masing 4.400), Canggu (2.900); Komodo Island (1.600); Prambanan (1.300); Gili Islands (880) — Populer di Belanda | Prambanan (1.300; Populer di Belanda) sebagai pendamping Borobudur; Tana Toraja (320; Dikenal) untuk budaya | Layak selektif | Borobudur adalah DTW flagship budaya yang sangat erat dengan minat sejarah dan jejak leluhur Belanda, sehingga menjadi pasangan segmen–daya tarik terkuat untuk OOH selektif. |
| Amerika Serikat | Inspirasi & Pertimbangan | Bahari (62,21%), gastronomi (57,57%), perkotaan (56,43%), petualangan (43,72%), budaya (42,79%), ekowisata (37,81%); wisatawan matang yang berlibur lama lewat hub transit | Bali, Labuan Bajo, Lombok–Gili Tramena, Borobudur–Yogyakarta–Prambanan, Raja Ampat | Ubud (9.900), Komodo Island (8.100), Nusa Penida, Borobudur, Uluwatu (masing-masing 6.600), Canggu (4.400), Gili Islands dan Seminyak (masing-masing 3.600) — Populer di Amerika Serikat | Raja Ampat (kata kunci destinasi 14.800; raja ampat diving 2.900) untuk selam dan bahari | Layak selektif | Komodo Island dan Borobudur adalah DTW flagship yang cocok dengan minat bahari, petualangan, dan budaya Amerika Serikat, sehingga OOH selektif dapat dipertimbangkan di simpul perjalanan tertentu. |
| Rusia | Inspirasi & Pertimbangan (wisatawan liburan murni) | Bahari (72,67%), perkotaan (66,65%), gastronomi (61,93%), petualangan (53,95%), budaya (50,80%), wellness (37,69%); pembeli paket hotel/resor keluarga atau pasangan | Bali; Lombok–Gili Tramena sebagai lanjutan | Nusa Penida (210), Ubud (170), Canggu dan Uluwatu (masing-masing 90) — berlabel Populer secara relatif, tetapi volumenya sangat kecil | Gili Islands (10) terlalu kecil untuk dijadikan andalan | Tidak disarankan | Volume pencarian Google di Rusia sangat kecil (DTW tertinggi 210) dan pencarian lebih banyak berlangsung di mesin lokal, sehingga kelimpahan informasi flagship tidak terbukti dan promosi lebih tepat lewat konten digital berbahasa Rusia serta penyedia paket. |
| Jerman | Inspirasi & Pertimbangan (non-petualang); jalur petualang: Pertimbangan & Konversi | Bahari (65,72%), gastronomi (54,39%), petualangan (51,11%), budaya (42,60%), ekowisata (40,46%), geopark (18,99%); liburan sangat lama dan gemar riset | Bali (pintu masuk), Lombok–Gili Tramena, Labuan Bajo, Raja Ampat, Manado–Likupang, Bangka Belitung, Danau Toba, Toraja (tambahan) | Ubud dan Nusa Penida (masing-masing 8.100), Uluwatu (5.400), Gili Islands dan Canggu (masing-masing 3.600), Borobudur dan Komodo Island (masing-masing 2.900) — Populer di Jerman | Raja Ampat (kata kunci destinasi 12.100) untuk bahari/ekowisata; Tana Toraja (260; Dikenal) untuk budaya di luar jalur utama | Layak selektif | Untuk wisatawan non-petualang, Nusa Penida, Gili Islands, dan Komodo Island adalah DTW flagship yang erat dengan minat bahari, sedangkan jalur petualang berada pada tahap Pertimbangan & Konversi dan tidak membutuhkan OOH. |
| Prancis | Inspirasi & Pertimbangan (non-petualang); jalur petualang: Pertimbangan & Konversi | Bahari (70,14%), gastronomi (59,06%), petualangan (54,99%), budaya (49,55%); pasangan dan keluarga yang berlibur lama | Bali, Lombok–Gili Tramena, Labuan Bajo, Raja Ampat, Borobudur–Yogyakarta–Prambanan | Ubud (14.800), Nusa Penida (8.100), Uluwatu (6.600), Canggu (4.400), Gili Islands dan Borobudur (masing-masing 2.900), Komodo Island dan Seminyak (masing-masing 2.400) — Populer di Prancis | Raja Ampat (kata kunci destinasi 12.100) untuk bahari dan penyelaman | Layak selektif | Nusa Penida dan Gili Islands adalah DTW flagship bahari yang sangat erat dengan minat bahari Prancis (70,14%, tertinggi di antara pasar), sehingga OOH selektif dapat dipertimbangkan untuk wisatawan non-petualang. |

## 4. Catatan khusus menurut tahap funnel

### 4.1 Delapan pasar Inspirasi & Pertimbangan (kandidat utama ATL/OOH pendukung)

| Negara | Penilaian OOH | Pasangan segmen dan DTW yang paling kuat | Catatan |
|---|---|---|---|
| Inggris | Layak selektif | Bahari/petualangan × Gili Islands (5.400) dan Komodo Island (4.400) | Selancar hanya ceruk pendukung; golf tidak dipakai. |
| Belanda | Layak selektif | Sejarah/budaya/jejak leluhur × Borobudur (4.400), didampingi Prambanan (1.300) | Pasangan paling khas karena minatnya spesifik dan DTW-nya flagship. |
| Amerika Serikat | Layak selektif | Bahari/petualangan × Komodo Island (8.100); budaya × Borobudur (6.600) | Tidak ada penerbangan langsung; perjalanan melalui hub transit. |
| Jerman (non-petualang) | Layak selektif | Bahari × Nusa Penida (8.100), Gili Islands (3.600), Komodo Island (2.900) | Jalur petualang (Pertimbangan & Konversi) tidak membutuhkan OOH. |
| Prancis (non-petualang) | Layak selektif | Bahari × Nusa Penida (8.100) dan Gili Islands (2.900) | Minat bahari tertinggi (70,14%). Jalur petualang tidak membutuhkan OOH. |
| Tiongkok | Tidak disarankan | – | Tidak ada basis Semrush Tiongkok; pencarian berlangsung di platform lokal. |
| Korea Selatan | Tidak disarankan | – | Volume absolut kecil (DTW tertinggi 720). |
| Rusia | Tidak disarankan | – | Volume absolut sangat kecil (DTW tertinggi 210); sasaran adalah wisatawan liburan murni. |

Untuk lima pasar yang **layak selektif**, OOH tetap tunduk pada pengetatan AN-B3-33: hanya di titik terbatas yang sesuai dengan segmen, materi dirancang khusus untuk pasangan segmen dan DTW tersebut, menampilkan DTW flagship, memakai bahasa Inggris atau bahasa asli negara sasaran, dan wajib berkode QR atau *landing page* agar terukur. Kelayakan biaya dan lokasi penempatan belum dianalisis karena data biaya OOH per negara tidak tersedia.

### 4.2 Pasar Konversi & Advokasi dan Pertimbangan & Konversi

- **Konversi & Advokasi (Malaysia, Singapura, Australia, India):** tidak disarankan memakai OOH jangkauan luas. Pasar ini sudah mengenal Indonesia; kebutuhannya adalah penawaran, paket, dan kunjungan ulang melalui OTA, maskapai, dan kanal digital bertarget. DTW flagship tetap dipakai sebagai visual pada kanal digital tersebut.
- **Pertimbangan & Konversi (Jepang, Arab Saudi, Uni Emirat Arab):** tidak disarankan memakai OOH. Pertimbangan lebih efektif dibangun melalui mitra perjalanan (H.I.S./JTB, Almosafer, operator paket UEA) dan konten digital.
- **Titik transit/bandara:** tidak ada data proyek tentang efektivitas atau biaya OOH di bandara negara asal maupun bandara transit. Karena itu, OOH di titik transit tidak diusulkan; bila kelak dipertimbangkan, syarat Kunci 1/Kunci 2 dan kode QR tetap berlaku.

## 5. Catatan singkat untuk pasar wisnus

- **DTW flagship wisnus (Populer):** Dieng (301.000), Ubud (246.000), Canggu (165.000), Uluwatu (135.000), Karimunjawa (110.000), Seminyak (90.500), Borobudur (74.000), Prambanan (74.000), Kawah Ijen (74.000), Nusa Penida (60.500), dan Mandalika (40.500). Dieng, Karimunjawa, Kawah Ijen, Prambanan, dan Mandalika Populer bagi wisnus, tetapi tidak bagi wisman.
- **Kesesuaian minat:** Minat Utama wisnus adalah perkotaan (18,33%), pegunungan (16,20%), olahraga dan kesenian (14,76%), dan pedesaan (14,36%), dengan kuliner (43,60%) sebagai pendamping. Minat pegunungan bertemu dengan Dieng, Bromo, dan Kawah Ijen; minat budaya dan kesenian dengan Borobudur dan Prambanan.
- **Penilaian:** OOH domestik **tidak disarankan sebagai kanal utama**. Sebagian besar perjalanan wisnus berlangsung di dalam provinsi (71,3%), dan tahap funnel wisnus didominasi Pertimbangan & Konversi. Kebutuhan utamanya adalah paket menginap jarak dekat serta paket penerbangan langsung (0 transit) atau paket terpadu dengan destinasi transit (maksimal 1 transit), yang lebih tepat disampaikan melalui iklan digital bertarget, OTA, maskapai, dan kereta. Bila OOH domestik tetap dipertimbangkan, pilihannya hanya DTW flagship wisnus di titik transit yang relevan (misalnya stasiun kereta atau bandara) dengan kode QR.

## 6. Keterbatasan data

1. Tiongkok daratan tidak tersedia di Semrush, sehingga Kunci 1 untuk Tiongkok tidak dapat diuji dengan data pencarian negaranya sendiri.
2. Hanya 18 konsep DTW yang memiliki kata kunci Semrush; DTW di Greater Jakarta, Kepulauan Riau, Taman Nasional Teluk Cenderawasih, Pulau Weh, dan Medan belum dapat dikelas.
3. Volume Semrush mengukur pencarian Google. Di beberapa negara, pencarian juga berlangsung di platform atau mesin lokal (misalnya Xiaohongshu/Douyin di Tiongkok, Naver di Korea Selatan, Yandex di Rusia), sehingga volume Google dapat meremehkan minat di negara tersebut.
4. Volume adalah rata-rata bulanan pada saat penarikan 12 Desember 2026.
5. Data biaya dan lokasi OOH per negara tidak tersedia, sehingga penilaian hanya menyangkut kesesuaian segmen, minat, dan DTW.

## Lampiran A. Volume pencarian DTW per negara (Semrush)

t.a. = tidak tersedia (Tiongkok); t.t. = tidak tercatat pada basis data negara tersebut.

| DTW | Malaysia | Singapura | Australia | India | Jepang | Arab Saudi | UEA | Tiongkok | Korsel | Inggris | Belanda | AS | Rusia | Jerman | Prancis | Jumlah 14 pasar |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ubud | 5.400 | 6.600 | 18.100 | 40.500 | 1.600 | 1.300 | 2.400 | t.a. | 720 | 8.100 | 6.600 | 9.900 | 170 | 8.100 | 14.800 | 124.290 |
| nusa penida | 5.400 | 4.400 | 9.900 | 27.100 | 1.300 | 590 | 1.300 | t.a. | 480 | 5.400 | 4.400 | 6.600 | 210 | 8.100 | 8.100 | 83.280 |
| uluwatu | 3.600 | 4.400 | 18.100 | 8.100 | 1.000 | 720 | 1.900 | t.a. | 480 | 5.400 | 4.400 | 6.600 | 90 | 5.400 | 6.600 | 66.790 |
| seminyak | 3.600 | 3.600 | 14.800 | 9.900 | 480 | 1.000 | 1.300 | t.a. | 210 | 4.400 | 1.900 | 3.600 | 20 | 1.600 | 2.400 | 48.810 |
| canggu | 3.600 | 4.400 | 9.900 | 5.400 | 2.900 | 880 | 1.300 | t.a. | 590 | 4.400 | 2.900 | 4.400 | 90 | 3.600 | 4.400 | 48.760 |
| komodo island | 5.400 | 4.400 | 5.400 | 4.400 | 1.000 | 210 | 590 | t.a. | 320 | 4.400 | 1.600 | 8.100 | 50 | 2.900 | 2.400 | 41.170 |
| borobudur | 4.400 | 3.600 | 1.900 | 4.400 | 1.900 | 170 | 320 | t.a. | 390 | 2.400 | 4.400 | 6.600 | 40 | 2.900 | 2.900 | 36.320 |
| gili islands | 1.000 | 1.900 | 5.400 | 9.900 | 390 | 170 | 590 | t.a. | 170 | 5.400 | 880 | 3.600 | 10 | 3.600 | 2.900 | 35.910 |
| prambanan | 880 | 1.000 | 390 | 720 | 590 | 20 | 20 | t.a. | 110 | 390 | 1.300 | 1.000 | 70 | 1.300 | 880 | 8.670 |
| belitung | 1.300 | 4.400 | 720 | 210 | 110 | 10 | 10 | t.a. | 10 | 210 | 260 | 320 | 40 | 390 | 320 | 8.310 |
| bunaken | 170 | 260 | 210 | 20 | 140 | 20 | 30 | t.a. | 20 | 140 | 390 | 260 | 10 | 480 | 390 | 2.540 |
| mandalika | 1.000 | 210 | 170 | 320 | 110 | 20 | 20 | t.a. | 20 | 140 | 50 | 210 | 10 | 390 | 260 | 2.930 |
| tana toraja | 320 | 140 | 210 | 90 | 20 | 20 | t.t. | t.a. | t.t. | 170 | 320 | 480 | 30 | 260 | 140 | 2.200 |
| derawan | 110 | 20 | 20 | 110 | 20 | t.t. | 20 | t.a. | 20 | 20 | 30 | 20 | 10 | 30 | 70 | 500 |
| kawah ijen | 1.900 | 720 | 480 | 880 | 390 | 40 | 20 | t.a. | 110 | 390 | 390 | 1.600 | 70 | 590 | 1.600 | 9.180 |
| mentawai | 880 | 260 | 880 | 320 | 480 | 20 | 20 | t.a. | 20 | 390 | 590 | 880 | 20 | 720 | 1.000 | 6.480 |
| dieng | 1.600 | 720 | 170 | 260 | 390 | t.t. | 30 | t.a. | 90 | 320 | 110 | 2.900 | 10 | 720 | 480 | 7.800 |
| karimunjawa | 1.300 | 720 | 320 | 70 | 140 | 110 | t.t. | t.a. | 170 | 260 | 1.000 | 260 | 10 | 880 | 880 | 6.120 |

## Lampiran B. Volume pencarian kata kunci destinasi per negara (Semrush)

| Destinasi (kata kunci) | Malaysia | Singapura | Australia | India | Jepang | Arab Saudi | UEA | Tiongkok | Korsel | Inggris | Belanda | AS | Rusia | Jerman | Prancis | Jumlah 14 pasar |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| bali | 27.100 | 22.200 | 90.500 | 368.000 | 12.100 | 9.900 | 18.100 | t.a. | 4.400 | 90.500 | 40.500 | 246.000 | 2.400 | 110.000 | 135.000 | 1.176.700 |
| raja ampat | 4.400 | 4.400 | 9.900 | 6.600 | 1.900 | 480 | 1.000 | t.a. | 590 | 6.600 | 5.400 | 14.800 | 140 | 12.100 | 12.100 | 80.410 |
| lombok | 14.800 | 9.900 | 18.100 | 9.900 | 2.900 | 1.300 | 1.600 | t.a. | 1.900 | 12.100 | 12.100 | 9.900 | 1.600 | 18.100 | 14.800 | 129.000 |
| labuan bajo | 22.200 | 8.100 | 4.400 | 2.400 | 1.300 | 320 | 390 | t.a. | 480 | 1.900 | 1.600 | 3.600 | 10 | 2.400 | 1.900 | 51.000 |
| jakarta | 22.200 | 12.100 | 18.100 | 60.500 | 6.600 | 2.900 | 5.400 | t.a. | 2.400 | 27.100 | 12.100 | 90.500 | 1.900 | 33.100 | 33.100 | 328.000 |
| batam | 40.500 | 22.200 | 1.900 | 4.400 | 880 | 320 | 590 | t.a. | 480 | 1.900 | 880 | 4.400 | 30 | 2.400 | 1.300 | 82.180 |
| bintan | 5.400 | 18.100 | 1.300 | 1.600 | 260 | 20 | 140 | t.a. | 140 | 1.000 | 320 | 720 | 10 | 1.300 | 590 | 30.900 |
| lake toba | 5.400 | 2.900 | 1.300 | 1.300 | 210 | 20 | 110 | t.a. | 20 | 1.000 | 720 | 2.900 | 20 | 590 | 590 | 17.080 |
| mount bromo | 22.200 | 0 | 2.900 | 6.600 | 320 | 70 | 390 | t.a. | 480 | 3.600 | 1.600 | 4.400 | 70 | 2.900 | 1.300 | 46.830 |
| yogyakarta | 8.100 | 8.100 | 3.600 | 5.400 | 1.600 | 390 | 480 | t.a. | 590 | 2.900 | 2.900 | 5.400 | 110 | 3.600 | 3.600 | 46.770 |
| manado | 2.400 | 1.900 | 1.000 | 590 | 480 | 10 | 110 | t.a. | 390 | 480 | 720 | 1.600 | 50 | 880 | 720 | 11.330 |
| wakatobi | 320 | 320 | 320 | 140 | 140 | 30 | 30 | t.a. | 30 | 210 | 140 | 1.000 | 20 | 590 | 210 | 3.500 |
| morotai | 110 | 30 | 260 | 30 | 30 | 30 | 30 | t.a. | 30 | 50 | 110 | 170 | 10 | 880 | 90 | 1.860 |
| bangka belitung | 720 | 320 | 90 | 110 | 50 | 20 | 20 | t.a. | 20 | 40 | 20 | 210 | 10 | 140 | 70 | 1.840 |

**Sumber:** Teable bsemLeX4HiUacV4SzTO: semrush_volume_entitas_v1 (ditarik 12 Desember 2026), ref_dtw_v1, dtw_minat_v1, klasifikasi_popularitas_dtw_v1 (kosong). Arsip lokal: draf_an_b3_19_sd_29.md (AN-B3-24 s.d. AN-B3-28), draf_an_b3_30_sd_37.md (AN-B3-30 s.d. AN-B3-33), profil_dan_penimbangan_segmen_an_b3_01_02.md. Arahan Galih tentang ATL dan DTW flagship, 26 Desember 2026.
