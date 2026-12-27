# Pratinjau Penguncian 3 Tabel Klasifikasi di Teable (Hanya Baca)

- **Tanggal pemeriksaan:** Sabtu, 26 Desember 2026, sekitar pukul 23.10–23.30 WIB (UTC+7).
- **Base:** Teable TFF `bsemLeX4HiUacV4SzTO`.
- **Sifat pekerjaan:** hanya baca. Tidak ada baris, kolom, atau skema yang diubah, ditambah, atau dihapus di Teable.
- **Acuan versi 2:** `analisis_tim_peneliti_v1` (`AN-B3-04` s.d. `AN-B3-30`, `AN-B3-40`), konsolidasi final wisnus (`docs/arsip-analisis/konsolidasi_final_wisnus_bab3_dan_waktu_promosi.md`), dan `semrush_volume_entitas_v1` (ditarik 12 Desember 2026).
- **Waktu ubah terakhir di Teable:** `klasifikasi_pasar_minat_v1` dan `klasifikasi_kesiapan_destinasi_v1` terakhir dibuat/diubah 23 Desember 2026 pukul 19.12 WIB, sehingga isinya masih kerangka awal sebelum keputusan versi 2 (26 Desember 2026).

---

## 1. Ringkasan kondisi saat ini

| Tabel | Table ID | Jumlah baris | Kolom klasifikasi (singleSelect) | Opsi yang tersedia | Isi saat ini |
|---|---|---:|---|---|---|
| `klasifikasi_pasar_minat_v1` | `tblAnh44Lp6scJvimp0` | 15 | `status_klasifikasi` | `Utama`, `Potensial`, `Fokus`, `Belum ditetapkan` | 15 negara wisman, semuanya `Belum ditetapkan` |
| `klasifikasi_kesiapan_destinasi_v1` | `tblRn5rOl3RTXYs9jBz` | 18 | `penetapan_tim` | `Siap Jual`, `Berkembang`, `Bertumbuh`, `Belum ditetapkan` | 18 destinasi, semuanya `Belum ditetapkan` |
| `klasifikasi_popularitas_dtw_v1` | `tblmaVAXWOHERguu0AZ` | 0 | `kelas_popularitas` | `Populer`, `Dikenal`, `Tumbuh`, `Belum ditetapkan` | Kosong |

**Opsi status akhir.** Tidak satu pun dari ketiga tabel memiliki kolom status persetujuan terpisah, dan tidak ada opsi `"Disetujui"`, `"Ditetapkan"`, atau `"Final"`. Kolom singleSelect yang ada justru menyimpan **hasil klasifikasi** (Utama/Potensial, level kesiapan, kelas popularitas), dengan `Belum ditetapkan` sebagai nilai awal. Sebagai pembanding, opsi `Final` hanya ada pada kolom `status_analisis` di `analisis_tim_peneliti_v1`. Karena itu, "mengunci" ketiga tabel ini secara praktis berarti **mengisi nilai klasifikasi versi 2** pada kolom tersebut, bukan mengganti nilainya menjadi "Disetujui".

**Pemeriksaan ejaan dan nada.** Tidak ditemukan `"Perancis"` maupun kata terlarang (`wajib`, `harus`, `mengharuskan`, `utamakan`, `dorong`, `alihkan`, `kemas`, `lengkapi`, `sajikan`, `fokuskan`) di seluruh kolom ketiga tabel. Nama negara sudah tertulis `"Prancis"`.

---

## 2. `klasifikasi_pasar_minat_v1` (15 baris)

### 2.1 Skema
`nama_entitas` (teks), `jenis_klasifikasi` (`Negara`, `Provinsi asal`, `Minat`), `segmen_pasar` (`Wisman`, `Wisnus`), `status_klasifikasi` (`Utama`, `Potensial`, `Fokus`, `Belum ditetapkan`), `alasan_tim`, `elemen_pedoman`, `sumber_resmi`, `tautan_sumber`.

### 2.2 Isi saat ini dan usulan per baris

