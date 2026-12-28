# Brief Khusus Pengembangan Aplikasi Strategi Pemasaran Pariwisata Indonesia

Dokumen serah terima pengembang · Tim Prisma · 28 Desember 2026 WIB

> **[RINGKASAN]** Aplikasi ini merupakan pendamping interaktif Laporan Strategi Pemasaran Pariwisata Indonesia 2025–2027, termasuk arahan strategis 2027–2029, yang disusun Tim Prisma untuk Kementerian Pariwisata. Laporan Versi 2 adalah acuan utama. Aplikasi membaca data dari base Teable **Tourism - Facts and Figures** dan menampilkan kotak **Ringkasan** serta **Insight** sesuai posisi dalam laporan. Per 28 Desember 2026, Bab I dan Bab II sudah final, Bab II telah ditambah kotak Insight, Bab III sudah direvisi dan lulus pemeriksaan ulang QC dengan catatan minor, sedangkan Bab IV–VI belum ditulis.

## 1. Ringkasan Eksekutif & Tujuan Aplikasi

Pengguna utama aplikasi adalah tim Kementerian Pariwisata (Kemenpar) Bidang Pemasaran. Pemilik proyek dan pengambil keputusan adalah Galih (Ahmad Hudaiby Galihkusumah). Aplikasi membantu pengguna menelusuri saluran promosi dan distribusi, pesan pemasaran, corong pemasaran (*funnel*), segmen 15 negara fokus dan pasar wisatawan Nusantara, lima Minat Khusus, destinasi, serta hasil ajudikasi 63 butir. Ajudikasi adalah penilaian tim atas rekomendasi dari beberapa dokumen strategi untuk menentukan rekomendasi yang diterima, diterima bersyarat, ditunda, atau ditolak.

Pada 26 Desember 2026, Galih menetapkan bahwa aplikasi perlu memuat konten dan *insight* yang sama persis dengan laporan dan hasil telaah bersama. Seluruh data, gambar, grafik, ilustrasi, analisis, dan *insight* dalam laporan dapat diakses dan disunting melalui aplikasi Teable. Penyuntingan dilakukan melalui panel tim dengan tetap melindungi tabel fakta terverifikasi (lihat bagian 3.7).

Bila ada perbedaan isi, urutan acuan adalah keputusan terbaru Galih, naskah Laporan Versi 2 terbaru beserta outline finalnya, lalu catatan proyek yang lebih lama. Beberapa tabel Teable masih menyimpan nilai atau label lama; nilai tersebut dipetakan pada tampilan aplikasi tanpa mengubah data aslinya.

**Tabel 1.1 Istilah**

| Istilah | Arti |
|---|---|
| Wisman dan wisnus | Wisatawan mancanegara dan wisatawan Nusantara (wisatawan domestik) |
| Halaman negara | Halaman yang menampilkan data dan strategi untuk satu negara asal wisatawan, misalnya Jepang |
| Halaman provinsi | Halaman yang menampilkan data untuk satu provinsi asal wisatawan Nusantara |
| Halaman minat | Halaman untuk satu jenis kegiatan wisata, misalnya wisata bahari |
| Corong pemasaran (*funnel*) | Tahapan pemasaran: membuat orang mengenal Indonesia (Inspirasi), mempertimbangkan perjalanan (Pertimbangan), melakukan kunjungan (Konversi), dan merekomendasikan Indonesia (Advokasi) |
| DTW | Daya tarik wisata, yaitu tempat atau atraksi wisata tertentu |
| 4A | Atraksi, amenitas (fasilitas), aksesibilitas, dan layanan pendukung destinasi |
| ATL, BTL, TTL | Promosi kepada khalayak luas (*above the line*), promosi langsung kepada kelompok tertentu (*below the line*), dan gabungan keduanya (*through the line*) |
| TLDR | Kotak berwarna yang memuat inti suatu bagian dalam satu atau beberapa kalimat |

## 2. Progres Proyek Sejauh Ini (Per 28 Desember 2026)

### 2.1 Laporan Versi 2

Laporan mencakup Bab I–VI. Bab IV Laporan Versi 2 adalah Monitoring dan Evaluasi, berbeda dari Bab IV dokumen Pedoman Strategi Pemasaran Pariwisata (Kemenpar, Desember 2025), yang tidak dikerjakan.

**Tabel 2.1 Status Laporan**

| Dokumen | Status | Lokasi |
|---|---|---|
| Outline final | Final, 33 halaman, 76 visual | `outline_laporan_v2_final.md` dan `.docx` |
| Bank Literatur Consensus | 17 rujukan utama L01–L17; artikel ilmiah diperiksa melalui Crossref. Bab III memakai L01–L17 serta Park dkk. (2020); 18 DOI yang diperiksa valid dan tidak ada retraksi | `bank_literatur_consensus.md` |
| Bab I — Pendahuluan | Final, MD dan DOCX, 19 halaman | `bab1_pendahuluan_v2.md` dan `.docx` |
| Bab II — Analisis Situasi Pemasaran Pariwisata | Final, MD dan DOCX, 50 halaman; lulus pemeriksaan ulang QC dan Sitasi. Penulis telah menambahkan 12 kotak Insight pada sub-subbab (total 18 Insight); DOCX belum dirender ulang | `bab2_analisis_situasi_v2.md` dan `.docx` |
| Bab III — Formulasi Strategi Pemasaran Pariwisata | Draf awal 17.750 kata, 50 visual, 62 rujukan, sudah diaudit QC dan Sitasi. Pada pukul 08.27 WIB penulis menyelesaikan revisi gabungan: 18.488 kata, 67 rujukan, 23 Insight. Pemeriksaan ulang QC pukul 08.31 WIB: Lulus dengan Catatan Minor. DOCX belum dibuat | `bab3_strategi_pemasaran_v2.md` |
| Bab IV — Monitoring dan Evaluasi Strategi Pemasaran Pariwisata | Tahap berikutnya | Outline final |
| Bab V — Ringkasan Eksekutif | Tahap berikutnya; matriks ajudikasi 63 butir untuk subbab 5.5 sudah tersedia | Outline final |
| Bab VI — Penutup | Tahap berikutnya | Outline final |
| Bab VII — Realisasi Biaya dan V-65 | Ditangguhkan sementara; disimpan dalam arsip | — |

Berkas pada kolom Lokasi berada di folder `docs/laporan-v2/` dalam repositori GitHub. Berkas kerja terbaru berada di `/workspace/laporan-v2/` pada komputer tim. Audit QC awal Bab III menemukan 1 temuan mayor dan 12 temuan minor; audit Sitasi menemukan 4 temuan mayor dan 14 temuan minor. Temuan tersebut menjadi dasar revisi penulis. Enam belas sel target per segmen pada Bab III masih bertuliskan "Belum ada data" dan menunggu keputusan Kemenpar.

### 2.2 Aset Visual

Tersedia **76 visual aktif** dalam format PNG 300 DPI, SVG, JPG, dan CSV: Gelombang 1 sebanyak 11 visual, Gelombang 2 sebanyak 55 visual, dan Gelombang 3 sebanyak 10 visual. Indeks berada di `docs/aset-visual-v2/README.md`, dan daftar visual tiap gelombang ada di `MANIFEST.md`. V-08 telah digabungkan ke V-07. Folder juga memuat beberapa berkas arsip atau tambahan, sehingga daftar visual aktif diambil dari manifes.

**Tabel 2.2 Visual Baru dan Revisi**

| Kode | Jenis | Keterangan |
|---|---|---|
| V-21a | Baru | Rekonsiliasi Fokus Pasar 15 → 7 → 15, subbab 3.1.2 |
| V-47a | Baru dan direvisi | Model Kampanye Nasional, subbab 3.3.3.3; Wonderful Indonesia kini berada di atas Di Indonesia Aja sebagai kampanye domestik |
| V-38h | Baru | Wisata Makanan sebagai Wisata Minat Khusus, adaptasi Figur 1.1 Hall & Sharples (2003), subbab 3.1.3.3 |
| V-64 | Baru dalam bentuk 63 butir | Matriks ajudikasi 63 rekomendasi, Bab V subbab 5.5; sebelumnya 28 materi |
| V-19 | Direvisi | Sumber Lakin 2025 diganti dengan BPS dan Renstra Kemenpar 2025–2029 |
| V-26 | Direvisi | MICE diperbaiki dari 10,33% menjadi 9,96%; kategori minat diselaraskan, termasuk penambahan geopark |
| V-22 | Direvisi | Istilah lama pada catatan kaki diganti menjadi Wisata Gastronomi |

Keempat revisi visual terbaru (V-19, V-26, V-22, V-47a) tersimpan di `/workspace/aset-visual-v2/` dan belum disalin ke repositori. Beberapa gambar lama masih memuat label "Tumbuh" atau "Bertumbuh / Rintisan".

### 2.3 Repositori dan Cadangan

