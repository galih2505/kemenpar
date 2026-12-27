# Progres Pembuatan Dashboard dan Aplikasi — per 26 Desember 2026

- **Diperbarui:** 27 Desember 2026, pukul 20.00 WIB (UTC+7) — ditambahkan ringkasan posisi terkini pada bagian 8; catatan aplikasi sebelumnya tetap dipertahankan sesuai tanggal pemeriksaannya.
- **Cakupan:** status seluruh aplikasi dashboard proyek, keputusan desain dan aturan isi yang sudah disetujui Galih, serta catatan dashboard lain yang ditemukan di komputer kerja.
- **Cara pemeriksaan:** catatan ini disusun dari `BRIEF.md`, `docs/cetak_biru_aplikasi_baru.md`, `docs/prompt_app_baru_teable.txt`, log tugas tim, dan folder kerja dashboard. Halaman publik aplikasi dibuka secara hanya-baca pada 25 Desember 2026. Tidak ada aplikasi, tabel, atau data yang diubah.

---

## 1. Status seluruh aplikasi

### 1.1 Aplikasi Teable App Builder di base TFF (`bsemLeX4HiUacV4SzTO`)

| Aplikasi | ID | Status tercatat | Peran | Pemeriksaan 25 Desember 2026 |
|---|---|---|---|---|
| **Strategi Pemasaran Pariwisata Indonesia** (aplikasi baru) | `appFSxPsMjKvP2BDoAW` | Published v2 | Aplikasi utama proyek, dibangun dari nol, 16 menu mengikuti alur Pedoman Bab II dan Bab III. Termasuk **Panel Sunting Tim Peneliti** pada alamat `/ruang-kerja`. | Halaman publik https://appfsxpsmjkvp2bdoaw.teable.app menjawab HTTP 200 dengan judul "Strategi Pemasaran Pariwisata Indonesia". Halaman https://appfsxpsmjkvp2bdoaw.teable.app/ruang-kerja menjawab HTTP 200 dan memuat "Panel Sunting Tim Peneliti". Nomor versi terbit tidak tampil di halaman publik, sehingga status Published v2 mengikuti catatan brief 23 Desember 2026. |
| **Kinerja Pariwisata Indonesia** (lama) | `appECdo6MclNeP9HZfy` | Published v29 | Aplikasi lama; dibiarkan utuh sebagai rujukan dan tidak diubah. | https://appecdo6mclnep9hzfy.teable.app menjawab HTTP 200 dan mengarahkan ke halaman login aplikasi. |
| **Editor Analisis Pariwisata** (lama) | `app4TgkXT0CUzcjtebq` | Published v6 | Aplikasi lama untuk menyunting teks analisis dan keputusan tim; dibiarkan utuh. Prompt pembuatannya ada di `/workspace/dok-t508/_editor_analisis/prompt_teable_app_editor.md`. | Tidak dibuka ulang; status mengikuti catatan brief. |
| **Teable App** (lama) | `appgs8IyNKwMGsrerMm` | Berada di Trash sejak 23 Desember 2026 pukul 12.39 WIB | Aplikasi lama. | Trash dibiarkan apa adanya; tidak dihapus dan tidak dipulihkan. |

Tautan editor aplikasi baru: https://app.teable.ai/base/bsemLeX4HiUacV4SzTO/app/appFSxPsMjKvP2BDoAW

Kode sumber aplikasi berada di dalam Teable App Builder dan tidak diekspor ke repositori ini. Bila platform baru tidak memakai Teable App Builder, aplikasi dapat dibangun ulang dari `docs/prompt_app_baru_teable.txt` dan `docs/cetak_biru_aplikasi_baru.md`.

### 1.2 Dashboard lain di luar Teable

| Aplikasi | Platform | Status tercatat | Keterangan |
|---|---|---|---|
| **indo-tcc** (dashboard strategi pemasaran pariwisata) | Grok Build | Terbit sebagai aplikasi privat pada 22 Desember 2026 pukul 15.23 WIB di https://indo-tcc.apps.grok.bot | Dibangun oleh bot Pembangun Dashboard atas keputusan Galih pada 22 Desember 2026 agar dashboard berdiri sendiri di Grok Build. Halaman: Ringkasan (Tourism Command Center), D1 fokus pasar 15 negara, D2 18 destinasi, serta D3 strategic dan P12. Tata letak diverifikasi terhadap sketsa desktop dan ponsel; data dibaca dari Teable TFF secara GET saja. Log mencatat langkah berikutnya "menunggu pengecekan angka langsung oleh Galih". |