Acuan: `AN-B3-06`, `AN-B3-07`, `AN-B3-08` — Pasar Utama wisman = negara dengan pangsa nilai pengeluaran wisman ≥ 5% (Draf Bab 3 v3 Prisma, Tabel 3.1, keputusan Galih 26 Desember 2026). Seluruh 15 negara tetap **Fokus Pasar**; status Fokus dicatat terpisah di `alasan_tim`, bukan menggantikan Utama/Potensial.

| No. | Record ID | nama_entitas | jenis / segmen | status_klasifikasi saat ini | Usulan status_klasifikasi | Catatan |
|---:|---|---|---|---|---|---|
| 1 | `recmspAWSCwm9fyZVSy` | Malaysia | Negara / Wisman | Belum ditetapkan | **Utama** | Fokus Pasar |
| 2 | `recud3Xu4yqlZVN7zYj` | Singapura | Negara / Wisman | Belum ditetapkan | **Utama** | Fokus Pasar |
| 3 | `recdlQ0gqPr6ddLUFuL` | Australia | Negara / Wisman | Belum ditetapkan | **Utama** | Fokus Pasar |
| 4 | `recsAi61hwDGjCqZLbK` | Tiongkok | Negara / Wisman | Belum ditetapkan | **Utama** | Fokus Pasar |
| 5 | `recYi1cJ0ntuOXr2Gwq` | India | Negara / Wisman | Belum ditetapkan | **Utama** | Fokus Pasar |
| 6 | `recwDHYnT01AYnuwub0` | Jepang | Negara / Wisman | Belum ditetapkan | **Potensial** | Fokus Pasar |
| 7 | `recuItm3iekt74to4yC` | Korea Selatan | Negara / Wisman | Belum ditetapkan | **Utama** | Fokus Pasar; pangsa nilai 5,03% |
| 8 | `recocTob4NgVaMxru9A` | Inggris | Negara / Wisman | Belum ditetapkan | **Potensial** | Fokus Pasar; pangsa nilai 4,74% |
| 9 | `recAco92Qx2xIHWkR7r` | Jerman | Negara / Wisman | Belum ditetapkan | **Potensial** | Fokus Pasar |
| 10 | `recMbc1P2OPBUlM4NKu` | Belanda | Negara / Wisman | Belum ditetapkan | **Potensial** | Fokus Pasar |
| 11 | `rec6cVJqVflgQcpTcbM` | Prancis | Negara / Wisman | Belum ditetapkan | **Potensial** | Fokus Pasar; ejaan sudah benar |
| 12 | `recOMZ4Ba94zjnU8vTl` | Amerika Serikat | Negara / Wisman | Belum ditetapkan | **Utama** | Fokus Pasar |
| 13 | `recrJRUOpjgHIFbq4Fc` | Arab Saudi | Negara / Wisman | Belum ditetapkan | **Potensial** | Fokus Pasar |
| 14 | `rec2jwoPUk3lJKSsCcX` | Uni Emirat Arab | Negara / Wisman | Belum ditetapkan | **Potensial** | Fokus Pasar |
| 15 | `recH1jnT0RHZ2UQGtbI` | Rusia | Negara / Wisman | Belum ditetapkan | **Potensial** | Fokus Pasar; `alasan_tim` memuat kalimat "Keputusan funnel untuk Rusia tercatat belum ditetapkan di keputusan_funnel_pasar_v1." Kalimat ini dapat dipertahankan atau diperbarui sesuai keputusan funnel Rusia yang berlaku. |

Hasil: 7 Utama (Australia, Tiongkok, Malaysia, Singapura, India, Korea Selatan, Amerika Serikat) + 8 Potensial (Jepang, Inggris, Prancis, Jerman, Belanda, Rusia, Arab Saudi, Uni Emirat Arab). Daftar dan ejaan negara sudah cocok; yang belum ada hanya nilai klasifikasinya.

