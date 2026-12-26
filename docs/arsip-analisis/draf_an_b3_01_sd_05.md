# Draf Awal Bab III Subbab 3.0 Pengantar Formulasi Strategi — AN-B3-01 s.d. AN-B3-05

**Status:** draf untuk reviu Galih. **Belum disimpan ke Teable.** Teable hanya dibaca; tidak ada baris yang diubah.
**Disusun:** 25 Desember 2026 (malam, WIB), dari base Teable `bsemLeX4HiUacV4SzTO` dan naskah *Pedoman Penyusunan Strategi Pemasaran Pariwisata* (Kementerian Pariwisata, Desember 2025), berkas `/workspace/audit-funnel/txt/pedoman.txt`.

| Kode | ID baris | Elemen pedoman | Topik | Cakupan | Status saat ini |
|---|---|---|---|---|---|
| AN-B3-01 | `rectYVCgMluloHBgnG6` | B3-2 | Profil pasar sasaran gabungan (pendekatan multi segment) | 15 Negara Fokus; 38 Provinsi | Belum diisi |
| AN-B3-02 | `recSqQaMCgcuyD7djk9` | B3-3 | Cara menimbang target segmen (potensi kunjungan, pengeluaran, akses, kesesuaian destinasi) | 15 Negara Fokus | Belum diisi |
| AN-B3-03 | `rec4qWmpgRHyMieEAcl` | B3-4 | Catatan jadwal peninjauan fokus pasar secara periodik | Nasional | Belum diisi |
| AN-B3-04 | `recohNnVmZk03MHg8z7` | B3-6 | Aturan pembagian Utama dan Potensial untuk wisman dan wisnus (geografis dan minat) | 15 Negara Fokus; 38 Provinsi | Belum diisi |
| AN-B3-05 | `recHUsQPLKvqH8DdxWL` | B3-7 | Aturan segmentasi pasar wisman menurut negara asal dan minat (Utama, Potensial, Fokus) | 15 Negara Fokus | Belum diisi |

Catatan kolom: tabel `analisis_tim_peneliti_v1` tidak memiliki kolom `pertanyaan_kunci`. Pertanyaan yang dijawab tiap slot dibaca dari `topik_analisis` dan uraian elemen di `status_elemen_pedoman_v1`.

## Catatan istilah (diverifikasi ke naskah Pedoman)

- **multi segment** — tertulis demikian di Pedoman hlm. 28: "menggabungkan dua atau lebih dimensi segmentasi pasar (geografis, demografis, psikografis, dan perilaku)".
- **Pasar Utama (Established Market)**, **Pasar Potensial (Emerging)**, **Minat Utama (High Demand)**, **Minat Potensial (Growing Demand)** — hlm. 29 (Gambar 3.1), hlm. 32, hlm. 35.
- **Fokus Pasar (Strategic Direction)** — hlm. 33; **Fokus Minat (Strategic Direction)** — hlm. 36.
- **Level 1 – Siap Jual, Level 2 – Berkembang, Level 3 – Bertumbuh** — hlm. 27. Sesuai arahan Galih, Level 3 ditulis **Level 3 – Bertumbuh / Rintisan** karena Kementerian Pariwisata berencana mengganti "Bertumbuh" menjadi "Rintisan".
- **Daya Tarik Populer, Daya Tarik Dikenal, Daya Tarik Tumbuh** — hlm. 27 dan 47. Popularitas menurut Galih diukur dari volume pencarian calon wisatawan (Semrush).
- Perhatian istilah: Laporan Kinerja Deputi Bidang Pemasaran 2025 memakai frasa "15 Pasar Utama" untuk 15 negara fokus. Frasa itu **tidak sama** dengan "Pasar Utama" menurut Pedoman. Menurut Pedoman, Fokus Pasar adalah turunan Renstra atau arahan Menteri dan dapat berasal dari Pasar Utama maupun Pasar Potensial (hlm. 33). Karena itu, 15 negara fokus dalam draf ini disebut **15 negara fokus**, dan pembagiannya menjadi Pasar Utama atau Pasar Potensial **belum ditetapkan**.

## Status data klasifikasi di Teable

