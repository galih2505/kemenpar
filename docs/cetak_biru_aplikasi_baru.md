# Cetak Biru Aplikasi Baru dan Daftar Final Permintaan Data ke Kemenpar

Pedoman Strategi Pemasaran Pariwisata (Kementerian Pariwisata, Desember 2025), Bab II dan Bab III, 115 elemen (`B2-1` s.d. `B3-83`). Disusun 23 Desember 2026 (WIB) setelah penelusuran enam tahap tuntas.

Catatan kerja: seluruh pemeriksaan dilakukan dengan cara hanya membaca. Tidak ada tabel yang dibuat atau diubah di Teable dan tidak ada berkas yang diunggah ke Google Drive. Nama tabel baru pada bagian 2.3 masih berupa usulan.

## 1. Ringkasan Keputusan Final (6 Tahap, 115 Elemen)

### 1.1 Keputusan arsitektur

Galih memutuskan membangun **aplikasi baru dari nol**. Urutan menu aplikasi baru sejak awal mengikuti alur Pedoman: Bab II (analisis situasi, pasar wisatawan, produk pariwisata), lalu Bab III (penetapan fokus pasar, penetapan fokus produk, formulasi strategi).

- Data tetap diambil dari tabel data terverifikasi di Teable **Tourism - Facts and Figures** (`TFF`).
- Aplikasi lama **Kinerja Pariwisata Indonesia** v29 dibiarkan utuh sebagai rujukan dan tidak diubah.
- Bagian naskah analisis dan keputusan tim disiapkan agar bisa diisi dan disunting langsung oleh tim di aplikasi baru.

### 1.2 Hasil penelusuran per tahap

| Tahap | Bagian pedoman | Elemen | Siap/tampilan | Data Kemenpar | Data sekunder luar | Analisis tim |
|---|---|---|---:|---:|---:|---:|
| 1 | Bab II: Pengantar, 2.1, 2.2 | `B2-1` s.d. `B2-13` | 1 | 7 | 0 | 5 |
| 2 | Bab II: 2.3, 2.4 | `B2-14` s.d. `B2-32` | 8 | 1 | 8 | 2 |
| 3 | Bab III: Pengantar, 3.1, 3.1.A, 3.1.B | `B3-1` s.d. `B3-40` | 8 | 5 | 9 | 18 |
| 4 | Bab III: 3.2 | `B3-41` s.d. `B3-57` | 3 | 2 | 1 | 11 |
| 5 | Bab III: 3.3 Langkah 1 dan 2 | `B3-58` s.d. `B3-74` | 13 | 1 | 0 | 3 |
| 6 | Bab III: 3.3 Langkah 3 dan 4 | `B3-75` s.d. `B3-83` | 1 | 2 | 1 | 5 |
| **Total** | | **115** | **34** | **18** | **19** | **44** |

Angka dihitung dari kebutuhan utama tiap elemen menurut rancangan kerja. Setelah penelusuran, sebagian kebutuhan data sudah terpenuhi oleh dokumen yang ada (RPJMN, KEN 2025/2026) atau akan dilengkapi dari sumber publik resmi, seperti dirinci di bawah.

### 1.3 Keputusan data yang sudah dikunci Galih

