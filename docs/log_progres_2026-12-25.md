# Log Progres Proyek — Posisi per 25 Desember 2026

- **Diperbarui:** 25 Desember 2026, pukul 09.16 WIB (UTC+7); pembaruan terakhir mencakup penyelesaian analisis Singapura, Australia, Tiongkok, dan India serta penyiapan serah terima ke platform AI penerus (bagian 8). Posisi pada bagian 1–7 menggambarkan keadaan pagi hari sebelum pembaruan tersebut.
- **Commit acuan sebelumnya:** `51f50e6` (23 Desember 2026, brief serah terima dan paket portabel)
- **Cakupan:** pekerjaan sejak 23 Desember 2026 malam sampai 25 Desember 2026 pagi, yaitu pengisian analisis tim peneliti untuk Bab II dan dimulainya analisis segmen pasar per negara pada Bab II Subbab 2.3.
- **Catatan dashboard:** progres pembuatan dashboard/aplikasi dicatat tersendiri di [`progres_dashboard.md`](progres_dashboard.md).

Dokumen ini hanya mencatat posisi kerja. Tidak ada data di Teable maupun Google Drive yang diubah saat catatan ini disusun; tabel Teable hanya dibaca.

---

## 1. Ringkasan posisi

| Bagian | Posisi per 25 Desember 2026 |
|---|---|
| Tabel `analisis_tim_peneliti_v1` (45 butir) | 5 butir berstatus **Draf** (`AN-B2-01` s.d. `AN-B2-05`), 40 butir masih **Belum diisi** (`AN-B2-06` s.d. `AN-B2-08` dan `AN-B3-01` s.d. `AN-B3-37`). |
| Analisis situasi Bab II (2.0) | `AN-B2-01` s.d. `AN-B2-04` terisi dari masukan Galih, status Draf. |
| Evaluasi kinerja pemasaran (2.2) | `AN-B2-05` terisi dari masukan Galih, status Draf. |
| Rekomendasi taktis Bab III yang diparkir | 16 butir, dicatat terpisah dari Bab II (lihat bagian 4). |
| Segmentasi pasar per negara (2.3, `AN-B2-06`) | Posisi pagi: **1/15 selesai:** Malaysia (analisis Galih dalam 3 bagian). **2/15:** Singapura, profil data 11 butir sudah siap dan menunggu analisis Galih. 13 negara lain belum dimulai. Baris `AN-B2-06` di Teable masih **Belum diisi**. **Posisi 09.16 WIB: 5/15 selesai** (lihat bagian 8). |
| Aplikasi Teable App Builder | Tidak ada perubahan yang tercatat sejak Published v2 (lihat `progres_dashboard.md`). |

## 2. Status tabel `analisis_tim_peneliti_v1`

Tabel `tblWcynPfwViEoHvdxV` di base TFF `bsemLeX4HiUacV4SzTO`, dibaca pada 25 Desember 2026.

| Kode | Subbab | Topik | Status | Penulis | Tanggal |
|---|---|---|---|---|---|
| `AN-B2-01` | 2.0 Analisis Situasi | Rangkuman analisis situasi pemasaran pariwisata Indonesia | Draf | Galih (Tim Peneliti) | 2026-12-24 |
| `AN-B2-02` | 2.0 Analisis Situasi | Kekuatan dan kelemahan internal ekosistem pemasaran | Draf | Galih (Tim Peneliti) | 2026-12-24 |
| `AN-B2-03` | 2.0 Analisis Situasi | Peluang dan ancaman eksternal | Draf | Galih (Tim Peneliti) | 2026-12-24 |
| `AN-B2-04` | 2.0 Analisis Situasi | Posisi, daya saing, dan faktor pembeda Indonesia | Draf | Galih (Tim Peneliti) | 2026-12-24 |
| `AN-B2-05` | 2.2 Evaluasi Kinerja Pemasaran Sebelumnya | Faktor keberhasilan dan area perbaikan pemasaran sebelumnya | Draf | Galih (Tim Peneliti) | 2026-12-24 |
| `AN-B2-06` | 2.3 Pasar Wisatawan (Segmentasi) | Tafsiran gaya hidup, nilai, dan motivasi wisatawan dari data minat | Belum diisi | — | — |
| `AN-B2-07`, `AN-B2-08` | 2.4 Produk Pariwisata | Kesiapan destinasi; pembeda antar destinasi berdasarkan DTW | Belum diisi | — | — |
| `AN-B3-01` s.d. `AN-B3-37` | Bab III | Seluruh butir analisis Bab III | Belum diisi | — | — |

