# Laporan Verifikasi Sitasi, Referensi, dan Angka Kunci — Bab II Analisis Situasi Pemasaran Pariwisata (Laporan Akhir Versi 2)

Tanggal pemeriksaan: 28 Desember 2026 (WIB). Objek: `/workspace/laporan-v2/bab2_analisis_situasi_v2.md`, `log-angka.md` (B2-001–B2-1135), dan `bank_literatur_consensus.md`. Naskah dan berkas sumber tidak diubah. Nomor baris mengikuti draf yang diperiksa. "PDF" berarti urutan halaman dalam berkas PDF.

**Kesimpulan: BELUM LULUS BERSIH.** Urutan sitasi lengkap, seluruh 16 DOI valid, dan sebagian besar angka kinerja kunci sesuai sumber. Namun, masih ada penggunaan Lakin 2024 yang bertentangan dengan keputusan proyek, satu rujukan yang tidak dapat dibuka, serta beberapa sitasi angka yang tidak menunjuk ke sumber yang memuat angka tersebut.

## 1. Temuan Kritis

1. **M1 — Lakin 2024 [17] digunakan pada Subbab 2.1.6.** Angka pagu Rp451.455.030.000 benar, tetapi sumbernya tidak diizinkan oleh keputusan proyek.
2. **M2 — [11] Proses Bisnis Pengembangan Strategi Pemasaran Pariwisata berstatus `unverifiable`.** Dokumen asli tidak ditemukan secara lokal maupun di Google Drive.
3. **M3 — Devisa dan kontribusi PDB 2025 (baris 656) disitasi ke sumber yang tidak memuat angka tersebut.** US$18,28 miliar ada di BPS [21]; 3,97% ada di paparan Kemenpar [9] dan [16], bukan di Lakin 2025 [50].
4. **M4 — Pernyataan bahwa target Lombok–Gili Tramena dan Labuan Bajo dalam Lakin 2025 berbeda dari Renstra (baris 768) tidak sesuai dengan kedua dokumen.** Target 2025 keduanya sama.
5. **M5 — Pangsa Bali 2025 sebesar 42,47% (baris 818) disitasi ke [3], padahal ditemukan di [21].**

Tidak ditemukan kesalahan urutan sitasi, sitasi yatim, DOI yang salah, atau catatan retraksi/koreksi di Crossref.

## 2. Temuan per Item

### M1 — Kritis: penggunaan Lakin 2024
- **Lokasi:** 2.1.6, baris 154 dan 168 (Tabel 2.8); daftar pustaka [17]; 41 entri log pada 2.1.6.
- **Masalah:** Pagu 2024 dirujuk ke Laporan Kinerja Deputi Bidang Pemasaran Tahun 2024. Baris 170 juga menyebut pagu 2026 (Rp210,1 miliar) di luar Subbab 2.6, meskipun hanya sebagai rujukan silang.
- **Bukti:** `keputusan.md`, keputusan 28 Desember 2026 06.49 WIB: "Penggunaan **Lakin Deputi Bidang Pemasaran 2025 (versi Mei 2026)** dibatasi khusus untuk **Bab II subbab 2.6** [...] Baseline 2024 pada subbab 2.2 tidak menggunakan Lakin. [...] dokumen LAKIN lainnya tetap tidak digunakan." [17] PDF 67 (cetak 62): "Realisasi anggaran Deputi Bidang Pemasaran setelah Automatic Adjustment s.d 14 Desember 2024 adalah sebesar Rp386.440.664.854,- atau 85,60% dari total pagu deputi setelah revisi DIPA 11 tanggal 21 November 2024."
- **Usulan:** Pindahkan perbandingan pagu 2024 ke Subbab 2.6 dan rujuk Lakin 2025 [50], PDF 136 (cetak 124), Tabel 3.15, yang memuat angka pagu 2024 yang sama; atau gunakan DIPA 2024/dokumen anggaran resmi lain yang diizinkan; atau minta pengecualian tertulis dari pemilik. Hapus [17] dan nomori ulang sitasi serta log jika sumbernya diganti.

### M2 — Kritis: [11] tidak dapat diverifikasi
- **Lokasi:** 2.1.2, baris 46; daftar pustaka [11].
- **Masalah:** Draf menyatakan proses bisnis menghubungkan fungsi strategi dengan penyusunan strategi, "mulai dari analisis situasi dan penentuan fokus pasar hingga penetapan produk, kampanye, dan evaluasi [11]."
- **Bukti:** Pencarian lokal dan pencarian Google Drive (judul "Proses Bisnis", isi judul dokumen, serta folder `1yk5qCx5h6yDJmmhvC2hSdbWBHoHlNoQl` dan `1kN9m64JLYp1SpXf6vj6hyogHP5xDXWUA`) tidak menemukan dokumen tersebut. Laporan pemeriksaan Bab I sebelumnya juga mencatat: "PDF asli *Proses Bisnis Pengembangan Strategi Pemasaran Pariwisata* **tidak ditemukan**, baik versi buku 52 halaman maupun versi paparan 27 halaman."
- **Usulan:** Sediakan PDF asli untuk memeriksa judul, tanggal Desember 2025, jumlah 52 halaman, dan isi klaim. Jika tidak tersedia, hapus klaim atau ganti dengan dokumen resmi yang dapat dibuka.

### M3 — Kritis: sitasi devisa dan kontribusi PDB 2025
- **Lokasi:** 2.6.1, baris 656; Tabel 2.26, baris 674, 676, dan sumber baris 680.
- **Masalah:** Devisa 2025 US$18,28 miliar disitasi ke [3, 50], dan kontribusi PDB 3,97% hanya ke [50]. Kedua nilai tidak ditemukan pada Lakin [50]. Kemunculan "18,28" di [3] PDF 101 adalah lama kunjungan wisman Swiss ("Swiss/Switzerland 18,28 17,02").
- **Bukti:** [21] PDF 29 (cetak 7): "2024 dengan capaian sebesar 16,70 miliar dolar AS" dan "further increasing to USD 18.28 billion in 2025" (teks Inggris). [16] PDF 10: "Kontribusi PDB Pariwisata 4,01 4 % 4,82 4,2 - 4,3 3,97 4,6 - 4,7 (Data Sementara Q1) 5,0 5". [9] slide 8: "Kontribusi PDB pariwisata (%) 4,82 4,6 4,2–4,3 3,97 4,6–4,7 4,01 (Q1)".
- **Usulan:** Ganti sitasi devisa menjadi [21] dan sitasi kontribusi PDB menjadi [9] atau [16]. Tambahkan [16] pada sumber Tabel 2.26 apabila data sementara triwulan I diambil dari sana.

### M4 — Kritis: klaim perbedaan target destinasi
- **Lokasi:** 2.6.4, baris 768.
- **Masalah:** Draf: "Beberapa target destinasi dalam Lakin 2025 berbeda dari target dalam Renstra, misalnya Lombok–Gili Tramena dan Labuan Bajo [...]".
- **Bukti:** [50] PDF 40: "Labuan Bajo (Juta 283.52 283.52 245,00* 86% USD)" dan "Lombok-Gili Tramena 800.6 800.6 872,43* 109%". [7] Permenpar 7/2025, PDF 103: "Devisa Pariwisata Labuan Bajo Juta USD 283,52 347,12 424,98 520,3"; PDF 156: "Devisa Pariwisata Lombok- Tenggara 800,60 957,52 1.145,19".
- **Usulan:** Hapus kedua contoh tersebut. Jika ada perbedaan target pada indikator atau tahun lain, sebutkan indikator dan angkanya.