### 2.3 Teks yang perlu diperbarui pada 15 baris yang ada
- `alasan_tim` saat ini (14 baris): "Termasuk 15 negara fokus/15 pasar utama Kemenpar. Pembagian Utama, Potensial, atau Fokus menurut Pedoman belum ditetapkan tim." Kalimat kedua sudah tidak sesuai karena pembagian versi 2 sudah diputuskan.
- Usulan `alasan_tim` (nada konsultan, contoh untuk Pasar Utama): "Termasuk 15 negara fokus yang menjadi Fokus Pasar menurut Laporan Kinerja Deputi Bidang Pemasaran 2025 dan Renstra Deputi Bidang Pemasaran 2025–2029. Ditempatkan sebagai Pasar Utama karena pangsa nilai pengeluaran wisman 2025 sekurang-kurangnya 5%, mengikuti Draf Bab 3 v3 Tim Prisma, Tabel 3.1, sesuai keputusan Galih 26 Desember 2026 (AN-B3-06, AN-B3-07)."
- Usulan `alasan_tim` (contoh untuk Pasar Potensial): "Termasuk 15 negara fokus yang menjadi Fokus Pasar. Ditempatkan sebagai Pasar Potensial karena pangsa nilai pengeluaran wisman 2025 di bawah 5%, tetapi pertumbuhan kunjungan atau belanja per kunjungan di atas rata-rata nasional, mengikuti Draf Bab 3 v3 Tim Prisma, Tabel 3.1, sesuai keputusan Galih 26 Desember 2026 (AN-B3-06, AN-B3-08)."
- `sumber_resmi` saat ini masih menyebut "Daftar 15 negara fokus dikunci Galih" dan belum mencantumkan Draf Bab 3 v3 Prisma Tabel 3.1 sebagai dasar pembagian. Dapat ditambahkan bila disetujui.

### 2.4 Baris yang belum ada (perlu ditambahkan bila tabel diharapkan memuat seluruh klasifikasi versi 2)

| Kelompok | jenis_klasifikasi / segmen_pasar | Entitas | Usulan status_klasifikasi | Acuan |
|---|---|---|---|---|
| Pasar Utama wisnus (5) | Provinsi asal / Wisnus | Jawa Barat; Jawa Timur; Jawa Tengah; DKI Jakarta; Banten | Utama | AN-B3-14, AN-B3-15, AN-B3-40 |
| Pasar Potensial wisnus (33) | Provinsi asal / Wisnus | Sumatera Utara; Sulawesi Selatan; DI Yogyakarta; Lampung; Bali; Sumatera Selatan; Riau; Sumatera Barat; Kalimantan Selatan; Aceh; Nusa Tenggara Barat; Kalimantan Timur; Sulawesi Utara; Kalimantan Barat; Sulawesi Tenggara; Sulawesi Tengah; Jambi; Kalimantan Tengah; Nusa Tenggara Timur; Bengkulu; Gorontalo; Kepulauan Bangka Belitung; Sulawesi Barat; Kepulauan Riau; Maluku Utara; Maluku; Papua; Kalimantan Utara; Papua Barat Daya; Papua Tengah; Papua Pegunungan; Papua Barat; Papua Selatan | Potensial | AN-B3-16, AN-B3-40 |
| Minat Utama wisman (5) | Minat / Wisman | Perkotaan; Gastronomi; Bahari; Budaya berwujud (situs); Petualangan | Utama | AN-B3-10, AN-B3-11 |
| Minat Potensial wisman (9) | Minat / Wisman | Ekowisata/lingkungan; Pedesaan; Kebugaran/wellness; Religi; Budaya tak benda; Geopark; MICE; Olahraga; Medis | Potensial | AN-B3-10, AN-B3-12 |
| Minat Utama wisnus (4) | Minat / Wisnus | Wisata Perkotaan (18,33%); Wisata Pegunungan (16,20%); Wisata Olahraga dan Kesenian (14,76%); Wisata Pedesaan (14,36%) | Utama | AN-B3-17, AN-B3-40 |
| Minat Potensial wisnus (5) | Minat / Wisnus | Petualangan; Bisnis (MICE); Bahari; Ekowisata; Kesehatan dan Kebugaran (wellness) | Potensial | AN-B3-18, AN-B3-40 |
| Minat pendamping wisnus (1) | Minat / Wisnus | Wisata Kuliner (43,60%) | Tidak ada opsi "Minat pendamping" | AN-B3-17, AN-B3-40 |
| Minat bawaan/melekat wisnus (1) | Minat / Wisnus | Wisata Edukasi (3,89%) | Tidak ada opsi "Minat bawaan/melekat" | AN-B3-30, AN-B3-40 |
| Ceruk Pariwisata Naik Kelas (5) | Minat / Wisman (Fokus Minat) | Gastronomi; Bahari; Kebugaran (wellness); Wastra; Seni dan desain | Fokus (opsi tersedia), dicatat sebagai usulan Kementerian Pariwisata | AN-B3-10 |