Pada 23 Desember 2026 Galih memutuskan membangun aplikasi baru dari nol di Teable App Builder, yaitu **Strategi Pemasaran Pariwisata Indonesia**. Tidak ditemukan catatan tertulis lanjutan dari Pembangun Dashboard setelah 22 Desember 2026; folder `/workspace/pembangun-dashboard/` hanya berisi daftar tabel dan gambar perbandingan tampilan (22 Desember 2026).

### 1.3 Susunan 16 menu aplikasi baru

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

Panel Sunting Tim Peneliti menjadi tempat tim menelusuri dan menyunting 45 butir `analisis_tim_peneliti_v1` (filter Bab, Subbab, Modul, dan status Belum diisi / Draf / Menunggu tinjauan / Final), dengan akses cepat ke `usulan_strategi_negara_v1`, `usulan_strategi_nusantara_v1`, dan `catatan_keputusan_strategi_v1`. Perubahan dicatat pada `log_perubahan_data_v1`.

## 2. Keputusan desain dan aturan isi yang sudah disetujui Galih

| No. | Keputusan | Isi yang disetujui |
|---:|---|---|
| 1 | Arsitektur | Aplikasi baru dibangun dari nol (keputusan 23 Desember 2026); aplikasi lama dibiarkan utuh sebagai rujukan. Menu mengikuti alur Pedoman Bab II lalu Bab III. |
| 2 | Negara fokus | **15 negara fokus** = 14 negara Tabel 3 kajian MarkPlus ditambah Rusia: Malaysia, Singapura, India, Tiongkok, Australia, Korea Selatan, Jepang, Inggris, Jerman, Belanda, **Prancis**, Amerika Serikat, Arab Saudi, Uni Emirat Arab, dan Rusia. Ejaan selalu `Prancis`, bukan `Perancis`. Negara di luar daftar tidak ditampilkan sebagai pasar sasaran. |
| 3 | Destinasi | **18 destinasi** = **13 destinasi prioritas Kemenpar** (10 DPP + 3 Destinasi Pariwisata Regeneratif) + **5 destinasi tambahan** (Toraja, Taman Nasional Teluk Cenderawasih, Pulau Weh, Derawan, dan Medan). Kedua kelompok dipisahkan/ditandai dengan jelas di tampilan; destinasi lain diberi label `Di luar 13 destinasi prioritas`. |
| 4 | Klasifikasi jenis DTW | Alam, budaya, dan buatan diperlakukan sebagai karakteristik DTW. Aturan: taman wisata (dirancang untuk wisatawan) = Buatan; taman masyarakat/lingkungan (taman kota) = Budaya; pemandian air panas = Alam; pasar budaya = Budaya; kebun raya = Alam; alun-alun = Budaya; Ragunan dan TMII = Buatan; desa wisata = Budaya; lapangan kota = Budaya; ikon/jembatan = mengikuti sumber. |
| 5 | Peta DTW | Peta hanya memakai **476 titik DTW yang memiliki koordinat asli**, dari total **1.363 DTW** di `ref_dtw_v1`. Titik tanpa koordinat asli tidak diplot. |
| 6 | Peta 38 provinsi | Memakai GeoJSON batas provinsi resmi **BIG Edisi 2026 Semester 1** (`BATAS_KABKOTA_AR_2026`). Berkas sumber ada di `/workspace/peta-provinsi-indonesia/indonesia-38-provinsi-big-2026-ringan.geojson` dan salinannya di repositori ini pada `geo/indonesia-38-provinsi-big-2026-ringan.geojson` (identik; 38 fitur provinsi). Keterangan sumber ada di `geo/source-big-2026.json`. |
| 7 | Ekspor dan salin | Tombol **unduh PNG dan JPG** pada setiap grafik, gambar, peta, dan tabel/kartu ringkasan; tombol **Salin Markdown** pada setiap tabel agar dapat langsung ditempel ke laporan. |
| 8 | Data kosong | Data yang tidak tersedia **dibiarkan kosong** dan diberi label `belum ada data`; bagian yang menunggu kiriman Kemenpar diberi label "Menunggu data Kemenpar". Tidak ada angka yang dikarang. Bagian analisis dan keputusan tim, termasuk bagian yang masih kosong, **dapat disunting** langsung oleh tim melalui Panel Sunting Tim Peneliti. |
| 9 | Funnel awal 15 negara | Disetujui 22 Desember 2026 sebagai data awal yang masih dapat diubah (`keputusan_funnel_pasar_v1`): **Konversi dan Advokasi** = Malaysia, India, Singapura, Australia; **Inspirasi dan Pertimbangan** = Tiongkok, Korea Selatan, Inggris, Jerman, Belanda, Prancis, Amerika Serikat; **Pertimbangan dan Konversi** = Jepang, Arab Saudi, Uni Emirat Arab; **Belum ditetapkan** = Rusia. |
| 10 | Minat segmen | Minat segmen ditampilkan sebagai **pernyataan konsultan** dengan nama sumber dalam kurung, misalnya "(Dentsu)", **berdampingan** dengan data minat Tripadvisor/hasil crawling yang sudah ada dan data Semrush. Tidak ada pengambilan data baru. |
| 11 | Proksi minat | **Mentawai** memakai data proksi Sumatera Barat; **Gastronomi** memakai data minat kuliner sebagai proksi; **Pariwisata Ramah Muslim (`MNT-17`)** sementara memakai proksi minat Religi (`MNT-08`); minat terpilih **Rusia** dibiarkan terbuka. |
| 12 | Lama tinggal dan belanja per malam ASEAN (Opsi A) | Lama tinggal dari SKW 2025 Lampiran/Tabel 12; belanja per kunjungan dari PES 2025 Tabel L14; label metode wajib ditampilkan: "Belanja per malam = belanja per kunjungan (PES 2025, Tabel L14) / rata-rata lama tinggal (SKW 2025, Tabel L12); hitungan tim, bukan angka terbitan BPS." |
| 13 | Sumber dan sitasi | Setiap angka dan tabel rujukan menampilkan nama sumber resmi dan tautan sumber yang dapat diklik bila tersedia. Sitasi gaya Vancouver merujuk dokumen asli. Angka 2024 memakai BPS revisi 2024. |
| 14 | Batas penyuntingan dari aplikasi | Aplikasi hanya boleh menulis ke tabel kerja dan analisis tim: `analisis_tim_peneliti_v1`, `klasifikasi_pasar_minat_v1`, `klasifikasi_kesiapan_destinasi_v1`, `klasifikasi_popularitas_dtw_v1`, `pencocokan_provinsi_destinasi_v1`, `kanal_promosi_distribusi_v1`, `keputusan_funnel_pasar_v1`, `usulan_strategi_negara_v1`, `usulan_strategi_nusantara_v1`, `catatan_keputusan_strategi_v1`, `interpretasi_halaman_v1`, `status_elemen_pedoman_v1`, dan `dokumen_strategis_evaluasi_v1`. Tabel data terverifikasi tidak diubah. |
| 15 | Tampilan | Bersih, modern, profesional seperti dashboard eksekutif konsultansi, responsif, berbahasa Indonesia baku, bilah samping dapat dilipat, dan sumber selalu tampil rapi. |