- `klasifikasi_pasar_minat_v1`: hanya 15 baris, semuanya jenis *Negara*, segmen *Wisman*, status **"Belum ditetapkan"**. Belum ada baris untuk provinsi asal wisnus maupun untuk minat.
- `konfig_bobot_matriks_v1`: bobot yang ada hanya untuk matriks pencocokan destinasi (skor sel Daya Tarik Utama 1, Pendukung 0,5; sinyal pasar Semrush, Amadeus, BPS, Tripadvisor masing-masing 1; ambang Skor Cocok 70; batas peringkat sinyal 5). **Tidak ada bobot** untuk empat pertimbangan target segmen di Pedoman hlm. 28.
- Indeks prioritas pasar (bobot yang diputuskan Galih pada 29 November 2025: nilai ekonomi 35, akses penerbangan 20, potensi pasar 15, pertumbuhan 10, sebaran ke luar Bali 10, pemerataan musim 10) tersimpan sebagai salinan lokal `/workspace/salin-data-pasar-teable-20261221/muatan/ipp_indeks_prioritas_final_v4_salinan_v1.json`. Tabel Teable-nya (`ipp_indeks_prioritas_final_v4_salinan_v1`) **sudah tidak ada** di base saat ini. Indeks itu mencakup 23 negara dan **tidak memuat Malaysia, Singapura, dan Uni Emirat Arab**, serta mengeluarkan Taiwan dan Hong Kong. Karena itu indeks ini hanya disebut sebagai bahan pembanding kerja tim, bukan dasar penetapan.
- `dokumen_strategis_evaluasi_v1` butir A11: tidak ditemukan keputusan Kementerian Pariwisata tentang jadwal peninjauan fokus pasar.
- `keputusan_funnel_pasar_v1`: tahap funnel 15 negara sudah *Disetujui*, dan memuat jumlah rute langsung, kursi pulang-pergi, serta status uji kapasitas kursi.

---

## AN-B3-01 — Profil pasar sasaran gabungan (pendekatan multi segment)

### Dasar Pedoman
Pedoman hlm. 28: penetapan fokus pasar adalah pemilihan satu atau beberapa segmen pasar yang dinilai paling potensial dan relevan. Strategi pemasaran pariwisata "seringkali menggunakan pendekatan multi segment, yaitu menggabungkan dua atau lebih dimensi segmentasi pasar (geografis, demografis, psikografis, dan perilaku)". Contoh Pedoman: "wisatawan usia muda (demografis) dari Jepang (geografis) dengan minat terhadap adventure travel (psikografis dan perilaku)". Hlm. 29: untuk penyusunan Strategi Pemasaran Pariwisata, fokus pasar terutama dilakukan secara geografis (negara dan provinsi/kota) dan psikografis (minat wisatawan), untuk wisman dan wisnus.

### Data yang dipakai
- Geografis wisman: `pasar_portofolio_v1` (BPS 2025), `m03_negara`.
- Demografis wisman: `seg_demografi_wisman_v1` (generasi dan maksud kunjungan, 2025).
- Psikografis/perilaku wisman: `seg_minat_pes_v1` (minat menurut Survei Pengeluaran Wisatawan Mancanegara, PES, 2025), `minat_terpilih_negara_v1`.
- Geografis wisnus: `stat_wisnus_wisnas` (perjalanan wisnus menurut provinsi asal, 2025), `ref_provinsi_v1` (38 provinsi).
- Tahap funnel: `keputusan_funnel_pasar_v1` dan sintesis `AN-B2-06`.

### Gambaran data 15 negara fokus (2025)

| Negara | Kunjungan 2025 | Tumbuh 2024–2025 | Generasi terbesar (PES 2025) | Berlibur | Minat teratas (PES 2025) | Tahap funnel (disetujui) |
|---|---:|---:|---|---:|---|---|
| Malaysia | 2.639.749 | +16,26% | Milenial 26,89% | 64,03% | Gastronomi 67,74%; Perkotaan 58,48% | Konversi dan Advokasi |
| Australia | 1.754.791 | +5,00% | Gen X 26,37%; Baby Boomer 24,65% | 86,43% | Bahari 69,48% | Konversi dan Advokasi |
| Singapura | 1.526.438 | +8,62% | Gen X 26,52%; Baby Boomer 24,91% | 73,90% | Perkotaan 62,48%; Wellness 30,48% | Konversi dan Advokasi |
| Tiongkok | 1.344.074 | +12,24% | Milenial 41,82% | 75,09% | Perkotaan 63,23%; Gastronomi 60,70% | Inspirasi dan Pertimbangan |
| India | 734.490 | +3,42% | Milenial 34,96% | 72,68% | Perkotaan 58,17%; Gastronomi 56,24% | Konversi dan Advokasi |
| Korea Selatan | 496.862 | +13,97% | Gen X 29,68%; Milenial 29,29% | 77,21% | Perkotaan 61,33%; Gastronomi 60,35% | Inspirasi dan Pertimbangan |
| Inggris | 412.902 | +5,38% | Milenial 26,63%; Gen X 25,59% | 87,61% | Bahari 63,57% | Inspirasi dan Pertimbangan |
| Amerika Serikat | 412.115 | −0,91% | Gen X 25,63%; Baby Boomer 24,70% | 83,34% | Bahari 62,21% | Inspirasi dan Pertimbangan |
| Jepang | 380.079 | +12,15% | Gen X 32,23% | 68,45% (bisnis 23,61%) | Gastronomi 58,58%; MICE 25,14% | Pertimbangan dan Konversi |
| Prancis | 367.904 | +6,20% | Milenial 28,23% | 89,18% | Bahari 70,14% | Inspirasi dan Pertimbangan |
| Jerman | 287.596 | +2,35% | Milenial 29,10% | 87,04% | Bahari 65,72%; Petualangan 51,11% | Inspirasi dan Pertimbangan |
| Belanda | 251.941 | −18,68% | Milenial 23,99% | 81,88% | Gastronomi 63,02%; Bahari 61,44% | Inspirasi dan Pertimbangan |
| Rusia | 219.162 | +21,67% | Milenial 38,26% | 89,21% | Bahari 72,67% | Pertimbangan dan Konversi |
| Arab Saudi | 156.318 | +15,31% | Milenial 33,08% | 75,17% | Gastronomi 61,92% | Pertimbangan dan Konversi |
| Uni Emirat Arab | 11.293 | +24,95% | Milenial 39,26% | 73,76% | Gastronomi 59,96% | Pertimbangan dan Konversi |