| Keputusan | Isi | Akibat |
|---|---|---|
| RPJMN 2025–2029 | Perpres Nomor 12 Tahun 2025 di folder Drive *Kebijakan Pariwisata Indonesia* langsung dipakai. | Keluar dari daftar permintaan ke Kemenpar (`B2-6`, `B2-8`). |
| Kalender KEN 2025/2026 | Salinan lokal Katalog Karisma Event Nusantara 2026 (125 event, 38 provinsi), Daftar KEN 2025 (110 event), dan Kepmen KEN 2025 langsung dipakai untuk `B2-24`. | Kalender KEN tidak perlu diminta ke Kemenpar. |
| LAKIN Deputi Pemasaran | Salinan lokal Laporan Kinerja Deputi Pemasaran 2024 dan LAKIN Asdep Strakom 2025 **tidak dipakai** tanpa izin. | LAKIN Deputi Pemasaran tetap diminta resmi ke Kemenpar (`B2-9`, `B2-13`). |
| 15 negara fokus | 14 negara dari Tabel 3 MarkPlus ditambah Rusia. | Dipakai sebagai daftar negara sasaran di Bab III. |
| 18 destinasi | 13 destinasi prioritas Kemenpar (10 DPP + 3 Destinasi Pariwisata Regeneratif) ditambah 5 destinasi tambahan. | Dipakai pada bagian produk dan fokus destinasi. |
| Lama tinggal dan belanja per malam ASEAN | Memakai SKW L12 dan PES L14 dengan label metode. | Tetap berlaku di aplikasi baru. |
| Data yang tidak tersedia | Dibiarkan kosong dengan tanda `"belum ada data"`. Tidak dilakukan *crawl* baru tanpa izin. | Berlaku untuk semua bagian. |
| Data sekunder Tahap 3 | Hanya 4 data publik resmi yang dilengkapi: outbound negara (`B3-8`, UN Tourism), penduduk negara (`B3-9`, World Bank/UN), penduduk provinsi (`B3-29`, BPS), dan PDRB/pengeluaran per kapita provinsi (`B3-30`, BPS). | Kekurangan data sekunder lainnya ditandai `"belum ada data"`: demografi PES yang tidak ditanyakan, komunitas, operator, eksposur media, konektivitas antarprovinsi multi-moda, dan direktori ASITA. |

## 2. Arsitektur Menu dan Halaman Aplikasi Baru

### 2.1 Susunan menu

Menu disusun berurutan sesuai Pedoman. Istilah yang dipakai dibuat sederhana:

- **Halaman negara** berarti halaman yang menampilkan data dan analisis untuk satu negara asal wisman (misalnya Jepang).
- **Halaman provinsi asal** berarti halaman untuk satu provinsi asal wisnus.
- **Halaman minat** berarti halaman untuk satu jenis minat wisata (misalnya wisata bahari atau kuliner).
- **Tahapan pemasaran (funnel)** berarti urutan aktivitas dari membuat orang tahu, membuat orang mempertimbangkan, mendorong pembelian, sampai membuat wisatawan merekomendasikan.

| No. | Menu | Isi singkat |
|---|---|---|
| 1 | **Beranda dan Peta Pedoman** | Daftar 115 elemen beserta statusnya (siap, menunggu data Kemenpar, belum ada data, analisis tim). |
| 2 | **Bab II › 2.0 Analisis Situasi** | Rangkuman analisis situasi, kekuatan dan kelemahan, peluang dan ancaman, posisi dan pembeda Indonesia. |
| 3 | **Bab II › 2.1 Dokumen Strategis** | Visi, misi, arah kebijakan, sasaran, indikator kinerja, dan daftar rujukan dokumen. |
| 4 | **Bab II › 2.2 Evaluasi Kinerja Pemasaran Sebelumnya** | Capaian dan kendala, evaluasi komunikasi, pelaksanaan kegiatan promosi, faktor keberhasilan, target vs realisasi. |
| 5 | **Bab II › 2.3 Pasar Wisatawan (Segmentasi)** | Segmentasi geografis, demografis, psikografis, perilaku, dan Tabel 2.1. |
| 6 | **Bab II › 2.4 Produk Pariwisata: Destinasi** | Pemetaan 18 destinasi, jenis kegiatan wisata, event, masukan daerah, definisi dan kesiapan 4A. |
| 7 | **Bab II › 2.4 Produk Pariwisata: Daya Tarik Wisata** | Tiga jenis DTW, analisis pembeda, dan indikator popularitas DTW. |
| 8 | **Bab III › 3.0 Pengantar Formulasi Strategi** | Tiga kegiatan formulasi, pendekatan multi segment, pertimbangan target segmen, jadwal peninjauan. |
| 9 | **Bab III › 3.1.A Penetapan Fokus Pasar Wisman** | Enam faktor penilaian negara, Pasar Utama dan Potensial, Fokus Pasar, serta Minat Utama, Potensial, dan Fokus. |
| 10 | **Bab III › 3.1.B Penetapan Fokus Pasar Wisnus** | Lima faktor penilaian provinsi asal, Pasar Utama, Potensial, dan Fokus provinsi, serta minat wisnus. |
| 11 | **Bab III › 3.2 Penetapan Fokus Produk: Destinasi dan DTW** | Tiga tingkat kesiapan destinasi, Fokus Destinasi, tiga kelas popularitas DTW, Fokus Daya Tarik. |
| 12 | **Bab III › 3.3 Langkah 1: Pencocokan Pasar dan Produk** | Kerangka strategi dan matriks kecocokan minat dengan destinasi untuk negara dan provinsi. |
| 13 | **Bab III › 3.3 Langkah 2: Tahapan Pemasaran (Marketing Funnel)** | Empat aktivitas: Awareness, Consideration, Conversion, Advocacy. |
| 14 | **Bab III › 3.3 Langkah 3: Kanal Promosi** | Pengelompokan kanal ATL, BTL, dan TTL serta fokus kanal per aktivitas. |
| 15 | **Bab III › 3.3 Langkah 4: Kanal Distribusi** | Kanal langsung (direct) dan tidak langsung (indirect), digital, agen perjalanan, Badan Otorita. |
| 16 | **Panel Sunting Tim (Editor)** | Tempat tim menulis dan mengubah naskah analisis, klasifikasi, serta keputusan, lengkap dengan riwayat perubahan. |