## 3. Keterkaitan dashboard dengan pengisian analisis

- Kelima butir `AN-B2-01` s.d. `AN-B2-05` sudah berstatus Draf di `analisis_tim_peneliti_v1` dan menjadi isi menu 2.0 Analisis Situasi, 2.2 Evaluasi Kinerja, serta Panel Sunting Tim Peneliti.
- Analisis segmen per negara terkait `AN-B2-06` pada menu 2.3, yang di Teable masih berstatus Belum diisi. Per 25 Desember 2026 pukul 09.16 WIB, **5/15 negara selesai** (Malaysia, Singapura, Australia, Tiongkok, India) dan pekerjaan dijeda sebelum #6 Jepang; analisisnya tersimpan di arsip, belum di Teable. Rinciannya ada di [`log_progres_2026-12-25.md`](log_progres_2026-12-25.md).

## 4. Dokumen dan catatan dashboard yang diperiksa

| Lokasi | Isi | Tanggal berkas |
|---|---|---|
| `docs/cetak_biru_aplikasi_baru.md` | Cetak biru aplikasi baru, 16 menu, daftar permintaan data ke Kemenpar | 23 Desember 2026 |
| `docs/prompt_app_baru_teable.txt` | Prompt pembangunan aplikasi baru di Teable App Builder | 23 Desember 2026 |
| `/workspace/dok-t508/_rancangan_dashboard/_versi_akhir_t575/Rancangan_Akhir_Dashboard.md` dan `/workspace/dok-t508/_prompt_t580/` | Rancangan akhir dan prompt dashboard (acuan Pembangun Dashboard), beserta 12 gambar sketsa | 22 Desember 2026 |
| `/workspace/pembangun_dashboard.txt` | Deskripsi tugas bot Pembangun Dashboard | 22 Desember 2026 |
| `/workspace/pembangun-dashboard/` | Daftar tabel TFF dan gambar perbandingan tampilan | 22 Desember 2026 |
| `/workspace/dok-t508/_editor_analisis/prompt_teable_app_editor.md` | Prompt Editor Analisis Pariwisata | 23 Desember 2026 |
| `/workspace/cek-teable-app-akses/catatan_cek_akses_teable_app.md` | Catatan teknis akses data dari aplikasi Teable | 23 Desember 2026 |
| `/workspace/peta-provinsi-indonesia/` | GeoJSON dan SVG 38 provinsi BIG 2026 | 22 Desember 2026 |

