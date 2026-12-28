# Brief Serah Terima Proyek: Aplikasi "Strategi Pemasaran Pariwisata Indonesia"

Dokumen ini adalah brief lengkap dan portabel untuk proyek aplikasi **Strategi Pemasaran Pariwisata Indonesia**. Brief ini disusun agar proyek dapat dilanjutkan oleh asisten AI atau pengembang mana pun, termasuk saat Galih berpindah platform AI.

- **Disusun:** 23 Desember 2026 (WIB, UTC+7)
- **Pembaruan posisi:** 27 Desember 2026, pukul 20.00 WIB (UTC+7); posisi dan keputusan terkini ada pada bagian 6.10. Riwayat sebelumnya ada pada bagian 6.7, [`docs/log_progres_2026-12-26.md`](docs/log_progres_2026-12-26.md), [`docs/arsip-analisis/konsolidasi_final_15_negara_bab3_dan_waktu_promosi.md`](docs/arsip-analisis/konsolidasi_final_15_negara_bab3_dan_waktu_promosi.md), dan [`docs/progres_dashboard.md`](docs/progres_dashboard.md).
- **Panduan platform AI penerus:** [`BRIEF_PENERUS_CHIEF.md`](BRIEF_PENERUS_CHIEF.md) (Langkah 0 duplikasi fungsi Chief Bot, peran, kapabilitas, aturan, dan titik lanjut) serta [`docs/skills-dan-kapabilitas-chief.md`](docs/skills-dan-kapabilitas-chief.md). Platform AI penerus membentuk dan mengonfigurasi ketujuh bot (**Chief, Library, Grafis, Statistisi, Strategist, Writer, Desainer**) sesuai folder [`bots/`](bots/) dan [`BRIEF_PENERUS_CHIEF.md`](BRIEF_PENERUS_CHIEF.md) bagian 0A, lalu menunggu konfirmasi Galih sebelum melanjutkan tugas proyek. Ketentuan ini merupakan prasyarat yang ditetapkan Galih pada 26 Desember 2026.
- **Pemilik proyek/pengambil keputusan:** Galih (Ahmad Hudaiby Galihkusumah)
- **Klien:** Kementerian Pariwisata Republik Indonesia (Kemenpar), khususnya Bidang Pemasaran
- **Acuan utama:** *Pedoman Strategi Pemasaran Pariwisata* (Kementerian Pariwisata, Desember 2025), Bab II dan Bab III, yang dipecah menjadi 115 elemen berkode `B2-1` sampai `B3-83`.

---

## Daftar Isi

1. Ringkasan Proyek dan Tujuan
2. Aturan Data, Keamanan, dan Batasan Kerja
3. Keputusan dan Konsensus yang Sudah Final
4. Arsitektur Teable dan Aplikasi Live
5. Tautan Google Drive dan Sumber Dokumen
6. Status Pekerjaan Saat Ini dan Langkah Lanjutan
7. Panduan Prompt Awal untuk Platform AI Baru
8. Isi Repositori

---

## 1. Ringkasan Proyek dan Tujuan

Proyek ini adalah pekerjaan konsultansi untuk membantu Kemenpar menyusun **strategi dan taktik pemasaran pariwisata** yang berbasis data. Hasil akhirnya berupa laporan strategi, dan aplikasi dashboard menjadi alat bantu agar tim Kemenpar dapat melihat data, analisis, dan keputusan strategi secara terpadu.

Pada 23 Desember 2026 Galih memutuskan **membangun aplikasi baru dari nol**, bukan menambal aplikasi lama *Kinerja Pariwisata Indonesia* (v29). Aplikasi baru bernama **Strategi Pemasaran Pariwisata Indonesia** dan dibangun di **Teable App Builder**. Susunan menunya mengikuti alur Pedoman:

- **Bab II — Analisis Situasi, Pasar, dan Produk:** analisis situasi, dokumen strategis, evaluasi kinerja pemasaran sebelumnya, pasar wisatawan (segmentasi), produk pariwisata (destinasi dan daya tarik wisata).
- **Bab III — Penetapan Fokus dan Formulasi Strategi:** kerangka penetapan pasar, fokus pasar wisatawan mancanegara (wisman), fokus pasar wisatawan nusantara (wisnus), fokus produk (destinasi dan daya tarik wisata), lalu formulasi strategi dalam empat langkah: pencocokan pasar dan produk, tahapan pemasaran (funnel), kanal promosi, dan kanal distribusi.

Seluruh isi Pedoman Bab II dan Bab III dipetakan menjadi **115 elemen** (`B2-1` s.d. `B3-83`). Setiap elemen memiliki status di tabel `status_elemen_pedoman_v1` dan ditampilkan pada menu *Beranda & Peta Pedoman*.

Aplikasi memiliki **16 menu** (1 beranda, 6 menu Bab II, 8 menu Bab III, dan 1 Panel Sunting Tim Peneliti). Rincian menu dan prompt pembangunannya ada di `docs/cetak_biru_aplikasi_baru.md` dan `docs/prompt_app_baru_teable.txt`.

**Istilah rancangan dalam bahasa sederhana** (Galih beberapa kali meminta istilah dijelaskan dengan sederhana):

- **Halaman negara:** halaman yang menampilkan data dan analisis untuk satu negara asal wisman, misalnya Jepang.
- **Halaman provinsi asal:** halaman untuk satu provinsi asal wisnus.
- **Halaman minat / halaman segmen:** halaman untuk satu jenis minat wisata, misalnya wisata bahari atau kuliner.
- **Tahapan pemasaran (funnel):** urutan kegiatan pemasaran, mulai dari membuat orang mengenal Indonesia (Awareness/Inspirasi), membuat orang mempertimbangkan (Consideration/Pertimbangan), meningkatkan kunjungan (Conversion/Konversi), sampai membuat wisatawan merekomendasikan (Advocacy/Advokasi).
- **DTW:** daya tarik wisata, yaitu tempat atau atraksi wisata tertentu.
- **4A:** kerangka kesiapan destinasi yang terdiri atas atraksi (*attraction*), amenitas (*amenity*), aksesibilitas (*accessibility*), dan layanan pendukung (*ancillary*).

---

## 2. Aturan Data, Keamanan, dan Batasan Kerja

Aturan berikut berlaku untuk siapa pun yang melanjutkan proyek.

### 2.1 Aturan data

1. **Hanya gunakan data proyek.** Data utama adalah dokumen yang diminta Kemenpar sebagai sumber data; data lain bersifat sekunder. Jangan menambahkan angka dari luar proyek tanpa persetujuan Galih.
2. **Angka tahun 2024 memakai data BPS revisi 2024** (versi paling baru), bukan versi awal. Bab II memakai baseline 2024 dan memuat subbab pengayaan data 2025–2026 di akhir bab; Bab III dapat langsung memakai data 2025–2026 untuk memperbaiki implementasi strategi 2027 (bagian 6.10).
3. **Sitasi memakai gaya Vancouver** dan merujuk ke **dokumen asli** (PDF/laporan penerbit), bukan ke berkas Excel hasil konversi.
4. **Setiap angka, tabel, dan rujukan selalu menyimpan `sumber_resmi` dan `tautan_sumber`** agar dapat ditelusuri kembali ke sumbernya.
5. **Data yang tidak tersedia dibiarkan kosong** dan diberi label `belum ada data`. Bagian yang menunggu kiriman data dari Kemenpar diberi label "Menunggu data Kemenpar". Jangan mengarang atau memperkirakan angka.
6. **Ejaan nama negara:** selalu gunakan ejaan baku `Prancis`.

### 2.2 Larangan tanpa izin eksplisit Galih

Jangan melakukan hal berikut tanpa perintah atau izin eksplisit dari Galih:

- menghapus, memindahkan, atau mengubah berkas di **Google Drive**;
- mengubah skema, menimpa, atau menghapus **tabel data terverifikasi** di Teable;
- menyentuh **base cadangan** `bselnkmeUKyrFBKjHgT`;
- melakukan **crawling atau pengambilan data baru** dari internet;
- memakai salinan lokal *Laporan Kinerja Deputi Pemasaran 2024* dan *LAKIN Asdep Strategi Komunikasi 2025* (keduanya tidak dipakai tanpa izin; LAKIN Deputi Pemasaran 2025 yang tersedia di publik sudah tercatat sebagai sumber publik);
- mengubah atau menghapus aplikasi lama.

### 2.3 Cara berkomunikasi dengan Galih

- **Jangan menanyakan ulang hal yang sudah diputuskan.** Periksa bagian 3 brief ini sebelum bertanya.
- **Jelaskan istilah rancangan dengan bahasa sederhana**, terutama istilah teknis tampilan aplikasi.
- Laporkan hasil secara ringkas, jelas, dan dalam Bahasa Indonesia baku.

### 2.4 Keamanan repositori

Repositori ini tidak memuat token, kunci API, kata sandi, atau kredensial pribadi. Jangan menambahkan kredensial ke repositori. Akses ke Teable dan Google Drive hanya memakai koneksi resmi pada platform yang digunakan.

---

## 3. Keputusan dan Konsensus yang Sudah Final

### 3.1 Negara target: 15 negara

15 negara fokus = 14 negara dari Tabel 3 kajian MarkPlus ditambah Rusia:

Malaysia, Singapura, India, Tiongkok, Australia, Korea Selatan, Jepang, Inggris, Jerman, Belanda, **Prancis**, Amerika Serikat, Arab Saudi, Uni Emirat Arab, dan Rusia.