Lima belas negara fokus menyumbang 10.995.714 kunjungan, atau sekitar 71,5% dari 15.386.646 kunjungan wisman 2025, dan sekitar 80,3% nilai pasar pada `pasar_portofolio_v1`.

### Gambaran data wisnus menurut provinsi asal (2025)
Total perjalanan wisnus 2025 sebanyak 1.200.332.559. Lima provinsi asal terbesar: Jawa Barat 218.795.015 (+21,2%), Jawa Timur 203.899.566 (−0,5%), Jawa Tengah 141.237.727 (+7,2%), DKI Jakarta 101.652.702 (+12,4%), dan Banten 76.184.966 (+23,1%). Kelimanya menyumbang sekitar 61,8% perjalanan wisnus. Pedoman hlm. 37 juga menyebut Jawa Barat, Jawa Timur, Jawa Tengah, DKI Jakarta, dan Banten sebagai provinsi besar yang memberi kontribusi utama. Data minat wisnus per provinsi belum diolah pada slot ini; pengelompokannya menjadi isi `AN-B3-13` s.d. `AN-B3-18`.

### Draf kolom `hasil_analisis_insight`

Pendekatan multi segment menurut Pedoman (hlm. 28) menggabungkan dua atau lebih dimensi segmentasi, yaitu geografis, demografis, psikografis, dan perilaku, agar gambaran pasar lebih akurat. Untuk Strategi Pemasaran Pariwisata, Pedoman (hlm. 29) menekankan dua dimensi: geografis (negara untuk wisman, provinsi untuk wisnus) dan psikografis (minat wisatawan). Dimensi demografis dan perilaku dipakai sebagai pelengkap untuk mempertajam profil di dalam tiap negara atau provinsi.

Untuk wisman, data 2025 menunjukkan bahwa negara asal saja belum cukup menggambarkan pasar sasaran. Contoh gabungan dari data proyek:
- Australia (geografis) didominasi Gen X dan Baby Boomer (demografis), 86,43% berlibur (perilaku), dengan minat bahari 69,48% (psikografis). Profil ini sesuai dengan arahan Bab II untuk segmen senior dan keluarga matang serta minat selancar dan selam.
- Jepang (geografis) didominasi Gen X (32,23%), dengan porsi bisnis tertinggi di antara 15 negara (23,61%), serta minat gastronomi, budaya, dan MICE. Profil ini sesuai dengan arahan Meetings, Incentives, Conferences, and Exhibitions (MICE)/bleisure dan segmen senior, di samping Joshi Tabi untuk perempuan muda.
- Tiongkok, Uni Emirat Arab, Arab Saudi, dan Rusia (geografis) didominasi Milenial (33–42%), sehingga pesan dan kanalnya lebih tepat diarahkan ke kelompok usia yang lebih muda.
- Malaysia (geografis) memiliki porsi berlibur terendah (64,03%) dan porsi "personal lainnya" 30,93%, dengan minat gastronomi 67,74% yang pada Bab II dibaca bersama perhatian pada kuliner halal.

Untuk wisnus, dimensi geografis adalah provinsi asal. Lima provinsi asal terbesar (Jawa Barat, Jawa Timur, Jawa Tengah, DKI Jakarta, dan Banten) menyumbang sekitar 61,8% dari 1.200.332.559 perjalanan wisnus 2025. Profil gabungan wisnus per provinsi (provinsi asal + minat) akan disusun pada slot wisnus berikutnya.

Profil gabungan ini adalah gambaran deskriptif. Penetapan segmen sasaran gabungan per negara belum dilakukan, dan pembagian 15 negara menjadi Pasar Utama, Pasar Potensial, atau Fokus Pasar menurut Pedoman masih "Belum ditetapkan" di `klasifikasi_pasar_minat_v1`.

### Draf kolom `implikasi_atau_rekomendasi`