Tidak ditemukan catatan progres dashboard yang lebih baru dari 23 Desember 2026.

## 5. Hal yang masih menunggu

- Penetapan funnel dan minat terpilih untuk Rusia.
- Pengisian tabel pencocokan dan kanal yang masih kosong (`pencocokan_provinsi_destinasi_v1`, `kanal_promosi_distribusi_v1`) oleh tim. `klasifikasi_popularitas_dtw_v1` sudah terisi 36 baris pada Langkah 2 (26 Desember 2026).
- Data internal Kemenpar yang belum tersedia (lihat `BRIEF.md` bagian 6.3).
- Perubahan aplikasi lama, pemulihan atau pengosongan Trash Teable, dan penerbitan ulang aplikasi tidak dilakukan tanpa perintah eksplisit Galih.

## 6. Rencana pembaruan tampilan halaman segmen pasar (arahan Galih, 25 Desember 2026)

Aplikasi Teable `Strategi Pemasaran Pariwisata Indonesia` (v2) diterbitkan pada 23 Desember 2026 sebelum templat baku 11 informasi kunci ditetapkan pada 24 Desember 2026. Saat aplikasi diperbarui berikutnya (oleh Chief atau platform penerus), tambahkan kebutuhan berikut:

1. **Tampilan utuh 11 informasi kunci per negara di menu 2.3 (Pasar Wisatawan / Segmentasi)** dengan pemilih (*dropdown*) 15 negara fokus, menyatukan:
   - Bagian 0 (Karakteristik negara asal) & Butir 4 (rasio *outbound* ke Indonesia) yang sebelumnya masih terpisah di menu 3.1.A;
   - Butir 1 (Minat PES), Butir 2 (Gaya hidup, nilai, motivasi), Butir 3 (Demografi), Butir 7 (Perilaku pencarian informasi termasuk Semrush & Google Trends), Butir 8 (UGC/Tripadvisor), Butir 9–10 (Destinasi & DTW favorit serta usulan kecocokan);
   - Butir yang belum tampil di v2: **Butir 5** (penerbangan langsung, *seating capacity*, *load factor*, dan rasio wisman dibanding penumpang), **Butir 6** (jumlah wisnas Indonesia ke negara tersebut), serta **Butir 11 lanjutan** (posisi Indonesia vs kompetitor ASEAN, serta pemisahan tegas *benchmark* penerbangan Amadeus vs *Intention Index* SV).
2. **Penempatan hasil analisis dan *insight* tim peneliti per segmen negara** (tetap menjaga pemisahan Bab II dan Bab III):
   - **Diagnosis Kunci & *Insight* Situasi (Bab II)** tampil langsung pada halaman **menu 2.3 (Pasar Wisatawan / Segmentasi)** di bawah/samping profil 11 butir negara yang dipilih, dan dapat disunting melalui Panel Sunting Tim Peneliti (`/ruang-kerja`).
   - **Arahan Strategis & Taktis (Bab III)** (termasuk penekanan khusus Galih per negara, seperti *last-minute deals* Singapura, selancar & kemitraan maskapai Australia, *dual destination* Tiongkok, *bleisure* India, serta standar kebersihan & *Joshi Tabi* Jepang) tampil pada halaman **menu 3.1.A (Fokus Pasar Wisman)** dan **menu 3.3 (Strategi & Kanal)**, dengan tautan silang cepat dari halaman 2.3 ke rekomendasi Bab III negara yang sama.