### 2.2 Rincian per menu

Keterangan tanda: **"menunggu data Kemenpar"** berarti bagian itu disiapkan tempatnya, tetapi isinya baru diisi setelah data dari Kemenpar diterima. **"belum ada data"** berarti data memang tidak tersedia dan dibiarkan kosong.

| Menu | (a) Elemen pedoman | (b) Sumber tabel Teable TFF / dokumen yang dipakai ulang | (c) Bisa diedit langsung oleh tim | (d) Menunggu data Kemenpar / belum ada data |
|---|---|---|---|---|
| 1. Beranda dan Peta Pedoman | Semua `B2-1` s.d. `B3-83` | Rancangan kerja dan catatan keputusan penelusuran | Status tiap elemen dan catatan tim | — |
| 2. Bab II › 2.0 Analisis Situasi | `B2-1`, `B2-2`, `B2-3`, `B2-4`, `B2-5` | Pembanding pesaing yang sudah ada; draf olahan tim 5 Des 2026 di folder *Bab 2 Renstra Pemasaran Pariwisata* sebagai bahan awal | Rangkuman analisis situasi, kekuatan dan kelemahan, peluang dan ancaman, posisi dan pembeda | Catatan kemitraan pemasaran (`B2-2`, tambahan): menunggu data Kemenpar |
| 3. Bab II › 2.1 Dokumen Strategis | `B2-6`, `B2-7`, `B2-8` | Renstra Kemenpar 2025–2029, Renstra Deputi Bidang Pemasaran 2025–2029 (IKSP Deputi, IKSK Asdep), RPJMN 2025–2029 (Perpres 12/2025), `stat_kementerian_pemasaran`, `ref_kpi_v1` (definisi KPI, target belum ada), `m01_sumber_dokumen` | Ringkasan arah kebijakan dan catatan tim | RKP, Renja Deputi, perjanjian kinerja, target angka KPI kampanye, RIPPARNAS, Rencana Induk Destinasi/ITMP, catatan rapat koordinasi: menunggu data Kemenpar |
| 4. Bab II › 2.2 Evaluasi Kinerja Pemasaran Sebelumnya | `B2-9`, `B2-10`, `B2-11`, `B2-12`, `B2-13` | Capaian dan kendala 2024 serta evaluasi citra/BAI 2024 (Renstra Deputi), Evaluasi Strategi Pemasaran 2025 (`02. Materi Markplus 2025.pdf`), `04. Materi Strategi Pivot 2026.pdf`, `05. Sintesis Dokumen Strategi Pemasaran Pariwisata.pptx`, `stat_kementerian_pemasaran`, `kem_bai_2025_negara` | Simpulan capaian, faktor keberhasilan, dan area perbaikan (`B2-12`, `B2-9`) | LAKIN Deputi Pemasaran, laporan evaluasi program dan komunikasi pemasaran: menunggu data Kemenpar. Pelaksanaan pameran, *sales mission*, kampanye digital, *joint promotion* (`B2-11`): menunggu data Kemenpar |
| 5. Bab II › 2.3 Pasar Wisatawan (Segmentasi) | `B2-14` s.d. `B2-20` | `stat_wisman`, `stat_wisnus_wisnas`, `seg_demografi_wisman_v1`, `seg_minat_pes_v1`, `ref_minat_tema_v1`, `kementerian_minat_per_negara_v1`, `profil_wisatawan_negara_v1`, `preferensi_segmentasi_14_pasar_v1`, `platform_info_wisatawan_v1`; PES Kemenpar 2012/2013 (data lama) | Tafsiran gaya hidup dan nilai wisatawan dari data minat (`B2-17`) | Pendapatan, pendidikan, status keluarga, kota asal wisman, kunjungan pertama/ulang dan ukuran rombongan terkini: belum ada data. Tabulasi PES yang tidak diterbitkan: opsional diminta ke Kemenpar |
| 6. Bab II › 2.4 Produk: Destinasi | `B2-21` s.d. `B2-29` | `ref_destinasi`, `m04_destinasi`, `destinasi_indikator_4a`, `skor_kesiapan_4a_v1`, `seg_minat_pes_v1` (wellness 24,75% nasional 2025), `dtw_minat_v1`, `stat_tsa` (jasa agen perjalanan), Katalog KEN 2026 dan Daftar KEN 2025 | Penjelasan kaitan kesiapan destinasi dengan intensitas promosi (`B2-28`) | Masukan dinas pariwisata daerah (`B2-25`): menunggu data Kemenpar. Direktori ASITA (`B2-23`), event daerah di luar KEN dan event internasional (`B2-24`), kategori kegiatan "event" tersendiri (`B2-22`): belum ada data |
| 7. Bab II › 2.4 Produk: Daya Tarik Wisata | `B2-30`, `B2-31`, `B2-32` | `ref_dtw_v1` (1.363 DTW), `destinasi_tempat_rating`, `dtw_sentimen_ringkasan_v1`, `google_trends_apac_dtw_v1`, `semrush_volume_entitas_v1`, `stat_odtw`, `analisis_sta_pasar_dtw` | Analisis pembeda antar destinasi berdasarkan DTW unggulannya (`B2-31`) | Publikasi perjalanan dan komunitas minat khusus: belum ada data |
| 8. Bab III › 3.0 Pengantar Formulasi Strategi | `B3-1` s.d. `B3-7` | RPJMN 2025–2029, Renstra Kemenpar, Renstra Deputi | Profil pasar sasaran gabungan, cara menimbang target segmen, jadwal peninjauan, aturan Utama/Potensial | Hasil *market intelligence* dan evaluasi pasar (`B3-5`): menunggu data Kemenpar |
| 9. Bab III › 3.1.A Fokus Pasar Wisman | `B3-8` s.d. `B3-26` | `stat_pengeluaran_wisman`, `f25_konektivitas_negara`, `stat_wisman`, `f03_kunjungan_bulanan`, `semrush_minat_liburan_volume_v1`, `minat_terpilih_negara_v1`, `kem_fokus_pasar_evolusi_v1`, `m03_negara` (15 negara fokus); outbound UN Tourism sebagian sudah ada di `stat_internasional_un_tourism_wttc` | Aturan dan daftar Pasar Utama/Potensial, Minat Utama/Potensial, bagan, rangkuman tren minat global | Dasar penetapan 15 negara fokus (`B3-17`) dan hubungan diplomatik serta kerja sama promosi per negara (`B3-12`): menunggu data Kemenpar. Komunitas global, operator tematik, eksposur media per minat (`B3-20`–`B3-22`): belum ada data |
| 10. Bab III › 3.1.B Fokus Pasar Wisnus | `B3-27` s.d. `B3-40` | `stat_wisnus_wisnas`, `f15_arus_wisnus_asal_tujuan`, `ref_provinsi_v1` | Aturan dan daftar Pasar Utama/Potensial provinsi, Minat Utama/Potensial wisnus | Fokus Pasar dan Fokus Minat wisnus dari Renstra/arahan Menteri (`B3-36`, `B3-40`): menunggu data Kemenpar. Konektivitas antarprovinsi multi-moda (`B3-31`), komunitas/operator/eksposur minat domestik (`B3-37`): belum ada data |
| 11. Bab III › 3.2 Fokus Produk | `B3-41` s.d. `B3-57` | `ref_destinasi` (18 destinasi), `ref_daya_tarik_minat_destinasi_v1` (kolom `level_kesiapan_pedoman`), `skor_kesiapan_4a_v1`, `ref_dtw_v1`, `destinasi_tempat_rating`, `dtw_sentimen_ringkasan_v1`, Renstra Kemenpar | Penetapan 3 tingkat kesiapan destinasi, penciri dan arah promosi tiap tingkat, pertimbangan Fokus Destinasi, 3 kelas popularitas DTW terpisah wisman dan wisnus, penjelasan popularitas vs nilai strategis | Koordinasi dengan Deputi Pengembangan Produk (`B3-41`) dan dasar penetapan resmi Fokus Destinasi (`B3-47`): menunggu data Kemenpar. Publikasi perjalanan dan komunitas untuk popularitas DTW (`B3-50`): belum ada data |
| 12. Bab III › 3.3 Langkah 1: Pencocokan Pasar dan Produk | `B3-58` s.d. `B3-68` | `kementerian_minat_per_negara_v1`, `minat_terpilih_negara_v1`, `ref_daya_tarik_minat_destinasi_v1`, `dtw_minat_v1`, `f09_preferensi_destinasi`, `f15_arus_wisnus_asal_tujuan`, `kem_kerangka_strategi_v1` | Matriks dan tabel hasil pencocokan provinsi wisnus × destinasi (`B3-67`, `B3-68`) | — |
| 13. Bab III › 3.3 Langkah 2: Tahapan Pemasaran | `B3-69` s.d. `B3-74` | `m09_tahap_funnel`, `p03_padanan_tahap_funnel`, `f22_funnel_negara`, `keputusan_funnel_pasar_v1` (15 baris, keputusan funnel 15 negara), `ref_kpi_v1` | Aktivitas funnel tunggal atau kombinasi per pasar (`B3-74`) | Catatan kegiatan penjualan (`B3-72`, digabung dengan `B2-11`): menunggu data Kemenpar |
| 14. Bab III › 3.3 Langkah 3: Kanal Promosi | `B3-75` s.d. `B3-78` | `f19_kanal_negara`, `strategi_taktik_pemasaran_v1` (`m11_kanal` saat ini kosong) | Pengelompokan kanal ATL, BTL, TTL dan fokus kanal per aktivitas funnel | — |
| 15. Bab III › 3.3 Langkah 4: Kanal Distribusi | `B3-79` s.d. `B3-83` | `semrush_ota_brand_demand_v1`, `platform_info_wisatawan_v1` (`m10_mitra` saat ini kosong) | Struktur kanal distribusi langsung dan tidak langsung (`B3-79`) | Mitra agen perjalanan/tour operator offline (`B3-81`), Badan Otorita dan PNBP (`B3-82`), capaian penjualan/kanal distribusi (`B3-83`): menunggu data Kemenpar; bila tidak tersedia, belum ada data. Angka kinerja OTA/mitra (`B3-80`): belum ada data |
| 16. Panel Sunting Tim (Editor) | Semua elemen analisis tim (44 elemen) | Tabel sunting yang sudah ada: `interpretasi_halaman_v1`, `usulan_strategi_negara_v1`, `usulan_strategi_nusantara_v1`, `keputusan_funnel_pasar_v1`, `catatan_keputusan_strategi_v1`, `log_perubahan_data_v1` | Semua naskah analisis, klasifikasi, dan keputusan | Status ketersediaan data per elemen |