1. Profil pasar sasaran untuk Bab III disusun secara gabungan: negara asal (wisman) atau provinsi asal (wisnus) sebagai dasar, lalu dipertajam dengan minat, generasi, dan maksud kunjungan. Contoh penulisannya mengikuti Pedoman, misalnya "Milenial dari Tiongkok yang berminat pada wisata perkotaan dan gastronomi".
2. Tahap funnel ditulis terpisah (Inspirasi/Awareness, Pertimbangan/Consideration, Konversi dan Advokasi/Conversion dan Advocacy), karena tiap tahap dapat menyasar segmen gabungan yang berbeda dan tidak harus berurutan.
3. Pesan untuk tiap profil gabungan ditulis dalam bahasa Inggris, atau bahasa Inggris dan bahasa asli negara sasaran (bahasa asli ditulis asli, bukan sekadar terjemahan).
4. Konten ramah pencarian kecerdasan buatan (AI) disiapkan untuk seluruh 15 negara sejak sekarang, termasuk pasar dengan adopsi AI rendah seperti Jerman.
5. Untuk Rusia, Australia, Prancis, dan Amerika Serikat, profil gabungan dibaca dengan catatan kehati-hatian: sebagian kehadiran warganya di Bali berpotensi beririsan dengan investasi/penanaman modal asing (PMA) atau tinggal lama, sehingga tidak seluruh kunjungan otomatis dibaca sebagai wisata liburan murni.
6. Perbaikan kualitas fisik destinasi serta penegakan izin usaha, investasi, dan imigrasi dicatat sebagai hal tertunda (pending) lintas kementerian/lembaga dan pemerintah daerah, bukan sebagai aksi pemasaran Kementerian Pariwisata.

---

## AN-B3-02 — Cara menimbang target segmen

### Dasar Pedoman
Pedoman hlm. 28: penetapan pasar sasaran (target segmen) dilakukan dengan mempertimbangkan empat hal: **potensi kunjungan, kemudahan akses, tingkat pengeluaran, dan kesesuaian destinasi dengan karakter segmen pasar**. Pedoman tidak memberi bobot angka untuk keempat pertimbangan ini. Pada kerangka kebijakan nasional, penentuan Fokus Pasar mengacu pada RPJMN dan Renstra Kementerian Pariwisata, serta mempertimbangkan *market intelligence*, tren perjalanan wisman dan wisnus, dan evaluasi kinerja pasar tahun-tahun sebelumnya (hlm. 28).

### Padanan data proyek untuk empat pertimbangan

| Pertimbangan Pedoman (hlm. 28) | Data proyek | Catatan |
|---|---|---|
| Potensi kunjungan | `stat_wisman`, `pasar_portofolio_v1` (kunjungan, pertumbuhan); pangsa Indonesia di Singapura, Malaysia, Thailand, dan Vietnam (`stat_wisman_kompetitor_asean`) | Potensi ambil pangsa terbesar: Tiongkok (pangsa Indonesia 7,13%), Korea Selatan (6,60%), India (10,90%), Jepang (11,42%), Uni Emirat Arab (3,83%) |
| Kemudahan akses | `keputusan_funnel_pasar_v1` (rute langsung, kursi pulang-pergi, status uji kursi); `f25_konektivitas_negara` kosong (0 baris) | Amerika Serikat, Inggris, Prancis, Jerman: 0 rute langsung; Rusia 1 rute; India 4 rute |
| Tingkat pengeluaran | `stat_pengeluaran_wisman`, `pasar_portofolio_v1` (belanja per kunjungan, lama tinggal, nilai pasar) | Nilai pasar tertinggi: Australia USD 2.521,3 juta, Tiongkok USD 1.630,17 juta, Malaysia USD 1.568,91 juta |
| Kesesuaian destinasi dengan karakter segmen | `ref_daya_tarik_minat_destinasi_v1`, `seg_minat_pes_v1`, hasil `AN-B2-07` dan `AN-B2-08` | Kesiapan destinasi (Level 1 – Siap Jual, Level 2 – Berkembang, Level 3 – Bertumbuh / Rintisan) membatasi intensitas promosi |

### Data akses dan nilai 15 negara fokus (2025)

| Negara | Nilai pasar (USD juta) | Belanja per kunjungan (USD) | Lama tinggal (malam) | Rute langsung | Kursi pulang-pergi | Status uji kursi |
|---|---:|---:|---:|---:|---:|---|
| Australia | 2.521,30 | 1.436,81 | 9,33 | 14 | 5.541.951 | tipis_indikatif |
| Tiongkok | 1.630,17 | 1.212,86 | 22,82 | 21 | 2.872.663 | tipis_indikatif |
| Malaysia | 1.568,91 | 594,34 | 7,05 | 28 | 12.545.730 | memadai_indikatif |
| Singapura | 952,12 | 623,75 | 6,86 | 15 | 9.656.294 | memadai_indikatif |
| India | 810,69 | 1.103,74 | 7,04 | 4 | 468.292 | bersyarat |
| Korea Selatan | 799,43 | 1.608,96 | 7,79 | 5 | 1.484.153 | tipis_indikatif |
| Amerika Serikat | 796,64 | 1.933,06 | 11,56 | 0 | 0 | bersyarat |
| Inggris | 753,51 | 1.824,91 | 12,98 | 0 | 0 | bersyarat |
| Prancis | 709,21 | 1.927,71 | 16,76 | 0 | 0 | bersyarat |
| Jerman | 544,88 | 1.894,59 | 17,47 | 0 | 0 | bersyarat |
| Jepang | 486,63 | 1.280,33 | 6,49 | 3 | 1.187.572 | tipis_indikatif |
| Belanda | 485,02 | 1.925,12 | 20,33 | 1 | 88.379 | bersyarat |
| Rusia | 404,58 | 1.846,05 | 24,43 | 1 | 99.224 | bersyarat |
| Arab Saudi | 277,37 | 1.774,41 | 12,99 | 11 | 2.089.134 | memadai_indikatif |
| Uni Emirat Arab | 20,12 | 1.781,70 | 9,69 | 6 | 1.905.427 | memadai_indikatif |