### M5 — Kritis: sitasi pangsa Bali 2025
- **Lokasi:** 2.6.5, baris 818.
- **Masalah:** "Bali menjadi tujuan 42,47% kunjungan wisman pada 2025 [3]." Angka 42,47 tidak ditemukan dalam [3].
- **Bukti:** [21] PDF 53 (cetak 31): "accounting for 42.47 percent of total national arrivals"; frasa Indonesia pada halaman yang sama: "dengan pangsa 42,47 persen dari total".
- **Usulan:** Ganti [3] menjadi [21].

### M6 — Periode realisasi devisa destinasi dalam Lakin 2025
- **Lokasi:** 2.6.4, baris 768; Gambar 2.12.
- **Masalah:** Draf menyebut realisasi devisa 13 destinasi "pada 2025" tanpa keterangan periode. Lakin menjelaskan sebagian realisasi sebagai capaian hingga Triwulan II.
- **Bukti:** [50] PDF 64 (cetak 55): "Devisa Pariwisata Lombok– Gili Tramena hingga Triwulan II Tahun 2025 terealisasi sebesar 872,43 juta USD dari target sebesar 800,6 juta USD, atau mencapai 109%." [50] PDF 67 (cetak 58): "Devisa Pariwisata Labuan Bajo hingga Triwulan II Tahun 2025 terealisasi sebesar 245 juta USD dari target sebesar 283,52 juta USD, atau mencapai 86%."
- **Usulan:** Tambahkan catatan bahwa Lakin mencatat realisasi Lombok–Gili Tramena dan Labuan Bajo hingga Triwulan II 2025, atau konfirmasikan cakupan waktunya sebelum menafsirkan capaian 75,50%.

### M7 — Kontribusi PDB berbeda pada edisi TSA terbaru
- **Lokasi:** Tabel 2.10 dan Tabel 2.26; baris 656.
- **Masalah:** Angka 2024 sebesar 4,82% sesuai [18]. Namun, BPS *Tourism Satellite Account Indonesia 2023–2025* (terbit 1 September 2026) merevisi angka 2024 dan mencatat angka 2025 yang berbeda dari 3,97%.
- **Bukti:** TSA 2023–2025, PDF 106 (cetak 88), Lampiran 6.6: "2024 1.057.307 8,42 22.138.991 5,97 4,78" dan "2025 1.138.900 7,72 23.821.104 7,60 4,78".
- **Usulan:** Tambahkan catatan perbedaan edisi pada Tabel 2.26. Jika membandingkan 2024 dan 2025, gunakan satu seri yang sama atau jelaskan bahwa 3,97% berasal dari paparan Kemenpar. Jangan menyatakan penurunan dari 4,82% ke 3,97% tanpa menyebut perbedaan sumber.

### M8 — Cakupan data paparan promosi wisnus
- **Lokasi:** 2.2.6, baris 347.
- **Masalah:** Draf menggeneralisasi 19,40% dan 80,60% ke seluruh perjalanan wisnus 2024.
- **Bukti:** [4] PDF 125 (cetak 99), Lampiran 8: "Persentase Perjalanan Wisatawan Nusantara Menurut Provinsi Asal dan Promosi yang Dilakukan Kemenparekraf¹ (persen), 2024"; "Indonesia 19,40² 80,60² 100,00"; "¹Hanya untuk maksud perjalanan Berlibur/Rekreasi".
- **Usulan:** Tulis "hanya 19,40% perjalanan wisnus untuk berlibur/rekreasi pada 2024 [...]".

### M9 — Peringkat TTDI 2019 dan 2023
- **Lokasi:** 2.2.1, Tabel 2.10, baris 212: "| Peringkat TTDI | 40 | 22 | 22 (TTDI 2024) | — |".
- **Masalah:** Nilai mengikuti Renstra Deputi, tetapi berbeda dari seri WEF 2024.
- **Bukti:** [8] PDF 7 (cetak 3): "Daya Saing Kepariwisataan 40 n.a 32 n.a 22 n.a (Peringkat TTDI)". [19] PDF 5: "Indonesia (+4.5%, 36th to 22nd)".
- **Usulan:** Gunakan seri WEF untuk 2019 dan 2024, atau beri catatan bahwa angka 40 berasal dari Renstra Deputi (indeks daya saing sebelumnya). Kosongkan kolom 2023 atau beri catatan bahwa peringkat 22 adalah TTDI edisi 2024.

### M10 — Inkonsistensi BAI 2024 dalam sumber
- **Lokasi:** 2.2.5, baris 325.
- **Masalah:** Draf menyalin kedua angka dari Renstra Deputi: skor internasional 2,52, sedangkan skor negara tertinggi 2,38 (India). Draf tidak menambahkan kesalahan sendiri, tetapi pembaca dapat melihat pertentangan.
- **Bukti:** [8] PDF 13 (cetak 9): "India mencatat skor tertinggi dengan nilai 2,38, diikuti oleh Australia (2,11) dan Tiongkok (2,08)". [8] PDF 14 (cetak 10): "2.52 2.46 2.59", pada "Gambar 1.5. Performa Brand Awareness Index Wonderful Indonesia – Pasar Internasional, 2024".
- **Usulan:** Tambahkan catatan singkat bahwa kedua angka dicatat sebagaimana tertulis dalam Renstra Deputi dan perbedaannya tidak dijelaskan dalam sumber, atau konfirmasikan dengan laporan BAI 2024.

### M11 — Pertumbuhan subperiode 2026
- **Lokasi:** 2.6.4, baris 758; Tabel 2.26, baris 672.
- **Masalah:** Pertumbuhan 7,68% (Januari–Mei) dan 1,65% (Juni–Oktober) hanya disitasi ke [51]. Nilai 7,68% ditemukan di [16]. Nilai 1,65% dapat dihitung ulang dengan menggabungkan [51] dan [16].
- **Bukti:** [16] PDF 12: "Kunjungan wisatawan mancanegara ke Indonesia periode Jan s.d. Mei 2026 mencapai 6,06 juta kunjungan atau naik 7,68 % (Y-o-Y)". [16] PDF 13 mencatat total Januari–Mei "5,634,214" (2025) dan "6,067,014" (2026). [51] PDF 5, Tabel 1: "Total (I+II) 1.348.993 1.427.114 1.326.997 12.781.779 13.332.397 -1,63 -7,02 4,31". Hasil hitung: (13.332.397 − 6.067.014) / (12.781.779 − 5.634.214) − 1 = 1,65%.
- **Catatan tambahan:** [16] PDF 10 mencatat "4,68" pada tabel yang sama untuk Januari–Mei 2026, berbeda dari PDF 12–13. Angka draf 6,07 juta sesuai dengan [9] slide 8 dan [16] PDF 13.
- **Usulan:** Ganti sitasi menjadi [16, 51] dan nyatakan bahwa pertumbuhan Juni–Oktober merupakan hasil perhitungan.