Jumlah baris bila seluruhnya ditambahkan: 15 + 38 + 14 + 9 + 2 + 5 = **83 baris**. Bila kuliner, edukasi, dan ceruk tidak dijadikan baris, jumlahnya 76 baris.

Catatan tumpang tindih: Gastronomi dan Bahari adalah Minat Utama wisman sekaligus ceruk usulan; Kebugaran/wellness adalah Minat Potensial wisman sekaligus ceruk usulan. Bila ceruk dicatat sebagai baris terpisah berstatus `Fokus`, nama minat yang sama akan muncul dua kali dengan status berbeda. Alternatifnya, status ceruk cukup dicatat di `alasan_tim` baris minat yang bersangkutan, sedangkan Wastra serta Seni dan desain (belum menjadi kategori minat tersendiri) dicatat sebagai baris baru berstatus `Fokus`.

Catatan Sumatera Utara: tetap Pasar Potensial sebagai kandidat teratas kenaikan status (kasus batas). Sulawesi Tenggara tetap Pasar Potensial dengan catatan turun 0,4% pada 2024–2025.

---

## 3. `klasifikasi_kesiapan_destinasi_v1` (18 baris)

### 3.1 Skema
`nama_destinasi`, `kelompok_destinasi` (`13 Destinasi Prioritas`, `5 Destinasi Tambahan`), `level_kesiapan_existing` (teks), `penetapan_tim` (`Siap Jual`, `Berkembang`, `Bertumbuh`, `Belum ditetapkan`), `penciri_destinasi`, `arah_promosi`, `alasan_tim`, `sumber_resmi`, `tautan_sumber`.

### 3.2 Perbandingan baris demi baris dengan versi 2 (Draf Bab 3 v3, Tabel 3.4, berbasis skor 4A; AN-B3-19 s.d. AN-B3-21)