Negara di luar daftar ini tidak ditampilkan sebagai pasar sasaran.

### 3.2 Destinasi: 18 destinasi

- **13 destinasi prioritas Kemenpar** = 10 Destinasi Pariwisata Prioritas (DPP) + 3 Destinasi Pariwisata Regeneratif.
- **5 destinasi tambahan** = Toraja, Taman Nasional Teluk Cenderawasih, Pulau Weh, Derawan, dan Medan.
- Destinasi lain diberi label `Di luar 13 destinasi prioritas`.

### 3.3 Lama tinggal dan belanja per malam negara ASEAN (Opsi A)

- **Lama tinggal:** Statistik Kunjungan Wisatawan Mancanegara (SKW) 2025, Lampiran/Tabel 12 (data Imigrasi).
- **Belanja per kunjungan:** Statistik Pengeluaran Wisatawan Mancanegara (PES) 2025, Tabel L14.
- **Label metode yang disertakan:**

> "Belanja per malam = belanja per kunjungan (PES 2025, Tabel L14) / rata-rata lama tinggal (SKW 2025, Tabel L12); hitungan tim, bukan angka terbitan BPS."

### 3.4 Jenis daya tarik wisata (DTW)

Alam, budaya, dan buatan diperlakukan sebagai karakteristik DTW. Aturan penetapan jenis:

| Jenis DTW | Klasifikasi |
|---|---|
| Taman wisata (dirancang untuk wisatawan) | Buatan |
| Taman masyarakat/lingkungan (taman kota) | Budaya |
| Pemandian air panas | Alam |
| Pasar budaya | Budaya |
| Kebun raya | Alam |
| Alun-alun | Budaya |
| Ragunan dan TMII | Buatan |
| Desa wisata | Budaya |
| Lapangan kota | Budaya |
| Ikon/penghubung lintas perairan | Mengikuti sumber |

**Peta DTW hanya memakai 476 titik DTW yang memiliki koordinat asli.** Titik tanpa koordinat asli tidak diplot.

### 3.5 Minat segmen

- Minat segmen ditampilkan sebagai **pernyataan konsultan** dengan nama sumber di dalam kurung, misalnya "(Dentsu)", berdampingan dengan data minat dari Tripadvisor/hasil crawling yang sudah ada dan data Semrush. Tidak ada pengambilan data baru.
- **Mentawai** memakai data proksi Sumatera Barat.
- **Wisata Gastronomi:** data minat kuliner pernah dipakai sebagai proksi pada klasifikasi awal. Sesuai pembedaan 27 Desember 2026, data kuliner umum tidak digunakan sebagai ukuran khusus permintaan Wisata Gastronomi (bagian 6.10).
- **Pariwisata Ramah Muslim (`MNT-17`)** sementara memakai proksi minat Religi (`MNT-08`).
- **Rusia** dibiarkan terbuka (minat terpilih Rusia belum ditetapkan).

### 3.6 Funnel awal 15 negara

Disetujui Galih pada 22 Desember 2026 sebagai data awal yang masih dapat diubah, dan tersimpan di `keputusan_funnel_pasar_v1`:

| Tahap funnel | Negara |
|---|---|
| Konversi dan Advokasi | Malaysia, India, Singapura, Australia |
| Inspirasi dan Pertimbangan | Tiongkok, Korea Selatan, Inggris, Jerman, Belanda, Prancis, Amerika Serikat |
| Pertimbangan dan Konversi | Jepang, Arab Saudi, Uni Emirat Arab |
| Belum ditetapkan | Rusia |

### 3.7 Fitur utama aplikasi

- Tombol **unduh PNG dan JPG** pada setiap grafik, gambar, peta, dan tabel/kartu ringkasan.
- Tombol **Salin Markdown** pada setiap tabel agar dapat langsung ditempel ke laporan.
- **Peta 38 provinsi** memakai GeoJSON batas provinsi resmi BIG Edisi 2026 Semester 1 (`BATAS_KABKOTA_AR_2026`), tersedia di `geo/indonesia-38-provinsi-big-2026-ringan.geojson`.
- Data kosong diberi label `belum ada data`.
- Bagian analisis dan keputusan tim dapat disunting langsung oleh tim melalui Panel Sunting Tim Peneliti.

### 3.8 Keputusan data lain

- **RPJMN 2025–2029** (Perpres Nomor 12 Tahun 2025) langsung dipakai; ringkasannya ada di `docs/ringkasan_rpjmn_2025_2029.md`.
- **Kalender KEN 2025/2026** dari salinan lokal langsung dipakai (tabel `kalender_event_ken_v1`).
- **Data sekunder Tahap 3** yang ditambahkan hanya empat: outbound negara (UN Tourism), penduduk negara (World Bank/UN), penduduk provinsi (BPS), serta PDRB/pengeluaran per kapita provinsi (BPS), tersimpan di `publik_indikator_pasar_v1`.
- **Arsitektur:** aplikasi baru dibangun dari nol; aplikasi lama dibiarkan utuh sebagai rujukan.

---

## 4. Arsitektur Teable dan Aplikasi Live

### 4.1 Lokasi data

| Objek | ID | Keterangan |
|---|---|---|
| Space Teable | `spcGsOZwBTEjFB2BSYo` | Space proyek |
| Base utama *Tourism - Facts and Figures* (TFF) | `bsemLeX4HiUacV4SzTO` | 173 tabel dalam 10 folder bernomor 01–10; tidak ada tabel di luar folder |
| Base cadangan | `bselnkmeUKyrFBKjHgT` | **Jangan disentuh** |

Katalog lengkap seluruh tabel (nama, ID tabel, folder, jumlah baris per 23 Desember 2026) ada di `data/katalog_teable_tff.json`.

### 4.2 Sepuluh folder bernomor

| No. | Folder | Node ID folder | Folder ID | Jumlah tabel |
|---|---|---|---|---:|
| 1 | 01. Referensi & Konfigurasi | `bnoebKCG9Q1XDRH0Aim` | `bnfu0CZlgMUZNpp5A5F` | 11 |
| 2 | 02. Pasar, Arus Wisatawan & Nilai Ekonomi | `bno5SR4T0lxYkmufc6Q` | `bnf2l9m1RVeE2pLq67u` | 11 |
| 3 | 03. Segmen, Preferensi, Minat & Profil Wisatawan | `bnonzcwZa6dtyqQUXCX` | `bnfLtoxzVVAuSGRyesC` | 16 |
| 4 | 04. Tren Digital, Pencarian, Sentimen & Visibilitas AI | `bno1bfP215PrYXdTkqk` | `bnftwOWNbHPHG0ZQr2x` | 31 |
| 5 | 05. Destinasi, DTW, Kesiapan 4A & Akses | `bnolv6O7NiNm6sUHKWm` | `bnfPUdqmzMrShzHuveB` | 28 |
| 6 | 06. Strategi, Funnel, Kampanye, Taktik & KPI | `bnoGD3aEJndxd56xpMQ` | `bnfvAjW3zZNMB6gSucq` | 15 |
| 7 | 07. Kerangka Platform Analitik (Master, Fakta & Relasi) | `bnorkZcZtIg3HbnRkXk` | `bnfqcgqhJakbrZ2rzJQ` | 47 |
| 8 | 08. Pesaing & Pembanding Internasional | `bnoET9cc6Cq01QAFoXy` | `bnfpcB8lQ7TvcPrdTcj` | 5 |
| 9 | 09. Sumber Data, Katalog & Metodologi | `bno4kdxe2e8yIndsRsd` | `bnf3TfHIaazIfyWHDPN` | 5 |
| 10 | 10. Administrasi, Log & Arsip (termasuk Kandidat Hapus) | `bnotMyCmHdcfoHGtsD8` | `bnfJ2DXlGTqHpezwBTy` | 4 |

### 4.3 Sebelas tabel baru (dibuat 23 Desember 2026)