### M12 — Ketepatan parafrase literatur
- **Lokasi:** baris 321, 414, 461, 505, 726, dan 790.
- **Masalah dan bukti:** Lihat bagian 4.
- **Usulan:**
  - Baris 414: hapus [26] dari kelompok [23, 24, 26], atau ganti dengan [25]. Baris 321: pisahkan Wang sebagai temuan efek saturasi pada pengeluaran, kepuasan, dan niat wisatawan.
  - Baris 461: hapus kata "hanya", menjadi "kelompok dengan keterlibatan tinggi paling mungkin memilih destinasi berdasarkan kegiatan yang berkaitan dengan makanan [39]".
  - Baris 505: pisahkan atribusi: "Ellis dan kolega mencatat bahwa masakan dipandang sebagai bagian dari identitas tempat [44], sedangkan Nistor dan Dezsi membahas gastronomi sebagai cara menghidupkan kembali warisan budaya [45]."
  - Baris 726: ganti "setelah faktor lain dikendalikan" menjadi "setelah endogenitas dikendalikan".
  - Baris 790: jelaskan bahwa Pratt dkk. mengukur konversi, dampak pengeluaran, dan imbal hasil 18 kampanye di Inggris [53], lalu nyatakan pemisahan indikator pemasaran dan indikator makro sebagai usulan tim; atau pindahkan sitasi [53] ke kalimat tentang pengukuran konversi.

### M13 — Catatan sumber tabel dan gambar
- **Lokasi:** Tabel 2.25 (baris 626), Gambar 2.11 (baris 760 dan 766), Gambar 2.14 (baris 804), Tabel 2.16 (baris 367).
- **Masalah:** Tabel 2.25 hanya menulis "Sumber: Sintesis Subbab 2.1–2.4, diolah." tanpa nomor sitasi. Gambar 2.11 dan proyeksi pada baris 760 tidak menyebut secara tegas bahwa proyeksi dibuat tim. Gambar 2.14 menulis "Sumber: BPS; Kementerian Pariwisata [2, 7]; ulasan daring wisatawan, diolah." tanpa nomor untuk BPS, padahal baris 798 menyitasi [2, 7, 41]. Tabel 2.16 menjelaskan cakupan Malaysia, tetapi tidak menyebut pengecualian data Singapura.
- **Bukti:** Draf baris 626, 766, dan 804 sebagaimana dikutip di atas. Salinan kerja lokal data Singapura [34] mencatat: "These figures exclude Malaysian citizens arriving by land." Catatan tersebut berasal dari salinan kerja, bukan kutipan langsung dari halaman resmi.
- **Usulan:** Tambahkan nomor sumber pada Tabel 2.25, misalnya WEF [19], BPS [3, 4, 12], dan Renstra [7, 8]. Tulis "Proyeksi diolah oleh tim penyusun berdasarkan BPS [3, 48, 51] dan Kementerian Pariwisata [7, 50]". Pada Gambar 2.14, tulis "BPS [41]" beserta publikasi BPS lain yang benar-benar digunakan. Tambahkan catatan cakupan Singapura pada Tabel 2.16 setelah memeriksa definisinya pada sumber SingStat/STB.

### M14 — Ketepatan atribusi dalam log angka
- **Lokasi:** `log-angka.md`, B2-270, B2-289, B2-324–B2-326, dan keseluruhan log.
- **Masalah:** B2-270 (US$16,71 miliar) mencatat [3, 4, 8]; hanya [8] yang memuat nilai tersebut. B2-289 (7 kawasan pariwisata) mencatat [7, 8], sedangkan paragraf draf baris 501 merujuk [41]. B2-324 (peringkat TTDI 22) mencatat [9]; B2-325 dan B2-326 (30 dari 41 indikator) mencatat [6, 7, 8]. Banyak entri mencantumkan seluruh daftar sumber tabel, dan tidak ada entri yang mencatat halaman.
- **Bukti:** B2-324: "Tabel 2.25: Kekuatan — Temuan Garis Dasar 2024" dengan sumber Hasil Sintesis [9]. Draf baris 621: "peringkat TTDI 22"; [19] PDF 11: "22 Indonesia 4.46 14 4.5% 12.4%".
- **Usulan:** Tetapkan satu sumber spesifik untuk setiap angka dan tambahkan kolom halaman/tabel. Tandai angka hasil perhitungan sebagai olahan tim beserta rumusnya.

### M15 — Pembulatan pada tabel
- **Lokasi:** Tabel 2.8, Tabel 2.14, Tabel 2.22.
- **Masalah:** Jumlah nilai tahunan program yang ditampilkan pada Tabel 2.8 = 208,05 + 484,80 + 464,30 + 491,30 + 516,79 = 2.165,24, sedangkan total tertulis 2.165,23. Kegiatan 29: 123,83 + 350,00 + 367,50 + 385,88 + 405,17 = 1.632,38, sedangkan total tertulis 1.632,37. Komponen Tabel 2.14 berjumlah Rp2.312.370, total Rp2.312.380. Komponen Tabel 2.22 berjumlah Rp1.449.529 miliar, total Rp1.449.530 miliar.
- **Bukti:** Total Tabel 2.8 sesuai nilai sebelum pembulatan: 208.045 + 484.800 + 464.300 + 491.295 + 516.788 = 2.165.228 (juta rupiah).
- **Usulan:** Pertahankan total dan tambahkan catatan "Perbedaan penjumlahan disebabkan oleh pembulatan."

### M16 — Konsistensi format Vancouver
- **Lokasi:** daftar pustaka.
- **Masalah:** Sepuluh publikasi BPS daring tidak memakai penanda [Internet] ([3], [4], [12], [18], [21], [36], [37], [42], [47], [48]), sedangkan [41] dan [51] memakainya. Tanggal akses tidak ada pada [1], [6], [40], dan [50]. Tautan [1] dan [54] menuju beranda; [32] menuju halaman kategori. Judul [30]–[34] bersifat umum. Nama jurnal ditulis lengkap secara konsisten; NLM Vancouver biasanya menyingkatnya, tetapi konsistensi internal tetap terjaga.
- **Bukti:** Halaman [32] menampilkan daftar yang memuat "International Tourist Arrivals to Thailand Jan - Dec 2025P". Berkas resmi Thailand tersedia di https://www.mots.go.th/images/v2022_875a5789-3bcc-4700-bf55-b86fa7f1053c.xlsx.
- **Usulan:** Tambahkan [Internet] pada seluruh publikasi BPS daring dan tanggal akses pada [1], [6], [40], [50]. Untuk [32], gunakan judul resmi dan tautan https://www.mots.go.th/news/1003140 atau berkas Excel tersebut. Untuk [54], sebutkan jenis data, pasar, dan daftar kata kunci/tanggal pengambilan. Dokumen kementerian tanpa URL ([2], [7]–[11], [13]–[17], [43], [49], [52]) dapat ditambah URL resmi bila tersedia.

### M17 — Target ASPA RPJMN 2025 belum ditemukan
- **Lokasi:** 2.1.3, baris 50; 2.6.1, baris 648; Tabel 2.26, baris 675.
- **Masalah:** Target US$1.300–1.381,3 tidak ditemukan dalam teks hasil OCR lampiran RPJMN maupun dokumen lain yang diperiksa. Status: `unverifiable`.
- **Bukti:** Target RPJMN lain ditemukan, misalnya [6] Lampiran II, PDF 151: "14,6-16,0 20,o-23,5" (OCR), dan [6] Lampiran I, PDF 122: "Devisa Pariwisata (Miliar USD) t4,o (2023], L9-22,1 32,0-39,4" (OCR).
- **Usulan:** Cantumkan halaman lampiran RPJMN yang memuat target ASPA tersebut agar dapat diperiksa.

## 3. Tabel Verifikasi 54 Referensi

Audit otomatis: 381 kemunculan sitasi individual; kemunculan pertama tepat [1] sampai [54]; 54 entri daftar pustaka; tidak ada nomor loncat, nomor ganda, entri duplikat, atau sitasi yatim. Tidak ada entri daftar pustaka yang merujuk Excel olahan, Teable, atau dokumen internal tim.