| No. | Record ID | nama_destinasi | kelompok | level_kesiapan_existing | penetapan_tim saat ini | Level versi 2 | Usulan penetapan_tim | Selisih |
|---:|---|---|---|---|---|---|---|---|
| 1 | `recw761oIBlek9dpPg1` | Bali | 13 Destinasi Prioritas | Level 1 – Siap Jual (pemetaan tim); RPJMN: Penguatan (Regeneratif) | Belum ditetapkan | Level 1 – Siap Jual (skor 72,2) | Siap Jual | Cocok dengan rujukan awal |
| 2 | `recDzE1EimUFxR3hLMI` | Borobudur-Yogyakarta-Prambanan | 13 Destinasi Prioritas | Level 2 – Berkembang (pemetaan tim); RPJMN: Percepatan | Belum ditetapkan | Level 1 – Siap Jual (skor 61,0) | Siap Jual | **Berbeda** dari rujukan awal (Level 2) |
| 3 | `recQhwf9JgThXu4lTeD` | Greater Jakarta | 13 Destinasi Prioritas | Level 1 – Siap Jual (pemetaan tim); RPJMN: Penguatan (Regeneratif) | Belum ditetapkan | Level 1 – Siap Jual (skor 58,8) | Siap Jual | Cocok dengan rujukan awal |
| 4 | `recrrnTksrfCy4r7DB3` | Kepulauan Riau | 13 Destinasi Prioritas | Level 1 – Siap Jual (pemetaan tim); RPJMN: Penguatan (Regeneratif) | Belum ditetapkan | Level 2 – Berkembang (skor 54,4; daya tarik 23,1) | Berkembang | **Berbeda** dari rujukan awal (Level 1) |
| 5 | `reczcN59WIOggv6mgfg` | Bangka Belitung | 13 Destinasi Prioritas | Level 3 – Bertumbuh (pemetaan tim); RPJMN: Pengembangan | Belum ditetapkan | Level 2 – Berkembang (skor 50,0) | Berkembang | **Berbeda** dari rujukan awal (Level 3) |
| 6 | `recXh6FdkdCgAwGcSbg` | Lombok-Gili Tramena | 13 Destinasi Prioritas | Level 2 – Berkembang (pemetaan tim); RPJMN: Percepatan | Belum ditetapkan | Level 2 – Berkembang (skor 47,3) | Berkembang | Cocok dengan rujukan awal |
| 7 | `rec1ve5t96qjMCe0qWw` | Bromo-Tengger-Semeru | 13 Destinasi Prioritas | Level 3 – Bertumbuh (pemetaan tim); RPJMN: Pengembangan | Belum ditetapkan | Level 2 – Berkembang (skor 42,3) | Berkembang | **Berbeda** dari rujukan awal (Level 3) |
| 8 | `recSBtJ5scp2yOW2L5P` | Labuan Bajo | 13 Destinasi Prioritas | Level 2 – Berkembang (pemetaan tim); RPJMN: Percepatan | Belum ditetapkan | Level 2 – Berkembang (skor 38,4) | Berkembang | Cocok dengan rujukan awal |
| 9 | `rec2jL7RCfU3vuSBRjC` | Manado-Likupang | 13 Destinasi Prioritas | Level 3 – Bertumbuh (pemetaan tim); RPJMN: Pengembangan | Belum ditetapkan | Level 2 – Berkembang (skor 38,0) | Berkembang | **Berbeda** dari rujukan awal (Level 3) |
| 10 | `recQYmOahe5m5JJ2yfT` | Danau Toba | 13 Destinasi Prioritas | Level 2 – Berkembang (pemetaan tim); RPJMN: Percepatan | Belum ditetapkan | Level 2 – Berkembang (skor 36,7) | Berkembang | Cocok dengan rujukan awal |
| 11 | `recZXnXNjB0nypuZQTA` | Raja Ampat | 13 Destinasi Prioritas | Level 3 – Bertumbuh (pemetaan tim); RPJMN: Pengembangan | Belum ditetapkan | Level 3 – Bertumbuh / Rintisan (skor 37,4) | Bertumbuh | Cocok; istilah Level 3 ditulis lengkap di catatan |
| 12 | `recQLaxEP7ZyIMSomAr` | Wakatobi | 13 Destinasi Prioritas | Level 3 – Bertumbuh (pemetaan tim); RPJMN: Pengembangan | Belum ditetapkan | Level 3 – Bertumbuh / Rintisan (skor 34,4) | Bertumbuh | Cocok |
| 13 | `recYTfSF2VEcSTC6V6k` | Morotai | 13 Destinasi Prioritas | Level 3 – Bertumbuh (pemetaan tim); RPJMN: Pengembangan | Belum ditetapkan | Level 3 – Bertumbuh / Rintisan (skor 29,3) | Bertumbuh | Cocok |
| 14 | `recYTgWtljvXCBLxWHk` | Toraja (Kete Kesu) | 5 Destinasi Tambahan | Tidak ada di kolom level_kesiapan_pedoman | Belum ditetapkan | Belum ditempatkan pada level (skor 4A belum tersedia) | Belum ditetapkan (diusulkan tetap) | Di luar 13 destinasi prioritas |
| 15 | `reczCTC3HH1jyJerHHb` | Taman Nasional Teluk Cenderawasih | 5 Destinasi Tambahan | Tidak ada di kolom level_kesiapan_pedoman | Belum ditetapkan | Belum ditempatkan pada level | Belum ditetapkan (diusulkan tetap) | Di luar 13 destinasi prioritas |
| 16 | `recBfAunIEiqewqwJU6` | Pulau Weh | 5 Destinasi Tambahan | Tidak ada di kolom level_kesiapan_pedoman | Belum ditetapkan | Belum ditempatkan pada level | Belum ditetapkan (diusulkan tetap) | Di luar 13 destinasi prioritas |
| 17 | `rec9Qyf9CQTpupovsbC` | Derawan | 5 Destinasi Tambahan | Tidak ada di kolom level_kesiapan_pedoman | Belum ditetapkan | Belum ditempatkan pada level | Belum ditetapkan (diusulkan tetap) | Di luar 13 destinasi prioritas |
| 18 | `rechpvD2Hrn7cPytaM8` | Medan | 5 Destinasi Tambahan | Tidak ada di kolom level_kesiapan_pedoman | Belum ditetapkan | Belum ditempatkan pada level | Belum ditetapkan (diusulkan tetap) | Di luar 13 destinasi prioritas |