### 2.3 Tabel baru yang perlu disiapkan di Teable TFF

Tabel berikut **belum dibuat**. Nama di kolom pertama hanyalah usulan dan dapat diganti saat pembangunan.

| Usulan nama tabel | Isi | Elemen terkait |
|---|---|---|
| `publik_indikator_pasar_v1` | Empat data publik resmi Tahap 3: outbound dan penduduk per negara fokus, penduduk dan PDRB/pengeluaran per kapita per provinsi, lengkap dengan sumber dan tahun. Outbound yang sudah ada di `stat_internasional_un_tourism_wttc` cukup dirujuk, tidak disalin ulang. | `B3-8`, `B3-9`, `B3-29`, `B3-30`, `B3-35` |
| `klasifikasi_pasar_minat_v1` | Kelompok Utama, Potensial, dan Fokus untuk negara, provinsi asal, dan minat (wisman dan wisnus), beserta alasan tim. | `B3-6`, `B3-7`, `B3-14`–`B3-17`, `B3-23`–`B3-27`, `B3-33`–`B3-36`, `B3-38`–`B3-40` |
| `klasifikasi_kesiapan_destinasi_v1` | Penetapan tim atas 3 tingkat kesiapan (Siap Jual, Berkembang, Bertumbuh) untuk 18 destinasi, merujuk kolom `level_kesiapan_pedoman` yang sudah ada, serta penciri dan arah promosi tiap tingkat. | `B3-42`–`B3-46`, `B3-48`, `B3-49` |
| `klasifikasi_popularitas_dtw_v1` | Kelas popularitas DTW (Populer, Dikenal, Tumbuh), terpisah untuk wisman dan wisnus, beserta alasan tim. | `B3-50`–`B3-57` |
| `pencocokan_provinsi_destinasi_v1` | Matriks dan hasil pencocokan minat provinsi wisnus dengan destinasi. | `B3-67`, `B3-68` |
| `kanal_promosi_distribusi_v1` | Daftar kanal promosi dengan kelompok ATL/BTL/TTL, fokus kanal per aktivitas funnel, dan struktur kanal distribusi langsung/tidak langsung. | `B3-75`–`B3-83` |
| `kalender_event_ken_v1` | Event dari Katalog KEN 2026 dan Daftar KEN 2025 (salinan lokal). | `B2-22`, `B2-24` |
| `dokumen_strategis_evaluasi_v1` | Daftar rujukan dokumen strategis dan evaluasi beserta statusnya (tersedia, sebagian, menunggu Kemenpar), dan isian data Kemenpar setelah diterima. | `B2-6`–`B2-13`, `B3-5`, `B3-12`, `B3-17`, `B3-36`, `B3-40`, `B3-41`, `B3-47` |
| `status_elemen_pedoman_v1` | Status 115 elemen untuk Beranda dan Peta Pedoman. | Semua |