Isi lengkap kelima butir Draf disalin di [`arsip-analisis/analisis_tim_peneliti_v1_status_2026-12-25.md`](arsip-analisis/analisis_tim_peneliti_v1_status_2026-12-25.md), dan salinan tabular seluruh 45 baris ada di [`../data/analisis_tim_peneliti_v1.csv`](../data/analisis_tim_peneliti_v1.csv) (diperbarui dari kondisi Teable per 25 Desember 2026).

Pada kelima butir Draf, kolom `implikasi_atau_rekomendasi` hanya memuat keterangan bahwa rekomendasi operasional dipisahkan dari Bab II dan dicatat untuk Bab III. Isi analisis berada di kolom `hasil_analisis_insight`.

## 3. Aturan kerja dan keputusan yang berlaku pada tahap analisis

1. **Basis data 2024, diperkuat 2025–2026.** Profil setiap negara memakai data tahun 2024 (angka 2024 memakai BPS revisi 2024) sebagai basis, lalu diperkuat dengan data 2025 dan, bila ada, 2026. Tahun setiap angka selalu disebut.
2. **Konsensus lama tinggal ASEAN (T-019, Opsi A).** Lama tinggal memakai SKW 2025 Lampiran/Tabel 12; belanja per kunjungan memakai PES 2025 Tabel L14; belanja per malam = belanja per kunjungan dibagi rata-rata lama tinggal, dengan label metode wajib: *"Belanja per malam = belanja per kunjungan (PES 2025, Tabel L14) / rata-rata lama tinggal (SKW 2025, Tabel L12); hitungan tim, bukan angka terbitan BPS."* Rumus yang sama dipakai untuk 2024.
3. **Pemisahan data pencarian penerbangan Amadeus dan *Intention Index* (SV).** Angka *benchmark* pencarian penerbangan Amadeus (Indonesia dibanding pesaing, satu skala yang sama) dan *Intention Index* berupa *Search Volume* (volume pencarian kata kunci wisata Indonesia di mesin pencari) berasal dari sumber dan satuan yang berbeda. Keduanya selalu disajikan terpisah dengan keterangan satuannya masing-masing dan tidak dibandingkan langsung. Galih menegaskan hal ini pada 24 Desember 2026 ("Jangan sampai salah lagi").
4. **Templat baku 11 butir *Pertanyaan Inti Segmen Pasar*.** Setiap negara disajikan dengan bagian 0 (karakteristik negara asal) lalu 11 butir:
   1. Minat (PES BPS, Lampiran 7)
   2. Gaya hidup, nilai, dan motivasi kunci
   3. Demografi
   4. Rasio total *traveler* (*outbound*) terhadap *traveler* ke Indonesia
   5. Penerbangan langsung, *seating capacity*, dan persentase wisman dibanding penumpang
   6. Jumlah wisatawan asal Indonesia yang berkunjung ke negara tersebut
   7. Perilaku pencarian informasi
   8. Preferensi di UGC
   9. Destinasi dan DTW paling banyak dikunjungi
   10. Usulan destinasi dan DTW yang cocok
   11. Informasi lainnya yang relevan
   Setelah profil disampaikan, Galih memberikan analisisnya, lalu analisis dicatat.
5. **Pemisahan analisis dan rekomendasi.** Bab II berisi analisis situasi. Masukan Galih yang bersifat rekomendasi taktis/operasional dipisahkan dan diparkir untuk Bab III.
6. **Data yang tidak tersedia** ditulis `belum ada data`; tidak ada angka yang dikarang.
7. **Urutan negara** mengikuti urutan negara fokus; setelah Malaysia dilanjutkan ke Singapura.