Ringkasan versi 2: Level 1 – Siap Jual = Bali, Borobudur–Yogyakarta–Prambanan, Greater Jakarta (3); Level 2 – Berkembang = Kepulauan Riau, Bangka Belitung, Lombok–Gili Tramena, Bromo–Tengger–Semeru, Labuan Bajo, Manado–Likupang, Danau Toba (7); Level 3 – Bertumbuh / Rintisan = Raja Ampat, Wakatobi, Morotai (3).

Lima destinasi berbeda antara kolom rujukan awal dan Tabel 3.4: BYP (2 → 1), Kepulauan Riau (1 → 2), Bangka Belitung (3 → 2), Bromo–Tengger–Semeru (3 → 2), Manado–Likupang (3 → 2). Kolom `level_kesiapan_existing` adalah rujukan historis dan diusulkan **tidak diubah**; perbedaan cukup dijelaskan di `alasan_tim`.

### 3.3 Kolom lain
- `penciri_destinasi` dan `arah_promosi`: kosong pada seluruh 18 baris. Penciri dan arah promosi per level sudah tersedia di `AN-B3-19` (Level 1), `AN-B3-20` (Level 2), dan `AN-B3-21` (Level 3). Pengisiannya dapat dipertimbangkan, tetapi bukan syarat penguncian klasifikasi.
- `alasan_tim` saat ini (13 destinasi): "Level existing adalah pemetaan tim sebelumnya dan hanya menjadi rujukan. Penetapan Siap Jual, Berkembang, atau Bertumbuh beserta penciri dan arah promosi diisi tim."
- `alasan_tim` saat ini (5 tambahan): "Destinasi tambahan. Level kesiapan belum dipetakan; penetapan diisi tim."
- Usulan `alasan_tim` untuk 13 destinasi: "Level kesiapan mengikuti Draf Bab 3 v3 Tim Prisma, Tabel 3.4, berbasis skor 4A, sesuai keputusan Galih 26 Desember 2026 (AN-B3-19 s.d. AN-B3-21). Kolom level_kesiapan_existing adalah pemetaan awal berdasarkan kelompok Renstra/RPJMN dan hanya menjadi rujukan." Untuk Level 3, istilah ditulis "Level 3 – Bertumbuh / Rintisan".
- Usulan `alasan_tim` untuk 5 tambahan: "Destinasi di luar 13 destinasi prioritas. Skor 4A belum tersedia sehingga belum ditempatkan pada level kesiapan. Dicatat sebagai catatan dan masukan tim peneliti kepada Kementerian Pariwisata agar dapat dipertimbangkan sebagai destinasi yang dapat ditargetkan (AN-B3-23)."
- Opsi `penetapan_tim` untuk Level 3 hanya bernama `Bertumbuh`. Penulisan "Level 3 – Bertumbuh / Rintisan" dapat ditempatkan di `alasan_tim` tanpa menambah opsi baru.

---

## 4. `klasifikasi_popularitas_dtw_v1` (0 baris)