| No. | Rujukan singkat | Kemunculan pertama | Eksistensi | Jenis sumber | DOI Crossref | Format Vancouver | Catatan |
|---|---|---|---|---|---|---|---|
| [1] | Badan Informasi Geospasial. Batas wilayah kabupaten/kota (BATAS_KABKOTA_AR_2026), Edisi Tahun 2026 Semester 1... | Baris 5 | Ditemukan | Primer | — | Tanpa tanggal akses; tautan beranda | Geoportal BIG terbuka; isi peta dimuat dengan JavaScript. |
| [2] | Kementerian Pariwisata, Asisten Deputi Strategi dan Komunikasi Pemasaran Pariwisata. Pedoman Strategi Pemasaran Pariwisata | Baris 9 | Ditemukan | Primer | — | Sesuai | Salinan teks pedoman tersedia. |
| [3] | Badan Pusat Statistik. Statistik Kunjungan Wisatawan Mancanegara 2025 | Baris 11 | Ditemukan | Primer | — | Tanpa [Internet] | Edisi revisi untuk data 2024. |
| [4] | Badan Pusat Statistik. Statistik Wisatawan Nusantara 2024 | Baris 11 | Ditemukan | Primer | — | Tanpa [Internet] |  |
| [5] | Republik Indonesia. Undang-Undang Nomor 59 Tahun 2024 tentang Rencana Pembangunan Jangka Panjang Nasio... | Baris 30 | Ditemukan | Primer | — | Sesuai | Halaman resmi peraturan.go.id terbuka; nomor dan judul sesuai. Nomor Lembaran Negara 194 tidak tampil pada halaman tersebut. |
| [6] | Republik Indonesia. Peraturan Presiden Nomor 12 Tahun 2025 tentang Rencana Pembangunan Jangka Menengah... | Baris 30 | Ditemukan | Primer | — | Tanpa tanggal akses | Halaman JDIH BPK dan lampiran lokal tersedia. |
| [7] | Kementerian Pariwisata. Peraturan Menteri Pariwisata Nomor 7 Tahun 2025 tentang Rencana Strategis Kementer... | Baris 30 | Ditemukan | Primer | — | Sesuai |  |
| [8] | Kementerian Pariwisata, Deputi Bidang Pemasaran. Rencana Strategis Deputi Bidang Pemasaran Tahun 2025–2029 (naskah 6 Juli 2026) | Baris 30 | Ditemukan | Primer; sekunder untuk sebagian data | — | Sesuai | Primer untuk perencanaan; sekunder untuk devisa Bank Indonesia dan BAI 2024. |
| [9] | Kementerian Pariwisata, Asisten Deputi Strategi dan Komunikasi Pemasaran. Dokumen Strategi Pemasaran Pariwisata 2025–2027: Hasil Sintesis [paparan] | Baris 30 | Ditemukan | Dokumen resmi sintesis | — | Sesuai | Paparan sintesis Kemenpar 22 Oktober 2026; sebagian isinya merangkum dokumen lain. |
| [10] | Kementerian Pariwisata. Peraturan Menteri Pariwisata Nomor 1 Tahun 2025 tentang Organisasi dan Tata Kerja ... | Baris 46 | Ditemukan | Primer | — | Sesuai |  |
| [11] | Kementerian Pariwisata. Proses Bisnis Pengembangan Strategi Pemasaran Pariwisata [buku] | Baris 46 | unverifiable | Dinyatakan sebagai dokumen Kemenpar | — | Sesuai | Dokumen asli tidak ditemukan; lihat M2. |
| [12] | Badan Pusat Statistik. Statistik Pengeluaran Wisatawan Mancanegara 2024 | Baris 64 | Ditemukan | Primer | — | Tanpa [Internet] |  |
| [13] | Kementerian Pariwisata, Deputi Bidang Pemasaran. Strategi Pemasaran Pariwisata (versi Menteri Pariwisata, 21 April 2025) [paparan] | Baris 96 | Ditemukan | Primer | — | Sesuai | Sampul lokal: "Update April 2025"; tanggal 21 April 2025 sesuai daftar dokumen utama pada BRAIN.md. |
| [14] | Kementerian Pariwisata, Asisten Deputi Strategi dan Komunikasi Pemasaran Pariwisata, MarkPlus. Kajian Strategi Pemasaran Pariwisata [white paper] | Baris 117 | Ditemukan | Primer | — | Sesuai | Kata pengantar September 2025; PDF 11 menyebut kajian dilakukan MarkPlus. |
| [15] | Kementerian Pariwisata, Dentsu. Wonderful Indonesia Strategi Komunikasi Pemasaran Pariwisata 2026 [paparan] | Baris 117 | Ditemukan | Primer | — | Sesuai | Sampul sesuai; nama Dentsu tidak terlihat pada teks yang terekstrak. |
| [16] | Kementerian Pariwisata, Deputi Bidang Pemasaran. Pariwisata Indonesia di Tengah Krisis Global (Paparan Pivot Strategi Pemasaran) [p... | Baris 117 | Ditemukan | Primer | — | Sesuai | Paparan 31 Juli 2026. |
| [17] | Kementerian Pariwisata, Deputi Bidang Pemasaran. Laporan Kinerja Deputi Bidang Pemasaran Tahun 2024 | Baris 154 | Ditemukan | Primer | — | Sesuai | Angka sesuai, tetapi penggunaan Lakin 2024 bertentangan dengan keputusan proyek (M1). |
| [18] | Badan Pusat Statistik. Tourism Satellite Account Indonesia 2022–2024 | Baris 187 | Ditemukan | Primer | — | Tanpa [Internet] |  |
| [19] | World Economic Forum. Travel & Tourism Development Index 2024 [Internet] | Baris 214 | Ditemukan | Primer | — | Sesuai | Tautan WEF memberi HTTP 403; salinan PDF lokal tersedia. |
| [20] | Thrane C, Farstad E. Domestic tourism expenditures: The non-linear effects of length of stay and travel... | Baris 261 | Ditemukan | Primer | 10.1016/j.tourman.2009.11.002 — HTTP 200; sesuai; tanpa pembaruan | Sesuai |  |
| [21] | Badan Pusat Statistik. Statistik Pengeluaran Wisatawan Mancanegara 2025 | Baris 287 | Ditemukan | Primer | — | Tanpa [Internet] |  |
| [22] | Sun YY, Stynes DJ. A note on estimating visitor spending on a per-day/night basis | Baris 319 | Ditemukan | Primer | 10.1016/j.tourman.2005.04.008 — HTTP 200; sesuai; tanpa pembaruan | Sesuai |  |
| [23] | García-Sánchez A, Fernández-Rubio E, Collado MD. Daily Expenses of Foreign Tourists, Length of Stay and Activities: Evidence from S... | Baris 321 | Ditemukan | Primer | 10.5367/te.2013.0218 — HTTP 200; sesuai; tanpa pembaruan | Sesuai |  |
| [24] | Gómez-Déniz E, Perez-Rodriguez JV. Modelling dependence between daily tourist expenditure and length of stay | Baris 321 | Ditemukan | Primer | 10.1177/1354816620925192 — HTTP 200; sesuai; tanpa pembaruan | Sesuai |  |
| [25] | Rahmiati F, Misnawati R. Factors affecting the expenditure of foreign tourists: the evidence from Indonesia | Baris 321 | Ditemukan | Primer | 10.36002/snts.v0i0.1269 — HTTP 200; sesuai; tanpa pembaruan | Sesuai | Prosiding; Crossref tidak mencatat nomor terbitan dan halaman. Judul Crossref tanpa tanda baca. |
| [26] | Wang L, Fong DKC, Law R, Fang B. Length of Stay: Its Determinants and Outcomes | Baris 321 | Ditemukan | Primer | 10.1177/0047287517700315 — HTTP 200; sesuai; tanpa pembaruan | Sesuai |  |
| [27] | Park S, Woo M, Nicolau JL. Determinant Factors of Tourist Expenses | Baris 321 | Ditemukan | Primer | 10.1177/0047287519829257 — HTTP 200; sesuai; tanpa pembaruan | Sesuai |  |
| [28] | Kumail T, Qeed MAA, Aburumman A, Abbas SM, Sadiq F. How Destination Brand Equity and Destination Brand Authenticity Influence Destinat... | Baris 329 | Ditemukan | Primer | 10.1080/10496491.2021.1989540 — HTTP 200; sesuai; tanpa pembaruan | Sesuai |  |
| [29] | Vlassi E, Papatheodorou A, Karachalis N. Evaluating the Effectiveness of Online Destination Marketing Campaigns from a Sust... | Baris 329 | Ditemukan | Primer | 10.3390/su16177649 — HTTP 200; sesuai; tanpa pembaruan | Sesuai |  |
| [30] | Tourism Malaysia. Tourist arrivals to Malaysia by nationality, 2024–2026 [Internet] | Baris 367 | Ditemukan | Primer | — | Sesuai | PDF resmi diunduh dan diverifikasi. |
| [31] | Japan National Tourism Organization (JNTO). Visitor arrivals to Japan [Internet] | Baris 367 | Ditemukan | Primer | — | Sesuai | PDF resmi diunduh dan diverifikasi. |
| [32] | Ministry of Tourism and Sports Thailand. International tourist arrivals to Thailand [Internet] | Baris 367 | Ditemukan | Primer | — | Tautan halaman kategori | Berkas Excel resmi diunduh dan diverifikasi. |
| [33] | Vietnam National Authority of Tourism. International visitors to Vietnam [Internet] | Baris 367 | Ditemukan | Primer | — | Sesuai | Halaman yang dirujuk tidak menampilkan isi tanpa skrip; rilis resmi VNAT hanya memuat angka pembulatan. |
| [34] | Singapore Department of Statistics. International visitor arrivals by place of residence [Internet] | Baris 367 | Ditemukan | Primer | — | Sesuai | Data resmi diperoleh melalui API SingStat M550001. |
| [35] | Korea Tourism Organization. Korea Tourism Data Lab 2025 [Internet] | Baris 367 | Ditemukan | Primer | — | Sesuai | PDF resmi diunduh dan diverifikasi. |
| [36] | Badan Pusat Statistik. Statistik Kunjungan Wisatawan Mancanegara 2024 | Baris 408 | Ditemukan | Primer | — | Tanpa [Internet] | Edisi sebelumnya; memuat 13.902.420. |
| [37] | Badan Pusat Statistik. Statistik Wisatawan Nasional 2024 | Baris 440 | Ditemukan | Primer | — | Tanpa [Internet] |  |
| [38] | Frochot I, Morrison AM. Benefit Segmentation: A Review of Its Applications to Travel and Tourism Research | Baris 461 | Ditemukan | Tinjauan/sintesis ilmiah | 10.1300/j073v09n04_02 — HTTP 200; sesuai; tanpa pembaruan | Sesuai |  |
| [39] | Levitt JA, Zhang P, DiPietro RB, Meng F. Food tourist segmentation: Attitude, behavioral intentions and travel planning beh... | Baris 461 | Ditemukan | Primer | 10.1080/15256480.2017.1359731 — HTTP 200; sesuai; tanpa pembaruan | Sesuai |  |
| [40] | Hall CM, Sharples L. The consumption of experiences or the experience of consumption? An introduction t... | Baris 461 | Ditemukan | Primer | 10.1016/B978-0-7506-5503-3.50004-X — HTTP 200; sesuai; tanpa pembaruan | Tanpa tanggal akses | Crossref hanya mencatat C. Hall; halaman judul buku mencantumkan editor dan kota Oxford. |
| [41] | Badan Pusat Statistik. Statistik Objek Daya Tarik Wisata 2024 [Internet] | Baris 493 | Ditemukan | Primer | — | Sesuai |  |
| [42] | Badan Pusat Statistik. Statistik Hotel dan Akomodasi Lainnya di Indonesia 2025 | Baris 495 | Ditemukan | Primer | — | Tanpa [Internet] |  |
| [43] | Kementerian Perhubungan. Statistik Angkutan Udara Tahun 2024 | Baris 495 | Ditemukan | Primer | — | Sesuai |  |
| [44] | Ellis A, Park E, Kim S, Yeoman I. What is food tourism? Tourism Management | Baris 505 | Ditemukan | Tinjauan/sintesis ilmiah | 10.1016/j.tourman.2018.03.025 — HTTP 200; sesuai; tanpa pembaruan | Sesuai | Crossref tidak mencatat nomor terbitan; sesuai dengan entri. |
| [45] | Nistor EL, Dezsi Ș. An Insight into Gastronomic Tourism through the Literature Published between 2012 ... | Baris 505 | Ditemukan | Tinjauan/sintesis ilmiah | 10.3390/su142416954 — HTTP 200; sesuai; tanpa pembaruan | Sesuai |  |
| [46] | Buhalis D. Marketing the competitive destination of the future | Baris 538 | Ditemukan | Tinjauan/sintesis ilmiah | 10.1016/s0261-5177(99)00095-3 — HTTP 200; sesuai; tanpa pembaruan | Sesuai |  |
| [47] | Badan Pusat Statistik. Tingkat Penghunian Kamar Hotel 2024 | Baris 588 | Ditemukan | Primer | — | Tanpa [Internet] |  |
| [48] | Badan Pusat Statistik. Statistik Wisatawan Nusantara 2025 | Baris 640 | Ditemukan | Primer | — | Tanpa [Internet] |  |
| [49] | Kementerian Pariwisata, Institute for Development of Economics and Finance (INDEF). Laporan Brand Awareness Index (BAI) Pariwisata Indonesia 2025 | Baris 646 | Ditemukan | Primer | — | Sesuai | Sampul sesuai; nama INDEF tidak terlihat pada teks yang terekstrak. |
| [50] | Kementerian Pariwisata, Deputi Bidang Pemasaran. Laporan Kinerja (LK) Deputi Bidang Pemasaran Kementerian Pariwisata Tahun 2025 | Baris 646 | Ditemukan | Primer | — | Tanpa tanggal akses | Kata pengantar bertanggal "Jakarta, Januari 2026"; entri memakai Mei 2026 sebagai waktu publikasi. |
| [51] | Badan Pusat Statistik. Berita Resmi Statistik: Perkembangan Pariwisata Oktober 2026 [Internet] | Baris 680 | Ditemukan | Primer | — | Sesuai |  |
| [52] | Kementerian Pariwisata. Program Prioritas Kementerian Pariwisata TA 2026 [paparan] | Baris 774 | Ditemukan | Primer | — | Sesuai |  |
| [53] | Pratt S, McCabe S, Cortes-Jimenez I, Blake A. Measuring the Effectiveness of Destination Marketing Campaigns: Comparative Analys... | Baris 790 | Ditemukan | Primer | 10.1177/0047287509336471 — HTTP 200; sesuai; tanpa pembaruan | Sesuai |  |
| [54] | Semrush. Data volume pencarian Google [Internet] | Baris 808 | Ditemukan | Primer | — | Tautan beranda | Data platform komersial; tautan hanya beranda. |

## 4. Verifikasi 16 Literatur Ilmiah

Seluruh 16 DOI mengembalikan HTTP 200 dari Crossref. Pemeriksaan pada rekaman karya (`update-to`, `updated-by`, `relation`) dan pencarian `filter=updates:<doi>` tidak menemukan retraksi, koreksi, atau pemberitahuan lain. Jumlah sitasi Crossref (`is-referenced-by-count`) tidak digunakan sebagai indikator retraksi. Metadata penulis, tahun edisi, judul, jurnal/buku, volume, nomor, dan halaman sesuai; tahun yang dipakai adalah tahun edisi cetak bila tersedia.

| Bank | No. | Status | Klaim dalam draf | Bukti |
|---|---|---|---|---|
| L01 | [23] | Supported | Baris 321 dan 414: pengeluaran harian di Spanyol turun dari €162,30 (1–3 malam) menjadi €51,91 (>14 malam). | Bank L01: "Rata-rata pengeluaran harian menurun menurut lama tinggal: €162,30 (1–3 malam), €90,89 (4–7 malam), €69,44 (8–14 malam), dan €51,91 (lebih dari 14 malam)." Abstrak Crossref tidak memuat nilai euro; nilai tersebut hanya dapat dicocokkan dengan bank literatur. DOI: 10.5367/te.2013.0218 |
| L02 | [24] | Supported | Baris 321 dan 414: hubungan negatif yang lebih lemah di Kepulauan Canaria. | Abstrak Crossref: "the estimation results obtained indicate a negative correlation and weak dependence structure between the number of nights’ stay and the daily expenditure." DOI: 10.1177/1354816620925192 |
| L03 | [20] | Supported | Baris 261, 321, 438: total pengeluaran meningkat dengan tambahan yang semakin kecil. | Bank L03: "Pada wisatawan domestik di Norwegia, hubungan lama tinggal dengan pengeluaran wisata positif tetapi meningkat dengan laju yang semakin kecil." Abstrak tidak tersedia di Crossref. DOI: 10.1016/j.tourman.2009.11.002 |
| L04 | [22] | Supported | Baris 319: rata-rata per malam dihitung dari pembagian dua rata-rata. | Bank L04: "Rata-rata pengeluaran per malam sebaiknya dihitung dari rata-rata pengeluaran per perjalanan dibagi rata-rata lama tinggal. Merata-ratakan hasil pembagian per responden umumnya menghasilkan nilai rata-rata per malam yang terlalu tinggi." Abstrak tidak tersedia di Crossref. DOI: 10.1016/j.tourman.2005.04.008 |
| L05 | [26] | Partly | Baris 321: total pengeluaran tetap dapat meningkat, tambahan manfaat mengecil [20, 26]. Baris 414: pengeluaran harian menurun [23, 24, 26]. | Abstrak Crossref: "this study empirically verified the proposed existence of the saturation effect of extended trip duration." Penelitian menganalisis "tourist expenditure, visitor satisfaction, and intentions to recommend and revisit". Bank L05: "Abstrak tidak menyatakan secara khusus bahwa pengeluaran yang diukur adalah pengeluaran per malam." DOI: 10.1177/0047287517700315 |
| L06 | [25] | Supported | Baris 321 dan 726: data Indonesia 2013–2016 menunjukkan pengaruh negatif lama tinggal terhadap pengeluaran harian. | Abstrak Crossref: "hence, Length of stay has a negative effect." Abstrak juga menyebut "daily tourist expenditure" dan tahun 2013–2016. DOI: 10.36002/snts.v0i0.1269 |
| Park 2020 | [27] | Partly | Baris 321 sesuai. Baris 726 menulis "setelah faktor lain dikendalikan", yang kurang spesifik. | Abstrak Crossref: "special attention should be drawn to the variable length of stay, which, after being controlled by endogeneity, completely loses its significance". Bank literatur baris 66 mencatat temuan ini sebagai batasan penafsiran. DOI: 10.1177/0047287519829257 |
| L07 | [40] | Supported | Baris 461, 505, 744: pembedaan wisatawan dengan motivasi utama makanan dan wisatawan yang menikmati makanan sebagai bagian perjalanan. | PDF buku Hall & Sharples (salinan /workspace/minat-khusus-update/pdf.txt, bagian "Defining food tourism"; bank L07 mencatat hlm. 9–10): "there is a need to differentiate between tourists who consume food as a part of the travel experience and those tourists whose activities, behaviours and, even, destination selection is influenced by an interest in food." DOI: 10.1016/B978-0-7506-5503-3.50004-X |
| L08 | [39] | Partly | Baris 461: "hanya kelompok dengan keterlibatan tinggi yang paling mungkin memilih destinasi [...]". Kata "hanya" sedikit memperkuat klaim. | Bank L08: "Kelompok tinggi memiliki sikap paling positif dan niat terkuat untuk mengonsumsi masakan lokal, serta paling mungkin memilih destinasi berdasarkan ketersediaan kegiatan yang berkaitan dengan makanan." Abstrak tidak tersedia di Crossref. DOI: 10.1080/15256480.2017.1359731 |
| L09 | [44] | Supported | Baris 505: masakan berkaitan dengan identitas tempat dan pelestarian warisan budaya [44, 45]. Secara gabungan didukung; atribusi lebih tepat jika dipisahkan. | Bank L09: "Banyak literatur memandang masakan sebagai bagian dari identitas tempat." Abstrak tidak tersedia di Crossref. DOI: 10.1016/j.tourman.2018.03.025 |
| L12 | [45] | Supported | Baris 505: sitasi gabungan dengan Ellis [44, 45]. | Abstrak Crossref: "with a focus on sustainability, and on gastronomy as a way to revive cultural heritage." DOI: 10.3390/su142416954 |
| L13 | [29] | Supported | Baris 329 dan 349: perangkat digital lebih efektif bila dipadukan dengan perencanaan strategis; pentingnya evaluasi kampanye. | Abstrak Crossref: "destination marketing can positively influence the funnel process potential travelers consider when deciding on a travel destination, only when digital tools are combined with effective strategic marketing planning [...]". DOI: 10.3390/su16177649 |
| L14 | [28] | Supported | Baris 329: ekuitas dan keaslian merek destinasi memengaruhi niat berkunjung di UEA. | Bank L14: "ekuitas merek destinasi (citra, kesadaran, loyalitas, dan kualitas merek) serta keaslian merek destinasi berpengaruh signifikan terhadap niat berkunjung." Abstrak tidak tersedia di Crossref. DOI: 10.1080/10496491.2021.1989540 |
| L15 | [38] | Supported | Baris 461: segmentasi berdasarkan manfaat melengkapi segmentasi geografi dan demografi. | Bank L15: "Segmentasi berdasarkan manfaat mengelompokkan pasar menurut manfaat yang dicari konsumen dari suatu produk, melengkapi pengelompokan demografis, sosial ekonomi, atau geografis." Abstrak tidak tersedia di Crossref. DOI: 10.1300/j073v09n04_02 |
| L16 | [46] | Supported | Baris 538 dan 582: pembedaan produk, kemitraan, dan keseimbangan pemangku kepentingan. | Bank L16: "Destinasi perlu membedakan produknya, membangun kemitraan pemerintah dan swasta, serta menyeimbangkan tujuan para pemangku kepentingan dengan keberlanjutan sumber daya lokal." Abstrak tidak tersedia di Crossref. DOI: 10.1016/s0261-5177(99)00095-3 |
| L17 | [53] | Partly | Baris 790: pemisahan indikator pemasaran yang dikendalikan Deputi dari indikator makro. | Abstrak Crossref: "This study investigates the success of 18 campaigns directed to potential domestic visitors, using the conversion study technique to evaluate expenditure impact and return on investment." Abstrak dan bank L17 tidak membahas pemisahan indikator Deputi dari indikator makro. DOI: 10.1177/0047287509336471 |

L10 (Richards 2021) dan L11 (Barzallo-Neira & Pulido-Fernández 2025) ada dalam bank literatur, tetapi tidak dikutip dalam Bab II.

## 5. Verifikasi Angka Kinerja Kunci dan Log Angka

| Indikator | Nilai dalam draf | Status | Bukti dan lokasi |
|---|---|---|---|
| Wisman 2024 | 13.886.678 | Sesuai | [3] PDF 72 (cetak 56), Lampiran 1: "2024 1.310.756 1.339.946 1.279.258 1.193.867 1.092.067 1.228.630 13.886.678". Pertumbuhan dari 11.677.825 (2023) = 18,91%. |
| Wisman 2024, edisi sebelumnya | 13.902.420 (tidak disebut dalam Bab II) | Sesuai | [36] PDF 68 (cetak 50): "2024 [...] 1.244.372 13.902.420". Bab II memakai angka revisi. |
| Wisnus 2024 | 1.021.084.031 perjalanan | Sesuai | [4] PDF 115 (cetak 89), Lampiran 1: "Indonesia 62.697.439 60.331.911 76.682.592 1.021.084.031". |
| ASPA, lama tinggal, dan pengeluaran per malam wisman 2024 | US$1.391,85; 11,42 malam; US$121,88 | Sesuai | [12] PDF 19 (cetak xvii): "Tahun 2024, seorang wisman rata-rata menghabiskan 1.391,85 dolar AS per kunjungan ke Indonesia." [12] PDF 120: "Jumlah/Grand Total 1.391,85 11,42 121,88". |
| Devisa pariwisata 2024 | US$16,71 miliar; BPS US$16,70 miliar | Sesuai | [8] PDF 6 (cetak 2): "sebesar 16,71 miliar USD (berdasarkan Laporan Neraca Pembayaran Indonesia (NPI) Indonesia-Bank Indonesia sampai dengan triwulan IV per-Februari Tahun 2025)." [21] PDF 28 (cetak 6) memuat 16,70 untuk 2024. Draf membedakan kedua nilai dan menulis penyebab selisih sebagai kemungkinan. |
| Belanja wisnus 2024 | Rp2.361,13 triliun | Sesuai | [4] PDF 150 (cetak 124), Lampiran 23: "Indonesia 15,99¹ 162,94¹ 58,60¹ 96,28¹ 120,28¹ 2.312,38¹". [4] PDF 19: "3,74 malam pada tahun 2024". 1.021.084.031 × Rp2.312.380 = Rp2.361,13 triliun. |
| Pengeluaran wisatawan domestik TSA 2024 | Rp1.954,26 triliun | Sesuai | [18] PDF 45 (cetak 27): "Pada 2024, total pengeluaran pariwisata domestik tercatat sebesar Rp1.954,26 triliun atau tumbuh 12,78 persen secara yoy". [18] PDF 89 (cetak 71), Glosarium: "pariwisata di dalam negeri yang dilakukan oleh wisatawan domestik dan wisatawan outbound sebelum dan sesudah [...] perjalanan wisata ke luar negeri." Selisih Rp406,88 triliun. Draf menjelaskan perbedaan secara umum dan menyatakan kedua angka tidak digunakan bergantian; sumber tidak memberikan rekonsiliasi numerik. |
| Kontribusi pariwisata terhadap PDB 2024 | 4,82%; Rp1.067.283 miliar | Sesuai dengan catatan | [18] PDF 102 (cetak 84), Lampiran 6.6: "2024 1.067.283 9,44 22.138.991 5,97 4,82". Edisi terbaru: M7. |
| Pagu Deputi Bidang Pemasaran 2024 | Rp451.455.030.000 (Rp451,5 miliar) | Sesuai dengan catatan | [17] PDF 66 (cetak 61), Tabel 3.13: "Deputi Bidang Pemasaran 1.688.064.000 451.455.030.000 98,37 453.143.094.000 386.440.664.854"; "*per tanggal 14 Desember 2024". Sumber tidak diizinkan: M1. |
| Target Renstra 2025–2029 | Wisman 2029 20,0–23,5 juta; devisa 2029 US$32,0–39,4 miliar; ASPA 2025 US$1.220 | Sesuai | Permenpar 7/2025 [7] PDF 115: "Devisa Pariwisata 17,1-18,3 22,00 - 24,70 25,50 - 28,60 29,30 - 32,90 32,00-39,40"; "IKSS 1.5 Kunjungan wisatawan mancanegara 14,0-15,0 16,0-17,6 17,6-19,1 19,2-20,9 20,0-23,5". |
| Target RPJMN 2025 | Wisman 14,6–16,0 juta; devisa US$19,0–22,1 miliar | Sesuai | [6] Lampiran II PDF 151 dan Lampiran I PDF 122; kutipan pada M17. |
| Target ASPA RPJMN 2025 | US$1.300–1.381,3 | unverifiable | Tidak ditemukan dalam teks sumber yang diperiksa; lihat M17. |
| Kerangka pendanaan 2025–2029 | Rp2.165,23 miliar | Sesuai | Permenpar 7/2025 [7] PDF 156: "Program 4: Pengembangan Pasar dan Deputi Bidang 208.045 484.800 464.300 491.295 516.788 Pemasaran Pariwisata Berkualitas". Jumlah = Rp2.165,228 miliar. Pembulatan: M15. |
| Malaysia | 2024: 37.961.485; 2025: 42.196.892 | Sesuai | PDF resmi [30] PDF 13: "2024 37,961,485"; "2025 42,196,892". |
| Jepang | 2024: 36.870.148; 2025: 42.683.837 | Sesuai | PDF resmi [31] PDF 2: "総数 Grand Total 36,870,148 42,683,837 15.8". |
| Korea Selatan | 2024: 16.369.629; 2025: 18.936.562 | Sesuai | PDF resmi [35] PDF 8: "입국자 수 명 17,502,756 3,198,017 11,031,665 16,369,629 18,936,562". |
| Thailand | 2024: 35.545.714; 2025: 32.974.321 | Sesuai | Excel resmi MOTS, Sheet1 baris 116 "Grand Total": total 2025p = 32974321; total 2024p = 35545714. Draf dengan benar menyebut data Thailand 2025 sementara. |
| Singapura | 2024: 16.526.344; 2025: 16.912.560 | Sesuai | API SingStat M550001, baris "Total International Visitor Arrivals By Place Of Residence": jumlah 12 bulan 2024 = 16.526.344; 2025 = 16.912.560. Pertumbuhan = 2,34%. |
| Vietnam | 2024: 17.583.901; pertumbuhan 2025: 20,38% | Sebagian terverifikasi | Rilis resmi TITC/VNAT, 21 Januari 2026 (https://thongke.tourism.vn/index.php/news/items/354): "tổng lượng khách quốc tế đến Việt Nam cả năm 2025 đạt gần 21,2 triệu lượt, tăng 20,4% so với năm trước". Angka rinci 17.583.901 dan 21.168.291 hanya ditemukan pada salinan kerja lokal; angka rincinya unverifiable pada sumber asli. |
| TTDI 2024 | Indonesia peringkat 22; sumber daya alam 5,43; budaya 3,98; harga 5,44; layanan 1,90 | Sesuai dengan catatan | [19] PDF 11: "22 Indonesia 4.46 14 4.5% 12.4%". [19] PDF 35 memuat skor ketujuh negara yang sesuai dengan Tabel 2.16. Perbedaan seri 2019/2023: M9. |
| BAI 2024 | Internasional 2,52; nusantara 3,21 | Sesuai dengan catatan | [8] PDF 14 (cetak 10): "Brand Awareness brand kepariwisataan Indonesia di pasar Nusantara pada tahun 2024 tercatat sebesar 3,21 (Cukup)." Lihat M10. |
| Wisman dan wisnus 2025 | 15.386.646; 1.200.332.559 | Sesuai | [3] PDF 72 (cetak 56): baris 2025 berakhir "15.386.646". [48] PDF 131 (cetak 105): "INDONESIA 96.001.666 96.448.709 105.978.131 1.200.332.559". Pertumbuhan masing-masing 10,80% dan 17,55%. |
| ASPA dan lama tinggal 2025 | US$1.267,07; turun 8,97%; 10,36 malam | Sesuai | [21] PDF 19 (cetak xvii): "tercatat sebesar 1.267,07 dolar AS, menurun 8,97 persen dibandingkan tahun 2024." [3] PDF 101 (cetak 85), Lampiran 12: "Rata-Rata/Average 11,42 10,36". |
| Devisa dan kontribusi PDB 2025 | US$18,28 miliar; 3,97% | Sesuai dengan catatan | [21] PDF 29; [16] PDF 10; [9] slide 8. Sitasi salah: M3; lihat juga M7. |
| BAI 2025 | Total 3,32; nusantara 3,80; mancanegara 2,49 | Sesuai | [49] PDF 33: "Brand Awareness Index (BAI) Wonderful Indonesia di tahun 2025 tercatat pada skor 3,32."; "perolehan BAI di pasar nusantara mencapai 3,80"; "perolehan BAI untuk pasar mancanegara hanya mencapai 2,49". |
| Lakin 2025: devisa 13 destinasi | US$16.090,07 juta; 75,50%; Bali US$9.603,98 juta | Sesuai dengan catatan | [50] PDF 40–41 (cetak 31–32): "Devisa Pariwisata Bali Pariwisata Pada Destinasi 1.1 12.665.99 12.665.99 9.603,98* 76%". Jumlah realisasi 13 destinasi = 16.090,07; 16.090,07 / 21.310,63 = 75,50%; enam destinasi melampaui target. Lihat M4 dan M6. |
| Anggaran 2025 dan 2026 | Rp201.728.795.000; Rp210.083.784.000 | Sesuai | [50] PDF 136 (cetak 124), Tabel 3.15: "451.455.030.000 386.440.664.854 201.728.795.000 185.879.722.029". [52] PDF 6: "DEPUTI BID. PEMASARAN 201.728.795.000 288.300.000.000 -5.700.000.000 - 72.516.216.000 210.083.784.000 17.411.358.440 8,29%". Penurunan 2025 = 55,32%; pagu 2026 = 43,33% dari rencana Renstra. |
| Wisman Januari–Oktober 2026 | 13,33 juta; +4,31% | Sesuai | [51] PDF 3: "jumlah kunjungan wisman dari Januari hingga Oktober 2026 mencapai 13,33 juta, meningkat 4,31 persen dibanding periode yang sama pada tahun sebelumnya (c-to-c)." Subperiode: M11. |
| Pangsa Bali 2025 | 42,47% | Sesuai dengan catatan | [21] PDF 53 (cetak 31). Sitasi salah: M5. |

### Audit log angka B2-001–B2-1135
- Terdapat 1.135 entri, unik dan berurutan dari B2-001 sampai B2-1135. Seluruh delapan kolom terisi; tidak ada duplikat persis.
- 594 entri berasal dari tabel dan 541 dari teks. Seluruh 1.135 entri (100%) cocok dengan konteks dan subbab pada draf.
- 264 entri merupakan tahun atau periode. Tiga entri lain tidak memiliki nomor sitasi dan dicatat sebagai "Sintesis tim penyusun dari Subbab 2.1–2.6".
- Ketidaksesuaian atribusi yang ditemukan dicatat pada M14. Kesesuaian log dengan draf tidak berarti setiap angka telah diverifikasi ke sumber asli.
- Pencocokan literal otomatis terhadap sumber lokal yang disitasi, di luar 264 entri tahun: 664 dari 871 entri (76,2%) ditemukan secara literal, 191 (21,9%) tidak ditemukan secara literal (termasuk hasil perhitungan, pembulatan, dan perbedaan satuan), dan 16 (1,8%) tidak memiliki sumber lokal yang disitasi. Hasil otomatis ini hanya alat bantu; verifikasi manual angka kunci disajikan pada tabel di atas.

### Kepatuhan aturan proyek
- Lakin 2025 [50] hanya muncul pada Subbab 2.6, baik dalam draf maupun dalam 97 entri log. Lakin 2024 [17] melanggar aturan (M1).
- Istilah "DPP pengembangan" digunakan dengan benar. Tidak ditemukan istilah "destinasi rintisan". Baris 497 dan 806 menjelaskan perbedaan label gambar "Level 3 – Bertumbuh / Rintisan", "DPP pengembangan", dan "daya tarik rintisan (sebelumnya bernama daya tarik tumbuh)".
- Seluruh 43 judul tabel/gambar bernomor memiliki catatan sumber; satu di antaranya tanpa nomor sitasi (Tabel 2.25).

## 6. Ringkasan Statistik dan Kesimpulan

| Aspek | Hasil |
|---|---|
| Referensi ditemukan | 53/54 (98.1%); unverifiable: 1/54 (1.9%) |
| Urutan sitasi dan kelengkapan | 54/54 (100.0%); 0 loncatan, 0 duplikat, 0 sitasi yatim |
| Referensi ke Excel olahan, Teable, atau dokumen internal tim | 0/54 (0.0%) |
| Format Vancouver konsisten | 38/54 (70.4%); perlu penyeragaman: 16/54 (29.6%) |
| DOI ilmiah valid di Crossref | 16/16 (100.0%) |
| Literatur dengan catatan retraksi/koreksi di Crossref | 0/16 (0.0%) |
| Klaim literatur | Supported 12/16 (75.0%); Partly 4/16 (25.0%); Not found 0/16; Contradicted 0/16 |
| Kelompok angka kunci (29 kelompok) | Sesuai: 20/29 (69.0%); Sesuai dengan catatan: 7/29 (24.1%); Sebagian terverifikasi: 1/29 (3.4%); unverifiable: 1/29 (3.4%) |
| Entri log yang cocok dengan draf | 1135/1135 (100.0%) |
| Jumlah temuan | 17 temuan: 5 kritis (M1–M5) dan 12 temuan lain (M6–M17) |

**Kesimpulan: BELUM LULUS BERSIH.** Perbaiki M1–M5 terlebih dahulu, kemudian M6–M17, sebelum Bab II dinyatakan lulus.