Catatan: kursi 0 untuk Amerika Serikat, Inggris, Prancis, dan Jerman berarti tidak ada rute langsung terjadwal yang tercatat; wisatawan dari negara-negara ini datang melalui hub transit. Status uji kursi memakai label tabel apa adanya.

### Draf kolom `hasil_analisis_insight`

Pedoman (hlm. 28) menetapkan empat pertimbangan untuk memilih target segmen: potensi kunjungan, kemudahan akses, tingkat pengeluaran, dan kesesuaian destinasi dengan karakter segmen pasar. Pedoman tidak menetapkan bobot angka maupun ambang untuk keempatnya. Karena itu, keempat pertimbangan dibaca berdampingan, bukan digabung menjadi satu skor.

Pembacaan data 2025 untuk 15 negara fokus:
- **Potensi kunjungan.** Malaysia, Australia, Singapura, dan Tiongkok adalah penyumbang kunjungan terbesar. Dibandingkan pesaing ASEAN, peluang menambah kunjungan paling besar ada di Tiongkok, Korea Selatan, India, Jepang, dan Uni Emirat Arab, karena pangsa Indonesia di negara-negara tersebut masih rendah.
- **Kemudahan akses.** Malaysia, Singapura, Arab Saudi, dan Uni Emirat Arab memiliki kapasitas kursi yang tercatat memadai. Amerika Serikat, Inggris, Prancis, dan Jerman tidak memiliki rute langsung, sehingga aksesnya bergantung pada hub transit (untuk Amerika Serikat, Bab II mengarahkan hub Singapura dan Jepang). India dan Rusia memiliki rute langsung terbatas.
- **Tingkat pengeluaran.** Australia, Tiongkok, dan Malaysia menghasilkan nilai pasar terbesar. Pasar Eropa, Amerika Serikat, Rusia, Arab Saudi, dan Uni Emirat Arab memiliki belanja per kunjungan tinggi, sebagian karena lama tinggal yang panjang.
- **Kesesuaian destinasi dengan karakter segmen.** Minat tiap negara dicocokkan dengan daya tarik destinasi dan kesiapan destinasinya. Destinasi Level 2 – Berkembang dan Level 3 – Bertumbuh / Rintisan dipromosikan secara selektif atau terkendali sesuai hasil `AN-B2-07`.

Dua catatan memengaruhi pembacaan angka. Pertama, sesuai arahan Galih (26 November 2025), setiap usulan fokus pasar atau pasar potensial diuji terhadap kapasitas kursi maskapai; pasar dengan kursi terbatas ditandai bersyarat. Kedua, untuk Rusia, Australia, Prancis, dan Amerika Serikat, volume kunjungan dan nilai pasar dibaca dengan catatan kehati-hatian irisan wisata dengan investasi/PMA atau tinggal lama di Bali.

### Draf kolom `implikasi_atau_rekomendasi`

1. Penimbangan target segmen memakai empat pertimbangan Pedoman (hlm. 28) secara berdampingan, dilengkapi uji kapasitas kursi. **Usulan untuk diputuskan Galih:** tidak memakai bobot angka untuk keempat pertimbangan, karena Pedoman tidak menetapkannya dan belum ada keputusan tim. Indeks prioritas pasar November 2025 hanya dipakai sebagai pembanding kerja, dan indeks itu tidak memuat Malaysia, Singapura, dan Uni Emirat Arab.
2. Hasil penimbangan menjadi bahan pembagian Pasar Utama dan Pasar Potensial pada `AN-B3-06` s.d. `AN-B3-08`, bukan penetapan pada slot ini.
3. Kandidat pasar alternatif di luar 15 negara (Taiwan, Filipina, Hong Kong, Kanada, Italia, Spanyol, dan Swiss) dapat ditimbang dengan empat pertimbangan yang sama bila Indonesia ingin membuka pasar baru. Potensi wisata murni sebagian kandidat ini dapat lebih tinggi daripada Rusia. Taiwan dan Hong Kong belum dirinci BPS pada publikasi 2025.
4. Akses melalui hub transit tidak dibaca sebagai tidak adanya akses, tetapi sebagai akses bersyarat yang perlu kerja sama dengan maskapai dan hub.