Tabel masih kosong, sehingga tidak ada baris yang tinggal dikunci. Penguncian berarti **menambahkan** baris klasifikasi yang sudah tercatat di `AN-B3-24` s.d. `AN-B3-28`.

### 4.1 Skema
`nama_dtw`, `destinasi`, `segmen_pasar` (`Wisman`, `Wisnus`), `kelas_popularitas` (`Populer`, `Dikenal`, `Tumbuh`, `Belum ditetapkan`), `nilai_strategis`, `alasan_tim`, `sumber_resmi`, `tautan_sumber`.

### 4.2 Pemeriksaan ulang volume pencarian Semrush (`semrush_volume_entitas_v1`, tipe entitas `dtw`, 18 konsep)
Angka SV wisman = jumlah 14 basis data pasar wisman; SV wisnus = basis data Indonesia. Hasil hitung ulang sama persis dengan tabel `AN-B3-25` s.d. `AN-B3-28`.

Ambang: wisman, DTW teratas Ubud 124.290 → Populer ≥ 12.429; Dikenal ≥ 1.243. Wisnus, DTW teratas Dieng 301.000 → Populer ≥ 30.100; Dikenal ≥ 3.010.

| No. | DTW | Destinasi padanan | SV wisman | Kelas wisman | SV wisnus | Kelas wisnus | Catatan |
|---:|---|---|---:|---|---:|---|---|
| 1 | Ubud | Bali | 124.290 | Populer | 246.000 | Populer | |
| 2 | Nusa Penida | Bali | 83.280 | Populer | 60.500 | Populer | |
| 3 | Uluwatu | Bali | 66.790 | Populer | 135.000 | Populer | |
| 4 | Seminyak | Bali | 48.810 | Populer | 90.500 | Populer | |
| 5 | Canggu | Bali | 48.760 | Populer | 165.000 | Populer | |
| 6 | Komodo Island / Pulau Komodo | Labuan Bajo | 41.170 | Populer | 27.100 | Dikenal | |
| 7 | Borobudur | Borobudur-Yogyakarta-Prambanan | 36.320 | Populer | 74.000 | Populer | |
| 8 | Gili Islands / Pulau Gili | Lombok-Gili Tramena | 35.910 | Populer | 590 | Tumbuh | Kata kunci "pulau gili" wisnus ditandai anomali kata kunci; tetap dihitung apa adanya |
| 9 | Kawah Ijen | Di luar 18 destinasi (Jawa Timur) | 9.180 | Dikenal | 74.000 | Populer | |
| 10 | Prambanan | Borobudur-Yogyakarta-Prambanan | 8.670 | Dikenal | 74.000 | Populer | |
| 11 | Belitung | Bangka Belitung | 8.310 | Dikenal | 18.100 | Dikenal | |
| 12 | Dieng | Di luar 18 destinasi (Jawa Tengah) | 7.800 | Dikenal | 301.000 | Populer | |
| 13 | Mentawai | Di luar 18 destinasi (Sumatera Barat) | 6.480 | Dikenal | 18.100 | Dikenal | |
| 14 | Karimunjawa | Di luar 18 destinasi (Jawa Tengah) | 6.120 | Dikenal | 110.000 | Populer | |
| 15 | Mandalika | Lombok-Gili Tramena | 2.930 | Dikenal | 40.500 | Populer | |
| 16 | Bunaken | Manado-Likupang | 2.540 | Dikenal | 14.800 | Dikenal | |
| 17 | Tana Toraja | Toraja (Kete Kesu), di luar 13 destinasi prioritas | 2.200 | Dikenal | 5.400 | Dikenal | |
| 18 | Derawan | Derawan, di luar 13 destinasi prioritas | 500 | Tumbuh | 8.100 | Dikenal | |

Usulan isi: **36 baris** (18 DTW × 2 segmen), masing-masing dengan `kelas_popularitas` sesuai tabel di atas, `alasan_tim` yang menyebut SV, porsi terhadap DTW teratas, dan ambang 10%/1%, serta `sumber_resmi` Semrush (`semrush_volume_entitas_v1`, ditarik 12 Desember 2026) dan acuan `AN-B3-24` s.d. `AN-B3-28`.