Naskah analisis tim dapat memakai tabel sunting yang sudah ada (lihat menu 16), sehingga tidak perlu tabel naskah baru kecuali diperlukan.

## 3. Daftar Final Permintaan Data ke Kemenpar (Siap Kirim/Salin)

RPJMN 2025–2029 dan kalender KEN 2025/2026 **tidak** dimasukkan karena salinan yang ada sudah disetujui untuk dipakai.

### A. Kebijakan dan Perencanaan

| No. | Data/dokumen yang diminta | Elemen terkait | Sifat |
|---|---|---|---|
| A1 | RKP Kemenpar (tahun berjalan/terbaru) | `B2-6`, `B2-8` | Wajib/Prioritas |
| A2 | Renja Deputi Bidang Pemasaran | `B2-8` | Wajib/Prioritas |
| A3 | Perjanjian kinerja Kemenpar, Deputi Bidang Pemasaran, dan Asdep di bawahnya, beserta target tahun berjalan | `B2-7` | Wajib/Prioritas |
| A4 | Target angka KPI kampanye pemasaran | `B2-7` | Wajib/Prioritas |
| A5 | RIPPARNAS dan Rencana Induk Destinasi Pariwisata Nasional/ITMP | `B2-8` | Wajib/Prioritas |
| A6 | Catatan rapat koordinasi dan hasil kesepakatan antarunit | `B2-8` | Wajib/Prioritas |
| A7 | Hasil *market intelligence* dan evaluasi kinerja pasar yang menjadi pertimbangan penetapan fokus pasar | `B3-5` | Wajib/Prioritas |
| A8 | Dasar penetapan 15 negara fokus (Renstra atau arahan Menteri) | `B3-17` | Wajib/Prioritas |
| A9 | Penetapan Fokus Pasar dan Fokus Minat wisnus (Renstra atau arahan Menteri) | `B3-36`, `B3-40` | Wajib/Prioritas |
| A10 | Catatan hubungan diplomatik dan riwayat kerja sama promosi per negara | `B3-12`, `B3-16` | Wajib/Prioritas |
| A11 | Keputusan Kemenpar tentang waktu peninjauan fokus pasar, bila ada | `B3-4` | Opsional |