| Tabel baru | ID tabel | Folder | Baris | Peran |
|---|---|---|---:|---|
| `publik_indikator_pasar_v1` | `tblJqvk9jie8tjgocvW` | 02 | 245 | Indikator publik resmi Tahap 3: outbound dan penduduk 15 negara fokus, penduduk dan PDRB/pengeluaran per kapita 38 provinsi (UN Tourism, World Bank/UN, BPS). |
| `kalender_event_ken_v1` | `tbl14He6lIYA0IzZMmL` | 02 | 235 | Kalender Karisma Event Nusantara 2025 (110 event) dan 2026 (125 event), total 235 event. |
| `klasifikasi_pasar_minat_v1` | `tblAnh44Lp6scJvimp0` | 03 | 76 | Terisi dan terkunci sesuai versi 2 (26 Desember 2026): 15 negara wisman (7 Utama + 8 Potensial), 38 provinsi wisnus (5 Utama + 33 Potensial), 14 minat wisman (5 Utama + 9 Potensial), dan 9 minat wisnus (4 Utama + 5 Potensial); kuliner (pendamping), edukasi (bawaan/melekat), dan ceruk pilihan Kementerian dicatat di `alasan_tim`. |
| `pencocokan_provinsi_destinasi_v1` | `tblJqdKWxJdibw8MJYy` | 03 | 0 | Pencocokan minat provinsi asal wisnus dengan destinasi; masih kosong, diisi tim. |
| `klasifikasi_kesiapan_destinasi_v1` | `tblRn5rOl3RTXYs9jBz` | 05 | 18 | Terisi dan terkunci sesuai versi 2 (26 Desember 2026): 13 destinasi prioritas mengikuti Draf Bab 3 v3 Tabel 3.4 (3 Siap Jual, 7 Berkembang, 3 Bertumbuh); 5 destinasi tambahan tetap "Belum ditetapkan" sebagai masukan tim. |
| `klasifikasi_popularitas_dtw_v1` | `tblmaVAXWOHERguu0AZ` | 05 | 36 | Terisi dan terkunci sesuai versi 2 (26 Desember 2026): 18 DTW × 2 segmen berdasarkan volume pencarian Semrush (wisman 8 Populer, 9 Dikenal, 1 Tumbuh; wisnus 11 Populer, 6 Dikenal, 1 Tumbuh). |
| `kanal_promosi_distribusi_v1` | `tbl6zTxmR1KECETb8FH` | 06 | 0 | Pengelompokan kanal promosi ATL/BTL/TTL, fokus kanal per funnel, struktur distribusi langsung/tidak langsung; masih kosong, diisi tim. |
| `status_elemen_pedoman_v1` | `tblhgzuab5CvLGZw0DM` | 06 | 115 | Status 115 elemen Pedoman (`B2-1` s.d. `B3-83`) untuk Beranda & Peta Pedoman. |
| `analisis_tim_peneliti_v1` | `tblWcynPfwViEoHvdxV` | 06 | 45 | 45 butir kerangka analisis tim peneliti (8 Bab II + 37 Bab III), seluruhnya berstatus "Belum diisi". |
| `sumber_publik_kemenpar_v1` | `tblt2ZzMYb0snv5Or45` | 09 | 57 | Katalog 57 baris hasil penelusuran sumber publik Kemenpar untuk butir permintaan data. |
| `dokumen_strategis_evaluasi_v1` | `tblfvhxfctbQV7QLuXF` | 09 | 32 | 32 baris rujukan dokumen strategis dan evaluasi beserta status ketersediaannya. |

### 4.4 Tabel kerja tim yang dapat disunting

Tabel berikut adalah tempat tim menulis analisis, interpretasi, opsi, dan keputusan. Perubahan data dicatat pada `log_perubahan_data_v1`.

| Tabel kerja tim | ID tabel | Folder | Baris |
|---|---|---|---:|
| `analisis_tim_peneliti_v1` | `tblWcynPfwViEoHvdxV` | 06 | 45 |
| `interpretasi_halaman_v1` | `tblKSS9ecT4cRvikiRQ` | 06 | 0 |
| `catatan_keputusan_strategi_v1` | `tblnAUUM2gQn9rK5dhU` | 06 | 0 |
| `usulan_strategi_negara_v1` | `tbljSQ2PoGCBr17EqyA` | 06 | 15 |
| `usulan_strategi_nusantara_v1` | `tbljP6r7jCXwtQdlgXr` | 06 | 1 |
| `keputusan_funnel_pasar_v1` | `tblznBVa4akxUi6aPCq` | 06 | 15 |
| `log_perubahan_data_v1` | `tblXTVwhny9vhFnnZp0` | 10 | 35 |

Selain itu, prompt pembangunan aplikasi juga mengizinkan penyuntingan tabel klasifikasi baru (`klasifikasi_pasar_minat_v1`, `klasifikasi_kesiapan_destinasi_v1`, `klasifikasi_popularitas_dtw_v1`, `pencocokan_provinsi_destinasi_v1`, `kanal_promosi_distribusi_v1`, `status_elemen_pedoman_v1`, `dokumen_strategis_evaluasi_v1`). Tabel data terverifikasi lainnya hanya dibaca.

### 4.5 Aplikasi

| Aplikasi | ID | Status | Tautan |
|---|---|---|---|
| **Strategi Pemasaran Pariwisata Indonesia** (baru) | `appFSxPsMjKvP2BDoAW` | Published v2 | Publik: https://appfsxpsmjkvp2bdoaw.teable.app · Editor: https://app.teable.ai/base/bsemLeX4HiUacV4SzTO/app/appFSxPsMjKvP2BDoAW |
| Kinerja Pariwisata Indonesia (lama) | `appECdo6MclNeP9HZfy` | Published v29, dibiarkan utuh | Publik: https://appecdo6mclnep9hzfy.teable.app |
| Editor Analisis Pariwisata (lama) | `app4TgkXT0CUzcjtebq` | Published v6, dibiarkan utuh | — |

Aplikasi lama `Teable App` sudah berada di Trash sejak 23 Desember 2026 pukul 12.39 WIB; Trash dibiarkan apa adanya.

**Susunan 16 menu aplikasi baru:**

1. Beranda & Peta Pedoman
2. Bab II › 2.0 Analisis Situasi
3. Bab II › 2.1 Dokumen Strategis
4. Bab II › 2.2 Evaluasi Kinerja Pemasaran Sebelumnya
5. Bab II › 2.3 Pasar Wisatawan (Segmentasi)
6. Bab II › 2.4 Produk Pariwisata: Destinasi & Event KEN
7. Bab II › 2.4 Produk Pariwisata: Daya Tarik Wisata (DTW)
8. Bab III › 3.0 Pengantar Formulasi Strategi (Kerangka Penetapan Pasar)
9. Bab III › 3.1.A Penetapan Fokus Pasar Wisman (15 Negara)
10. Bab III › 3.1.B Penetapan Fokus Pasar Wisnus (38 Provinsi)
11. Bab III › 3.2 Penetapan Fokus Produk: Destinasi dan DTW
12. Bab III › 3.3 Langkah 1: Pencocokan Pasar dan Produk
13. Bab III › 3.3 Langkah 2: Tahapan Pemasaran (Funnel)
14. Bab III › 3.3 Langkah 3: Kanal Promosi
15. Bab III › 3.3 Langkah 4: Kanal Distribusi
16. Panel Sunting Tim Peneliti (`/ruang-kerja`)

Kode sumber aplikasi berada di dalam Teable App Builder dan tidak diekspor ke repositori ini. Bila platform baru tidak memakai Teable App Builder, aplikasi dapat dibangun ulang berdasarkan `docs/prompt_app_baru_teable.txt` dan `docs/cetak_biru_aplikasi_baru.md`, dengan data tetap dibaca dari base TFF.

---

## 5. Tautan Google Drive dan Sumber Dokumen

| Sumber | ID / Tautan | Keterangan |
|---|---|---|
| Folder *Main Data Kementrian* | `1yk5qCx5h6yDJmmhvC2hSdbWBHoHlNoQl` | Dokumen utama Kemenpar (Menpar, MarkPlus, Dentsu, Strategi Pivot, Renstra Deputi Pemasaran) |
| Folder *Data Dokumen Kemenpar* | `1kN9m64JLYp1SpXf6vj6hyogHP5xDXWUA` | Berkas Excel olahan dokumen Kemenpar/konsultan, termasuk ketertarikan segmen |
| Subfolder *Sumber Publik Kemenpar (23 Des 2026)* | `1_hNZze9cfbGfv_f8CyfXSNn7wWEVdk8E` | 25 berkas sumber publik Kemenpar |
| Folder backup | `1AC3r8U8Gg17G_svPxho75flr4A9Vm1rm` | Cadangan proyek |
| Halaman Canvas *Cetak Biru & Daftar Permintaan Data* | https://cursor.com/canvas/store-a4756e86-f112-4c33-b3e1-16732657ce7a/bbaf0c46-c6e8-49ff-8866-fbd95891270f | Cetak biru aplikasi baru dan daftar final permintaan data ke Kemenpar |

Semua folder Drive hanya dibaca, kecuali Galih memberi izin eksplisit.

---

## 6. Status Pekerjaan Saat Ini dan Langkah Lanjutan

### 6.1 Yang sudah selesai (per 23 Desember 2026)

- Penelusuran enam tahap atas 115 elemen Pedoman selesai; hasilnya dirangkum di cetak biru.
- Sumber publik Kemenpar ditelusuri dan disimpan (57 baris di `sumber_publik_kemenpar_v1`; 25 berkas di subfolder Drive).
- Sebelas tabel baru dibuat dan diisi data awal; base TFF dirapikan sehingga 173 tabel berada di 10 folder bernomor.
- Aplikasi baru **Strategi Pemasaran Pariwisata Indonesia** terbit sebagai Published v2 dengan 16 menu, unduh PNG/JPG, Salin Markdown, peta 38 provinsi BIG 2026, dan 476 titik DTW berkoordinat asli.

Status 115 elemen di `status_elemen_pedoman_v1` saat brief ini disusun:

| Status | Bab II | Bab III | Total |
|---|---:|---:|---:|
| Siap/tampilan | 10 | 26 | 36 |
| Siap untuk analisis tim | 8 | 37 | 45 |
| Sebagian dari sumber publik | 13 | 11 | 24 |
| Menunggu data Kemenpar | 0 | 1 | 1 |
| Belum ada data | 1 | 8 | 9 |
| **Total** | **32** | **83** | **115** |

### 6.2 Pekerjaan berikutnya: pengisian analisis oleh tim peneliti

Tabel `analisis_tim_peneliti_v1` berisi **45 butir analisis** (8 Bab II + 37 Bab III), semuanya berstatus "Belum diisi". Galih akan menyampaikan analisisnya, lalu analisis tersebut dirapikan dan disimpan ke tabel ini agar tampil di aplikasi. Salinan kerangka ada di `data/analisis_tim_peneliti_v1.csv`.

**Bab II (8 butir):**