Repositori GitHub: [galih2505/kemenpar](https://github.com/galih2505/kemenpar). [PR #6](https://github.com/galih2505/kemenpar/pull/6) ke `main` masih terbuka pada saat brief ini disusun, dengan 452 berkas dan commit `3d61431`. PR tersebut memuat seluruh 76 visual, Bab I–II final, draf awal Bab III, bank literatur, log angka, skrip render DOCX, serta catatan proyek. Selama PR belum digabungkan, berkas Laporan Versi 2 tersedia pada cabang PR tersebut, belum pada `main`.

**Tabel 2.3 Cadangan Google Drive dan Halaman Tim**

| Berkas | Tautan |
|---|---|
| Paket Visual Gelombang 1 | https://drive.google.com/file/d/1DVv4UCGUFE5m34JHvjDW6kiCHjk822Id/view |
| Paket Visual Gelombang 2 | https://drive.google.com/file/d/14ePvwFn5W08OA5k2aspTfcKjDKoF6Pzd/view |
| Paket Visual Gelombang 3 | https://drive.google.com/file/d/1jlxMbc1NaytUyrA-rHq961RLA1D9d7RN/view |
| Laporan Versi 2 dan Catatan Proyek | https://drive.google.com/file/d/1demKV3BlqJ38wNThLZ5VC6DBoQPVUO0E/view |
| Git Bundle Repositori (commit `0f1f606`) | https://drive.google.com/file/d/1SOTh2mYZT2qshcrRzFODav3Y-S6GKxvQ/view |
| Bundel Git commit `3d61431`, bagian 1 | https://drive.google.com/file/d/1B9nS306ZGnih0BQD-I_BPBvZO50TJRb3/view |
| Bundel Git commit `3d61431`, bagian 2 | https://drive.google.com/file/d/1cuAEIfMCnwvXKu4Z9ut0AyGGUGnbNzFK/view |
| Halaman tim: Rujukan Konten Laporan Versi 2 | https://cursor.com/canvas/store-a4756e86-f112-4c33-b3e1-16732657ce7a/c8294fe7-7af7-49f2-a889-7fe5daa66965 |
| Halaman tim: Cetak Biru dan Permintaan Data | https://cursor.com/canvas/store-a4756e86-f112-4c33-b3e1-16732657ce7a/bbaf0c46-c6e8-49ff-8866-fbd95891270f |

Kelima paket cadangan utama dibuat sebelum sebagian revisi 28 Desember 2026. Akses ke Google Drive dan halaman tim mengikuti izin yang diberikan Galih.

### 2.4 Tiga Aplikasi Teable yang Sudah Ada

**Tabel 2.4 Aplikasi Teable**

| Aplikasi | ID | Status Tercatat | Keterangan |
|---|---|---|---|
| Strategi Pemasaran Pariwisata Indonesia | `appFSxPsMjKvP2BDoAW` | Published v2 | Aplikasi utama, dibangun dari nol sejak 23 Desember 2026. Memiliki 16 menu mengikuti alur Pedoman Bab II dan Bab III serta Panel Sunting Tim Peneliti di `/ruang-kerja`. Belum memuat seluruh isi Laporan Versi 2. [Aplikasi](https://appfsxpsmjkvp2bdoaw.teable.app) · [Editor](https://app.teable.ai/base/bsemLeX4HiUacV4SzTO/app/appFSxPsMjKvP2BDoAW) |
| Kinerja Pariwisata Indonesia | `appECdo6MclNeP9HZfy` | Published v29 | Aplikasi lama, dipertahankan sebagai rujukan. Versi 29 masih menulis **"Perancis"**, yang perlu diperbaiki menjadi **"Prancis"**. [Aplikasi](https://appecdo6mclnep9hzfy.teable.app) |
| Editor Analisis Pariwisata | `app4TgkXT0CUzcjtebq` | Published v6 | Aplikasi lama untuk menyunting teks analisis dan keputusan tim; dipertahankan utuh |

Nomor versi aplikasi di atas mengikuti catatan proyek terakhir. Kode sumber ketiga aplikasi berada di Teable App Builder dan tidak diekspor ke repositori. Pengembangan dapat melanjutkan aplikasi utama `appFSxPsMjKvP2BDoAW`; bila platform pengembang lain membangun aplikasi tersendiri, data tetap dibaca dari base yang sama. Dua aplikasi lama tidak diubah tanpa izin Galih, termasuk untuk perbaikan ejaan pada v29. Aplikasi lama lain bernama *Teable App* berada di Trash sejak 23 Desember 2026 dan dibiarkan di sana.

## 3. Peta Database Teable & Aturan Keamanan Data

### 3.1 Lokasi Data

**Tabel 3.1 Lokasi Teable**

| Objek | ID | Keterangan |
|---|---|---|
| Space Teable | `spcGsOZwBTEjFB2BSYo` | Space proyek |
| Base utama Tourism - Facts and Figures | `bsemLeX4HiUacV4SzTO` | 178 tabel aktif per 28 Desember 2026 |
| Base cadangan | `bselnkmeUKyrFBKjHgT` | Tidak boleh disentuh |

Katalog 23 Desember 2026 di `data/katalog_teable_tff.json` mencatat 173 tabel dalam 10 folder. Lima tabel berikutnya adalah `laporan_ringkasan_insight_v2`, `kem_rekomendasi_ajudikasi_63_v2`, `kompetitor_minat_alasan_v1`, `kompetitor_pasar_utama_v1`, dan `data_tambahan_segmen_pasar_v1`.

Seluruh 25 tabel fakta `F01`–`F25` dan seluruh tabel relasi `R01`–`R07` pada folder 07 saat ini kosong. Tabel tersebut merupakan kerangka platform analitik. Aplikasi membaca data dari tabel fakta yang sudah terisi, seperti `stat_wisman`, `stat_pengeluaran_wisman`, dan `stat_wisnus_wisnas`. Kode tabel relasi `R01`–`R07` tidak sama dengan kode ajudikasi R01–R63.

Beberapa tabel statistik berukuran besar: `stat_hotel_akomodasi_tpk` 158.024 baris, `stat_wisnus_wisnas` 76.387 baris, dan `stat_wisman` 74.419 baris. Data pada tabel tersebut sebaiknya diambil dengan filter tahun, variabel, dan wilayah, serta dibagi per halaman, atau diagregasikan di sisi server.

### 3.2 Skema laporan_ringkasan_insight_v2

Tabel `laporan_ringkasan_insight_v2` (`tblz7bdmXGFzavMXbQn`) sudah tersedia dan berisi **53 baris** serta **17 kolom**: 3 Ringkasan dan 50 Insight. Setiap baris adalah satu kotak dalam laporan.

**Tabel 3.2 Jumlah Kotak per Bab**

| Bab | Ringkasan | Insight Subbab | Insight Sub-subbab | Jumlah |
|---|---:|---:|---:|---:|
| Bab I | 1 | 9 | 0 | 10 |
| Bab II | 1 | 1 | 17 | 19 |
| Bab III | 1 | 3 | 20 | 24 |
| Jumlah | 3 | 13 | 37 | 53 |

**Tabel 3.3 Kolom Ringkasan & Insight**

| Kolom | Tipe | Keterangan |
|---|---|---|
| `kode_butir` | Teks | Kode unik per bab dan jenis, misalnya B1-R01 dan B1-I01; kolom utama |
| `jenis` | Pilihan tunggal | Ringkasan atau Insight |
| `bab` | Pilihan tunggal | Bab I, Bab II, Bab III |
| `judul_bab` | Teks | Judul bab |
| `kode_posisi` | Teks | Nomor subbab atau sub-subbab tempat kotak berada; 1.0, 2.0, 3.0 untuk Ringkasan Bab |
| `judul_posisi` | Teks | Judul bagian tempat kotak berada |
| `tingkat_posisi` | Pilihan tunggal | Bab, Subbab, atau Sub-subbab |
| `urutan` | Angka | Urutan kotak di dalam satu bab, dimulai dari 1 |
| `judul_kotak` | Teks | Judul singkat kartu |
| `isi_ringkas_tldr` | Teks panjang | Inti kotak untuk tampilan kartu |
| `elaborasi_deskripsi` | Teks panjang | Teks lengkap kotak sesuai naskah |
| `kode_visual_terkait` | Teks | Kode visual terkait, dipisahkan koma; dapat kosong |
| `status_naskah` | Teks | Status naskah asal |
| `berkas_sumber` | Teks | Nama berkas naskah; internal |
| `baris_dokumen` | Angka | Nomor baris pada berkas naskah; internal |
| `sumber_resmi` | Teks panjang | Nama sumber yang ditampilkan |
| `tautan_sumber` | Teks panjang | Tautan sumber yang ditampilkan |

**Pola penggunaan dalam aplikasi**

1. **Beranda:** ambil baris dengan `jenis = Ringkasan` dan `tingkat_posisi = Bab`, lalu urutkan menurut bab. Contoh: `B1-R01` pada `kode_posisi = 1.0`.
2. **Bagian tertentu pada suatu halaman:** tetapkan pasangan `bab` dan `kode_posisi` untuk bagian tersebut. Contoh: halaman Minat Khusus mengambil `bab = Bab III`, `jenis = Insight`, dan `kode_posisi = 3.1.3.3` (`B3-I06`).
3. **Satu subbab beserta sub-subbabnya:** ambil baris yang `kode_posisi`-nya sama dengan kode subbab atau diawali kode subbab diikuti titik. Untuk subbab 3.1, gunakan `3.1` dan awalan `3.1.`. Titik tersebut mencegah pencocokan keliru dengan kode lain. `kode_posisi` disimpan sebagai teks.
4. **Urutan tampil:** urutkan menurut bab, lalu `urutan` secara numerik. Nilai `urutan` dimulai kembali dari 1 pada setiap bab.
5. **Isi kartu:** tampilkan `judul_kotak`, `isi_ringkas_tldr`, dan posisi (`bab`, `kode_posisi`, `judul_posisi`). Sediakan tombol untuk membuka `elaborasi_deskripsi`, yaitu teks lengkap kotak dalam laporan. Bila `kode_visual_terkait` terisi, pisahkan nilainya berdasarkan koma dan tampilkan tautan ke visual yang sesuai.
6. **Status:** tampilkan penanda kecil bila `status_naskah` bukan Final, agar pembaca mengetahui bahwa isi masih berupa draf.
7. **Tidak ada kotak:** Insight hanya dibuat pada sub-subbab yang memuat informasi penting. Bila suatu bagian tidak memiliki kotak, aplikasi tidak menampilkan kartu kosong dan tidak membuat teks Insight sendiri.

Tabel ini tidak memiliki kolom khusus untuk negara atau provinsi. Pemetaan kartu ke halaman negara, provinsi, minat, atau destinasi sebaiknya disimpan sebagai konfigurasi di aplikasi berdasarkan `kode_posisi`, `kode_visual_terkait`, dan `kode_butir`. Kartu umum untuk seluruh pasar dapat ditampilkan sebagai kartu umum dengan keterangan posisinya.

Setiap penambahan atau revisi Ringkasan dan Insight pada laporan disinkronkan ke tabel ini. Gunakan `kode_butir` untuk mengenali baris, bukan `baris_dokumen`, karena nomor baris berubah ketika naskah disunting. Pilihan kolom `bab` saat ini hanya Bab I, Bab II, dan Bab III; Bab IV–VI perlu ditambahkan ke pilihan tersebut ketika bab-bab itu selesai, dengan persetujuan Galih.

### 3.3 Skema kem_rekomendasi_ajudikasi_63_v2

Tabel `kem_rekomendasi_ajudikasi_63_v2` (`tblmTcsi1aJ8Yd3CVS8`) berisi **63 baris** (R01–R63) dan 17 kolom, sesuai visual V-64 pada Bab V subbab 5.5. Tabel lama `kem_rekomendasi_ajudikasi_v1` (`tblmIBKpNobbDk61Lzv`, 26 butir sintesis Kemenpar 22 Oktober 2026) tetap utuh dan tidak digunakan sebagai sumber matriks terbaru.

**Tabel 3.4 Hasil Ajudikasi**

| Status | Jumlah | Kode |
|---|---:|---|
| Diterima | 6 | R01, R24, R34, R49, R50, R58 |
| Diterima bersyarat | 39 | Seluruh kode selain yang tercantum pada tiga baris lainnya |
| Ditunda | 1 | R12, pembukaan pasar baru |
| Ditolak | 17 | R02, R06, R09, R10, R11, R22, R29, R30, R33, R35, R36, R37, R39, R42, R52, R54, R55 |

**Tabel 3.5 Kolom Ajudikasi 63 Butir**

| Kolom | Tipe | Keterangan |
|---|---|---|
| `rek_id` | Teks | Kode R01–R63; kolom utama |
| `urutan` | Angka | Urutan butir |
| `bagian` | Pilihan tunggal | A. Arah, Kerangka Strategi, dan Target Kinerja; B. Fokus Pasar dan Segmen; C. Produk, Destinasi, dan Minat Khusus; D. Merek dan Kampanye; E. Kanal Promosi dan Distribusi; F. Digital dan Data; G. Kebijakan Pendukung dan Anggaran |
| `rekomendasi` | Teks panjang | Isi rekomendasi yang dinilai |
| `menpar_apr_2025` | Centang | Berasal dari dokumen Menpar April 2025 |
| `markplus_sep_2025` | Centang | Berasal dari dokumen MarkPlus September 2025 |
| `dentsu_2026` | Centang | Berasal dari dokumen Dentsu 2026 |
| `pivot_jul_2026` | Centang | Berasal dari Strategi Pivot Juli 2026 |
| `penilaian_dan_alasan` | Teks panjang | Penilaian dan alasan lengkap, termasuk syarat bagi butir bersyarat |
| `opsi_status` | Pilihan tunggal | Diterima, Diterima bersyarat, Ditunda, atau Ditolak |
| `rujukan_bab_subbab` | Teks panjang | Bab dan subbab terkait pada Laporan Versi 2 |
| `asal_butir` | Pilihan tunggal | Lampiran 57 butir (57 baris) atau Tambahan V-64 (6 baris) |
| `no_asli_lampiran` | Teks | Nomor asli pada lampiran; kosong untuk 6 butir tambahan |
| `kode_visual` | Teks | V-64 |
| `posisi_laporan` | Teks | Bab V, subbab 5.5 Ajudikasi Materi dan Strategic Statement |
| `sumber_resmi` | Teks panjang | Nama sumber |
| `tautan_sumber` | Teks panjang | Tautan sumber |

Kolom `rujukan_bab_subbab` berisi satu atau beberapa rujukan dalam bentuk teks, dipisahkan titik koma. Contoh R01: "Bab I (1.3 Maksud dan Tujuan); Bab V (5.5 Ajudikasi Materi dan Strategic Statement)". Aplikasi dapat membaca nomor subbab dari teks tersebut untuk menampilkan butir ajudikasi pada bagian laporan yang terkait.

### 3.4 Analisis Tim dan Data Tambahan Segmen

Tabel `analisis_tim_peneliti_v1` (`tblWcynPfwViEoHvdxV`) berisi **103 baris**: 27 baris Bab II dan 76 baris Bab III. Seluruh baris masih berstatus `Draf` pada kolom status tabel, meskipun sebagian analisisnya telah ditinjau dan dikunci oleh Galih. Tabel ini menyimpan analisis tim yang menjadi bahan laporan. Untuk isi yang ditampilkan kepada pembaca, Laporan Versi 2 dan tabel Ringkasan & Insight menjadi acuan utama.

Kolom: `kode_analisis`, `bab`, `subbab`, `modul_kerja`, `elemen_pedoman`, `menu_aplikasi`, `topik_analisis`, `cakupan_entitas`, `hasil_analisis_insight`, `implikasi_atau_rekomendasi`, `status_analisis`, `penulis_peneliti`, `tanggal_diperbarui`, `tabel_data_rujukan`, `sumber_resmi`, `tautan_sumber`.

Aplikasi memfilter tabel ini dengan `bab`, `subbab`, `modul_kerja`, `menu_aplikasi`, atau `cakupan_entitas`. Isi analisis berada pada `hasil_analisis_insight`, dan rekomendasinya pada `implikasi_atau_rekomendasi`. Baris penting antara lain AN-B3-38 (konsolidasi 15 negara), AN-B3-39 (waktu promosi wisman), AN-B3-40 dan AN-B3-41 (konsolidasi dan waktu promosi wisnus), serta AN-B3-71 s.d. AN-B3-76 (Minat Khusus).

Tabel `data_tambahan_segmen_pasar_v1` (`tblLJLZwJSOE6oPSipI`) berisi **173 baris** data pendukung untuk 15 negara, wisatawan Nusantara, serta data lintas negara tentang buletin elektronik dan aplikasi minat khusus. Baris DT-MSG-01 s.d. DT-MSG-15 memuat platform pesan dan buletin elektronik per negara.

Kolom: `id_entri`, `negara`, `butir_11`, `topik`, `nilai_atau_temuan`, `tahun_data`, `status_sumber`, `sumber_resmi`, `tautan_sumber`, `catatan_metode`, `tanggal_catat`.

Aplikasi memfilter tabel ini dengan `negara`, `butir_11`, dan `topik`. Nilai `tahun_data` berupa teks bebas, sehingga label tahun dan label data pelengkap perlu ditentukan dari isi teks tersebut beserta `status_sumber` dan `catatan_metode`.

### 3.5 Daftar Seluruh Tabel Aktif

Daftar berikut dibaca langsung dari Teable pada 28 Desember 2026. Kolom **Akses** menyatakan aturan penggunaan oleh aplikasi, bukan pengaturan izin teknis di Teable. **Baca** berarti aplikasi hanya membaca. **Baca/tulis tim** berarti hanya anggota tim yang diberi izin dapat menyunting melalui panel sunting, dengan pencatatan perubahan. Tabel klasifikasi yang sudah dikunci tetap mengikuti keputusan yang berlaku.

#### Tabel tambahan setelah 23 Desember 2026

| Tabel | ID | Baris | Fungsi | Akses |
|---|---|---:|---|---|
| `laporan_ringkasan_insight_v2` | `tblz7bdmXGFzavMXbQn` | 53 | Kotak Ringkasan dan Insight beserta posisinya dalam Laporan Versi 2 | Baca; sinkronisasi tim |
| `kem_rekomendasi_ajudikasi_63_v2` | `tblmTcsi1aJ8Yd3CVS8` | 63 | Matriks ajudikasi final 63 rekomendasi (V-64) | Baca |
| `kompetitor_minat_alasan_v1` | `tbl7lvB4GNdNH8zp3cD` | 44 | Minat dan alasan wisatawan memilih negara pesaing | Baca |
| `kompetitor_pasar_utama_v1` | `tblB4e5Xj3v09cbHmZL` | 179 | Pasar asal utama wisatawan di negara pesaing | Baca |
| `data_tambahan_segmen_pasar_v1` | `tblLJLZwJSOE6oPSipI` | 173 | Data tambahan segmen pasar per negara dan wisnus | Baca |

#### 01. Referensi & Konfigurasi

| Tabel | ID | Baris | Fungsi | Akses |
|---|---|---:|---|---|
| `konfig_bobot_matriks_v1` | `tbl89bymn0gJV7MkEFQ` | 9 | Bobot matriks penilaian | Baca |
| `konfig_rumus_dashboard_v1` | `tblYQQCnywOS18uDtGS` | 14 | Rumus perhitungan dashboard | Baca |
| `peta_kata_kunci_kawasan` | `tbl9Rbo6v2qjaw2P2Fh` | 49 | Kata kunci pencarian per kawasan | Baca |
| `peta_nama_negara` | `tblMPAWjLc4mkWhZniP` | 338 | Padanan penulisan nama negara | Baca |
| `ref_bahasa_proksi_asal` | `tbljfdJDGHJqAENZUtF` | 36 | Bahasa dan data pengganti menurut asal wisatawan | Baca |
| `ref_destinasi` | `tblwzH5bdLwY9gj0O1w` | 50 | Daftar acuan destinasi | Baca |
| `ref_dtw_v1` | `tblvZ2sCKYTxXiWLzU7` | 1.363 | Inventaris acuan daya tarik wisata | Baca |
| `ref_minat_tema_v1` | `tblWTm8nCLMayWwYs1w` | 47 | Daftar acuan minat dan tema wisata | Baca |
| `ref_negara_v1` | `tblhRYzAIrYz78ZxIg4` | 52 | Daftar acuan negara | Baca |
| `ref_padanan_kawasan_v1` | `tblR160QTbM805tJaDQ` | 206 | Padanan nama kawasan | Baca |
| `ref_provinsi_v1` | `tbldMl633bjoGBK9Djo` | 39 | Daftar acuan provinsi | Baca |

#### 02. Pasar, Arus Wisatawan & Nilai Ekonomi

| Tabel | ID | Baris | Fungsi | Akses |
|---|---|---:|---|---|
| `kalender_event_ken_v1` | `tbl14He6lIYA0IzZMmL` | 235 | Kalender Karisma Event Nusantara 2025–2026 | Baca |
| `kem_bai_2025_negara` | `tblJX7pcGMhbrHi3ely` | 14 | Indeks kesadaran merek (BAI) 2025 per negara | Baca |
| `pasar_portofolio_v1` | `tbldAHJCeIqF7p94YXP` | 43 | Portofolio pasar: kunjungan, belanja, dan lama tinggal per negara | Baca |
| `publik_indikator_pasar_v1` | `tblJqvk9jie8tjgocvW` | 245 | Indikator publik negara dan provinsi | Baca |
| `stat_hotel_akomodasi_tpk` | `tbletYEoZPHKcD8O458` | 158.024 | Statistik hotel, akomodasi, dan tingkat penghunian kamar | Baca |
| `stat_kementerian_pemasaran` | `tblKVZiKK604NGhZ4ZA` | 15.781 | Statistik pemasaran Kementerian | Baca |
| `stat_pengeluaran_wisman` | `tbljQNxDztC6JaXOnzi` | 28.415 | Statistik pengeluaran wisatawan mancanegara | Baca |
| `stat_tsa` | `tbl8jPMe2aQHVTJ6m4t` | 8.763 | Neraca Satelit Pariwisata | Baca |
| `stat_wisman` | `tblWlD3kwnWSXAe0uFD` | 74.419 | Statistik kunjungan wisatawan mancanegara | Baca |
| `stat_wisnus_wisnas` | `tblGeEqMi0F93FKJ4iX` | 76.387 | Statistik wisatawan Nusantara dan wisatawan nasional | Baca |
| `udara_pintu_masuk_bandara` | `tbllJEfvoYvoMLyEQvB` | 112 | Pintu masuk dan bandara | Baca |

#### 03. Segmen, Preferensi, Minat & Profil Wisatawan

| Tabel | ID | Baris | Fungsi | Akses |
|---|---|---:|---|---|
| `gerbang_kebijakan_visa` | `tblEWZpIcCRwxjLOpgn` | 15 | Kebijakan visa per negara | Baca |
| `kementerian_minat_per_negara_v1` | `tblLLczfyPcXyp5Z4pc` | 71 | Data minat wisatawan per negara dari Kementerian | Baca |
| `kementerian_olahan_profil_pasar` | `tbldpt4xeOspSrfe0X4` | 766 | Olahan profil pasar dari data Kementerian | Baca |
| `klasifikasi_pasar_minat_v1` | `tblAnh44Lp6scJvimp0` | 76 | Klasifikasi pasar negara, provinsi, dan minat | Baca; terkunci |
| `minat_terpilih_negara_v1` | `tblNf0l6k5QBsk9nWet` | 95 | Minat terpilih per negara | Baca |
| `pencocokan_provinsi_destinasi_v1` | `tblJqdKWxJdibw8MJYy` | 0 | Pencocokan provinsi asal wisnus dengan destinasi | Baca/tulis tim |
| `platform_info_wisatawan_v1` | `tblJkJLjLcZofAkT58L` | 99 | Platform pencarian informasi wisatawan | Baca |
| `preferensi_14_pasar_catatan_v1` | `tblkAe4u5md2T0c6whS` | 13 | Catatan preferensi 14 pasar | Baca |
| `preferensi_14_pasar_rujukan_v1` | `tblnxEhMsik8YmIBi0b` | 48 | Rujukan preferensi 14 pasar | Baca |
| `preferensi_14_pasar_v1` | `tbl83byWqFH4rkFtD8Z` | 14 | Preferensi wisatawan 14 pasar | Baca |
| `preferensi_segmentasi_14_pasar_v1` | `tblaouCFRQoGOxe2T8T` | 14 | Segmentasi preferensi 14 pasar | Baca |
| `profil_wisatawan_negara_v1` | `tblMt6HLqtav8suB5wb` | 91 | Profil wisatawan per negara | Baca |
| `seg_demografi_wisman_v1` | `tbl2GhLIdFjnO9iTJ1n` | 4.107 | Demografi wisatawan mancanegara | Baca |
| `seg_minat_pes_v1` | `tbljhHGSdoLCkgqPFnw` | 1.514 | Minat wisatawan dari survei pengeluaran (PES) | Baca |
| `seg_profil_naratif_v1` | `tblZFJIH3fdp99sSvII` | 0 | Uraian profil segmen | Baca |
| `struktur_anggaran_wisatawan_v1` | `tbl0teDHnTbcJkIxAXy` | 192 | Struktur anggaran wisatawan | Baca |

#### 04. Tren Digital, Pencarian, Sentimen & Visibilitas AI

| Tabel | ID | Baris | Fungsi | Akses |
|---|---|---:|---|---|
| `ai_perjalanan_data_proyek_v1` | `tblLd5W8LIIPTVkQPM4` | 7 | Data proyek tentang penggunaan AI dalam perjalanan | Baca |
| `ai_perjalanan_per_asisten_v1` | `tblOLmWUWrp9b27yqXj` | 7 | Penggunaan AI dalam perjalanan per asisten | Baca |
| `ai_perjalanan_sumber_v1` | `tbllg9ckaX78kL5OGdL` | 18 | Sumber data penggunaan AI dalam perjalanan | Baca |
| `ai_perjalanan_umum_negara_v1` | `tbld57NaFMd8H5gooum` | 16 | Penggunaan AI dalam perjalanan per negara | Baca |
| `ai_visibility_observasi_v1` | `tblSLGmbAokSqgL7cOD` | 150 | Pengamatan kemunculan Indonesia dalam jawaban AI | Baca |
| `ai_visibility_ringkasan_platform_v1` | `tbllbenCsUvG367EuFo` | 5 | Ringkasan visibilitas AI per platform | Baca |
| `ai_visibility_sumber_v1` | `tblIdyvnp5dL3dEWrHl` | 2.488 | Sumber yang dirujuk jawaban AI | Baca |
| `ai_visibility_top_domain_v1` | `tblP6Tlwks5gkeWJSZX` | 390 | Domain teratas dalam jawaban AI | Baca |
| `gastronomi_elemen_mention_v1` | `tblAOn1nqsRJ162OwTS` | 152 | Penyebutan unsur kuliner dalam ulasan | Baca |
| `gastronomi_ringkasan_segmen_v1` | `tbl02sYddg2thWen8oh` | 27 | Ringkasan segmen kuliner | Baca |
| `gastronomi_sentimen_aspek_v1` | `tblh3LeOpk7Rmsfhkef` | 162 | Sentimen kuliner per aspek | Baca |
| `gastronomi_sentimen_restoran_v1` | `tblVnryIigqE4QZKlyM` | 175 | Sentimen ulasan restoran | Baca |
| `gastronomi_ulasan_anonim_v1` | `tblCSufDYEtL6WscapM` | 5.218 | Ulasan kuliner anonim | Baca |
| `google_trends_apac_destinasi_v1` | `tbl91Ln7MTeo9QMZRjN` | 98 | Google Trends destinasi di Asia Pasifik | Baca |
| `google_trends_apac_dtw_v1` | `tblTdccMGAQgi8myvpC` | 182 | Google Trends daya tarik wisata di Asia Pasifik | Baca |
| `semrush_minat_liburan_organik_v1` | `tbllMK3n37bzUjYl1sX` | 127 | Pencarian organik minat liburan (Semrush) | Baca |
| `semrush_minat_liburan_volume_v1` | `tbliBZJqhNSoivACaSP` | 137 | Volume pencarian minat liburan (Semrush) | Baca |
| `semrush_niat_transaksi_v1` | `tblMZkaYLHB0zFIZuld` | 554 | Pencarian dengan niat transaksi (Semrush) | Baca |
| `semrush_ota_brand_demand_v1` | `tblCnGSRoxCMRbCv4hm` | 159 | Permintaan merek agen perjalanan daring (Semrush) | Baca |
| `semrush_ota_serp_v1` | `tblWSzzO6vOWgFIWbjn` | 310 | Hasil mesin pencari agen perjalanan daring (Semrush) | Baca |
| `semrush_penemuan_organik_v1` | `tblsvfw6Ps2llVnTILP` | 274 | Penemuan informasi melalui pencarian organik (Semrush) | Baca |
| `semrush_pertanyaan_wisatawan_v1` | `tblZ7cqUwLCGZ1j3DY0` | 104 | Pertanyaan wisatawan di mesin pencari (Semrush) | Baca |
| `semrush_tema_kemenpar_organik_v1` | `tbloDNKwQgB1hzSQPFe` | 290 | Pencarian organik tema Kemenpar (Semrush) | Baca |
| `semrush_tema_kemenpar_volume_v1` | `tbly1tRthERzaU1dEYb` | 355 | Volume pencarian tema Kemenpar (Semrush) | Baca |
| `semrush_volume_entitas_v1` | `tbllwdnCkdAicBapEdn` | 648 | Volume pencarian destinasi dan daya tarik (Semrush) | Baca |
| `ta_ulasan_negara_destinasi_lengkap_v1` | `tblp28Z0ZZnfzCAXptk` | 403 | Ulasan Tripadvisor lengkap per negara dan destinasi | Baca |
| `ta_ulasan_negara_destinasi_v1` | `tblBW66GonuCZFJ2IrG` | 195 | Ulasan Tripadvisor per negara dan destinasi | Baca |
| `ulx_agregat_elemen` | `tbl3mMllXgiJq7NGDTh` | 4.072 | Agregat ulasan per unsur | Baca |
| `ulx_agregat_tema_sentimen` | `tblOKDl9aYVKl5UtyTb` | 2.757 | Agregat tema dan sentimen ulasan | Baca |
| `x_intent_rekomendasi_v1` | `tblLaMQPq9oDi5pZHJM` | 179 | Niat dan rekomendasi perjalanan di X | Baca |
| `x_viral_keluhan_v1` | `tblgeowER5EeV09tRJc` | 352 | Keluhan wisatawan yang menyebar di X | Baca |

#### 05. Destinasi, DTW, Kesiapan 4A & Akses

| Tabel | ID | Baris | Fungsi | Akses |
|---|---|---:|---|---|
| `analisis_sta_pasar_dtw` | `tblFhirCtMkxM8YKlOf` | 335 | Analisis pasar dan daya tarik wisata | Baca |
| `anc_raw_jdih` | `tblueex7lRfEkqv4RQC` | 177 | Data awal regulasi dari jaringan dokumentasi hukum | Baca |
| `anc_tatakelola_v5` | `tblWsJgRAcTa0gfurDa` | 93 | Tata kelola layanan pendukung destinasi | Baca |
| `ancillary_komitmen_pemda` | `tblTrDApRBpbKzJIjfu` | 2.697 | Komitmen pemerintah daerah untuk layanan pendukung | Baca |
| `ancillary_nilai` | `tblpl3zNAEKUxoldtZv` | 2.321 | Nilai layanan pendukung destinasi | Baca |
| `destinasi_indikator_4a` | `tblP8KN7lipF4Yl92jy` | 9.301 | Indikator 4A destinasi | Baca |
| `destinasi_profil_target` | `tbli8McjZ3dDGTln3eb` | 520 | Profil sasaran destinasi | Baca |
| `destinasi_tempat_rating` | `tbloVrgaDp9d4l04dzf` | 5.295 | Tempat dan penilaian di destinasi | Baca |
| `dtw_akses_gerbang_v1` | `tblvuCP8CeLZ2pcQH11` | 1.363 | Akses daya tarik wisata dari pintu masuk | Baca |
| `dtw_minat_v1` | `tblsotcxooIuZmdG0T4` | 2.329 | Keterkaitan daya tarik wisata dan minat | Baca |
| `dtw_sentimen_ringkasan_v1` | `tblzHhPq90K5nz0z1CW` | 630 | Ringkasan sentimen daya tarik wisata | Baca |
| `dtw_ulasan_aspek_v1` | `tblIp4rFognUUsS9FCL` | 7.541 | Ulasan daya tarik wisata per aspek | Baca |
| `gastronomi_restoran_v1` | `tblI3YTnm7eL9PyRapT` | 180 | Daftar restoran | Baca |
| `gerbang_jadwal_rute_terdaftar` | `tbl8OO2sz9YipQCSPZy` | 1.285 | Jadwal rute terdaftar di pintu masuk | Baca |
| `gerbang_kapasitas_realisasi` | `tbly2w9uZdXjuHWNvoy` | 2.827 | Kapasitas dan realisasi pintu masuk | Baca |
| `gerbang_master_spesifikasi` | `tbl5ja1NcMITKT2Y8vF` | 746 | Data induk spesifikasi pintu masuk | Baca |
| `gerbang_waktu_tempuh_dtw` | `tblPtZtf8uhZSZoutcw` | 126 | Waktu tempuh dari pintu masuk ke daya tarik wisata | Baca |
| `klasifikasi_kesiapan_destinasi_v1` | `tblRn5rOl3RTXYs9jBz` | 18 | Klasifikasi kesiapan destinasi | Baca; terkunci |
| `klasifikasi_popularitas_dtw_v1` | `tblmaVAXWOHERguu0AZ` | 36 | Klasifikasi popularitas daya tarik wisata | Baca; terkunci |
| `penilaian_4a_kawasan` | `tblg693ui91k6glbzXU` | 13 | Penilaian 4A kawasan | Baca |
| `ref_daya_tarik_minat_destinasi_v1` | `tblF6VFs5bMEQupBTaT` | 210 | Acuan daya tarik dan minat per destinasi | Baca |
| `ref_rpjmd_tautan` | `tblvdllHeW2UPsiu8FE` | 81 | Tautan dokumen RPJMD | Baca |
| `skor_kesiapan_4a_v1` | `tbl8dTfAnyC9SqZpt3x` | 624 | Skor kesiapan 4A | Baca |
| `stat_odtw` | `tblmbNPH4NOfAVxDhmd` | 36.630 | Statistik objek dan daya tarik wisata | Baca |
| `udara_jadwal_langsung_intl` | `tblJdt569sK6bCbWk2m` | 261 | Jadwal penerbangan langsung internasional | Baca |
| `udara_kursi_negara` | `tblpnLYLp3lRoSkvs5k` | 167 | Kapasitas kursi penerbangan per negara | Baca |
| `udara_peringkat_negara_sta` | `tblncPmhwV7YTg5NlCw` | 30 | Peringkat konektivitas udara per negara | Baca |
| `udara_rute_ln_terpetakan_pasar` | `tblc3ks5CbfzAXH3n9g` | 394 | Pemetaan rute luar negeri ke pasar | Baca |

#### 06. Strategi, Funnel, Kampanye, Taktik & KPI

| Tabel | ID | Baris | Fungsi | Akses |
|---|---|---:|---|---|
| `analisis_tim_peneliti_v1` | `tblWcynPfwViEoHvdxV` | 103 | Analisis, insight, dan rekomendasi tim peneliti Bab II dan Bab III | Baca/tulis tim |
| `catatan_keputusan_strategi_v1` | `tblnAUUM2gQn9rK5dhU` | 0 | Catatan keputusan strategi tim | Baca/tulis tim |
| `interpretasi_halaman_v1` | `tblKSS9ecT4cRvikiRQ` | 0 | Interpretasi tim untuk setiap halaman aplikasi | Baca/tulis tim |
| `kanal_promosi_distribusi_v1` | `tbl6zTxmR1KECETb8FH` | 0 | Pengelompokan saluran promosi dan distribusi | Baca/tulis tim |
| `kem_arsitektur_kampanye_v1` | `tblFLMYyqBnWfAU6cw1` | 26 | Arsitektur kampanye Kementerian | Baca |
| `kem_fokus_pasar_evolusi_v1` | `tblnm60tTOYez67TQOQ` | 69 | Perubahan fokus pasar antar dokumen Kementerian | Baca |
| `kem_kerangka_strategi_v1` | `tblB7CHsVTjL0puLoIn` | 101 | Kerangka strategi Kementerian | Baca |
| `kem_matriks_strategi_asdep_v1` | `tblLhKU1GtOSl84qbhl` | 34 | Matriks strategi asisten deputi | Baca |
| `kem_rekomendasi_ajudikasi_v1` | `tblmIBKpNobbDk61Lzv` | 26 | Ajudikasi lama, 26 butir sintesis 22 Oktober 2026 | Baca |
| `keputusan_funnel_pasar_v1` | `tblznBVa4akxUi6aPCq` | 15 | Keputusan tahap corong pemasaran per pasar | Baca/tulis tim |
| `ref_kpi_v1` | `tblPD3X5WnvESqYXMZU` | 13 | Daftar acuan indikator kinerja | Baca |
| `status_elemen_pedoman_v1` | `tblhgzuab5CvLGZw0DM` | 115 | Status 115 elemen Pedoman | Baca/tulis tim |
| `strategi_taktik_pemasaran_v1` | `tblCdAAX3ogEGrjQq9z` | 0 | Strategi dan taktik pemasaran | Baca |
| `usulan_strategi_negara_v1` | `tbljSQ2PoGCBr17EqyA` | 15 | Opsi strategi per negara | Baca/tulis tim |
| `usulan_strategi_nusantara_v1` | `tbljP6r7jCXwtQdlgXr` | 1 | Opsi strategi pasar Nusantara | Baca/tulis tim |

#### 07. Kerangka Platform Analitik (Master, Fakta & Relasi)

| Tabel | ID | Baris | Fungsi | Akses |
|---|---|---:|---|---|
| `F01 strategi_negara` | `tbloQ1Sfr1KI8gtu52E` | 0 | Fakta: strategi negara | Baca |
| `F02 kinerja_pasar` | `tblVM4ftMQcuRbjHCTD` | 0 | Fakta: kinerja pasar | Baca |
| `F03 kunjungan_bulanan` | `tblQojRuHDFiplpwZTu` | 0 | Fakta: kunjungan bulanan | Baca |
| `F04 profil_pasar` | `tblT3G1Jrt9Zy4VFBRt` | 0 | Fakta: profil pasar | Baca |
| `F05 demografi_wisman` | `tbl4fZB42OFGPGPgH8q` | 0 | Fakta: demografi wisman | Baca |
| `F06 minat_aktivitas` | `tbl06RFNAfwki1VnsRh` | 0 | Fakta: minat aktivitas | Baca |
| `F07 pola_waktu` | `tbl9SY6dF2bb3EBNob8` | 0 | Fakta: pola waktu | Baca |
| `F08 musiman_wisnus_wisman` | `tblMxsmN5ifjgrJlbS4` | 0 | Fakta: musiman wisnus wisman | Baca |
| `F09 preferensi_destinasi` | `tblLMO3rhRAZqNx3Brl` | 0 | Fakta: preferensi destinasi | Baca |
| `F10 pencarian` | `tbl7gXVJUO5kRWWpviT` | 0 | Fakta: pencarian | Baca |
| `F11 benchmark_kompetitor` | `tbl13Bsfkwn29p3X5OY` | 0 | Fakta: benchmark kompetitor | Baca |
| `F12 ulasan_negara_destinasi` | `tblTra5TbLhwd0vpMsP` | 0 | Fakta: ulasan negara destinasi | Baca |
| `F13 persepsi_destinasi` | `tblybB4af9nO02SjZ6g` | 0 | Fakta: persepsi destinasi | Baca |
| `F14 arus_pintu_masuk` | `tbl7LZXy8saaBGelwAy` | 0 | Fakta: arus pintu masuk | Baca |
| `F15 arus_wisnus_asal_tujuan` | `tblRZ8yO96ubC3JYar8` | 0 | Fakta: arus wisnus asal tujuan | Baca |
| `F16 intensitas_wilayah` | `tblPVVpOmfURl5iUsX0` | 0 | Fakta: intensitas wilayah | Baca |
| `F17 titik_peta` | `tblzcK4AXqOBlNsQsSv` | 0 | Fakta: titik peta | Baca |
| `F18 dampak_kunjungan` | `tblGzirLO4ZPqyAScWw` | 0 | Fakta: dampak kunjungan | Baca |
| `F19 kanal_negara` | `tblJ8DSeB9bpuk5j6Qc` | 0 | Fakta: kanal negara | Baca |
| `F20 bahan_pesan_negara` | `tbl04AiNpO0Yc2vs9pY` | 0 | Fakta: bahan pesan negara | Baca |
| `F21 pesan_kunci_negara` | `tblRJ5VHdvOJZ918snO` | 0 | Fakta: pesan kunci negara | Baca |
| `F22 funnel_negara` | `tblKcm3hIadsglyeT9N` | 0 | Fakta: funnel negara | Baca |
| `F23 nilai_kpi` | `tblDcEjExcLkNfOBYvF` | 0 | Fakta: nilai kpi | Baca |
| `F24 visibilitas_ai` | `tblVlaAF6uJ4u0MvuRQ` | 0 | Fakta: visibilitas ai | Baca |
| `F25 konektivitas_negara` | `tbl4T5mBqSuk7bQaIjc` | 0 | Fakta: konektivitas negara | Baca |
| `M01 sumber_dokumen` | `tbl4vWxiS7tfI9PFT09` | 104 | Data induk: sumber dokumen | Baca |
| `M02 rujukan_tabel_tff` | `tblI5zyesWfFEwo7w3u` | 73 | Data induk: rujukan tabel tff | Baca |
| `M03 negara` | `tblG9sReb0DPAxo8lCr` | 15 | Data induk: negara | Baca |
| `M04 destinasi` | `tblHEwNZmG0kV28Gp4n` | 8 | Data induk: destinasi | Baca |
| `M05 kelompok_label` | `tblfZjW5XDlqAp9XgJR` | 1 | Data induk: kelompok label | Baca |
| `M06 program` | `tbl5XuNPSQXVmFPPmxv` | 0 | Data induk: program | Baca |
| `M07 kampanye` | `tbldPkFnNPyvLlf1lh9` | 0 | Data induk: kampanye | Baca |
| `M08 tema_komunikasi` | `tblqcLs9aZf7dmhkZuf` | 0 | Data induk: tema komunikasi | Baca |
| `M09 tahap_funnel` | `tblEgLLcpAz5hzfYOap` | 0 | Data induk: tahap funnel | Baca |
| `M10 mitra` | `tblV8mySbpZU10Mme4v` | 0 | Data induk: mitra | Baca |
| `M11 kanal` | `tblw9sLe2BNpShjHH2g` | 0 | Data induk: kanal | Baca |
| `M12 definisi_kpi` | `tblmn8iNN6agpjozPNe` | 0 | Data induk: definisi kpi | Baca |
| `P01 padanan_nama_negara` | `tblScCq4nwIhgR5Et5J` | 0 | Padanan: padanan nama negara | Baca |
| `P02 padanan_nama_destinasi` | `tbljZmUH7Ls7g9ve1ga` | 0 | Padanan: padanan nama destinasi | Baca |
| `P03 padanan_tahap_funnel` | `tblrvptVC0aaSUd8J71` | 0 | Padanan: padanan tahap funnel | Baca |
| `R01 kampanye_negara` | `tblQ1KO8TMZOpOFlIT5` | 0 | Relasi: kampanye negara | Baca |
| `R02 kampanye_destinasi` | `tbljBNgsEd99sLALovw` | 0 | Relasi: kampanye destinasi | Baca |
| `R03 kampanye_kanal` | `tbls1gydWlqYUamIb4o` | 0 | Relasi: kampanye kanal | Baca |
| `R04 kampanye_mitra` | `tblUBGB8YPJEgXrJgB0` | 0 | Relasi: kampanye mitra | Baca |
| `R05 kampanye_tema` | `tbldR9eMupY4qvivK7g` | 0 | Relasi: kampanye tema | Baca |
| `R06 program_negara` | `tblLR7d5YCOqV9zSqiT` | 0 | Relasi: program negara | Baca |
| `R07 mitra_negara` | `tblHGfJqLJx66MTk7Se` | 0 | Relasi: mitra negara | Baca |

#### 08. Pesaing & Pembanding Internasional

| Tabel | ID | Baris | Fungsi | Akses |
|---|---|---:|---|---|
| `semrush_benchmark_nto_v1` | `tblyV51Jn2LC46gZTgh` | 50 | Perbandingan pencarian organisasi pariwisata nasional (Semrush) | Baca |
| `stat_internasional_un_tourism_wttc` | `tblFXzzY5M5hQPsWdhw` | 2.345 | Statistik internasional UN Tourism dan WTTC | Baca |
| `stat_wisman_kompetitor_asean` | `tbl0OaU1OkZHiG1nFp4` | 7.257 | Statistik wisatawan negara pesaing ASEAN | Baca |
| `x_benchmark_nto_profil_v1` | `tbl4KeKH9CkzlMmWKfv` | 7 | Profil X organisasi pariwisata nasional | Baca |
| `x_benchmark_nto_unggahan_v1` | `tbljulGE3ibimg7lxNW` | 148 | Unggahan X organisasi pariwisata nasional | Baca |

#### 09. Sumber Data, Katalog & Metodologi

| Tabel | ID | Baris | Fungsi | Akses |
|---|---|---:|---|---|
| `dokumen_strategis_evaluasi_v1` | `tblfvhxfctbQV7QLuXF` | 32 | Dokumen strategis dan evaluasi | Baca/tulis tim |
| `katalog_dataset` | `tblgyHCMS3DPJnvxj1k` | 2.047 | Katalog kumpulan data | Baca |
| `katalog_dokumen` | `tblnQJMvKv4wKKnUeCn` | 111 | Katalog dokumen sumber | Baca |
| `ref_sumber_data_tim` | `tbld7Eh74rv0pdfZICD` | 29 | Acuan sumber data tim | Baca |
| `sumber_publik_kemenpar_v1` | `tblt2ZzMYb0snv5Or45` | 57 | Sumber publik Kemenpar | Baca |

#### 10. Administrasi, Log & Arsip (termasuk Kandidat Hapus)

| Tabel | ID | Baris | Fungsi | Akses |
|---|---|---:|---|---|
| `crawl_log_run` | `tblql7pTNHCA5vDovxb` | 129 | Log pengambilan data internet | Baca |
| `log_perubahan_data_v1` | `tblXTVwhny9vhFnnZp0` | 35 | Log perubahan data | Baca; tambah log |
| `Users` | `tblZvZxL8okDQgWgIdG` | 6 | Pengguna | Terbatas administrator |
| `Users_Editor_Analisis` | `tblhAeCOxcLsumQQ0MU` | 2 | Pengguna editor analisis | Terbatas administrator |

### 3.6 Kolom Kunci Tabel Fakta Utama

**Tabel 3.6 Kolom Kunci Tabel Fakta**

| Tabel | ID | Kolom Kunci |
|---|---|---|
| `stat_wisman` | `tblWlD3kwnWSXAe0uFD` | `periode`, `topik`, `variabel`, `kategori`, `wilayah`, `negara_id`, `nilai`, `satuan`, `doc_id`, `halaman` |
| `stat_pengeluaran_wisman` | `tbljQNxDztC6JaXOnzi` | `periode`, `topik`, `variabel`, `kategori`, `negara_id`, `nilai`, `satuan`, `doc_id`, `halaman` |
| `stat_wisnus_wisnas` | `tblGeEqMi0F93FKJ4iX` | `periode`, `topik`, `variabel`, `kategori`, `wilayah`, `provinsi_id`, `nilai`, `satuan`, `doc_id` |
| `stat_hotel_akomodasi_tpk` | `tbletYEoZPHKcD8O458` | `periode`, `variabel`, `wilayah`, `provinsi_id`, `nilai`, `satuan`, `doc_id` |
| `pasar_portofolio_v1` | `tbldAHJCeIqF7p94YXP` | `negara`, `kelompok`, `kunjungan_2025`, `nilai_pasar_2024_usd_juta`, `nilai_pasar_2025_usd_juta`, `pangsa_nilai_pasar_pct` |
| `ref_negara_v1` | `tblhRYzAIrYz78ZxIg4` | `negara_id`, `nama_negara_id`, `nama_negara_en`, `alias_nama` |
| `ref_provinsi_v1` | `tbldMl633bjoGBK9Djo` | `provinsi_id`, `kode_bps`, `nama_provinsi_baku`, `pulau_region` |
| `klasifikasi_pasar_minat_v1` | `tblAnh44Lp6scJvimp0` | `nama_entitas`, `jenis_klasifikasi`, `segmen_pasar`, `status_klasifikasi`, `alasan_tim` |
| `seg_minat_pes_v1` | `tbljhHGSdoLCkgqPFnw` | `negara_id`, `tahun`, `kategori_baku`, `minat_id`, `persen`, `doc_id` |
| `minat_terpilih_negara_v1` | `tblNf0l6k5QBsk9nWet` | `negara_id`, `nama_negara`, `minat_id`, `peran_minat`, `urutan` |
| `profil_wisatawan_negara_v1` | `tblMt6HLqtav8suB5wb` | `negara`, `dimensi`, `ringkasan`, `tahun_data`, `judul_sumber`, `url_sumber` |
| `keputusan_funnel_pasar_v1` | `tblznBVa4akxUi6aPCq` | `negara_id`, `nama_negara`, `tahap_funnel_utama_usulan`, `status_keputusan` |
| `ai_visibility_observasi_v1` | `tblSLGmbAokSqgL7cOD` | `platform`, `bahasa`, `tema`, `indonesia_mentioned`, `peringkat_indonesia`, `sentiment` |
| `ref_destinasi` | `tblwzH5bdLwY9gj0O1w` | `destinasi_id`, `nama`, `nama_alias`, `kelompok`, `provinsi_proksi_utama` |
| `ref_dtw_v1` | `tblvZ2sCKYTxXiWLzU7` | `dtw_id`, `nama_dtw_baku`, `provinsi`, `destinasi_id`, `jenis_dtw`, `lat`, `lng`, `sumber_koordinat` |
| `klasifikasi_kesiapan_destinasi_v1` | `tblRn5rOl3RTXYs9jBz` | `nama_destinasi`, `kelompok_destinasi`, `level_kesiapan_existing`, `penetapan_tim` |
| `klasifikasi_popularitas_dtw_v1` | `tblmaVAXWOHERguu0AZ` | `nama_dtw`, `destinasi`, `segmen_pasar`, `kelas_popularitas` |
| `kem_arsitektur_kampanye_v1` | `tblFLMYyqBnWfAU6cw1` | `kampanye_id`, `tingkat`, `nama`, `induk_id`, `sasaran`, `status_versi`, `rek_id` |
| `kompetitor_pasar_utama_v1` | `tblB4e5Xj3v09cbHmZL` | `negara_kompetitor`, `negara_asal`, `tahun_data`, `jumlah_kunjungan`, `pangsa_persen` |
| `kompetitor_minat_alasan_v1` | `tbl7lvB4GNdNH8zp3cD` | `negara_kompetitor`, `alasan_atau_minat`, `angka_dan_temuan`, `tahun_survei` |
| `katalog_dokumen` | `tblnQJMvKv4wKKnUeCn` | `doc_id`, `judul`, `instansi`, `tahun_terbit`, `url` |
| `log_perubahan_data_v1` | `tblXTVwhny9vhFnnZp0` | `kode_log`, `waktu_ubah`, `tabel_sasaran`, `kode_baris`, `nama_kolom`, `nilai_lama`, `nilai_baru` |

Tabel statistik menyimpan banyak variabel, periode, dan wilayah dalam bentuk baris. Sebelum menjumlahkan nilai, saring berdasarkan `topik`, `variabel`, `periode`, `satuan`, dan dokumen sumber agar angka nasional tidak dijumlahkan bersama angka wilayah atau angka dari publikasi yang berbeda.

### 3.7 Aturan Keamanan Data

1. Base cadangan `bselnkmeUKyrFBKjHgT` tidak boleh disentuh, baik untuk dibaca sebagai sumber aplikasi maupun untuk diubah.
2. Tabel fakta terverifikasi tidak boleh dihapus atau ditimpa. Perubahan skema, penghapusan, atau penimpaan data hanya dilakukan setelah Galih memberi izin eksplisit.
3. Trash Teable tidak boleh dikosongkan, dan isinya tidak dipulihkan atau dihapus tanpa izin Galih.
4. Dua baris anomali pada `ref_dtw_v1` (`tblvZ2sCKYTxXiWLzU7`), yaitu **DTW-011** (Parkir mobil Tamansari) dan **DTW-598** (Hamzah Batik Malioboro), dikeluarkan dari agregasi dan hitungan inventaris, termasuk ketika menghitung data turunan yang merujuk kedua kode tersebut. Kedua baris tetap disimpan di tabel.
5. Setiap angka, tabel, grafik, dan kartu menampilkan `sumber_resmi` dan `tautan_sumber`. Hanya 16 tabel yang memiliki kedua kolom tersebut. Untuk tabel statistik lama, sumber ditelusuri melalui `doc_id` ke `katalog_dokumen` (`tblnQJMvKv4wKKnUeCn`), yang memuat `judul`, `instansi`, `tahun_terbit`, dan `url`; hubungan ini sudah diperiksa pada `stat_wisman`. Katalog lain adalah `katalog_dataset`, `ref_sumber_data_tim`, dan `M01 sumber_dokumen`. Bila tautan tidak tersedia, tampilkan nama sumber dan keterangan bahwa tautan belum ada; jangan membuat tautan sendiri.
6. Penyuntingan oleh tim dilakukan di Panel Sunting Tim Peneliti dan hanya untuk pengguna yang diberi izin. Setiap perubahan dicatat pada `log_perubahan_data_v1` (`tblXTVwhny9vhFnnZp0`). Agar seluruh isi laporan dapat disunting sesuai arahan Galih tanpa menimpa fakta terverifikasi, koreksi atas data fakta, gambar, Ringkasan, dan Insight sebaiknya disimpan sebagai catatan perubahan atau salinan suntingan yang ditinjau sebelum disinkronkan ke laporan.
7. Tabel pengguna (`Users` dan `Users_Editor_Analisis`) tidak ditampilkan kepada pembaca umum.
8. Token, kunci API, dan kata sandi tidak disimpan dalam repositori atau dokumen. Akses Teable memakai koneksi resmi platform pengembang.
9. Folder Google Drive hanya dibaca. Pengambilan data baru dari internet (*crawling*) hanya dilakukan setelah Galih menyetujuinya.
10. Sejak 16 Desember 2026, data dan dokumen proyek tidak lagi diklasifikasikan sebagai rahasia klien; Galih mengatur sendiri hak akses dalam aplikasi. Keterbukaan ini bukan izin untuk menerbitkan atau mengirim data ke pihak luar.

## 4. Arsitektur Halaman & Fitur Target Aplikasi

Aplikasi menyediakan tujuh kelompok halaman berikut. Keenam belas menu aplikasi utama yang sudah ada dapat dipertahankan atau disusun ulang, selama seluruh isi Laporan Versi 2 tetap dapat ditemukan. Untuk paritas penuh, setiap bab dan subbab Laporan Versi 2, termasuk Bab I, Bab II, dan nanti Bab IV–VI, perlu dapat dibuka beserta data, visual, dan penjelasannya.

**Tabel 4.1 Daftar Halaman**

| Halaman | Acuan Laporan | Data Utama |
|---|---|---|
| Beranda / Ringkasan Strategis | Bab I, Bab II, Bab V | `laporan_ringkasan_insight_v2`, `stat_wisman`, `stat_wisnus_wisnas` |
| Pasar Mancanegara | 2.3.1, 3.1.1–3.1.2, 3.3, 3.4 | `klasifikasi_pasar_minat_v1`, `pasar_portofolio_v1`, `data_tambahan_segmen_pasar_v1`, `analisis_tim_peneliti_v1` |
| Pasar Nusantara | 2.3.2, 3.1.1, 3.3 | `klasifikasi_pasar_minat_v1`, `stat_wisnus_wisnas`, `publik_indikator_pasar_v1` |
| Minat Khusus | 3.1.3.3 | `analisis_tim_peneliti_v1` (AN-B3-71 s.d. AN-B3-76), V-38f, V-38g, V-38h |
| Destinasi & Daya Tarik | 2.2.7, 2.4, 3.2 | `ref_destinasi`, `ref_dtw_v1`, `klasifikasi_kesiapan_destinasi_v1`, `klasifikasi_popularitas_dtw_v1` |
| Ajudikasi & Kampanye | 3.3.3.3, 5.5 | `kem_rekomendasi_ajudikasi_63_v2`, `kem_arsitektur_kampanye_v1` |
| Ringkasan & Insight | Seluruh bab | `laporan_ringkasan_insight_v2` |

### 4.1 Beranda / Ringkasan Strategis

Beranda menampilkan tujuan strategi 2025–2027 dan arahan transisi menuju 2027–2029. Arahan transisi terdapat pada Bab I (tujuan dan ruang lingkup), Bab III (arah bertahap 2027 menuju 2029), Bab IV (evaluasi dan pemutakhiran siklus), serta Bab VI (transisi menuju strategi 2027–2029). Untuk bab yang belum ditulis, tampilkan keterangan bahwa naskah belum tersedia.

Beranda juga memuat indikator kinerja utama dengan baseline 2024, yaitu **13.886.678** kunjungan wisatawan mancanegara menurut BPS revisi 2024, serta satu kartu **Ringkasan** untuk setiap bab dari `laporan_ringkasan_insight_v2`. Setiap kartu membuka bab atau halaman terkait.

### 4.2 Pasar Mancanegara: 15 Negara Fokus

Pengguna memilih satu dari 15 negara asal wisatawan mancanegara dan dapat membandingkan beberapa negara.

1. **Tujuh Pasar Utama**, dengan pangsa nilai belanja ≥ 5%: Malaysia, Singapura, Australia, Tiongkok, India, Korea Selatan, dan Amerika Serikat.
2. **Delapan Pasar Potensial**, dengan pangsa nilai belanja < 5%: Jepang, Inggris, Jerman, Belanda, Prancis, Arab Saudi, Uni Emirat Arab, dan Rusia. Promosi di Rusia ditujukan khusus kepada wisatawan **liburan murni**, terpisah dari wisatawan yang tinggal lama atau menanamkan modal.

Klasifikasi ini memakai data 2025 sebagai data pelengkap. Penyebut pangsa belanja adalah **US$15.890,20 juta**, yaitu jumlah nilai ekonomi pasar yang dihitung dalam matriks. Nilai tersebut berbeda dari total nasional US$19.495,96 juta (15.386.646 kunjungan × rata-rata pengeluaran nasional US$1.267,07). Kelima belas negara menyumbang 80,30%: 57,13% dari Pasar Utama dan 23,17% dari Pasar Potensial. Aplikasi menampilkan definisi penyebut bersama persentase tersebut.

Setiap halaman negara memuat:

1. Profil wisatawan: kunjungan, lama tinggal, pengeluaran, demografi, minat, dan preferensi, termasuk 11 informasi kunci segmen pasar yang telah ditetapkan tim.
2. Saluran promosi dan saluran distribusi, termasuk platform pesan, waktu tunggu pemesanan, dan opsi waktu promosi.
3. Pesan pemasaran untuk negara tersebut.
4. Corong pemasaran (*funnel*) yang terpisah untuk setiap negara. Menurut Bab III subbab 3.3.2, Malaysia, Singapura, Australia, dan India berada pada Konversi dan Advokasi; Jepang, Arab Saudi, dan Uni Emirat Arab pada Pertimbangan dan Konversi; Jerman dan Prancis dipisahkan antara segmen petualang (Pertimbangan dan Konversi) dan non-petualang (Inspirasi dan Pertimbangan); Tiongkok, Korea Selatan, Inggris, Belanda, Amerika Serikat, dan Rusia pada Inspirasi dan Pertimbangan.
5. Kehadiran Indonesia dalam jawaban mesin pencari dan asisten berbasis kecerdasan buatan (AI), dari tabel dengan awalan `ai_visibility` dan `ai_perjalanan`.
6. Pencocokan produk dan destinasi: produk utama, destinasi utama, dan destinasi lanjutan sesuai subbab 3.3.1.
7. Kartu **Insight** yang relevan, misalnya B3-I04 (3.1.2), B3-I13 (3.3.1.6), dan B3-I22 (3.4), ditambah analisis negara dari `analisis_tim_peneliti_v1`.

Tabel `keputusan_funnel_pasar_v1` menyimpan keputusan funnel awal dan masih mencatat Rusia sebagai belum ditetapkan; tampilan mengikuti Laporan Versi 2. Data pencarian penerbangan Amadeus dan *Intention Index* (volume pencarian) ditampilkan terpisah karena sumber dan satuannya berbeda. Pembukaan pasar baru (R12) berstatus Ditunda.

### 4.3 Pasar Nusantara: 38 Provinsi

Halaman ini menampilkan peta 38 provinsi dan rincian setiap provinsi asal wisatawan Nusantara.

1. **Lima Pasar Utama di Jawa:** Jawa Barat, Jawa Timur, Jawa Tengah, DKI Jakarta, dan Banten.
2. **Sepuluh provinsi penopang:** Aceh, Bali, DI Yogyakarta, Kalimantan Selatan, Lampung, Riau, Sulawesi Selatan, Sumatera Barat, Sumatera Selatan, dan Sumatera Utara.
3. **Dua puluh tiga provinsi berkembang:** provinsi lainnya.

Pembagian penopang dan berkembang tersedia pada kolom `kelompok_koridor` data V-23. Tabel `klasifikasi_pasar_minat_v1` hanya membedakan 5 provinsi Utama dan 33 provinsi Potensial.

Minat wisnus terdiri atas **empat Minat Utama** (Perkotaan, Pegunungan, Olahraga & Kesenian, Pedesaan) dan **lima Minat Potensial** (Petualangan, Bisnis/MICE, Bahari, Ekowisata, Kesehatan & Kebugaran). Kuliner ditampilkan sebagai minat pendamping, sedangkan edukasi sebagai minat bawaan. Strategi wisnus dibedakan menjadi Jalur A (perjalanan menginap antardaerah di Jawa dan Bali) dan Jalur B (perjalanan antarpulau ke destinasi di luar Jawa). Tampilkan pula saluran, pesan, corong pemasaran, dan waktu promosi wisnus (AN-B3-40 dan AN-B3-41), serta kartu Insight seperti B2-I09, B3-I03, dan B3-I21.

Peta provinsi memakai GeoJSON batas provinsi Badan Informasi Geospasial (BIG) Edisi 2026 Semester 1 pada `geo/indonesia-38-provinsi-big-2026-ringan.geojson`.

### 4.4 Minat Khusus

Minat Khusus merupakan lima ceruk **Pariwisata Naik Kelas**: **Wisata Gastronomi**, **Bahari**, **Kebugaran (Wellness)**, **Wastra**, serta **Seni dan Desain**. Setiap ceruk menampilkan potensi, tantangan, sasaran, dan penyedia. Permintaan diuraikan secara deskriptif; data yang ditampilkan berfokus pada penyedia.

Inventaris memuat **466 entri di 18 provinsi**: Wisata Gastronomi 197, Bahari 124, Kebugaran 85, Wastra 46, serta Seni dan Desain 14 (V-38f dan V-38g). Inventaris ini adalah hasil pemetaan, bukan sensus; satu lokasi dapat tercatat pada lebih dari satu ceruk. Perkiraan audiens sekitar 2–5% kelompok berpenghasilan tertinggi merupakan perkiraan analitis dan diberi keterangan demikian.

Tampilkan V-38h, adaptasi Figur 1.1 Hall & Sharples (2003), untuk membedakan kuliner pendamping dari wisata gastronomi dan wisata gourmet. Kuliner umum merupakan kegiatan pendamping wisata perkotaan, pedesaan, dan wisata lainnya. Wisata gastronomi dan wisata gourmet menjadikan makanan sebagai motivasi utama perjalanan. Pembedaan ini didasarkan pada motivasi perjalanan, bukan harga. Kategori BPS "Wisata Gastronomi / Culinary Tourism" dibaca sebagai kuliner pendamping. Tabel `klasifikasi_pasar_minat_v1` masih mencatat "Gastronomi" sebagai salah satu dari lima Minat Utama wisman; Laporan Versi 2 mencantumkan empat Minat Utama wisman (perkotaan, bahari, budaya berwujud, petualangan) dengan kuliner sebagai pendamping. Kartu Insight: B3-I06 (3.1.3.3).

### 4.5 Destinasi & Daya Tarik

1. **13 destinasi prioritas Kemenpar:** empat Destinasi Pariwisata Prioritas (DPP) percepatan, yaitu Borobudur–Yogyakarta–Prambanan, **Lombok–Gili Tramena**, Danau Toba, dan Labuan Bajo; enam DPP pengembangan, yaitu Manado-Likupang, Bangka Belitung, Raja Ampat, Bromo-Tengger-Semeru, Wakatobi, dan Morotai; serta tiga destinasi regeneratif, yaitu Bali, Greater Jakarta, dan Kepulauan Riau.
2. **Lima destinasi rekomendasi tim:** Medan, Tana Toraja, Pulau Weh, Taman Nasional Teluk Cenderawasih, dan Derawan. Skor 4A kelima destinasi ini belum tersedia.
3. **Delapan destinasi alternatif:** Bandung, Semarang, Surabaya, Malang, Solo/Surakarta, Makassar, Padang & Bukittinggi, dan Bogor.

Tingkat kesiapan destinasi terdiri atas Level 1 – Siap Jual (Bali, Borobudur–Yogyakarta–Prambanan, Greater Jakarta), Level 2 – Berkembang (7 destinasi), dan Level 3 – Bertumbuh (Raja Ampat, Wakatobi, Morotai). Tingkat kesiapan ini berbeda dari klasifikasi popularitas daya tarik wisata, yaitu **populer, dikenal, dan rintisan**, yang dihitung terpisah untuk wisman dan wisnus berdasarkan volume pencarian. Label lama "Tumbuh" pada data popularitas ditampilkan sebagai "rintisan".

Gunakan nama baku **Lombok–Gili Tramena**. Peta DTW hanya menampilkan titik yang memiliki koordinat asli (catatan proyek: 476 dari 1.363 DTW). Halaman ini juga memuat kalender Karisma Event Nusantara dan perbandingan dengan **enam negara pesaing**: Thailand, Malaysia, Singapura, Vietnam, Jepang, dan Korea Selatan. Filipina tidak termasuk negara pesaing; Filipina hanya muncul sebagai pembanding pasar asal wisatawan pada subbab 3.4.1. Kartu Insight: B3-I07, B3-I08, dan B3-I11.

### 4.6 Ajudikasi 63 Butir & Kampanye Nasional

Matriks ajudikasi menampilkan seluruh 63 butir dari `kem_rekomendasi_ajudikasi_63_v2`, dengan filter berdasarkan status, bagian A–G, dokumen asal, dan bab rujukan. Pengguna dapat membuka setiap butir untuk membaca penilaian dan alasan lengkapnya. Sediakan pula visual V-64. Butir berstatus Ditolak atau Ditunda tetap dapat dilihat dalam matriks, tetapi tidak ditampilkan sebagai strategi yang berlaku.

Bagian kampanye menampilkan V-47a: **Wonderful Indonesia** sebagai merek induk tunggal bagi wisman dan wisnus, dengan **Di Indonesia Aja** sebagai kampanye domestik di bawahnya. R34 (Wonderful Indonesia sebagai payung komunikasi) berstatus Diterima. R35 adalah rekomendasi untuk mengelola dua merek secara terpisah dan berstatus **Ditolak**; hasilnya, Di Indonesia Aja ditempatkan di bawah Wonderful Indonesia.

### 4.7 Panel Ringkasan & Insight

Panel ini memuat seluruh kotak dari `laporan_ringkasan_insight_v2`. Pengguna dapat mencari kata pada judul, teks singkat, dan teks lengkap, serta menggabungkan filter bab, jenis (Ringkasan atau Insight), tingkat posisi (Bab, Subbab, Sub-subbab), subbab atau sub-subbab tertentu, dan status naskah. Hasil diurutkan sesuai urutan laporan. Setiap hasil membuka bagian laporan dan visual terkait.

### 4.8 Fitur Umum

1. Tombol unduh PNG dan JPG pada setiap grafik, gambar, peta, dan kartu ringkasan, serta tombol Salin Markdown pada setiap tabel. Hasil unduhan tetap memuat sumber.
2. Panel Sunting Tim Peneliti (`/ruang-kerja`) untuk analisis, interpretasi, opsi strategi, dan keputusan tim.
3. Tampilan yang dapat digunakan pada komputer dan ponsel, dengan navigasi berbahasa Indonesia.
4. Data yang tidak tersedia ditampilkan sebagai **belum ada data**, bukan nol. Data yang menunggu kiriman Kemenpar diberi label "Menunggu data Kemenpar".

## 5. Aturan Bahasa, Data, dan Desain UI

### 5.1 Tahun dan Sumber Data

1. Data kinerja berfokus pada **tahun 2024 dan sebelumnya**. Baseline wisman 2024 adalah **13.886.678** kunjungan menurut BPS revisi 2024, bukan angka awal sebelum revisi.
2. Setiap data **2025–2026** diberi label eksplisit **"Data pelengkap dan tambahan"** pada grafik, tabel, kartu, dan teks, termasuk klasifikasi pasar dan pencocokan produk–pasar yang memakai data 2025. Tahun setiap angka disebutkan.
3. **LAKIN 2025** (Laporan Kinerja Deputi Bidang Pemasaran 2025, versi Mei 2026) hanya digunakan untuk **Bab II subbab 2.6**, termasuk V-06a dan V-06b. LAKIN lain tidak digunakan. Bila Insight dari subbab 2.6 ditampilkan di halaman lain, batas penggunaan sumber ini tetap berlaku.
4. Dokumen utama Kemenpar menjadi sumber utama; data BPS dan data lain dibedakan menurut asalnya. Sitasi laporan memakai gaya Vancouver dan merujuk dokumen asli.
5. Angka, kutipan, dan sumber tidak boleh dikarang. Hasil hitungan tim diberi keterangan metode. Contoh: belanja per malam = belanja per kunjungan dibagi rata-rata lama tinggal. Pengeluaran wisatawan per malam cenderung menurun ketika lama tinggal lebih panjang, sedangkan total pengeluaran per kunjungan dapat tetap meningkat.

### 5.2 Bahasa dan Istilah

Gunakan Bahasa Indonesia baku (EYD V). Rekomendasi ditulis dengan nada konsultan yang memberi saran dan pilihan, misalnya "sebaiknya", "dapat dipertimbangkan", atau "direkomendasikan", sehingga keputusan tetap berada di tangan Kemenpar. Hindari kata perintah dan kata yang menutup pilihan lain, seperti "utamakan", "dorong", "alihkan", "kemas", dan "lengkapi".

**Tabel 5.1 Penggantian Istilah**

| Istilah yang Tidak Digunakan | Pengganti |
|---|---|
| wajib, harus, mengharuskan | sebaiknya, dapat dipertimbangkan, direkomendasikan |
| Disarankan | Pertimbangkan untuk, Dapat dipertimbangkan untuk |
| Usulan, diusulkan | Opsi |
| Gerbang | Kriteria (untuk tahap kelayakan); pintu masuk (untuk makna harfiah) |
| Jembatan | Tautan Pelacakan atau Penghubung |
| Pending | Ditunda, Menunggu data Kemenpar, atau keterangan lain sesuai keadaan |
| Gastronomi Mewah | Wisata Gastronomi |
| Perancis | Prancis |

Nama teknis tabel dan kolom yang sudah ada, misalnya `usulan_strategi_negara_v1`, dipertahankan agar koneksi data tetap berfungsi, tetapi label yang dilihat pengguna memakai istilah pengganti. Bila data lama memuat istilah yang tidak digunakan, perbaiki teks pada tampilan atau catat untuk ditinjau tanpa menimpa data terverifikasi.

Judul, subjudul, dan judul kolom dibuat ringkas dan langsung, misalnya "Keterangan", "Pihak Terkait", dan "Opsi Tindak Lanjut". Label singkat memakai satu atau dua kata, misalnya "Indikator Capaian". Hindari gaya bahasa yang berlebihan atau klise.

### 5.3 Desain UI

1. Latar putih bersih dengan gaya publikasi editorial. Hindari hiasan, gradasi, dan elemen dekoratif yang tidak membawa informasi.
2. Seluruh teks berwarna hitam murni **#000000**, termasuk judul, isi kotak, dan keterangan sumber.
3. Kotak **Ringkasan** dan **Insight** bergaya TLDR dengan warna cerah dan mencolok. Laporan memakai kuning **#FEF3C7** dengan garis tepi **#F59E0B** untuk Ringkasan, dan biru **#E0F2FE** dengan garis tepi **#0284C7** untuk Insight. Aplikasi sebaiknya memakai warna yang sama agar konsisten dengan laporan.
4. Grafik dan kategori memakai palet pastel yang konsisten dengan teks gelap berkontras tinggi.
5. Judul grafik singkat, tanpa label kecil di atas judul dan tanpa subjudul penjelas di bawah judul. Keterangan metode ditempatkan di bawah grafik.
6. Sumber yang ditampilkan kepada pembaca adalah sumber resmi publik. Jangan menampilkan nama tabel Teable, nama berkas internal Excel atau CSV, atau catatan pembersihan basis data pada tampilan pembaca. Kolom `berkas_sumber` dan `baris_dokumen` hanya digunakan secara internal.

## 6. Pekerjaan Selanjutnya

1. **Persiapan akses.** Hubungkan platform pengembang ke base `bsemLeX4HiUacV4SzTO` melalui koneksi resmi, dan ambil berkas Laporan Versi 2 dari PR #6 atau dari `main` setelah PR tersebut digabungkan.
2. **Penyelesaian laporan.** Tim proyek menyelesaikan verifikasi ulang Bab II dan Bab III, merender ulang DOCX, lalu menulis Bab IV–VI. Bab VII dan V-65 tetap ditangguhkan.
3. **Sinkronisasi aset.** Setelah mendapat persetujuan Galih, unggah revisi V-19, V-26, V-22, dan V-47a serta naskah terbaru ke repositori. Selaraskan label lama pada gambar lainnya sebelum tata letak akhir.
4. **Pembangunan halaman.** Lanjutkan aplikasi `appFSxPsMjKvP2BDoAW` atau bangun aplikasi baru sesuai bagian 4, dimulai dari Beranda, panel Ringkasan & Insight, dan matriks ajudikasi, kemudian halaman pasar, minat khusus, dan destinasi.
5. **Pemetaan sumber.** Buat pemetaan sumber untuk tabel fakta lama yang belum memiliki `sumber_resmi` dan `tautan_sumber`, tanpa mengubah tabel aslinya.
6. **Sinkronisasi narasi.** Perbarui `laporan_ringkasan_insight_v2` setiap kali Ringkasan atau Insight ditambah atau direvisi, dan tambahkan Bab IV–VI setelah selesai.
7. **Pengisian data kosong.** Dua tabel kerja, `kanal_promosi_distribusi_v1` dan `pencocokan_provinsi_destinasi_v1`, masih kosong. Sementara itu, saluran dan pencocokan pasar–destinasi diambil dari Bab III, `analisis_tim_peneliti_v1`, dan data visual.
8. **Perbaikan ejaan aplikasi lama.** Perbaiki "Perancis" menjadi "Prancis" pada Kinerja Pariwisata Indonesia v29 setelah Galih memberi izin perubahan aplikasi lama tersebut.
9. **Pemeriksaan penerimaan.** Cocokkan setiap halaman dengan Laporan Versi 2: 15 negara (7 + 8), 38 provinsi (5 + 10 + 23), lima Minat Khusus, 13 + 5 + 8 destinasi, enam negara pesaing, 63 butir ajudikasi (6/39/1/17), seluruh kotak Ringkasan dan Insight, serta 76 visual aktif. Periksa label data pelengkap, pengecualian DTW-011 dan DTW-598, tampilan sumber, istilah, dan warna teks.
10. **Penerbitan.** Sampaikan hasil pemeriksaan kepada Galih. Penerbitan atau penerbitan ulang aplikasi dilakukan setelah Galih menyetujuinya.