### B. Evaluasi Kinerja dan Promosi

| No. | Data/dokumen yang diminta | Elemen terkait | Sifat |
|---|---|---|---|
| B1 | LAKIN Deputi Bidang Pemasaran (periode terakhir), diminta resmi | `B2-9`, `B2-13` | Wajib/Prioritas |
| B2 | Laporan evaluasi program dan kegiatan promosi | `B2-9`, `B2-13` | Wajib/Prioritas |
| B3 | Laporan evaluasi komunikasi pemasaran | `B2-10` | Wajib/Prioritas |
| B4 | Laporan pelaksanaan pameran, *sales mission*, kampanye digital, dan *joint promotion* (nama kegiatan, jumlah, hasil), termasuk catatan kegiatan penjualan (bursa, kerja sama mitra penjualan) | `B2-11`, `B3-72`, `B2-2` | Wajib/Prioritas |
| B5 | Catatan kemitraan pemasaran | `B2-2` | Opsional |

### C. Produk, Daerah, dan Event Tambahan

| No. | Data/dokumen yang diminta | Elemen terkait | Sifat |
|---|---|---|---|
| C1 | Masukan dan aspirasi dinas pariwisata daerah | `B2-25` | Wajib/Prioritas |
| C2 | Hasil koordinasi fokus produk dengan Deputi Pengembangan Produk | `B3-41` | Wajib/Prioritas |
| C3 | Dasar penetapan resmi Fokus Destinasi selain yang sudah ada di Renstra (arahan Menteri) | `B3-47`, `B3-48` | Wajib/Prioritas |
| C4 | Kalender event daerah di luar KEN dan daftar event internasional di Indonesia | `B2-24` | Opsional |
| C5 | Hasil tabulasi PES untuk kota tempat tinggal, frekuensi kunjungan, jumlah anggota rombongan, dan pemakaian paket wisata (ditanyakan di kuesioner PES 2025 tetapi tidak diterbitkan), bila dimiliki Kemenpar/BPS | `B2-18`, `B2-19` | Opsional |