| Kode | Elemen | Topik analisis |
|---|---|---|
| AN-B2-01 | B2-1 | Rangkuman analisis situasi pemasaran pariwisata Indonesia |
| AN-B2-02 | B2-2 | Kekuatan dan kelemahan internal ekosistem pemasaran |
| AN-B2-03 | B2-3 | Peluang dan ancaman eksternal |
| AN-B2-04 | B2-4 | Posisi, daya saing, dan faktor pembeda Indonesia |
| AN-B2-05 | B2-12 | Faktor keberhasilan dan area perbaikan pemasaran sebelumnya |
| AN-B2-06 | B2-17 | Tafsiran gaya hidup, nilai, dan motivasi wisatawan dari data minat (segmentasi psikografis) |
| AN-B2-07 | B2-28 | Kaitan kesiapan destinasi dengan intensitas dan cara promosi |
| AN-B2-08 | B2-31 | Analisis pembeda antar destinasi berdasarkan daya tarik wisata unggulannya |

**Bab III (37 butir):**

| Kode | Elemen | Topik analisis |
|---|---|---|
| AN-B3-01 | B3-2 | Profil pasar sasaran gabungan (pendekatan multi segment) |
| AN-B3-02 | B3-3 | Cara menimbang target segmen |
| AN-B3-03 | B3-4 | Catatan jadwal peninjauan fokus pasar secara periodik |
| AN-B3-04 | B3-6 | Aturan pembagian Utama dan Potensial untuk wisman dan wisnus |
| AN-B3-05 | B3-7 | Aturan segmentasi pasar wisman menurut negara asal dan minat |
| AN-B3-06 | B3-14 | Bagan dan pembagian negara menjadi Pasar Utama dan Pasar Potensial wisman |
| AN-B3-07 | B3-15 | Aturan dan daftar Pasar Utama wisman |
| AN-B3-08 | B3-16 | Aturan, kriteria, dan daftar Pasar Potensial wisman |
| AN-B3-09 | B3-18 | Rangkuman tren minat global wisman |
| AN-B3-10 | B3-23 | Bagan dan pembagian Minat Utama dan Minat Potensial wisman |
| AN-B3-11 | B3-24 | Aturan dan daftar Minat Utama wisman |
| AN-B3-12 | B3-25 | Aturan dan daftar Minat Potensial wisman |
| AN-B3-13 | B3-27 | Pengelompokan pasar wisnus menurut provinsi asal dan minat |
| AN-B3-14 | B3-33 | Bagan Pasar Utama, Potensial, dan Fokus Pasar provinsi asal wisnus |
| AN-B3-15 | B3-34 | Aturan dan daftar Pasar Utama wisnus |
| AN-B3-16 | B3-35 | Aturan dan daftar Pasar Potensial wisnus |
| AN-B3-17 | B3-38 | Aturan dan daftar Minat Utama wisnus |
| AN-B3-18 | B3-39 | Aturan dan daftar Minat Potensial wisnus |
| AN-B3-19 | B3-43 | Penciri dan arah promosi destinasi Level 1 – Siap Jual |
| AN-B3-20 | B3-44 | Penciri dan arah promosi destinasi Level 2 – Berkembang |
| AN-B3-21 | B3-45 | Penciri dan arah promosi destinasi Level 3 – Bertumbuh |
| AN-B3-22 | B3-46 | Hubungan kesiapan destinasi dengan pendekatan dan intensitas promosi |
| AN-B3-23 | B3-48 | Aspek pertimbangan penetapan Fokus Destinasi |
| AN-B3-24 | B3-51 | Aturan klasifikasi DTW: Populer, Dikenal, Tumbuh |
| AN-B3-25 | B3-52 | Aturan dan label Daya Tarik Populer |
| AN-B3-26 | B3-53 | Aturan dan label Daya Tarik Dikenal |
| AN-B3-27 | B3-54 | Aturan dan label Daya Tarik Tumbuh |
| AN-B3-28 | B3-55 | Klasifikasi DTW terpisah untuk wisman dan wisnus |
| AN-B3-29 | B3-57 | Penjelasan popularitas dibanding nilai strategis Fokus Daya Tarik |
| AN-B3-30 | B3-67 | Matriks pencocokan minat wisatawan provinsi sasaran dengan destinasi |
| AN-B3-31 | B3-68 | Tabel hasil pencocokan pasar dan produk untuk pasar provinsi (wisnus) |
| AN-B3-32 | B3-74 | Penentuan aktivitas funnel tunggal atau kombinasi untuk tiap pasar |
| AN-B3-33 | B3-75 | Pengelompokan kanal promosi Above the Line (ATL) |
| AN-B3-34 | B3-76 | Pengelompokan kanal promosi Below the Line (BTL) |
| AN-B3-35 | B3-77 | Pengelompokan kanal promosi Through the Line (TTL) |
| AN-B3-36 | B3-78 | Pemilihan fokus kanal promosi per aktivitas funnel |
| AN-B3-37 | B3-79 | Struktur kanal distribusi langsung dan tidak langsung |

Kolom yang diisi tim: `hasil_analisis_insight`, `implikasi_atau_rekomendasi`, `status_analisis` (Belum diisi / Draf / Menunggu tinjauan / Final), `penulis_peneliti`, dan `tanggal_diperbarui`.

Selain itu, tabel pencocokan dan kanal yang masih kosong (`pencocokan_provinsi_destinasi_v1`, `kanal_promosi_distribusi_v1`) menunggu keputusan tim. `klasifikasi_popularitas_dtw_v1` sudah terisi 36 baris dan funnel Rusia sudah ditetapkan pada tahap Inspirasi & Pertimbangan untuk wisatawan liburan murni (26 Desember 2026).

### 6.3 Data internal Kemenpar yang belum tersedia secara publik

Daftar final permintaan data ke Kemenpar ada di bagian 3 `docs/cetak_biru_aplikasi_baru.md` (20 butir utama/prioritas dan 4 butir opsional). Sebagian butir sudah terpenuhi sebagian dari sumber publik (lihat `docs/hasil_cari_publik_kemenpar.md` dan `data/ekstraksi_publik_kemenpar.csv`). Yang masih belum tersedia atau hanya tersedia sebagian antara lain:

- kinerja kanal digital/kanal promosi per negara;
- target angka KPI kampanye pemasaran (A4);
- Renja Deputi Bidang Pemasaran (A2, belum ditemukan di publik);
- laporan evaluasi program, kegiatan promosi, dan evaluasi komunikasi pemasaran (B2, B3);
- hasil koordinasi fokus produk dengan Deputi Pengembangan Produk (C2);
- masukan dan aspirasi dinas pariwisata daerah (C1);
- daftar mitra agen perjalanan dan tour operator, data Badan Otorita, dan laporan kanal distribusi (D1–D3);
- hasil tabulasi PES untuk kota tempat tinggal, frekuensi kunjungan, jumlah anggota rombongan, dan pemakaian paket wisata (C5).

Data sekunder yang tidak tersedia (demografi PES yang tidak ditanyakan, komunitas, operator, eksposur media, konektivitas antarprovinsi multi-moda, direktori ASITA) ditandai `belum ada data`.

### 6.4 Item tertunda yang tidak boleh dikerjakan tanpa perintah eksplisit Galih

- Mengirim daftar permintaan data ke Kemenpar (daftar siap, tetapi pengirimannya menunggu Galih).
- Menetapkan funnel dan minat terpilih untuk Rusia.
- Merumuskan pesan kunci per negara (Galih akan merumuskannya sendiri).
- Crawling atau pengambilan data baru, termasuk pelengkapan data lanjutan yang pernah ditunda Galih.
- Memakai salinan lokal LAKIN Deputi Pemasaran 2024 dan LAKIN Asdep Strakom 2025.
- Mengubah, memulihkan, atau menghapus aplikasi lama maupun isi Trash Teable.
- Membuat repositori remote atau mengunggah repositori ini ke layanan Git tanpa persetujuan Galih.

### 6.5 Pembaruan posisi per 25 Desember 2026

Bagian 6.1 dan 6.2 menggambarkan posisi saat brief disusun (23 Desember 2026). Sejak itu:

- **`analisis_tim_peneliti_v1`:** `AN-B2-01` s.d. `AN-B2-05` terisi dari masukan Galih dan berstatus **Draf** (tanggal diperbarui 24 Desember 2026). `AN-B2-06` s.d. `AN-B2-08` dan seluruh 37 butir Bab III masih **Belum diisi**. Salinan terbaru ada di `data/analisis_tim_peneliti_v1.csv` dan `docs/arsip-analisis/analisis_tim_peneliti_v1_status_2026-12-25.md`.
- **Rekomendasi operasional** dari masukan Galih dipisahkan dari Bab II dan diparkir untuk Bab III: 16 butir di `docs/arsip-analisis/catatan_rekomendasi_bab3_galih.md`.
- **Segmentasi per negara (2.3):** posisi pagi 25 Desember 2026: analisis Malaysia oleh Galih selesai (3 bagian); profil 11 butir Singapura siap dan menunggu analisis Galih. Posisi terbaru ada di bagian 6.6.
- **Aturan tahap analisis:** basis data 2024 diperkuat 2025–2026; konsensus lama tinggal ASEAN T-019 (Opsi A); pemisahan *benchmark* pencarian penerbangan Amadeus dan *Intention Index* (*Search Volume*); templat baku 11 butir *Pertanyaan Inti Segmen Pasar*.
- **Dashboard:** status seluruh aplikasi dan keputusan desain tercatat di `docs/progres_dashboard.md`.