---

## AN-B3-03 — Catatan jadwal peninjauan fokus pasar secara periodik

### Dasar Pedoman
Pedoman hlm. 28: "Proses ini dilakukan secara periodik sekurang-kurangnya setiap dua tahun, untuk menyesuaikan dengan dinamika pasar global, tren perjalanan baru, dan hasil evaluasi kinerja pemasaran di tahun-tahun sebelumnya." Hlm. 33: pengelolaan segmen pasar dilakukan "secara berkelanjutan dan berbasis hasil evaluasi kinerja tahunan". Hlm. 33 juga menyatakan Pasar Potensial dapat ditingkatkan menjadi Pasar Utama apabila hasil evaluasi menunjukkan peningkatan signifikan.

### Data proyek
- `dokumen_strategis_evaluasi_v1` butir A11: tidak ditemukan keputusan Kementerian Pariwisata tentang jadwal peninjauan fokus pasar.
- `kem_fokus_pasar_evolusi_v1`: daftar pasar berubah dalam waktu singkat: 14 pasar (Strategi Pemasaran 2025), 15 pasar (ditambah Rusia), penyempitan sementara menjadi 7 pasar aktif pada strategi pivot 2026, lalu usulan kembali bertahap ke 15 pasar. Catatan tahap terakhir menyebut peninjauan bulanan dan keputusan oleh Deputi Bidang Pemasaran; catatan tabel menyebutnya "usulan penyelarasan Sintesis slide 3, belum keputusan".

### Draf kolom `hasil_analisis_insight`

Pedoman (hlm. 28) mewajibkan peninjauan fokus pasar secara periodik, sekurang-kurangnya setiap dua tahun, agar sesuai dengan dinamika pasar global, tren perjalanan baru, dan hasil evaluasi kinerja pemasaran. Pedoman juga menyebut evaluasi kinerja tahunan sebagai dasar pengelolaan segmen (hlm. 33). Pedoman tidak menetapkan bulan, tahun mulai, atau pihak pemutus peninjauan.

Pengalaman 2025–2026 menunjukkan daftar pasar dapat berubah lebih cepat dari dua tahun. Daftar bergerak dari 14 pasar menjadi 15 pasar, lalu menyempit sementara menjadi 7 pasar aktif pada strategi pivot 2026, dan diusulkan kembali bertahap ke 15 pasar. Perubahan ini menunjukkan perlunya pemantauan yang lebih sering daripada batas minimum dua tahun, tanpa mengubah batas minimum tersebut.

### Draf kolom `implikasi_atau_rekomendasi`

1. Penetapan fokus pasar ditinjau sekurang-kurangnya setiap dua tahun sesuai Pedoman (hlm. 28), dengan bahan evaluasi kinerja tahunan (hlm. 33).
2. **Usulan untuk diputuskan Galih:** di antara dua peninjauan, dilakukan pemantauan tahunan atas kunjungan, nilai pasar, akses, dan pangsa terhadap pesaing ASEAN. Pemantauan tahunan tidak otomatis mengubah penetapan; perubahan hanya dilakukan pada peninjauan atau bila ada arahan Menteri/Deputi.
3. Bahan peninjauan mencakup kandidat pasar alternatif di luar 15 negara (Taiwan, Filipina, Hong Kong, Kanada, Italia, Spanyol, Swiss), dengan uji kapasitas kursi.
4. Jadwal pasti (bulan dan tahun peninjauan berikutnya) belum ditetapkan karena tidak ada keputusan Kementerian Pariwisata (butir A11).

---

## AN-B3-04 — Aturan pembagian Utama dan Potensial untuk wisman dan wisnus (geografis dan minat)

### Dasar Pedoman
- Hlm. 29: fokus pasar dilakukan untuk wisman (geografis negara dan psikografis minat) dan wisnus (geografis provinsi dan psikografis minat). "Untuk segmentasi secara geografis dan minat, Fokus Pasar akan dibagi menjadi 2 tingkatan, yaitu Utama dan Potensial."
- Hlm. 32: Pasar Utama wisman adalah pasar yang telah memberi kontribusi signifikan terhadap kinerja pariwisata Indonesia, baik jumlah kunjungan, lama tinggal, maupun pengeluaran, sudah mapan, dan memiliki hubungan promosi berkelanjutan. Pasar Potensial adalah pasar yang berpotensi dikembangkan tetapi belum menjadi prioritas promosi nasional.
- Hlm. 35: Minat Utama memiliki permintaan kuat dan pangsa besar; Minat Potensial memiliki volume kecil tetapi tren positif atau peningkatan popularitas, bersifat ceruk (*niche*).
- Hlm. 37: wisnus disegmentasi menurut provinsi asal dan minat, dengan kategori Utama, Potensial, dan Fokus yang paralel dengan wisman.
- Hlm. 39: Pasar Utama wisnus adalah provinsi asal dengan kontribusi terbesar terhadap pergerakan wisata domestik. Pasar Potensial wisnus adalah provinsi dengan pertumbuhan mobilitas positif tetapi belum menjadi Pasar Utama.
- Hlm. 41: Minat Utama wisnus memiliki permintaan besar dan popularitas tinggi (contoh Pedoman: wisata alam, city leisure, kuliner, religi, staycation, outdoor ringan, pantai, taman hiburan). Minat Potensial wisnus belum besar tetapi trennya positif (contoh: diving domestik, gowes touring, sport tourism, glamping premium, yoga retreat).