### D. Kemitraan, Kanal Distribusi, dan Badan Otorita

| No. | Data/dokumen yang diminta | Elemen terkait | Sifat |
|---|---|---|---|
| D1 | Daftar mitra agen perjalanan dan *tour operator* offline Kemenpar | `B3-81` | Wajib/Prioritas (bila tidak ada: "belum ada data") |
| D2 | Data Badan Otorita Pariwisata (Borobudur, Labuan Bajo Flores, Danau Toba) sebagai kanal penjualan langsung, beserta PNBP-nya | `B3-82` | Wajib/Prioritas (bila tidak ada: "belum ada data") |
| D3 | Laporan capaian penjualan atau kanal distribusi | `B3-83` | Wajib/Prioritas (bila tidak ada: "belum ada data") |

Ringkas: 20 butir Wajib/Prioritas dan 4 butir Opsional.

## 4. Daftar 4 Data Publik Resmi yang Akan Dilengkapi (Tahap 3)

| Elemen | Data | Sumber resmi | Cakupan | Catatan ketersediaan saat ini |
|---|---|---|---|---|
| `B3-8` | Jumlah wisatawan yang bepergian ke luar negeri (outbound) per negara asal | UN Tourism | 15 negara fokus | Sebagian sudah ada di `stat_internasional_un_tourism_wttc` (UN Tourism outbound departures, 2019–2024). Dari 15 negara fokus, Malaysia belum ada pada seri perjalanan outbound, sehingga perlu dilengkapi dari sumber resmi yang sama. |
| `B3-9` | Jumlah penduduk negara asal | World Bank atau UN Population Division | 15 negara fokus | Belum ada di aplikasi. |
| `B3-29` | Jumlah penduduk provinsi | BPS (Proyeksi Penduduk/Statistik Indonesia) | 38 provinsi | Belum ada di aplikasi. |
| `B3-30` | Daya beli masyarakat: PDRB per kapita dan pengeluaran per kapita provinsi | BPS | 38 provinsi | Belum ada di aplikasi. |

Pengambilan keempat data ini dilakukan dari publikasi resmi, bukan *crawl* baru, dan disimpan di tabel usulan `publik_indikator_pasar_v1` setelah disetujui.

## 5. Daftar Pekerjaan Analisis dan Keputusan Tim Konsultan

Semua pekerjaan di bawah dirancang agar bisa diisi dan diedit langsung oleh tim melalui Panel Sunting Tim di aplikasi baru.