### 6.6 Pembaruan posisi per 25 Desember 2026, pukul 09.16 WIB

- **Segmentasi per negara (2.3, terkait `AN-B2-06`):** **5/15 negara fokus selesai**: 1. Malaysia, 2. Singapura, 3. Australia, 4. Tiongkok, 5. India. Analisis keempat negara setelah Malaysia disetujui atau disimpan Galih pada 25 Desember 2026, masing-masing dengan penekanan khusus: Singapura (promo *last-minute deals*), Australia (selancar dan *diving*, prioritas kemitraan maskapai, segmen matang/senior dan keluarga matang, wisata budaya), Tiongkok (*dual destination* dengan *hub destination* Malaysia/Kuala Lumpur dan Singapura), dan India (*bleisure* dengan *extended promotion* dari destinasi bisnis ke destinasi liburan, misalnya Jakarta + Yogyakarta atau Surabaya + Bali).
- **Jeda:** setelah menyimpan analisis India, Galih meminta pekerjaan dijeda ("Simpan dan pause pekerjaan"). Pekerjaan dilanjutkan dari negara fokus **#6 Jepang**. Sisa 10 negara: Jepang, Korea Selatan, Inggris, Jerman, Belanda, Prancis, Amerika Serikat, Arab Saudi, Uni Emirat Arab, dan Rusia.
- **Status Teable:** `AN-B2-01` s.d. `AN-B2-05` tetap **Draf**; `AN-B2-06` dan butir lainnya tetap **Belum diisi** menurut catatan terakhir. Teable dan Google Drive tidak diubah saat pembaruan ini.
- **Rekomendasi Bab III:** 16 butir tetap diparkir; arahan Bab III dari 5 negara tersimpan di `docs/arsip-analisis/analisis_segmen_negara_galih.md` dan belum diberi nomor lanjutan.
- **Arsip:** analisis 5 negara ada di `docs/arsip-analisis/analisis_segmen_negara_galih.md`; profil 11 butir ada di `docs/arsip-analisis/profil_singapura_11_butir.md`, `profil_australia_11_butir.md`, `profil_tiongkok_11_butir.md`, dan `profil_india_11_butir.md`.
- **Serah terima ke platform lain:** Galih akan berpindah platform AI dan meminta fungsi Chief Bot diduplikasi lebih dahulu oleh platform penerus. Panduannya ada di `BRIEF_PENERUS_CHIEF.md`, dan *skill* proyek disalin ke `skills/`.
- **GitHub:** repositori lokal belum memiliki remote; pembaruan di-*commit* secara lokal dan pengunggahan menunggu Galih menentukan repositori tujuan.

---

## 7. Panduan Prompt Awal untuk Platform AI Baru

Untuk platform penerus Chief Bot, gunakan prompt siap tempel pada bagian 7 [`BRIEF_PENERUS_CHIEF.md`](BRIEF_PENERUS_CHIEF.md). Platform AI penerus membentuk dan mengonfigurasi ketujuh bot (**Chief, Library, Grafis, Statistisi, Strategist, Writer, Desainer**) sesuai folder [`bots/`](bots/) dan [`BRIEF_PENERUS_CHIEF.md`](BRIEF_PENERUS_CHIEF.md) bagian 0A, lalu menunggu konfirmasi Galih sebelum melanjutkan tugas proyek. Ketentuan ini merupakan prasyarat yang ditetapkan Galih pada 26 Desember 2026. Prompt di bawah adalah versi sebelumnya.

Salin blok berikut sebagai pesan pertama kepada asisten AI di platform baru, lalu lampirkan atau unggah repositori ini.

```text
Anda adalah asisten proyek konsultansi "Strategi Pemasaran Pariwisata Indonesia" untuk klien Kementerian Pariwisata (Kemenpar). Pemilik dan pengambil keputusan proyek adalah Galih.

Baca lebih dahulu berkas BRIEF.md di repositori terlampir, lalu docs/cetak_biru_aplikasi_baru.md dan data/katalog_teable_tff.json.

Konteks:
- Aplikasi "Strategi Pemasaran Pariwisata Indonesia" (Teable App Builder, appFSxPsMjKvP2BDoAW, Published v2, https://appfsxpsmjkvp2bdoaw.teable.app) mengikuti alur Pedoman Strategi Pemasaran Pariwisata Bab II dan Bab III (115 elemen B2-1 s.d. B3-83) dengan 16 menu.
- Data berada di base Teable "Tourism - Facts and Figures" (bsemLeX4HiUacV4SzTO): 173 tabel dalam 10 folder bernomor. Base cadangan bselnkmeUKyrFBKjHgT jangan disentuh.
- Posisi kerja saat ini (25 Desember 2026, 09.16 WIB): aplikasi sudah terbit dan base sudah rapi. Dari 45 butir analisis tim peneliti di tabel analisis_tim_peneliti_v1, AN-B2-01 s.d. AN-B2-05 berstatus Draf dan 40 butir lain masih "Belum diisi". Analisis segmen per negara (terkait AN-B2-06): 5/15 selesai (Malaysia, Singapura, Australia, Tiongkok, India); pekerjaan dijeda sebelum #6 Jepang. Lihat docs/log_progres_2026-12-25.md dan BRIEF_PENERUS_CHIEF.md. Galih akan menyampaikan analisisnya; tugas Anda merapikan dan menyimpannya tanpa mengubah makna, lengkap dengan sumber.

Aturan mengikat:
1. Hanya gunakan data proyek. Angka 2024 memakai BPS revisi 2024.
2. Sitasi gaya Vancouver ke dokumen asli, bukan Excel konversi. Selalu simpan sumber_resmi dan tautan_sumber.
3. Data yang tidak ada diberi label "belum ada data"; jangan mengarang angka.
4. Tanpa izin eksplisit Galih, jangan menghapus/mengubah Google Drive, tabel terverifikasi, base cadangan, aplikasi lama; jangan melakukan crawling baru.
5. 15 negara fokus (14 MarkPlus + Rusia); selalu tulis "Prancis". 18 destinasi = 13 prioritas + 5 tambahan.
6. Terapkan keputusan final di BRIEF.md bagian 3 (lama tinggal & belanja per malam ASEAN Opsi A beserta label metode, aturan jenis DTW, 476 titik DTW berkoordinat asli, proksi minat segmen, funnel awal 15 negara).
7. Jelaskan istilah rancangan dengan bahasa sederhana dan jangan menanyakan ulang hal yang sudah diputuskan.
8. Jangan menyimpan token, kunci API, atau kata sandi di repositori.

Konfirmasikan bahwa Anda sudah membaca BRIEF.md, ringkas posisi kerja dalam 3–5 kalimat, lalu tunggu arahan Galih.
```

---

## 8. Isi Repositori

| Berkas | Isi |
|---|---|
| `README.md` | Panduan cepat serah terima, cara memulihkan repositori, dan aturan keselamatan utama |
| `BRIEF.md` | Dokumen ini |
| `bots/` | Kapabilitas ketujuh bot (Chief, Library, Grafis, Statistisi, Strategist, Writer, Desainer) dan ringkasan tim |
| `docs/aset-visual-v2/` | Indeks, manifes, catatan teks pendamping, dan berkas visual tambahan Laporan Versi 2 |
| `docs/audit_bahasa_brief.py` | Audit bahasa portabel dan daftar kata yang tidak digunakan |
| `docs/log_progres_2026-12-27.md` | Log progres dan keputusan 27 Desember 2026 |
| `BRIEF_PENERUS_CHIEF.md` | Panduan platform AI penerus untuk menduplikasi fungsi Chief Bot sebelum melanjutkan pekerjaan |
| `docs/skills-dan-kapabilitas-chief.md` | Katalog *skill* proyek dan kapabilitas fungsional Chief Bot |
| `skills/` | Salinan *skill* kustom proyek: `analisis-konten-dokumen`, `laporan-resmi-indonesia`, `nilai-ekonomi-pasar-wisatawan` |
| `docs/cetak_biru_aplikasi_baru.md` | Cetak biru aplikasi baru, susunan 16 menu, dan daftar final permintaan data ke Kemenpar |
| `docs/prompt_app_baru_teable.txt` | Prompt pembangunan aplikasi baru di Teable App Builder |
| `docs/ringkasan_rpjmn_2025_2029.md` | Ringkasan bagian pariwisata RPJMN 2025–2029 |
| `docs/hasil_cari_publik_kemenpar.md` | Hasil penelusuran sumber publik Kemenpar |
| `data/katalog_teable_tff.json` | Katalog 173 tabel dan 10 folder base TFF beserta jumlah baris |
| `data/analisis_tim_peneliti_v1.csv` | 45 butir analisis tim peneliti, salinan kondisi Teable per 25 Desember 2026 |
| `docs/log_progres_2026-12-25.md` | Log progres pekerjaan per 25 Desember 2026 |
| `docs/progres_dashboard.md` | Progres pembuatan dashboard: status aplikasi dan keputusan desain |
| `docs/arsip-analisis/` | Arsip analisis peneliti: analisis segmen 5 negara oleh Galih, profil 11 butir Singapura, Australia, Tiongkok, dan India, 16 butir rekomendasi Bab III, status dan isi `analisis_tim_peneliti_v1` |
| `data/publik_indikator_pasar_v1.csv` | Indikator publik resmi (outbound, penduduk, PDRB/pengeluaran per kapita) |
| `data/kalender_event_ken_v1.csv` | Kalender KEN 2025–2026 |
| `data/ekstraksi_publik_kemenpar.csv` | Ekstraksi sumber publik Kemenpar per butir permintaan data |
| `geo/indonesia-38-provinsi-big-2026-ringan.geojson` | Batas 38 provinsi BIG Edisi 2026 Semester 1 (versi ringan untuk web) |
| `geo/source-big-2026.json` | Keterangan sumber dan pengolahan GeoJSON BIG |
| `.gitignore` | Daftar berkas yang tidak dilacak Git |