Rekap: Wisman 8 Populer, 9 Dikenal, 1 Tumbuh. Wisnus 11 Populer, 6 Dikenal, 1 Tumbuh.

### 4.3 Baris anomali dan Puncak Waringin
- `DTW-011` (Parkir mobil Tamansari) dan `DTW-598` (Hamzah Batik Malioboro) berada di `ref_dtw_v1`, bukan di `klasifikasi_popularitas_dtw_v1`. Keduanya tidak memiliki kata kunci Semrush. Karena tabel popularitas kosong, tidak ada yang perlu dihapus. Bila nanti ditambahkan, keduanya cukup ditandai sebagai dikecualikan dari hitungan, tanpa dihapus dari inventaris.
- **Puncak Waringin** (`DTW-036`, Labuan Bajo): tidak ada di `klasifikasi_popularitas_dtw_v1` (tabel kosong), tidak memiliki kata kunci di `semrush_volume_entitas_v1`, dan tidak disebut di `analisis_tim_peneliti_v1`. Pada daftar DTW 18 Desember 2026 statusnya tercatat "belum terklasifikasi". Sesuai arahan, status ini hanya dicatat dan tidak didesak; usulan pengisian 36 baris di atas tidak memasukkan Puncak Waringin.

---

## 5. Butir yang perlu keputusan Galih

1. **Arti "status akhir".** Ketiga tabel tidak memiliki opsi `"Disetujui"`/`"Ditetapkan"`/`"Final"`. Usulan: penguncian dilakukan dengan mengisi nilai klasifikasi versi 2 (Utama/Potensial, Siap Jual/Berkembang/Bertumbuh, Populer/Dikenal/Tumbuh) dan memperbarui `alasan_tim`, tanpa menambah kolom status baru. Penambahan kolom berarti perubahan skema dan perlu persetujuan tersendiri.
2. **Cakupan `klasifikasi_pasar_minat_v1`.** Saat ini hanya 15 negara wisman. Apakah tabel ini juga diisi dengan 38 provinsi wisnus, minat wisman, minat wisnus, dan ceruk usulan? Bila ya, bagaimana mencatat Wisata Kuliner (minat pendamping) dan Edukasi (minat bawaan/melekat) karena tidak ada opsi status yang sesuai: (a) ditambahkan sebagai baris dengan `status_klasifikasi` = `Belum ditetapkan` dan keterangan di `alasan_tim`; (b) tidak dijadikan baris, cukup dicatat di `alasan_tim`; atau (c) menambah opsi baru (perubahan skema). Hal serupa berlaku untuk 5 ceruk Pariwisata Naik Kelas: memakai opsi `Fokus` sebagai baris terpisah, atau mencatatnya di `alasan_tim`.
3. **Lima destinasi tambahan** diusulkan tetap `Belum ditetapkan` pada `penetapan_tim`, dengan `alasan_tim` yang menjelaskan posisinya sebagai catatan dan masukan tim kepada Kementerian Pariwisata.

---

## 6. Rencana pembaruan ringkas (belum dijalankan)

| Tabel | Tindakan yang diusulkan | Jumlah |
|---|---|---:|
| `klasifikasi_pasar_minat_v1` | Ubah `status_klasifikasi` 15 negara (7 Utama, 8 Potensial) dan perbarui `alasan_tim` | 15 baris diubah |
| `klasifikasi_pasar_minat_v1` | Tambah baris wisnus dan minat, bila disetujui | 61–68 baris baru |
| `klasifikasi_kesiapan_destinasi_v1` | Ubah `penetapan_tim` 13 destinasi sesuai Tabel 3.4 dan perbarui `alasan_tim`; 5 tambahan tetap `Belum ditetapkan` dengan `alasan_tim` diperbarui | 13 + 5 baris diubah |
| `klasifikasi_popularitas_dtw_v1` | Tambah 18 DTW × 2 segmen dari volume pencarian Semrush | 36 baris baru |