### Draf kolom `hasil_analisis_insight`

Menurut Pedoman (hlm. 29), pembagian Utama dan Potensial berlaku untuk empat kelompok: negara asal wisman, minat wisman, provinsi asal wisnus, dan minat wisnus. Aturan umumnya sama, yaitu Utama untuk segmen yang sudah memberi kontribusi besar dan mapan, sedangkan Potensial untuk segmen yang masih berkembang tetapi menunjukkan pertumbuhan atau potensi.

| Kelompok | Utama | Potensial | Rujukan |
|---|---|---|---|
| Negara asal wisman | Kontribusi signifikan pada kunjungan, lama tinggal, atau pengeluaran; mapan; hubungan promosi berkelanjutan | Berpotensi dikembangkan, belum menjadi prioritas promosi nasional | hlm. 32 |
| Minat wisman | Permintaan kuat, pangsa besar, sudah mapan | Volume kecil tetapi tren positif atau popularitas meningkat | hlm. 35 |
| Provinsi asal wisnus | Kontribusi terbesar terhadap pergerakan wisata domestik; mapan dan stabil | Pertumbuhan mobilitas positif, belum menjadi Pasar Utama | hlm. 39 |
| Minat wisnus | Permintaan besar, popularitas tinggi | Belum besar, tetapi tren positif dan daya tarik kuat di komunitas tertentu | hlm. 41 |

Pedoman tidak menetapkan ambang angka untuk memisahkan Utama dan Potensial. Di Teable, `klasifikasi_pasar_minat_v1` baru memuat 15 negara asal wisman dan seluruhnya "Belum ditetapkan"; belum ada baris untuk provinsi asal wisnus dan minat.

Data yang tersedia untuk menerapkan aturan ini: kunjungan, lama tinggal, belanja, dan nilai pasar per negara (`pasar_portofolio_v1`); perjalanan wisnus per provinsi asal 2024–2025 (`stat_wisnus_wisnas`); minat wisman (PES 2025, `seg_minat_pes_v1`); serta volume pencarian Semrush untuk popularitas, sesuai definisi Kementerian Pariwisata yang disampaikan Galih.

### Draf kolom `implikasi_atau_rekomendasi`

1. Pembagian Utama dan Potensial dilakukan terpisah untuk empat kelompok di atas, dengan definisi Pedoman masing-masing.
2. Karena Pedoman tidak memberi ambang angka, **usulan untuk diputuskan Galih:** pemisahan memakai perbandingan antarpasar pada data 2025 (kontribusi kunjungan, lama tinggal, pengeluaran, dan pertumbuhan), tanpa ambang angka baku, dan hasilnya dicatat sebagai usulan tim sampai ditetapkan.
3. Untuk minat, popularitas dibaca dari volume pencarian calon wisatawan (Semrush), sejalan dengan keputusan Galih untuk popularitas destinasi dan daya tarik wisata.
4. Daftar hasil pembagian disusun pada slot berikutnya: `AN-B3-06` s.d. `AN-B3-08` (negara wisman), `AN-B3-10` s.d. `AN-B3-12` (minat wisman), dan `AN-B3-13` s.d. `AN-B3-18` (wisnus).

---

## AN-B3-05 — Aturan segmentasi pasar wisman menurut negara asal dan minat (Utama, Potensial, Fokus)

### Dasar Pedoman
- Hlm. 30: segmentasi wisman melalui dua pendekatan, yaitu geografis (negara atau kawasan asal) dan psikografis (minat, motivasi, dan perilaku perjalanan). Pasar wisman dikelompokkan ke dalam kategori Utama, Potensial, dan Fokus.
- Hlm. 30–31: faktor nilai strategis negara: volume wisatawan keluar negeri, jumlah penduduk, tingkat pengeluaran, konektivitas dan aksesibilitas, hubungan diplomatik dan promosi, serta kinerja kunjungan sebelumnya (tren lima sampai sepuluh tahun).
- Hlm. 32: kriteria Pasar Potensial: pertumbuhan jumlah wisatawan di atas rata-rata tahun berjalan; pengeluaran wisatawan di atas rata-rata tahun berjalan; negara yang dapat mendorong citra pariwisata Indonesia; hubungan diplomatik yang erat dengan Indonesia.
- Hlm. 33: Fokus Pasar adalah turunan Renstra Kementerian Pariwisata atau arahan Menteri, dapat diambil dari Pasar Utama maupun Pasar Potensial. Fokus Pasar menjadi fokus utama kebijakan pemasaran nasional, termasuk penyusunan Unique Selling Point (USP), produk unggulan, tahapan aktivitas pemasaran, anggaran promosi, dan kanal distribusi.
- Hlm. 34–36: minat dinilai dari tren minat global, volume pencarian digital, ukuran komunitas, jumlah operator dan industri pendukung, serta eksposur media. Fokus Minat adalah turunan Renstra atau arahan Menteri dan dapat berasal dari Minat Utama maupun Minat Potensial.