---

### 6.7 Pembaruan Posisi Proyek & Keputusan Mengikat (26 Desember 2026, malam WIB)

1. **Bab II dan Bab III 3.0–3.3 (15/15 Negara) Rampung Dikunci:**
   - Seluruh 15 negara pasar sasaran (Malaysia #1 s.d. Rusia #15) telah selesai ditinjau dan dikunci Galih pada 26 Desember 2026, termasuk keputusan final tahap *marketing funnel*, penyaringan OOH 4 kriteria (5 negara selektif TTL; 10 belum menjadi prioritas), pengurangan ATL murni ke TTL, BTL→TTL, kehadiran di pencarian AI, *famtrip* TA/TO 3 tingkat, kemitraan aplikasi minat khusus, peta platform pesan & *newsletter* (`DT-MSG-01` s.d. `DT-MSG-15`), serta kerangka waktu tunggu pemesanan (*lead time*) dan waktu terbaik promosi untuk seluruh 15 negara.
   - Tabel Teable `analisis_tim_peneliti_v1` (`tblWcynPfwViEoHvdxV`) kini berisi **56 baris** (seluruhnya berstatus `Draf`), mencakup `AN-B2-01` s.d. `AN-B2-08`, `AN-B2-06-GBR` s.d. `AN-B2-06-RUS`, `AN-B2-KOMP-01`, dan `AN-B3-01` s.d. `AN-B3-39` (termasuk `AN-B3-38` konsolidasi final 15 negara dan `AN-B3-39` kerangka *lead time* & waktu promosi).
   - Tabel Teable `data_tambahan_segmen_pasar_v1` (`tblLJLZwJSOE6oPSipI`) kini berisi **157 baris** termasuk `DT-MSG-01` s.d. `DT-MSG-15`.
2. **Aturan Nada Konsultan Halus (26 Desember 2026):**
   - Seluruh analisis, rekomendasi, dan dokumen laporan proyek Kemenpar menggunakan bahasa saran dan pertimbangan terbuka (*Pertimbangkan untuk*, *sebaiknya*, *dapat dipertimbangkan*, *direkomendasikan*), bebas dari kata imperatif atau kaku, dengan penjelasan singkat saat nama platform asing pertama kali disebut dan ejaan baku **Prancis**.
3. **Struktur Laporan Disepakati Bersama Kemenpar (26 Desember 2026):**
   - **TIDAK mengerjakan Bab IV** seperti di dokumen Pedoman.
   - Struktur laporan mengikuti **format Laporan Versi 1 (Laporan 15 Desember 2026, ID Google Drive `1xsGq0BARm-2uSp1_r1wtTgE3MQiOCyS7`)**, dan ide pesan promosi tidak diminta eksplisit di Bab III Pedoman.
4. **Syarat Paritas Penuh Laporan ↔ Aplikasi Teable (arahan Galih, 26 Desember 2026):**
   - Aplikasi yang dibuat di Teable (`appFSxPsMjKvP2BDoAW`) perlu menghasilkan konten dan *insight* yang **sama persis** dengan laporan serta hasil telaah bersama.
   - Semua yang ada di laporan — termasuk **data, gambar, grafis, ilustrasi, serta penjelasan/analisis/*insight* dari tim penyusun** — dapat **diakses DAN diedit** di dalam aplikasi Teable.

### 6.8 Daftar Kerja Lanjutan Setelah Bab III 3.3 (Diperbarui 26 Desember 2026, pukul 22.51 WIB)

Daftar kerja berikut diperbarui sesuai arahan Galih pada 26 Desember 2026 pukul 22.50–22.51 WIB, dengan penambahan Langkah 4 baru (desain & pengembangan elemen visual pendukung dokumen) di antara verifikasi temuan revisi tim dan penyusunan naskah Laporan Versi 2. Galih menyampaikan bahwa Langkah 1 akan dikerjakan lebih dahulu.

1. **Penyelarasan Pasar Nusantara (wisnus) di Bab III 3.3 — SELESAI (disetujui Galih, 26 Desember 2026 pukul 23.01 WIB):** merapikan pemetaan kanal promosi, distribusi, dan waktu promosi wisnus agar setara dengan 15 negara wisman. Hasilnya dicatat di Teable `analisis_tim_peneliti_v1` sebagai `AN-B3-40` (`recRO8Z8RX8NuyNj9Dk`, konsolidasi final 10 pilar, funnel terpisah, distribusi, aplikasi khusus, dan platform pesan) dan `AN-B3-41` (`recx1po4G3FSehQCmWd`, kerangka waktu tunggu pemesanan dan opsi jendela waktu promosi wisnus), keduanya berstatus `Draf`. Data publik pendukung tercatat sebagai `DT-IDN-05` s.d. `DT-IDN-20` di `data_tambahan_segmen_pasar_v1`. Total `analisis_tim_peneliti_v1` = 58 baris dan `data_tambahan_segmen_pasar_v1` = 173 baris. Arsip: `docs/arsip-analisis/konsolidasi_final_wisnus_bab3_dan_waktu_promosi.md`.
2. **Penguncian 3 tabel klasifikasi di Teable — SELESAI (Galih menyetujui opsi "Isi lengkap 76 baris (wisman, wisnus, minat) & kunci 3 tabel", 26 Desember 2026):** `klasifikasi_pasar_minat_v1` = **76 baris** (15 negara wisman: 7 Utama + 8 Potensial, seluruhnya tetap Fokus Pasar; 38 provinsi wisnus: 5 Utama + 33 Potensial; 14 minat wisman: 5 Utama + 9 Potensial, dengan posisi 5 ceruk Pariwisata Naik Kelas sebagai opsi dari Kementerian Pariwisata dicatat di `alasan_tim`; 9 minat wisnus: 4 Utama + 5 Potensial, dengan Wisata Kuliner 43,60% dicatat sebagai minat pendamping dan Edukasi sebagai minat bawaan/melekat di `alasan_tim` tanpa baris tersendiri); `klasifikasi_kesiapan_destinasi_v1` = **18 baris** (13 destinasi prioritas mengikuti Draf Bab 3 v3 Tabel 3.4: 3 Siap Jual, 7 Berkembang, 3 Bertumbuh dengan istilah "Level 3 – Bertumbuh / Rintisan" di `alasan_tim`; 5 destinasi tambahan tetap `Belum ditetapkan` sebagai masukan tim kepada Kementerian Pariwisata; `level_kesiapan_existing` tidak diubah; `penciri_destinasi` dan `arah_promosi` diisi dari AN-B3-19 s.d. AN-B3-21); `klasifikasi_popularitas_dtw_v1` = **36 baris** (18 DTW × wisman/wisnus dari volume pencarian Semrush: wisman 8 Populer, 9 Dikenal, 1 Tumbuh; wisnus 11 Populer, 6 Dikenal, 1 Tumbuh, dengan anomali kata kunci "pulau gili" ditandai). Skema kolom tidak diubah dan tidak ada baris yang dihapus. Ketiga tabel tidak memiliki opsi status "Disetujui"/"Ditetapkan"/"Final", sehingga penguncian dilakukan dengan mengisi nilai klasifikasi versi 2.
3. **Verifikasi 2 temuan menarik dari revisi tim (opsional) — SELESAI (keputusan Galih, 26 Desember 2026 pukul 23.54 WIB):** sumber asli *Laporan Brand Monitoring 2024* dan perbandingan BAI 2024→2025 telah ditelusuri. **Temuan 2 (perbandingan BAI 2024→2025)** dapat dikutip dengan rujukan resmi Renstra Deputi Bidang Pemasaran 2025–2029 hlm. 9 (baseline 2024: India 2,38; Australia 2,11; Tiongkok 2,08) serta Laporan BAI 2025 hlm. 34 (perbedaan sampel dan kriteria responden) dan hlm. 50 (BAI 2025: India 3,08; Tiongkok 2,67; Australia 2,03), tanpa angka persepsi 2024 per negara yang belum ditemukan sumber primernya. **Temuan 1 (*Laporan Brand Monitoring 2024*)** ditunda sampai berkas primer diterima dari tim; bila pola kanal informasi per negara ingin dipaparkan, dapat dipakai angka resmi Laporan BAI 2025. Arsip: `docs/arsip-analisis/verifikasi_brand_monitoring_dan_bai_26des2026.md`.
4. **Desain & pengembangan elemen visual pendukung dokumen (BARU, arahan Galih 26 Desember 2026 pukul 22.50–22.51 WIB):** merancang desain yang menarik dan profesional untuk setiap komponen penting dokumen — meliputi grafik, *figure*, ilustrasi, spektrum, kuadran, diagram, peta, dan tabel — yang dapat dikerjakan bersama `@Grafis` (grafik dan tabel data) serta `@Desainer` (diagram dan ilustrasi konseptual). Seluruh elemen visual ini disiapkan agar dapat dilihat langsung di aplikasi Teable sekaligus dapat diunduh.
5. **Penyusunan & audit naskah Laporan Versi 2:** mengikuti struktur Laporan Versi 1 yang disepakati Kemenpar (tanpa Bab IV Pedoman), memakai seluruh keputusan final bernada konsultan halus, terintegrasi dengan elemen visual Langkah 4, lalu diaudit sitasi, rujukan Kemenpar, dan mutunya.
6. **Pembaruan Aplikasi Teable menuju paritas penuh dengan laporan:** memastikan seluruh data, elemen visual yang dapat diunduh, serta analisis tim tampil persis seperti laporan sekaligus dapat diakses dan diedit di aplikasi (termasuk perapihan ejaan nama negara menjadi `"Prancis"` di aplikasi Kinerja).

Status per 26 Desember 2026 pukul 23.54 WIB: **Langkah 1 (Penyelarasan Pasar Nusantara di Bab III 3.3)**, **Langkah 2 (Penguncian 3 tabel klasifikasi di Teable)**, dan **Langkah 3 (Verifikasi 2 temuan menarik dari revisi tim, opsional)** sudah selesai. Langkah aktif berikutnya: **Langkah 4 (Desain & pengembangan elemen visual pendukung dokumen)**.

### 6.9 Pembaruan Posisi Proyek, Status Visual, dan Aturan Global (27 Desember 2026, WIB)

**Status Langkah 4 (Desain & pengembangan elemen visual pendukung dokumen), per 27 Desember 2026 pukul 20.00 WIB:**
- **70 visual aktif:** Gelombang 1 = 11 visual (V-19, V-23, V-26, V-27, V-30, V-32, V-39, V-41, V-51, V-54, V-55); Gelombang 2 = 49 visual, termasuk V-38a–V-38g; Gelombang 3 = 10 visual (V-01–V-03 dan V-58–V-64).
- V-08 digabungkan ke V-07. V-65 (Realisasi Biaya / Bab VII) disimpan di arsip dan tidak masuk Laporan Versi 2 saat ini.
- **Langkah berikutnya:** Langkah 5 (penyusunan & audit naskah Laporan Versi 2, Bab I–VI) dan Langkah 6 (pembaruan aplikasi Teable menuju paritas penuh).
- Aset visual dikerjakan di folder kerja `/workspace/aset-visual-v2/` (`gelombang-1/`, `gelombang-2/`, `gelombang-3/`). Salinan manifes, catatan teks pendamping, serta berkas visual tambahan V-38a–V-38g tersedia di `docs/aset-visual-v2/`. Blueprint desain visual: `docs/arsip-analisis/blueprint_desain_visual_laporan_v2_26des2026.md`.
- Pembaruan 27 Desember 2026: PNG dan JPG V-22 dirender ulang dari SVG terbaru (3.600 × 2.266 piksel, 300 DPI); V-25 tetap berupa grafik batang horizontal dengan titik pembanding wisman (3.600 × 2.448 piksel).

**Aturan global 26–27 Desember 2026 (berlaku untuk seluruh visual, tabel, analisis, dan naskah laporan):**
1. **Nada konsultan (26 Desember 2026):** seluruh analisis, rekomendasi, visual, tabel, dan naskah memakai rumusan yang memberi saran dan opsi ("sebaiknya", "dapat dipertimbangkan", "direkomendasikan"), agar keputusan akhir tetap berada di tangan tim Kementerian Pariwisata. Kata imperatif, kata yang menyatakan paksaan, serta kata kerja yang menutup opsi lain tidak digunakan, termasuk bentuk turunannya. Istilah, platform asing, dan akronim dijelaskan singkat pada kemunculan pertama.
2. **Rumusan saran (27 Desember 2026):** gunakan "Pertimbangkan untuk" atau "Dapat dipertimbangkan untuk" sebagai pengganti bentuk pasif dari kata kerja menyarankan. Untuk hal yang kurang tepat, gunakan "Belum sesuai" atau "Belum menjadi prioritas".
3. **Pilihan tindakan (27 Desember 2026):** gunakan **"Opsi"** pada judul tabel, visual, judul kolom, maupun naskah (misalnya "Opsi Jendela Waktu Promosi ..."), menggantikan kata benda dan kata kerja untuk rancangan yang diajukan.
4. **Istilah dan subjudul anti-AI-slop (27 Desember 2026):** gunakan "Kriteria" untuk tahap kelayakan dan "pintu masuk" untuk makna harfiah; gunakan "Tautan Pelacakan" atau "Penghubung" untuk keterkaitan antarelemen. Metafora klise untuk kedua makna tersebut tidak digunakan. Subjudul atau label setengah kalimat diganti istilah lugas 1–2 kata, seperti "Alur Promosi Luas – Terpadu", "Indikator Capaian", atau "Indikator Evaluasi".
5. **Judul, subjudul, dan judul kolom (27 Desember 2026):** ringkas, lugas, dan efektif. Gunakan istilah langsung seperti "Keterangan", "Pihak Terkait", atau "Opsi Tindak Lanjut"; hindari frasa bertele-tele yang diawali keterangan alasan atau diakhiri keterangan pertimbangan.
6. **Wisata kuliner dan Wisata Gastronomi (27 Desember 2026):** "kuliner" dipakai untuk wisata kuliner biasa sebagai motivasi sekunder atau minat pendamping. **"Wisata Gastronomi"** adalah istilah baku untuk segmen minat khusus yang menjadikan pengalaman makanan sebagai motivasi utama perjalanan. Penambahan kata "mewah" pada nama segmen tersebut tidak digunakan. Rincian definisi dan sitasi ada pada bagian Minat Khusus.
7. **Koordinasi lintas pihak:** istilah bahasa Inggris untuk status tertunda tidak digunakan. Butir di luar kewenangan langsung Kementerian Pariwisata ditulis sebagai butir yang optimalisasi atau perbaikannya memerlukan koordinasi dengan pihak lain.
8. **Tujuh aturan desain visual editorial:** (1) tanpa metodologi di dalam gambar — metodologi ditempatkan sebagai teks pendamping tepat di bawah grafik, dengan pengingat khusus untuk V-15 dan V-28; (2) tanpa gaya AI slop; (3) tanpa kicker (label kecil di atas judul); (4) tanpa subjudul penjelas di bawah judul; (5) judul singkat berwarna hitam pekat `#000000`; (6) palet pastel konsisten dengan teks gelap berkontras tinggi; (7) catatan kaki tanpa nama laporan dan hanya memuat sumber publik resmi — tanpa nama tabel Teable, nama berkas internal, atau catatan pembersihan basis data.
9. **Ejaan:** selalu tulis **"Prancis"** sesuai ejaan baku Bahasa Indonesia.

Daftar lengkap kata yang tidak digunakan tersimpan dalam skrip audit portabel `docs/audit_bahasa_brief.py`. Dari folder utama repositori, jalankan `python3 docs/audit_bahasa_brief.py --daftar` untuk melihat daftar tersebut, atau `python3 docs/audit_bahasa_brief.py <berkas>` untuk memeriksa naskah. Nama teknis tabel dan berkas yang sudah ada dipertahankan agar rujukan tetap berfungsi.

**Keputusan khusus Gelombang 2:**
- **V-25:** grafik batang horizontal dengan titik pembanding wisman; kotak keterangan "1,20 miliar perjalanan wisnus (2025)"; jumlah persentase 11 kegiatan wisnus mencapai 157,72%.
- **V-44:** dibingkai sebagai contoh opsional alur TTL dan BTL yang dapat disesuaikan oleh tim Kementerian Pariwisata.
- **V-45:** dua panel dengan kata *Funnel* ditulis miring: "*Funnel* Konversi" serta "Indikator Evaluasi" dan "Waktu Evaluasi".
- **V-53:** judul "Opsi Jendela Waktu Promosi Pasar Nusantara menurut Jenis Perjalanan" dan kolom "Opsi Jendela Promosi".
- **V-56:** judul "Strategi Pemasaran dan Koordinasi Lintas Kementerian dan Lembaga"; kolom "Butir Strategi", "Pasar Terkait", "Keterangan", "Pihak Terkait", dan "Opsi Tindak Lanjut".

### 6.10 Posisi dan Keputusan Terkini (27 Desember 2026, pukul 20.00 WIB)

Bila terdapat perbedaan dengan catatan sebelumnya, keputusan pada bagian ini dan aturan global pada bagian 6.9 yang berlaku.

**Cakupan Laporan Versi 2.** Laporan saat ini mencakup **Bab I–VI**: Bab I Pendahuluan, Bab II Analisis Situasi Pemasaran Pariwisata, Bab III Formulasi Strategi Pemasaran Pariwisata, **Bab IV Monitoring dan Evaluasi Strategi Pemasaran Pariwisata**, Bab V Ringkasan Eksekutif, dan Bab VI Penutup. **Bab VII (Realisasi Biaya) beserta visual V-65 disimpan dalam arsip dan tidak masuk laporan saat ini.** Bab IV Laporan Versi 2 berbeda dari Bab IV dokumen Pedoman, yang tetap tidak dikerjakan.

**Tahun Data (keputusan Galih, 27 Desember 2026).**
- **Bab II (Analisis Situasi):** analisis utama tetap menggunakan baseline **data 2024**, termasuk **13.886.678** wisatawan mancanegara menurut BPS revisi 2024. Di **akhir Bab II**, dibuat **subbab terpisah untuk pengayaan data 2025 dan 2026** guna menilai perkembangan dan memverifikasi tren.
- **Bab III (Strategi Pemasaran):** data **2025 dan 2026** dapat digunakan secara langsung untuk memperbaiki implementasi strategi pada tahun **2027**.
- Tahun setiap angka tetap disebutkan. Keputusan ini menggantikan pengaturan tahun data sebelumnya.

**Minat Khusus — Lima Segmen Pariwisata Naik Kelas.**
- **Posisi:** analisis tambahan pada Bab III, tepat setelah pembahasan Minat Utama dan Minat Potensial.
- **Lima segmen:** **Wisata Gastronomi**, **Bahari**, **Kebugaran (*Wellness*)**, **Wastra**, serta **Seni dan Desain**, sesuai Strategi Pivot 2026 Kementerian Pariwisata (31 Juli 2026, hlm. 8).
- **Penyajian:** sisi permintaan ditulis secara deskriptif, tanpa tabel atau grafik utama permintaan. Sajian data berfokus pada sisi penyediaan/penyedia melalui **V-38f** (sebaran penyedia menurut provinsi) dan **V-38g** (profil contoh penyedia).
- **Inventaris:** **466 entri di 18 provinsi** = Bahari **124** + Wisata Gastronomi **197** + Kebugaran **85** + Wastra **46** (tanpa DTW-598; DI Yogyakarta 4 tempat) + Seni dan Desain **14**. Inventaris ini merupakan hasil pemetaan, bukan sensus seluruh penyedia di Indonesia; satuan antarsegmen berbeda dan satu lokasi dapat tercatat pada lebih dari satu segmen.
- **Definisi dan sitasi:** wisata kuliner biasa (*culinary / rural-urban tourism*) merupakan motivasi sekunder atau minat pendamping wisata lain. **Wisata Gastronomi** (*gourmet / gastronomic / cuisine tourism*) merupakan wisata minat khusus dengan makanan sebagai motivasi utama perjalanan. Rujukan: **Hall & Sharples (2003, Bab 1, hlm. 9–10 & Figur 1.1; mengutip Hall & Mitchell, 2001a: 308)** dalam *Food Tourism Around the World* (ed. Hall, Sharples, Mitchell, Macionis, & Cambourne). Literatur tersebut mendefinisikan gastronomi berdasarkan motivasi perjalanan, bukan semata-mata harga.
- **Catatan BPS:** Statistik Pengeluaran Wisatawan Mancanegara 2025 (PES 2025), Lampiran 7, hlm. 120, memakai label **"Wisata Gastronomi / Culinary Tourism"** untuk kegiatan kuliner umum. Dalam laporan ini, kategori BPS tersebut dibaca sebagai wisata kuliner pendamping dan tidak digunakan sebagai ukuran khusus permintaan Wisata Gastronomi.
- **Sudut pandang:** paparkan fakta dan data mengenai daya tarik wisata sebagai bahan pertimbangan, disertai tantangan setiap segmen.

| Minat Khusus | Potensi | Tantangan |
|---|---|---|
| Wisata Gastronomi | Banyak makanan khas daerah yang dapat ditingkatkan menjadi produk berkualitas tinggi dan menarik bagi wisatawan. | Produk eksklusif menarik wisnus kelas menengah atas, terutama lapisan atas kelas menengah, tetapi pasarnya terbatas dan bergantung pada kemampuan ekonomi. Kelompok ini juga cenderung berwisata ke luar negeri. Bagi wisman, belum ada daya tarik Wisata Gastronomi setara daya tarik unggulan (*flagship*) yang mampu menarik wisatawan dari luar negeri untuk datang khusus menikmatinya. |
| Bahari | Negara kepulauan dengan lebih dari 17.000 pulau, garis pantai sangat panjang, dan keindahan alam bawah laut di seluruh Indonesia. | Akses menuju sebagian besar pulau masih sangat terbatas. |
| Kebugaran (*Wellness*) | Telah berkembang di sejumlah destinasi dan berpotensi terus tumbuh seiring meningkatnya perhatian pada kesehatan dan keinginan kembali ke alam. | Biaya relatif tinggi, pasar sempit, dan memerlukan kanal pemasaran khusus. |
| Wastra | Budaya yang sangat kaya dari ratusan suku bangsa, sebagian dengan tradisi seni busana dan tekstil, dapat menjadi alternatif daya tarik wisata. | Pasar sangat ceruk (*niche*). Dapat dipertimbangkan sebagai minat pendamping, terutama bagi wisatawan kelas atas. |
| Seni dan Desain | Kekayaan seni Indonesia dan daya tarik karya pengrajin yang kuat. | Pasar sangat ceruk dan biaya relatif tinggi. Dapat dipertimbangkan sebagai minat pendamping bagi wisatawan kelas atas. |

Kelima segmen dalam konteks Pariwisata Naik Kelas memerlukan biaya relatif lebih tinggi daripada wisata lain. Sasarannya diperkirakan sekitar **2–5% audiens dengan pendapatan tertinggi**; kisaran ini merupakan perkiraan analitis, bukan hasil pengukuran statistik. Pasarnya sempit, tetapi potensi pendapatannya tinggi. Kanal pemasaran dan upaya (*effort*) penjangkauannya berbeda dari segmen lain. Saat ini belum tersedia data yang akurat mengenai cara menjangkau segmen berpendapatan tinggi, sehingga kelima segmen ini dapat dipertimbangkan secara hati-hati dan bertahap, dengan membandingkan biaya serta upaya promosi terhadap hasilnya. Keputusan akhir berada pada Kementerian Pariwisata.

Arsip analisis: `docs/arsip-analisis/analisis_kelayakan_minat_khusus_kemenpar_v2.md`. Catatan Teable: `AN-B3-71` s.d. `AN-B3-76`.

**Aset, Database, dan Halaman Tim.**
- **70 visual aktif:** Gelombang 1 = **11**, Gelombang 2 = **49** (termasuk V-38f dan V-38g), Gelombang 3 = **10**. V-65 diarsipkan; V-08 telah digabungkan ke V-07. Sebanyak 63 visual awal (11 + 42 + 10) telah disetujui Galih; tujuh visual tambahan V-38a–V-38g dicatat sesuai status tinjauannya pada manifes.
- **Teable `analisis_tim_peneliti_v1`** (`tblWcynPfwViEoHvdxV`): **103 baris**, mencakup `AN-B3-01` s.d. `AN-B3-76` beserta analisis Bab II; **0 temuan audit bahasa**. Teable merupakan sumber data terkini; CSV awal di `data/` adalah salinan historis 25 Desember 2026.
- **Halaman Tim (Canvas):** [Rujukan Konten Laporan Versi 2](https://cursor.com/canvas/store-a4756e86-f112-4c33-b3e1-16732657ce7a/c8294fe7-7af7-49f2-a889-7fe5daa66965).
- **Repositori GitHub:** [galih2505/kemenpar](https://github.com/galih2505/kemenpar), branch `main`.
- **Langkah lanjutan:** sesuaikan naskah dengan pembagian tahun data di atas, lanjutkan penyusunan dan audit naskah Laporan Versi 2 (Bab I–VI), lalu perbarui aplikasi Teable menuju paritas penuh dengan laporan. Platform AI penerus memulai pekerjaan setelah ketujuh bot terbentuk dan Galih mengonfirmasinya.

**Pembaruan V-64 (28 Desember 2026).** V-64 kini berupa matriks ajudikasi 63 rekomendasi strategi dan ditempatkan pada **Bab V, subbab 5.5 Ajudikasi Materi dan Strategic Statement**, beserta justifikasinya. Sebelumnya, V-64 memuat 28 materi dan ditempatkan pada Bab VI. Hasil terbaru: 6 Diterima, 39 Diterima bersyarat, 1 Ditunda (R12), dan 17 Ditolak. Berkas tersedia di docs/aset-visual-v2/gelombang-3/V-64_matriks-ajudikasi-rekomendasi-63-butir.{csv,md,docx,svg,png,jpg}.

**Penyimpanan data ajudikasi di Teable (28 Desember 2026, 07.22 WIB).** Atas arahan Galih, matriks ajudikasi final 63 butir (`R01–R63`, `V-64`, Bab V subbab 5.5 Ajudikasi Materi dan Strategic Statement) disimpan di Teable base **Tourism - Facts and Figures** (`bsemLeX4HiUacV4SzTO`) pada tabel baru **`kem_rekomendasi_ajudikasi_63_v2`** (table ID `tblmTcsi1aJ8Yd3CVS8`) sebanyak **63 baris**: 6 Diterima, 39 Diterima bersyarat, 1 Ditunda (R12), dan 17 Ditolak. Tabel lama `kem_rekomendasi_ajudikasi_v1` (`tblmIBKpNobbDk61Lzv`, 26 butir sintesis Kemenpar 22 Oktober 2026) dibiarkan utuh. Kolom utama: `rek_id` (R01–R63, kolom utama), `urutan`, `bagian` (A–G), `rekomendasi`, `menpar_apr_2025`, `markplus_sep_2025`, `dentsu_2026`, `pivot_jul_2026` (centang asal dokumen), `penilaian_dan_alasan` (justifikasi lengkap), `opsi_status` (Diterima / Diterima bersyarat / Ditunda / Ditolak), `rujukan_bab_subbab`, `asal_butir` (Lampiran 57 butir / Tambahan V-64), `no_asli_lampiran`, `kode_visual` (V-64), `posisi_laporan` (Bab V, subbab 5.5), `sumber_resmi`, `tautan_sumber`. Setiap baris memuat `sumber_resmi` dan `tautan_sumber` sesuai aturan penyimpanan Teable proyek.