## 4. Rekomendasi taktis Bab III yang diparkir (16 butir)

Sumber: [`arsip-analisis/catatan_rekomendasi_bab3_galih.md`](arsip-analisis/catatan_rekomendasi_bab3_galih.md).

- **Butir 1–9** berasal dari masukan analisis tahap pertama Galih untuk `AN-B2-01` s.d. `AN-B2-04`: kemitraan setara dengan industri; *AI Command Center* Strakom sebagai *expert system*; koordinasi lintas lembaga; pesan dan *hook* spesifik per segmen negara; strategi kanal digital dan AI SEO (GEO/AEO); skema *hub* dan *twin destination* (Singapura, Bali); amplifikasi *flagship attractions* dan desa wisata *activity-first*; dorongan pasar Asia non-ASEAN dan peninjauan ulang pasca-Pivot 2026; program khusus wisnus.
- **Butir 10–16** berasal dari evaluasi kinerja pemasaran (`AN-B2-05`, 24 Desember 2026 pukul 13.22 WIB): fokus saluran konversi dan advokasi; perluasan *joint promotion* ke kanal penjualan; evaluasi pascapameran dan *sales mission* berkala; realokasi belanja *awareness* ke media sosial dan digital; paket taktik wisnus dan jendela *off-peak*; konektivitas, *big data* berorientasi solusi, dan kesiapan destinasi; KPI berbasis aksi audiens saat anggaran terbatas.

Catatan: analisis segmen Malaysia juga memuat beberapa arahan yang ditandai "(catatan rekomendasi Bab III)", misalnya strategi menghadapi Thailand, kemudahan akses ≤2–3 jam, penjualan Sumatra/Kalimantan, pesan keluarga–teman–pasangan, kerja sama hotel, konten berbahasa Melayu, AI SEO khusus Malaysia, dan informasi koneksi Jakarta–Bandung. Arahan tersebut masih berada di dalam catatan analisis Malaysia dan **belum** diberi nomor lanjutan pada daftar 16 butir.

## 5. Progres Bab II Subbab 2.3 per negara

| No. | Negara | Profil 11 butir | Analisis Galih | Keterangan |
|---:|---|---|---|---|
| 1 | Malaysia | Disampaikan | **Selesai** (3 bagian, 24 Desember 2026 pukul 17.48, 18.13, dan 18.20 WIB) | [`arsip-analisis/analisis_segmen_negara_galih.md`](arsip-analisis/analisis_segmen_negara_galih.md) |
| 2 | Singapura | **Siap**, disampaikan 24 Desember 2026 | Belum ada | [`arsip-analisis/profil_singapura_11_butir.md`](arsip-analisis/profil_singapura_11_butir.md) |
| 3–15 | India, Tiongkok, Australia, Korea Selatan, Jepang, Inggris, Jerman, Belanda, Prancis, Amerika Serikat, Arab Saudi, Uni Emirat Arab, Rusia | Belum | Belum | — |

### 5.1 Pokok analisis Malaysia oleh Galih