### Draf kolom `hasil_analisis_insight`

Pedoman (hlm. 30) membagi pasar wisman menurut negara asal dan menurut minat, lalu mengelompokkannya menjadi Utama, Potensial, dan Fokus. Fokus Pasar dan Fokus Minat bukan tingkatan di atas Utama, melainkan penetapan strategis dari Renstra atau arahan Menteri yang dapat berasal dari segmen Utama maupun Potensial (hlm. 33 dan 36).

Untuk 15 negara fokus, dasar penetapannya sebagai fokus pasar tercatat pada Laporan Kinerja Deputi Bidang Pemasaran 2025 dan Renstra Deputi Bidang Pemasaran 2025–2029 (`dokumen_strategis_evaluasi_v1` butir A8). Pembagian internal 15 negara menjadi Pasar Utama atau Pasar Potensial belum ditetapkan (`klasifikasi_pasar_minat_v1`). Penetapan Fokus Minat wisman juga belum tercatat.

Perubahan daftar pasar 2025–2026 (14 pasar, 15 pasar, 7 pasar aktif sementara, usulan kembali ke 15 pasar) menunjukkan bahwa status Fokus Pasar mengikuti arahan kebijakan dan dapat berubah. Karena itu, status Fokus dicatat terpisah dari pembagian Utama dan Potensial.

Kandidat pasar alternatif di luar 15 negara (Taiwan, Filipina, Hong Kong, Kanada, Italia, Spanyol, Swiss) belum berstatus apa pun menurut Pedoman. Kandidat ini dapat dinilai sebagai calon Pasar Potensial pada peninjauan berikutnya, dengan uji kapasitas kursi.

### Draf kolom `implikasi_atau_rekomendasi`

1. Segmentasi wisman dilakukan pada dua pendekatan (negara asal dan minat), masing-masing dengan kategori Utama dan Potensial, lalu Fokus Pasar dan Fokus Minat dicatat sebagai penetapan kebijakan yang dapat berasal dari keduanya.
2. Lima belas negara fokus diperlakukan sebagai Fokus Pasar berdasarkan Renstra dan laporan kinerja Deputi Pemasaran, tanpa menyamakannya dengan "Pasar Utama" menurut Pedoman sampai pembagiannya ditetapkan.
3. Penilaian negara memakai enam faktor nilai strategis (hlm. 30–31) dan empat kriteria Pasar Potensial (hlm. 32), ditambah uji kapasitas kursi sesuai arahan Galih.
4. Penilaian minat memakai lima faktor Pedoman (hlm. 34–35), dengan volume pencarian digital diwakili data Semrush.
5. Kandidat pasar alternatif di luar 15 negara dicatat sebagai bahan peninjauan, bukan sebagai penetapan.

---

## Hal untuk diputuskan Galih sebelum disimpan

1. **Bobot penimbangan target segmen (AN-B3-02):** Pedoman tidak memberi bobot. Usulan: empat pertimbangan dibaca berdampingan tanpa bobot angka, ditambah uji kapasitas kursi.
2. **Jadwal peninjauan (AN-B3-03):** Pedoman hanya menetapkan minimum dua tahun sekali. Usulan: pemantauan tahunan di antara peninjauan, tanpa mengubah penetapan secara otomatis. Bulan dan tahun peninjauan belum ditetapkan.
3. **Cara memisahkan Utama dan Potensial (AN-B3-04 dan AN-B3-05):** Pedoman tidak memberi ambang angka. Usulan: perbandingan antarpasar pada data 2025 tanpa ambang baku, dicatat sebagai usulan tim.

## Sumber
- Kementerian Pariwisata. Pedoman Penyusunan Strategi Pemasaran Pariwisata. Desember 2025, hlm. 27–41.
- Teable: `analisis_tim_peneliti_v1`, `status_elemen_pedoman_v1`, `klasifikasi_pasar_minat_v1`, `konfig_bobot_matriks_v1`, `pasar_portofolio_v1`, `m03_negara`, `seg_demografi_wisman_v1`, `seg_minat_pes_v1`, `minat_terpilih_negara_v1`, `keputusan_funnel_pasar_v1`, `kem_fokus_pasar_evolusi_v1`, `dokumen_strategis_evaluasi_v1`, `stat_wisnus_wisnas`, `ref_provinsi_v1`.
- Sintesis Bab II `AN-B2-06` dan arahan lintas pasar Galih, 25 Desember 2026.