---

## 5. Syarat Paritas Penuh Laporan ↔ Aplikasi Teable (Arahan Galih, 26 Desember 2026)

Sebagai syarat utama pada pembaruan berikutnya atas aplikasi **Strategi Pemasaran Pariwisata Indonesia** (`appFSxPsMjKvP2BDoAW`):

1. **Paritas konten & *insight*:** Aplikasi Teable perlu menghasilkan konten dan *insight* yang **sama persis** dengan naskah laporan (mengikuti format Laporan Versi 1, 15 Desember 2026, `1xsGq0BARm-2uSp1_r1wtTgE3MQiOCyS7`, tanpa Bab IV Pedoman) serta hasil telaah bersama di `analisis_tim_peneliti_v1` (56 baris per 26 Desember 2026, termasuk `AN-B3-38` dan `AN-B3-39`).
2. **Akses & kemampuan sunting menyeluruh:** Semua komponen yang tampil di laporan — termasuk **data, gambar, grafis, ilustrasi, serta penjelasan/analisis/*insight* dari tim penyusun** — dapat **diakses DAN diedit** langsung di dalam aplikasi Teable.
3. **Nada konsultan halus:** Seluruh teks rekomendasi yang tampil di aplikasi menggunakan bahasa saran yang halus dan terbuka (bebas kata imperatif/kaku).

---

## 7. Daftar Kerja Lanjutan Setelah Bab III 3.3 (Diperbarui 26 Desember 2026, pukul 22.51 WIB)

Daftar kerja berikut diperbarui sesuai arahan Galih pada 26 Desember 2026 pukul 22.50–22.51 WIB, dengan penambahan Langkah 4 baru (desain & pengembangan elemen visual pendukung dokumen) di antara verifikasi temuan revisi tim dan penyusunan naskah Laporan Versi 2. Galih menyampaikan bahwa Langkah 1 akan dikerjakan lebih dahulu.

1. **Penyelarasan Pasar Nusantara (wisnus) di Bab III 3.3 — SELESAI (disetujui Galih, 26 Desember 2026 pukul 23.01 WIB):** merapikan pemetaan kanal promosi, distribusi, dan waktu promosi wisnus agar setara dengan 15 negara wisman. Hasilnya dicatat di Teable `analisis_tim_peneliti_v1` sebagai `AN-B3-40` (`recRO8Z8RX8NuyNj9Dk`, konsolidasi final 10 pilar, funnel terpisah, distribusi, aplikasi khusus, dan platform pesan) dan `AN-B3-41` (`recx1po4G3FSehQCmWd`, kerangka waktu tunggu pemesanan dan usulan jendela waktu promosi wisnus), keduanya berstatus `Draf`. Data publik pendukung tercatat sebagai `DT-IDN-05` s.d. `DT-IDN-20` di `data_tambahan_segmen_pasar_v1`. Total `analisis_tim_peneliti_v1` = 58 baris dan `data_tambahan_segmen_pasar_v1` = 173 baris. Arsip: `docs/arsip-analisis/konsolidasi_final_wisnus_bab3_dan_waktu_promosi.md`.
2. **Penguncian 3 tabel klasifikasi di Teable — SELESAI (Galih menyetujui opsi "Isi lengkap 76 baris (wisman, wisnus, minat) & kunci 3 tabel", 26 Desember 2026):** `klasifikasi_pasar_minat_v1` = **76 baris** (15 negara wisman: 7 Utama + 8 Potensial, seluruhnya tetap Fokus Pasar; 38 provinsi wisnus: 5 Utama + 33 Potensial; 14 minat wisman: 5 Utama + 9 Potensial, dengan posisi 5 ceruk Pariwisata Naik Kelas sebagai usulan Kementerian Pariwisata dicatat di `alasan_tim`; 9 minat wisnus: 4 Utama + 5 Potensial, dengan Wisata Kuliner 43,60% dicatat sebagai minat pendamping dan Edukasi sebagai minat bawaan/melekat di `alasan_tim` tanpa baris tersendiri); `klasifikasi_kesiapan_destinasi_v1` = **18 baris** (13 destinasi prioritas mengikuti Draf Bab 3 v3 Tabel 3.4: 3 Siap Jual, 7 Berkembang, 3 Bertumbuh dengan istilah "Level 3 – Bertumbuh / Rintisan" di `alasan_tim`; 5 destinasi tambahan tetap `Belum ditetapkan` sebagai masukan tim kepada Kementerian Pariwisata; `level_kesiapan_existing` tidak diubah; `penciri_destinasi` dan `arah_promosi` diisi dari AN-B3-19 s.d. AN-B3-21); `klasifikasi_popularitas_dtw_v1` = **36 baris** (18 DTW × wisman/wisnus dari volume pencarian Semrush: wisman 8 Populer, 9 Dikenal, 1 Tumbuh; wisnus 11 Populer, 6 Dikenal, 1 Tumbuh, dengan anomali kata kunci "pulau gili" ditandai). Skema kolom tidak diubah dan tidak ada baris yang dihapus. Ketiga tabel tidak memiliki opsi status "Disetujui"/"Ditetapkan"/"Final", sehingga penguncian dilakukan dengan mengisi nilai klasifikasi versi 2.
3. **Verifikasi 2 temuan menarik dari revisi tim (opsional) — SELESAI (keputusan Galih, 26 Desember 2026 pukul 23.54 WIB):** sumber asli *Laporan Brand Monitoring 2024* dan perbandingan BAI 2024→2025 telah ditelusuri. **Temuan 2 (perbandingan BAI 2024→2025)** dapat dikutip dengan rujukan resmi Renstra Deputi Bidang Pemasaran 2025–2029 hlm. 9 (baseline 2024: India 2,38; Australia 2,11; Tiongkok 2,08) serta Laporan BAI 2025 hlm. 34 (perbedaan sampel dan kriteria responden) dan hlm. 50 (BAI 2025: India 3,08; Tiongkok 2,67; Australia 2,03), tanpa angka persepsi 2024 per negara yang belum ditemukan sumber primernya. **Temuan 1 (*Laporan Brand Monitoring 2024*)** ditunda sampai berkas primer diterima dari tim; bila pola kanal informasi per negara ingin dipaparkan, dapat dipakai angka resmi Laporan BAI 2025. Arsip: `docs/arsip-analisis/verifikasi_brand_monitoring_dan_bai_26des2026.md`.
4. **Desain & pengembangan elemen visual pendukung dokumen (BARU, arahan Galih 26 Desember 2026 pukul 22.50–22.51 WIB):** merancang desain yang menarik dan profesional untuk setiap komponen penting dokumen — meliputi grafik, *figure*, ilustrasi, spektrum, kuadran, diagram, peta, dan tabel — yang dapat dikerjakan bersama `@Grafis` (grafik dan tabel data) serta `@Desainer` (diagram dan ilustrasi konseptual). Seluruh elemen visual ini disiapkan agar dapat dilihat langsung di aplikasi Teable sekaligus dapat diunduh.
5. **Penyusunan & audit naskah Laporan Versi 2:** mengikuti struktur Laporan Versi 1 yang disepakati Kemenpar (tanpa Bab IV Pedoman), memakai seluruh keputusan final bernada konsultan halus, terintegrasi dengan elemen visual Langkah 4, lalu diaudit sitasi, rujukan Kemenpar, dan mutunya.
6. **Pembaruan Aplikasi Teable menuju paritas penuh dengan laporan:** memastikan seluruh data, elemen visual yang dapat diunduh, serta analisis tim tampil persis seperti laporan sekaligus dapat diakses dan diedit di aplikasi (termasuk perapihan ejaan nama negara menjadi `"Prancis"` di aplikasi Kinerja).

Status per 26 Desember 2026 pukul 23.54 WIB: **Langkah 1 (Penyelarasan Pasar Nusantara di Bab III 3.3)**, **Langkah 2 (Penguncian 3 tabel klasifikasi di Teable)**, dan **Langkah 3 (Verifikasi 2 temuan menarik dari revisi tim, opsional)** sudah selesai. Langkah aktif berikutnya: **Langkah 4 (Desain & pengembangan elemen visual pendukung dokumen)**.

Terkait Langkah 4 dan Langkah 6, elemen visual (grafik, *figure*, ilustrasi, spektrum, kuadran, diagram, peta, dan tabel) sebaiknya disiapkan dalam format yang dapat ditampilkan di aplikasi Teable dan diunduh, sehingga mendukung syarat paritas penuh Laporan ↔ Aplikasi pada bagian di atas.

## 8. Posisi Terkini (27 Desember 2026, pukul 20.00 WIB)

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