- **Pesaing alami utama adalah Thailand:** 31% perjalanan keluar Malaysia menuju Thailand, sedangkan ke Indonesia 22%.
- **Pola libur akhir pekan dan akhir pekan panjang;** akses yang nyaman dari Malaysia ke Indonesia berdurasi kurang dari 2 jam, maksimal 3 jam.
- **Minat kuliner (60,75% / Gastronomi 67,74%)** dibaca sebagai perhatian terhadap makanan, yang melekat pada religi dan jaminan kehalalan (sesuai ralat Galih), bukan semata kuliner sebagai tujuan utama.
- **Minat perkotaan tinggi (54,26% / 58,48%)** karena kunjungan ke kota besar yang dekat: Jakarta, Batam, Bandung, dan Medan; Batam juga dapat dicapai dengan transportasi laut/air melalui Singapura.
- **Kedekatan wilayah:** menjual Sumatra ke Malaysia Semenanjung dan Kalimantan ke Malaysia di Borneo; memperkuat akses udara dan laut, termasuk ke Bangka Belitung.
- **Arus dua arah timpang:** wisatawan Indonesia ke Malaysia (4,15 juta, 2024) hampir dua kali lipat wisatawan Malaysia ke Indonesia (2,27 juta, 2024).
- **Ruang tumbuh kursi udara:** 28 rute langsung, sekitar 5,9 juta kursi satu arah per tahun; wisman Malaysia lewat pintu udara baru sekitar 1,03 juta (21,9%).
- **Rombongan dan pesan:** dominan keluarga (32,5%), teman, dan pasangan; pesan diarahkan ke wisata keluarga, makanan ramah Muslim, wisata bersama teman, dan pasangan/*honeymoon*.
- **Akomodasi hotel 62,98%:** peluang kerja sama promosi dengan hotel.
- **Generasi:** Milenial 27,39%, Gen X 25,28%, Gen Z 17,66% dan mulai meningkat.
- **Pendorong keputusan:** daya tarik destinasi, kesesuaian anggaran, dan diskon (terkait wisata perkotaan dan belanja).
- **Sumber informasi:** referensi personal/sosial 60,2%, OTA 27,9%, situs hotel 8,6%; 62% memesan karena tren media sosial, sehingga konten khusus berbahasa Melayu relevan.
- **Konsistensi wisata perkotaan** pada Semrush, Google Trends, dan pintu masuk utama (Soekarno-Hatta, Batam, Kualanamu, Juanda).
- **Niat memakai AI tinggi (53%–59%):** perlu strategi AI SEO (GEO/AEO) khusus segmen Malaysia.
- **UGC Tripadvisor** bersentimen sangat positif; terlihat peran DTW unggulan (Danau Toba, Borobudur, Prambanan) dan afinitas ke Sumatra.
- **Konektivitas dan informasi Jakarta–Bandung** perlu ditingkatkan.

### 5.2 Profil Singapura yang siap dianalisis

Profil memuat bagian 0 dan 11 butir, dengan pemisahan tegas antara *benchmark* Amadeus (Bangkok 32,1 juta, Kuala Lumpur 24,3 juta, Bali 21,6 juta, Jakarta 13,0 juta) dan *Intention Index* SV (1.309.350; peringkat 4 dari 15; pangsa 10,39%). Beberapa data ditandai `belum ada data`, antara lain PDB/pendapatan per kapita dan kurs, pola waktu libur khusus Singapura, pendidikan, total *outbound* 2025, *booking window*, serta data kunjungan destinasi menurut kebangsaan.

## 6. Langkah berikutnya

1. Menerima dan mencatat analisis Galih untuk Singapura.
2. Melanjutkan profil 11 butir untuk negara fokus berikutnya sesuai arahan Galih.
3. Menentukan kapan analisis segmen per negara dimasukkan ke baris `AN-B2-06` di Teable (saat ini masih Belum diisi), serta apakah arahan rekomendasi Malaysia diberi nomor lanjutan pada daftar rekomendasi Bab III.
4. Mengunggah repositori ke GitHub hanya setelah Galih menentukan repositori tujuan. Saat catatan ini disusun, repositori lokal belum memiliki remote dan `gh` di komputer kerja belum login.

## 7. Berkas arsip yang ditambahkan

| Berkas | Isi |
|---|---|
| `docs/log_progres_2026-12-25.md` | Dokumen ini |
| `docs/progres_dashboard.md` | Catatan lengkap progres pembuatan dashboard/aplikasi |
| `docs/arsip-analisis/analisis_segmen_negara_galih.md` | Analisis segmen Malaysia oleh Galih (3 bagian) |
| `docs/arsip-analisis/catatan_rekomendasi_bab3_galih.md` | 16 butir rekomendasi taktis Bab III yang diparkir |
| `docs/arsip-analisis/profil_singapura_11_butir.md` | Profil 11 butir Singapura yang siap dianalisis |
| `docs/arsip-analisis/analisis_tim_peneliti_v1_status_2026-12-25.md` | Status 45 butir dan isi lengkap `AN-B2-01` s.d. `AN-B2-05` |
| `data/analisis_tim_peneliti_v1.csv` | Salinan tabular 45 butir, diperbarui sesuai Teable per 25 Desember 2026 |

---

## 8. Pembaruan posisi per 25 Desember 2026, pukul 09.16 WIB

Bagian ini memperbarui posisi pada bagian 1–7. Sejak catatan pagi, analisis segmen dilanjutkan untuk Singapura, Australia, Tiongkok, dan India. Setelah menyimpan analisis India, Galih meminta pekerjaan dijeda ("Simpan dan pause pekerjaan"), lalu meminta seluruh catatan diperbarui untuk perpindahan ke platform AI lain dan meminta fungsi Chief Bot dicatat agar dapat diduplikasi platform penerus. Teable dan Google Drive tidak dibaca ulang dan tidak diubah saat pembaruan ini.

### 8.1 Ringkasan

| Bagian | Posisi 09.16 WIB |
|---|---|
| `analisis_tim_peneliti_v1` | `AN-B2-01` s.d. `AN-B2-05` **Draf**; `AN-B2-06` dan butir lain **Belum diisi** (menurut catatan terakhir). |
| Segmentasi per negara (2.3, `AN-B2-06`) | **5/15 selesai:** Malaysia, Singapura, Australia, Tiongkok, India. **Dijeda sebelum #6 Jepang.** |
| Sisa negara | 10: Jepang, Korea Selatan, Inggris, Jerman, Belanda, Prancis, Amerika Serikat, Arab Saudi, Uni Emirat Arab, Rusia. |
| Rekomendasi Bab III | 16 butir diparkir, ditambah arahan Bab III dari analisis 5 negara (belum diberi nomor lanjutan). |
| Dashboard | Tidak ada perubahan tercatat sejak 23 Desember 2026. |
| Serah terima | [`../BRIEF_PENERUS_CHIEF.md`](../BRIEF_PENERUS_CHIEF.md) dan [`skills-dan-kapabilitas-chief.md`](skills-dan-kapabilitas-chief.md) disusun; *skill* proyek disalin ke `skills/`. |
| GitHub | Repositori lokal belum memiliki remote; pembaruan di-*commit* lokal, unggahan menunggu Galih menentukan tujuan. |

### 8.2 Progres per negara

| No. | Negara | Profil 11 butir | Analisis Galih | Penekanan khusus Galih | Arsip profil |
|---:|---|---|---|---|---|
| 1 | Malaysia | Disampaikan | Selesai (3 bagian, 24 Desember 2026) | Ralat tafsiran minat kuliner (melekat pada religi dan jaminan halal) | — |
| 2 | Singapura | Disampaikan | Selesai dan disetujui | Perkuat promo *last-minute deals* | [`arsip-analisis/profil_singapura_11_butir.md`](arsip-analisis/profil_singapura_11_butir.md) |
| 3 | Australia | Disampaikan | Selesai, disetujui dan diperkaya | Selancar dan *diving*; prioritas kemitraan maskapai; catatan realistis platform vila/Airbnb; segmen matang/senior dan keluarga matang; wisata budaya | [`arsip-analisis/profil_australia_11_butir.md`](arsip-analisis/profil_australia_11_butir.md) |
| 4 | Tiongkok | Disampaikan | Selesai, disetujui dan diperkaya | Fokus promosi *dual destination* dengan *hub destination* seperti Malaysia (Kuala Lumpur) dan Singapura | [`arsip-analisis/profil_tiongkok_11_butir.md`](arsip-analisis/profil_tiongkok_11_butir.md) |
| 5 | India | Disampaikan | Selesai, disimpan dan diperkaya | Fokus *bleisure* dengan *extended promotion* dari destinasi bisnis ke destinasi liburan, misalnya Jakarta + Yogyakarta atau Surabaya + Bali | [`arsip-analisis/profil_india_11_butir.md`](arsip-analisis/profil_india_11_butir.md) |
| 6 | **Jepang** | Belum disusun | Belum | — | — |
| 7–15 | Korea Selatan, Inggris, Jerman, Belanda, Prancis, Amerika Serikat, Arab Saudi, Uni Emirat Arab, Rusia | Belum | Belum | — | — |

Seluruh analisis Galih untuk 5 negara ada di [`arsip-analisis/analisis_segmen_negara_galih.md`](arsip-analisis/analisis_segmen_negara_galih.md).

### 8.3 Pokok arahan Bab III per negara (diparkir)

- **Singapura (6 arahan):** geser kunjungan sehari ke menginap 2–3 malam; pisahkan taktik koridor laut (Kepri) dan udara; pesan untuk segmen ≥45 tahun dan keluarga mapan; **perkuat promo *last-minute deals*** (penekanan Galih); media sosial dan AI SEO; dua puncak musiman Juni dan Desember.
- **Australia (6 arahan):** **selancar** sebagai segmen unggulan bersama *diving*; *Bali Plus* ke Lombok, Labuan Bajo, dan Raja Ampat; **prioritaskan kemitraan maskapai** (kemitraan platform vila/Airbnb dinilai lebih rumit); segmen matang hingga senior dan keluarga matang dengan wisata budaya; situs maskapai, advokasi, dan laman resmi; kunci *booking* awal tahun.
- **Tiongkok (5 arahan):** **fokus promosi *dual destination* dengan hub Malaysia (Kuala Lumpur) dan Singapura** (arahan utama Galih); perbesar kapasitas penerbangan langsung; kuasai ekosistem digital dan AI lokal Tiongkok; produk untuk Milenial/Gen Z dan hotel bintang 4+ dengan pesan keamanan; jendela pemesanan singkat sebelum Imlek, libur musim panas, dan Golden Week.
- **India (5 arahan):** **fokus *bleisure* dengan *extended promotion* destinasi bisnis ke destinasi liburan** (Jakarta + Yogyakarta, Surabaya + Bali; arahan utama Galih); buka sumbatan penerbangan langsung dan optimalkan hub transit; *wedding/honeymoon*, keluarga, dan jaminan kuliner vegetarian/halal; YouTube, OTA India, dan AI SEO; dua puncak Mei–Juni dan Desember serta kemudahan visa.
- **Malaysia:** arahan Bab III berada di dalam catatan analisis Malaysia (lihat bagian 4).

### 8.4 Langkah berikutnya

1. Setelah Galih meminta pekerjaan dilanjutkan, susun profil 11 butir **Jepang** (#6) dengan format yang sama, lalu ikuti alur analisis pada [`../BRIEF_PENERUS_CHIEF.md`](../BRIEF_PENERUS_CHIEF.md) bagian 5.
2. Lanjutkan 9 negara sisanya.
3. Menentukan kapan analisis segmen dimasukkan ke `AN-B2-06` di Teable, dan apakah arahan Bab III per negara diberi nomor lanjutan setelah 16 butir.
4. Mengunggah ke GitHub setelah Galih menentukan repositori tujuan.

### 8.5 Berkas yang ditambahkan atau diperbarui pada pukul 09.16 WIB

| Berkas | Perubahan |
|---|---|
| `BRIEF_PENERUS_CHIEF.md` | Baru: panduan platform AI penerus untuk menduplikasi fungsi Chief Bot |
| `docs/skills-dan-kapabilitas-chief.md` | Baru: katalog *skill* dan kapabilitas Chief Bot |
| `skills/` | Baru: salinan `analisis-konten-dokumen`, `laporan-resmi-indonesia`, `nilai-ekonomi-pasar-wisatawan` |
| `docs/arsip-analisis/analisis_segmen_negara_galih.md` | Diperbarui: analisis 5 negara |
| `docs/arsip-analisis/profil_australia_11_butir.md`, `profil_tiongkok_11_butir.md`, `profil_india_11_butir.md` | Baru |
| `docs/arsip-analisis/profil_singapura_11_butir.md` | Diperiksa, sudah identik dengan versi terbaru |
| `README.md`, `BRIEF.md`, `docs/log_progres_2026-12-25.md`, `docs/progres_dashboard.md` | Diperbarui ke posisi 5/15 |