| Modul kerja | Pekerjaan | Elemen terkait |
|---|---|---|
| Modul 1. Analisis Situasi (Bab II) | Rangkuman analisis situasi; kekuatan dan kelemahan internal; peluang dan ancaman eksternal; posisi dan faktor pembeda Indonesia; faktor keberhasilan dan area perbaikan. | `B2-1`, `B2-2`, `B2-3`, `B2-4`, `B2-12` |
| Modul 2. Produk Pariwisata (Bab II) | Kaitan kesiapan destinasi dengan intensitas promosi; analisis pembeda antar destinasi berdasarkan DTW unggulannya; tafsiran gaya hidup dari data minat. | `B2-28`, `B2-31`, `B2-17` |
| Modul 3. Kerangka Penetapan Pasar (Bab III) | Profil pasar sasaran gabungan; cara menimbang target segmen; catatan jadwal peninjauan fokus pasar; aturan pembagian Utama/Potensial. | `B3-2`, `B3-3`, `B3-4`, `B3-6`, `B3-7` |
| Modul 4. Fokus Pasar Wisman | Aturan dan daftar Pasar Utama dan Potensial negara; bagan; rangkuman tren minat global; aturan dan daftar Minat Utama dan Potensial wisman. | `B3-14`, `B3-15`, `B3-16`, `B3-18`, `B3-23`, `B3-24`, `B3-25` |
| Modul 5. Fokus Pasar Wisnus | Pengelompokan pasar wisnus menurut provinsi dan minat; bagan Utama, Potensial, dan Fokus provinsi; Minat Utama dan Potensial wisnus. | `B3-27`, `B3-33`, `B3-34`, `B3-35`, `B3-38`, `B3-39` |
| Modul 6. Fokus Produk: Destinasi | Penciri dan arah promosi destinasi Siap Jual, Berkembang, dan Bertumbuh; hubungan kesiapan dengan intensitas promosi; pertimbangan Fokus Destinasi. | `B3-43`, `B3-44`, `B3-45`, `B3-46`, `B3-48` |
| Modul 7. Fokus Produk: Daya Tarik Wisata | Aturan dan label DTW Populer, Dikenal, dan Tumbuh, terpisah untuk wisman dan wisnus; penjelasan popularitas dibanding nilai strategis. | `B3-51`, `B3-52`, `B3-53`, `B3-54`, `B3-55`, `B3-57` |
| Modul 8. Pencocokan Pasar dan Produk | Matriks pencocokan minat provinsi wisnus dengan destinasi dan tabel hasilnya. | `B3-67`, `B3-68` |
| Modul 9. Tahapan Pemasaran (Funnel) | Aktivitas funnel tunggal atau kombinasi untuk tiap pasar, melanjutkan keputusan funnel 15 negara. | `B3-74` |
| Modul 10. Kanal Promosi dan Distribusi | Pengelompokan kanal promosi ATL, BTL, dan TTL; fokus kanal per aktivitas funnel; struktur kanal distribusi langsung dan tidak langsung. | `B3-75`, `B3-76`, `B3-77`, `B3-78`, `B3-79` |

## 6. Urutan Langkah Eksekusi Pembangunan Aplikasi Baru

1. **Lengkapi data awal.** Ambil 4 data publik resmi Tahap 3 (outbound dan penduduk negara dari UN Tourism serta World Bank/UN; penduduk dan PDRB/pengeluaran per kapita provinsi dari BPS). Siapkan isi RPJMN 2025–2029 dan kalender KEN 2025/2026 dari salinan yang sudah disetujui. Hasilnya diperiksa dan dicatat sumbernya sebelum dimuat.
2. **Siapkan tabel kerja baru di Teable TFF.** Setelah Galih menyetujui nama dan strukturnya, buat tabel usulan pada bagian 2.3 (indikator publik, klasifikasi pasar/minat, kesiapan destinasi, popularitas DTW, pencocokan provinsi, kanal, kalender KEN, dokumen strategis, status elemen). Tabel data terverifikasi yang sudah ada tidak diubah.
3. **Bangun aplikasi baru dari nol.** Susun 16 menu sesuai bagian 2.1 di Teable App Builder atau platform lain yang dipilih Galih, dengan data dari Teable TFF. Aplikasi Kinerja Pariwisata Indonesia v29 dibiarkan utuh sebagai rujukan. Bagian yang menunggu data Kemenpar diberi tanda "menunggu data Kemenpar", dan yang tidak tersedia diberi tanda "belum ada data".
4. **Uji dan isi naskah analisis tim.** Uji setiap menu terhadap 115 elemen pedoman, lalu tim mengisi naskah analisis dan keputusan pada Modul 1–10 melalui Panel Sunting Tim. Setelah data dari Kemenpar diterima, bagian yang bertanda "menunggu data Kemenpar" dilengkapi.
