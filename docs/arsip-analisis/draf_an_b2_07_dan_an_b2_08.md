# Draf AN-B2-07 dan AN-B2-08 — Bab II Subbab 2.4 Produk Pariwisata

**Status:** draf diperbarui pada 25 Desember 2026 (malam, WIB) sesuai arahan Galih: entri DTW janggal diabaikan dari hitungan, popularitas memakai volume pencarian Semrush, dan istilah Level 3 ditulis "Level 3 – Bertumbuh / Rintisan". **Disimpan ke Teable `analisis_tim_peneliti_v1` sebagai Draf** sesuai persetujuan Galih (25 Desember 2026), dan sudah dibaca ulang untuk verifikasi.
**Disusun:** 25 Desember 2026 (WIB), dari tabel terverifikasi di base Teable `bsemLeX4HiUacV4SzTO`.
**Slot:**
- `AN-B2-07` (`recBGodDwDHhXT35pKL`) — 2.4 Produk Pariwisata: Destinasi — *Kaitan kesiapan destinasi dengan intensitas dan cara promosi* (elemen pedoman B2-28; cakupan 18 destinasi; status saat ini *Belum diisi*).
- `AN-B2-08` (`recuKu8XPE2iW51vdls`) — 2.4 Produk Pariwisata: Daya Tarik Wisata — *Analisis pembeda antar destinasi berdasarkan daya tarik wisata unggulannya* (elemen pedoman B2-31; cakupan 18 destinasi dan DTW; status saat ini *Belum diisi*).

**Cakupan 18 destinasi (sesuai keputusan Galih 22 Desember 2026, tercatat di `klasifikasi_kesiapan_destinasi_v1`):**
- **13 destinasi prioritas kementerian** = 10 Destinasi Pariwisata Prioritas (DPP) + 3 Destinasi Pariwisata Regeneratif.
  - 4 DPP percepatan: Borobudur-Yogyakarta-Prambanan (BYP), Lombok-Gili Tramena, Danau Toba, Labuan Bajo.
  - 6 DPP pengembangan: Manado-Likupang, Bangka Belitung, Raja Ampat, Bromo-Tengger-Semeru, Wakatobi, Morotai.
  - 3 Destinasi Pariwisata Regeneratif: Bali, Greater Jakarta, Kepulauan Riau.
- **5 destinasi tambahan (label: "Di luar 13 destinasi prioritas"):** Toraja (Kete Kesu) `DST-K01`, Taman Nasional Teluk Cenderawasih `DST-K02`, Pulau Weh `DST-K03`, Derawan `DST-K04`, Medan `DST-K05`.

---

## Bagian A — AN-B2-07: Kaitan Kesiapan Destinasi dengan Intensitas dan Cara Promosi

### A.1 Dasar pedoman
**Sumber istilah level.** Istilah **Level 1 – Siap Jual, Level 2 – Berkembang, dan Level 3 – Bertumbuh / Rintisan** bersumber resmi dari *Pedoman Penyusunan Strategi Pemasaran Pariwisata* (Kementerian Pariwisata, Desember 2025, hlm. 27 dan 42–45). Dalam pedoman, Level 3 tertulis "Bertumbuh"; berdasarkan perbaikan dari Kementerian Pariwisata, istilah "Bertumbuh" direncanakan diganti menjadi "Rintisan", sehingga draf ini menulis "Level 3 – Bertumbuh / Rintisan". Penempatan setiap destinasi pada level tertentu adalah **rujukan kerja tim** (pemetaan tim sebelumnya di `klasifikasi_kesiapan_destinasi_v1`), bukan penetapan resmi.

Pedoman Strategi Pemasaran Pariwisata (Kemenpar, Desember 2025) menyatakan bahwa tidak seluruh destinasi dapat dipromosikan pada skala dan intensitas yang sama (hlm. 23), dan analisis kesiapan dipakai untuk (1) menentukan destinasi yang siap untuk kampanye pemasaran skala besar, (2) mengidentifikasi cara promosi untuk destinasi yang baru tumbuh atau sedang berkembang, dan (3) menyusun strategi pemasaran yang sejalan dengan rencana pengembangan destinasinya. Kesiapan dinilai dari empat aspek: atraksi (*attraction*), amenitas (*amenity*), aksesibilitas (*accessibility*), dan layanan pendukung (*ancillary*) — kerangka 4A.

Pada hlm. 42–44, pedoman mengarahkan:
- **Level 1 – Siap Jual:** ekspansi pasar, penetrasi segmen baru, penguatan posisi; kampanye *branding* skala besar, pameran, promosi bersama (*joint promotion*) dengan maskapai dan agen perjalanan daring (*Online Travel Agent*, OTA), aktivasi digital, dan temu bisnis (*business matching*).
- **Level 2 – Berkembang:** *branding* digital maupun luring, perjalanan pengenalan (*familiarization trip*) untuk media, *influencer*, dan industri, promosi skala nasional dan selektif, serta promosi bertahap sesuai kapasitas layanan.
- **Level 3 – Bertumbuh / Rintisan:** terbatas dan selektif; pembangunan kesadaran (*awareness*) awal, edukasi pasar dan penyemaian minat, promosi melalui media milik sendiri (*owned media*), dan penguatan kapasitas promosi daerah; tidak dialokasikan untuk promosi masif.

### A.2 Status penetapan level di Teable
Pada `klasifikasi_kesiapan_destinasi_v1`, kolom `penetapan_tim` untuk **seluruh 18 destinasi masih "Belum ditetapkan"**, dan kolom `penciri_destinasi` serta `arah_promosi` masih kosong. Level yang tersedia adalah **level kesiapan hasil pemetaan tim sebelumnya** (`level_kesiapan_existing`), yang menurut catatan tabel "hanya menjadi rujukan". Karena itu, draf ini memakai level pemetaan tersebut **sebagai rujukan kerja**, bukan sebagai penetapan final. Penetapan level beserta penciri dan arah promosi per level merupakan isi slot Bab III (`AN-B3-19` s.d. `AN-B3-22`).

### A.3 Tabel ringkas 18 destinasi: kesiapan dan indikator pendukung

Catatan kolom:
- **Skor 4A** dari `skor_kesiapan_4a_v1` (skala 0–100). Baris skor total di tabel itu berstatus `CONTOH/deskriptif`, sehingga dipakai sebagai gambaran pembanding, bukan nilai resmi. Skor 4A hanya tersedia untuk 13 destinasi prioritas.
- **Rute internasional terjadwal** dan **kunjungan wisatawan mancanegara (wisman) melalui gerbang** dari `destinasi_indikator_4a`. Angka gerbang mengikuti gerbang yang melayani kawasan; untuk Danau Toba dan Bromo-Tengger-Semeru, gerbangnya adalah *hub* di luar delineasi (Kualanamu dan Juanda), sehingga menjadi proksi.
- **Kamar hotel bintang 2025** dari `destinasi_indikator_4a`, pada tingkat **provinsi proksi** (bukan khusus kawasan).

| No | Destinasi | Kelompok | Level kesiapan (pemetaan tim, rujukan) | Kategori RPJMN | Skor 4A: Attraction / Amenity / Accessibility / Ancillary | Skor rerata 4A (deskriptif) | Kelas 4A (aspek terlemah) | Rute internasional terjadwal (Nov–Des 2026) | Kunjungan wisman melalui gerbang 2025 | Kamar hotel bintang 2025 (provinsi proksi) |
|---:|---|---|---|---|---|---:|---|---:|---:|---|
| 1 | Bali | 13 prioritas – Regeneratif | Level 1 – Siap Jual | Penguatan | 79,2 / 72,6 / 63,2 / 73,6 | 72,2 | Accessibility / I. Relatif siap | 41 | 6.935.563 | 84.500 (Bali) |
| 2 | Greater Jakarta | 13 prioritas – Regeneratif | Level 1 – Siap Jual | Penguatan | 48,7 / 47,4 / 88,8 / 50,3 | 58,8 | Amenity / I. Relatif siap | 49 | 2.760.838 | 55.092 (DKI Jakarta) |
| 3 | Kepulauan Riau | 13 prioritas – Regeneratif | Level 1 – Siap Jual | Penguatan | 23,1 / 65,1 / 75,5 / 53,9 | 54,4 | Attraction / III. Tertahan satu aspek | 3 | 2.007.392 | 12.539 (Kepulauan Riau) |
| 4 | Borobudur-Yogyakarta-Prambanan | 13 prioritas – DPP percepatan | Level 2 – Berkembang | Percepatan | 53,6 / 53,9 / 63,3 / 73,1 | 61,0 | Attraction / I. Relatif siap | 4 | 108.823 | 21.467 (DI Yogyakarta) |
| 5 | Lombok-Gili Tramena | 13 prioritas – DPP percepatan | Level 2 – Berkembang | Percepatan | 33,8 / 48,3 / 52,0 / 55,0 | 47,3 | Attraction / II. Siap bersyarat | 2 | 94.675 | 13.636 (NTB) |
| 6 | Danau Toba | 13 prioritas – DPP percepatan | Level 2 – Berkembang | Percepatan | 34,1 / 21,7 / 38,8 / 52,0 | 36,7 | Amenity / III. Tertahan satu aspek | 5 | 289.656 (proksi Kualanamu) | 13.570 (Sumatera Utara) |
| 7 | Labuan Bajo | 13 prioritas – DPP percepatan | Level 2 – Berkembang | Percepatan | 18,7 / 24,4 / 66,2 / 44,2 | 38,4 | Attraction / IV. Kendala ganda | 2 | belum ada data | 5.058 (NTT) |
| 8 | Manado-Likupang | 13 prioritas – DPP pengembangan | Level 3 – Bertumbuh / Rintisan | Pengembangan | 34,3 / 27,6 / 40,6 / 49,6 | 38,0 | Amenity / III. Tertahan satu aspek | 5 | 61.495 | 5.813 (Sulawesi Utara) |
| 9 | Bangka Belitung | 13 prioritas – DPP pengembangan | Level 3 – Bertumbuh / Rintisan | Pengembangan | 35,7 / 44,7 / 57,9 / 61,6 | 50,0 | Attraction / II. Siap bersyarat | 1 | belum ada data | 4.130 (Kep. Bangka Belitung) |
| 10 | Raja Ampat | 13 prioritas – DPP pengembangan | Level 3 – Bertumbuh / Rintisan | Pengembangan | 40,4 / 38,5 / 33,3 / 37,4 | 37,4 | Accessibility / IIb. Merata tetapi rendah | 0 | belum ada data | 1.473 (Papua Barat Daya) |
| 11 | Bromo-Tengger-Semeru | 13 prioritas – DPP pengembangan | Level 3 – Bertumbuh / Rintisan | Pengembangan | 37,4 / 52,2 / 35,6 / 44,0 | 42,3 | Accessibility / II. Siap bersyarat | 10 | 329.945 (proksi Juanda) | 42.389 (Jawa Timur) |
| 12 | Wakatobi | 13 prioritas – DPP pengembangan | Level 3 – Bertumbuh / Rintisan | Pengembangan | 21,8 / 32,1 / 30,3 / 53,5 | 34,4 | Attraction / III. Tertahan satu aspek | 0 | belum ada data | 1.992 (Sulawesi Tenggara) |
| 13 | Morotai | 13 prioritas – DPP pengembangan | Level 3 – Bertumbuh / Rintisan | Pengembangan | 12,2 / 23,7 / 45,0 / 36,3 | 29,3 | Attraction / IV. Kendala ganda | 0 | belum ada data | 1.133 (Maluku Utara) |
| 14 | Toraja (Kete Kesu) | Di luar 13 destinasi prioritas | Belum dipetakan | – | belum ada data | – | – | belum ada data | belum ada data | 14.431 (Sulawesi Selatan) |
| 15 | Taman Nasional Teluk Cenderawasih | Di luar 13 destinasi prioritas | Belum dipetakan | – | belum ada data | – | – | belum ada data | belum ada data | 695 (Papua Barat) |
| 16 | Pulau Weh | Di luar 13 destinasi prioritas | Belum dipetakan | – | belum ada data | – | – | belum ada data (proksi provinsi Aceh: Bandara Sultan Iskandar Muda) | 44.826 (proksi Sultan Iskandar Muda, provinsi Aceh) | 3.553 (Aceh) |
| 17 | Derawan | Di luar 13 destinasi prioritas | Belum dipetakan | – | belum ada data | – | – | belum ada data | belum ada data | 7.128 (Kalimantan Timur) |
| 18 | Medan | Di luar 13 destinasi prioritas | Belum dipetakan | – | belum ada data | – | – | 5 (proksi provinsi Sumatera Utara) | 289.656 (proksi Kualanamu, provinsi Sumatera Utara) | 13.570 (Sumatera Utara) |

**Pembacaan indikator:**
1. **Level 1 – Siap Jual (Bali, Greater Jakarta, Kepulauan Riau)** memiliki skor rerata 4A tertinggi (72,2; 58,8; 54,4) dan merupakan pintu masuk wisman terbesar: 6,94 juta, 2,76 juta, dan 2,01 juta kunjungan melalui gerbang pada 2025. Bali dan Greater Jakarta juga memiliki rute internasional terjadwal terbanyak (41 dan 49). Kepulauan Riau hanya memiliki 3 rute internasional terjadwal, tetapi menerima 2,01 juta kunjungan melalui pintu laut dan udara Batam, Tanjung Uban, Tanjung Pinang, dan Tanjung Balai, yang menunjukkan peran besar akses laut lintas batas dari Singapura dan Malaysia. Skor Attraction Kepulauan Riau rendah (23,1), sehingga kelas 4A-nya "III. Tertahan satu aspek".
2. **Level 2 – Berkembang (BYP, Lombok-Gili Tramena, Danau Toba, Labuan Bajo)** berada di antara Level 1 dan Level 3. BYP memiliki skor rerata 61,0, lebih tinggi daripada Greater Jakarta dan Kepulauan Riau, tetapi tetap dipetakan sebagai Level 2. Danau Toba tertahan pada amenitas (21,7) dan Labuan Bajo pada atraksi (18,7) serta amenitas (24,4).
3. **Level 3 – Bertumbuh / Rintisan (Manado-Likupang, Bangka Belitung, Raja Ampat, Bromo-Tengger-Semeru, Wakatobi, Morotai)** umumnya memiliki akses internasional langsung terbatas: Raja Ampat, Wakatobi, dan Morotai tercatat 0 rute internasional terjadwal, dan Bangka Belitung 1 rute dengan hanya 22 penumpang internasional bandara pada 2025. Pengecualian adalah Bromo-Tengger-Semeru (10 rute melalui Juanda) dan Manado-Likupang (5 rute), serta Bangka Belitung yang skor rerata 4A-nya (50,0) lebih tinggi daripada seluruh destinasi Level 2 selain BYP.
4. **5 destinasi tambahan** belum memiliki pemetaan level kesiapan maupun skor 4A. Indikator yang tersedia hanya berupa proksi provinsi, sehingga tidak cukup untuk menetapkan level.

### A.4 Kaitan kesiapan dengan intensitas dan cara promosi (usulan draf)

Prinsip: kesiapan destinasi menentukan **intensitas promosi, tahap *funnel* yang ditekankan, jenis pesan, dan segmen sasaran**. Perbaikan fisik dan mutu destinasi (amenitas, akses, kebersihan) berada di luar kewenangan langsung Kemenpar dan dicatat sebagai ***pending* lintas kementerian/lembaga dan pemerintah daerah (pemda)**. Karena itu, arah di bawah hanya mengatur cara pemasaran, bukan pembangunan infrastruktur.

| Level kesiapan (rujukan) | Intensitas promosi | Tahap *funnel* yang ditekankan | Cara dan pesan promosi | Segmen sasaran | Destinasi |
|---|---|---|---|---|---|
| Level 1 – Siap Jual | Tinggi; kampanye skala besar | Konversi dan Advokasi, dengan Inspirasi untuk segmen baru | Kampanye *branding* destinasi, promosi bersama maskapai dan OTA, paket siap beli, program loyalitas dan ajakan merekomendasikan; Bali sebagai pintu masuk paket *Bali Plus* / destinasi ganda (*dual destination*) ke destinasi lain | Pasar yang sudah mengenal Indonesia dan wisatawan berulang (*repeater*), serta segmen baru bernilai tinggi | Bali, Greater Jakarta, Kepulauan Riau |
| Level 2 – Berkembang | Sedang dan selektif; bertahap sesuai kapasitas layanan | Pertimbangan dan Konversi | Perjalanan pengenalan untuk media, *influencer*, dan industri; paket tambahan (*add-on*) dari *hub* Bali, Jakarta, atau Kepulauan Riau; konten panduan perencanaan yang menjawab pertanyaan praktis | Segmen minat khusus yang sesuai daya tarik unggulan destinasi (budaya, bahari, alam) | BYP, Lombok-Gili Tramena, Danau Toba, Labuan Bajo |
| Level 3 – Bertumbuh / Rintisan | Terkendali dan terbatas; tidak masif | Inspirasi dan Pertimbangan | Penceritaan (*storytelling*) dan konten edukasi tentang potensi destinasi, posisi sebagai destinasi di luar jalur umum (*off the beaten track*), tanpa janji berlebihan (*over-promising*) soal akses dan fasilitas; media milik sendiri | Komunitas minat khusus (selam, ekowisata, petualangan, sejarah) | Manado-Likupang, Bangka Belitung, Raja Ampat, Bromo-Tengger-Semeru, Wakatobi, Morotai |
| Belum dipetakan (5 tambahan) | Belum diusulkan; menunggu pemetaan level | Belum diusulkan | Diperlakukan sebagai pelengkap portofolio di luar 13 destinasi prioritas sampai levelnya dipetakan | Belum diusulkan | Toraja (Kete Kesu), Taman Nasional Teluk Cenderawasih, Pulau Weh, Derawan, Medan |

**Catatan silang dengan tahap *funnel* pasar.** Tahap *funnel* awal 15 pasar (misalnya Konversi dan Advokasi untuk Malaysia, India, Singapura, Australia) adalah tahap pada sisi **pasar**, sedangkan tahap yang ditekankan pada tabel di atas adalah sisi **produk/destinasi**. Keduanya perlu dipadukan di Bab III: misalnya, pasar Konversi dan Advokasi dapat diarahkan membeli paket destinasi Level 1, sedangkan destinasi Level 3 tetap dikenalkan secara terbatas kepada segmen minat khusus di pasar mana pun.

**Konten ramah pencarian kecerdasan buatan (AI).** Sesuai aturan lintas pasar, setiap destinasi perlu memiliki konten faktual dan terstruktur yang mudah dirujuk platform AI (lokasi, akses, daya tarik unggulan, musim, dan fasilitas yang benar-benar tersedia), dalam bahasa Inggris dan/atau bahasa asli negara sasaran. Untuk destinasi Level 3 dan destinasi tambahan, konten ini menjadi sarana utama membangun kesadaran awal tanpa promosi masif, dan isinya harus sesuai kondisi nyata agar tidak menimbulkan janji berlebihan.

### A.5 Draf narasi untuk kolom `hasil_analisis_insight` (AN-B2-07)

Kesiapan destinasi menentukan skala dan intensitas promosi karena tidak seluruh destinasi dapat dipromosikan dengan cara yang sama (Pedoman Strategi Pemasaran Pariwisata, hlm. 23). Dari 18 destinasi yang dicakup, 13 merupakan destinasi prioritas kementerian (10 DPP dan 3 Destinasi Pariwisata Regeneratif) dan 5 merupakan destinasi tambahan di luar 13 destinasi prioritas. Berdasarkan pemetaan tim sebelumnya yang masih menjadi rujukan (penetapan tim belum dilakukan), tiga Destinasi Pariwisata Regeneratif (Bali, Greater Jakarta, Kepulauan Riau) berada pada Level 1 – Siap Jual; empat DPP percepatan (Borobudur-Yogyakarta-Prambanan, Lombok-Gili Tramena, Danau Toba, Labuan Bajo) pada Level 2 – Berkembang; dan enam DPP pengembangan (Manado-Likupang, Bangka Belitung, Raja Ampat, Bromo-Tengger-Semeru, Wakatobi, Morotai) pada Level 3 – Bertumbuh / Rintisan. Lima destinasi tambahan belum dipetakan levelnya.

Indikator pendukung menunjukkan pola yang sejalan dengan pemetaan tersebut. Destinasi Level 1 memiliki skor rerata 4A tertinggi (Bali 72,2; Greater Jakarta 58,8; Kepulauan Riau 54,4) dan menjadi pintu masuk wisman terbesar pada 2025 (6.935.563; 2.760.838; dan 2.007.392 kunjungan melalui gerbang). Destinasi Level 2 memiliki skor rerata 36,7–61,0, dengan aspek amenitas yang tertahan di Danau Toba (21,7) serta atraksi dan amenitas di Labuan Bajo (18,7 dan 24,4). Destinasi Level 3 umumnya memiliki akses internasional langsung terbatas: Raja Ampat, Wakatobi, dan Morotai tidak memiliki rute internasional terjadwal, dan Bangka Belitung hanya memiliki 1 rute. Terdapat beberapa ketidaksesuaian yang perlu dicermati: skor rerata BYP (61,0) lebih tinggi daripada Greater Jakarta dan Kepulauan Riau, dan skor rerata Bangka Belitung (50,0) lebih tinggi daripada tiga destinasi Level 2. Hal ini menunjukkan bahwa level kesiapan tidak hanya ditentukan oleh skor teknis, tetapi juga oleh peran strategis destinasi.

### A.6 Draf narasi untuk kolom `implikasi_atau_rekomendasi` (AN-B2-07)

1. **Level 1 – Siap Jual (Bali, Greater Jakarta, Kepulauan Riau):** intensitas promosi tinggi dengan penekanan pada tahap Konversi dan Advokasi, melalui kampanye *branding*, promosi bersama maskapai dan OTA, serta paket siap beli. Bali diposisikan sebagai pintu masuk paket *Bali Plus* atau destinasi ganda ke destinasi lain, sedangkan Greater Jakarta dan Kepulauan Riau diarahkan pada wisata perkotaan, MICE (pertemuan, insentif, konvensi, dan pameran), dan kunjungan lintas batas.
2. **Level 2 – Berkembang (BYP, Lombok-Gili Tramena, Danau Toba, Labuan Bajo):** intensitas sedang dan selektif dengan penekanan pada tahap Pertimbangan dan Konversi, melalui perjalanan pengenalan, paket tambahan dari *hub*, dan konten panduan perencanaan, yang ditujukan pada segmen minat khusus sesuai daya tarik unggulan masing-masing.
3. **Level 3 – Bertumbuh / Rintisan (Manado-Likupang, Bangka Belitung, Raja Ampat, Bromo-Tengger-Semeru, Wakatobi, Morotai):** intensitas terkendali dengan penekanan pada tahap Inspirasi dan Pertimbangan, melalui penceritaan, edukasi pasar, dan media milik sendiri, tanpa janji berlebihan mengenai akses dan fasilitas.
4. **Lima destinasi tambahan (Toraja, Taman Nasional Teluk Cenderawasih, Pulau Weh, Derawan, Medan):** belum diusulkan arah promosinya sampai level kesiapannya dipetakan.
5. **Konten ramah pencarian AI** disiapkan untuk seluruh destinasi dan seluruh pasar, dengan isi faktual yang sesuai kondisi nyata destinasi.
6. ***Pending* lintas lembaga:** perbaikan fisik dan mutu destinasi, termasuk amenitas, aksesibilitas, dan kebersihan yang menjadi aspek terlemah di beberapa destinasi, berada di luar kewenangan langsung Kemenpar dan dicatat sebagai konteks *pending* lintas kementerian/lembaga dan pemda, bukan sebagai aksi pemasaran Kemenpar.

---

## Bagian B — AN-B2-08: Pembeda Antar Destinasi Berdasarkan Daya Tarik Wisata Unggulannya

### B.1 Dasar pedoman dan metode hitung
Pedoman hlm. 25 menyatakan bahwa analisis daya tarik wisata (DTW) dilakukan untuk mengidentifikasi daya tarik unggulan, memahami keragaman produk, dan memberi wawasan diferensiasi agar destinasi tidak saling bersaing secara internal, tetapi saling melengkapi dalam portofolio nasional. Jenis DTW terdiri atas alam, budaya, dan buatan (hlm. 24).

**Sumber dan cara hitung (skrip `olah_dtw.py` dan `olah_dtw_objek.py`):**
- Master DTW `ref_dtw_v1` berisi **1.363 baris**. Dari jumlah itu, **667 baris** terkait 18 destinasi: 13 destinasi prioritas, Toraja (Kete Kesu), dan Taman Nasional Teluk Cenderawasih berdasarkan `destinasi_id`; Pulau Weh sebagai baris Kota Sabang dan Medan sebagai baris Kota Medan yang tercatat di destinasi provinsi. **Derawan tidak memiliki baris DTW** di `ref_dtw_v1`.
- Hitungan utama memakai **objek DTW unik**: hanya kelas `atraksi` dan `aktivitas` (operator paket dan kuliner dikeluarkan), bagian kompleks dikeluarkan, dan duplikat/nama lain digabung melalui kolom `objek_wakil_grup` pada tabel kerja `rincian-dtw-per-baris.csv` (18 Desember 2026, diturunkan dari `ref_dtw_v1` dan `destinasi_tempat_rating`). Untuk destinasi tambahan, duplikat nama yang jelas digabung manual (Maimun Palace = Istana Maimun). Sesuai arahan Galih 25 Desember 2026, Ke'te' Kesu' (DTW-733) dan Ke'te' Kesu' Toraja (DTW-732) digabung menjadi satu objek, dan entri janggal diabaikan dari hitungan tanpa dihapus dari Teable (lihat B.2).
- **Jenis DTW:** nilai langsung sumber (Alam/Budaya/Buatan); subjenis hasil *crawl* dipadankan (misalnya `pantai`, `taman_nasional` → Alam; `heritage_tradisional`, `tempat_ibadah` → Budaya); lalu diterapkan aturan jenis DTW final di BRIEF bagian 3.4 (Ragunan dan TMII = Buatan; kebun raya = Alam; alun-alun = Budaya; desa wisata = Budaya). Nilai "Belum terklasifikasi", "Lainnya", "aktivitas", "paket", dan kosong dibiarkan sebagai **Belum ditetapkan**.
- **DTW unggulan** dikenali dari penyebutan dalam dokumen kementerian (kolom `disebut_dokumen_kementerian` pada tabel kerja 18 Desember 2026). Jumlah ulasan Google hanya menjadi konteks tambahan dan tidak tersedia untuk sebagian objek, terutama di Bali, Labuan Bajo, Pulau Weh, dan Medan.
- **Popularitas** diukur dari volume pencarian Semrush (`semrush_volume_entitas_v1`), sesuai arahan Galih 25 Desember 2026 (lihat B.3).
- Tabel `klasifikasi_popularitas_dtw_v1` (Populer/Dikenal/Tumbuh) **masih kosong**. Karena itu, klasifikasi popularitas pada bagian B.3 disusun langsung dari volume pencarian Semrush sebagai usulan awal.

### B.2 Sebaran dan komposisi jenis DTW per destinasi (objek unik, hitungan bersih)

**Entri janggal yang diabaikan dari hitungan (arahan Galih, 25 Desember 2026).** Entri berikut **diabaikan dari hitungan analisis, tetapi tidak dihapus dari Teable**:
- `DTW-011` *Parkir mobil Tamansari* (BYP): titik parkir, bukan daya tarik wisata.
- `DTW-598` *Hamzah Batik Malioboro* (BYP): toko batik, bukan daya tarik wisata.
- Duplikat `DTW-733` *Ke'te' Kesu'* digabung dengan `DTW-732` *Ke'te' Kesu' Toraja* menjadi 1 objek di Toraja.

**Pemeriksaan Tugu Zero Point.** `DTW-045` *Tugu Zero Point* **tidak diabaikan**. Koordinat Google Maps (1,4907 LU; 124,8391 BT) dan label Tripadvisor "Zero Point Manado" menunjukkan objek ini memang berada di Kota Manado. Baris `DTW-782` *Zero Point* yang beralamat Jakarta Selatan adalah duplikatnya (jumlah ulasan 4.082 berbanding 4.090) dan sudah tergabung dalam satu objek, sehingga tidak menambah hitungan.

Hasilnya, jumlah objek DTW unik bersih pada 18 destinasi adalah **541** (sebelumnya 544).

| No | Destinasi | Kelompok | Objek DTW unik (bersih) | Alam | Budaya | Buatan | Belum ditetapkan | Porsi Alam / Budaya / Buatan dari yang terklasifikasi |
|---:|---|---|---:|---:|---:|---:|---:|---|
| 1 | Borobudur-Yogyakarta-Prambanan | 13 prioritas | 109 | 49 | 51 | 7 | 2 | 45,8% / 47,7% / 6,5% |
| 2 | Lombok-Gili Tramena | 13 prioritas | 20 | 14 | 0 | 2 | 4 | 87,5% / 0,0% / 12,5% |
| 3 | Danau Toba | 13 prioritas | 25 | 15 | 7 | 2 | 1 | 62,5% / 29,2% / 8,3% |
| 4 | Labuan Bajo | 13 prioritas | 29 | 24 | 0 | 2 | 3 | 92,3% / 0,0% / 7,7% |
| 5 | Manado-Likupang | 13 prioritas | 17 | 5 | 4 | 5 | 3 | 35,7% / 28,6% / 35,7% |
| 6 | Bangka Belitung | 13 prioritas | 14 | 7 | 2 | 0 | 5 | 77,8% / 22,2% / 0,0% |
| 7 | Raja Ampat | 13 prioritas | 19 | 12 | 1 | 1 | 5 | 85,7% / 7,1% / 7,1% |
| 8 | Bromo-Tengger-Semeru | 13 prioritas | 23 | 11 | 2 | 0 | 10 | 84,6% / 15,4% / 0,0% |
| 9 | Wakatobi | 13 prioritas | 21 | 9 | 3 | 2 | 7 | 64,3% / 21,4% / 14,3% |
| 10 | Morotai | 13 prioritas | 10 | 1 | 2 | 0 | 7 | 33,3% / 66,7% / 0,0% |
| 11 | Bali | 13 prioritas | 133 | 76 | 31 | 13 | 13 | 63,3% / 25,8% / 10,8% |
| 12 | Greater Jakarta | 13 prioritas | 58 | 12 | 28 | 15 | 3 | 21,8% / 50,9% / 27,3% |
| 13 | Kepulauan Riau | 13 prioritas | 36 | 10 | 6 | 17 | 3 | 30,3% / 18,2% / 51,5% |
| 14 | Toraja (Kete Kesu) | Di luar 13 destinasi prioritas | 10 | 0 | 5 | 0 | 5 | 0,0% / 100,0% / 0,0% |
| 15 | Taman Nasional Teluk Cenderawasih | Di luar 13 destinasi prioritas | 1 | 1 | 0 | 0 | 0 | 100,0% / 0,0% / 0,0% |
| 16 | Pulau Weh | Di luar 13 destinasi prioritas | 1 | 1 | 0 | 0 | 0 | 100,0% / 0,0% / 0,0% |
| 17 | Derawan | Di luar 13 destinasi prioritas | 0 | 0 | 0 | 0 | 0 | belum ada data |
| 18 | Medan | Di luar 13 destinasi prioritas | 15 | 0 | 5 | 1 | 9 | 0,0% / 83,3% / 16,7% |
| | **Jumlah** | | **541** | **247** | **147** | **67** | **80** | |

Catatan: Morotai tampak dominan budaya hanya karena 7 dari 10 objeknya belum ditetapkan jenisnya, sementara pantai-pantainya (Dodola, Gorango, Sopi) termasuk yang belum ditetapkan. Karena itu, komposisi Morotai tidak dapat dibaca sebagai dominasi budaya.

### B.3 Popularitas destinasi dan daya tarik wisata berdasarkan volume pencarian Semrush

Menurut arahan Galih (25 Desember 2026), popularitas destinasi dan daya tarik wisata diukur dari **seberapa sering calon wisatawan mencari destinasi atau daya tarik tersebut, yang diukur dengan Semrush**. Jumlah ulasan Google tidak lagi menjadi ukuran utama popularitas dan hanya dipakai sebagai konteks tambahan pada bagian B.4.

**Sumber dan cakupan.** Data berasal dari tabel Teable `semrush_volume_entitas_v1` (648 baris, ditarik 12 Desember 2026, laporan *phrase_these*). Angka adalah rata-rata pencarian bulanan Google untuk bulan terbaru yang tersedia di tiap basis data saat penarikan. Cakupan pasar adalah 15 basis data Semrush: 14 pasar wisatawan mancanegara (Australia, Singapura, Malaysia, Jepang, Amerika Serikat, Inggris, India, Korea Selatan, Prancis, Jerman, Belanda, Rusia, Uni Emirat Arab, dan Arab Saudi) serta Indonesia (Nusantara). Tiongkok daratan tidak tersedia di Semrush. Tabel Semrush lain di Teable berisi frasa niat pencarian (hotel, penerbangan, pertanyaan) dan tidak dipakai sebagai volume entitas.

**Ukuran utama** adalah jumlah volume pencarian pada **14 pasar wisatawan mancanegara**, karena strategi ini terutama menyasar wisatawan mancanegara. Volume Indonesia (Nusantara) ditampilkan terpisah sebagai pembanding karena skalanya jauh lebih besar dan urutannya berbeda.

**Usulan ambang kelas (usulan tim, bukan ambang resmi kementerian).** Kelas dihitung relatif terhadap entitas dengan volume tertinggi pada daftar yang sama:
- **Populer:** volume paling sedikit 10% dari entitas teratas.
- **Dikenal:** volume paling sedikit 1% dan kurang dari 10% dari entitas teratas.
- **Tumbuh:** volume kurang dari 1% dari entitas teratas.

Untuk daftar destinasi, entitas teratas adalah Bali (1.176.700), sehingga batas Populer adalah 117.670 dan batas Dikenal adalah 11.767. Untuk daftar daya tarik wisata, entitas teratas adalah Ubud (124.290), sehingga batas Populer adalah 12.429 dan batas Dikenal adalah 1.243.

**Tabel B.3-1. Popularitas kata kunci destinasi menurut volume pencarian Semrush (14 pasar wisman)**

| Peringkat | Kata kunci Semrush | Padanan destinasi | Volume 14 pasar wisman | Porsi terhadap Bali | Usulan kelas (wisman) | Volume Nusantara | Kelas pembanding Nusantara |
|---:|---|---|---:|---:|---|---:|---|
| 1 | bali | Bali | 1.176.700 | 100,00% | Populer | 246.000 | Populer (peringkat 4) |
| 2 | jakarta | Greater Jakarta | 328.000 | 27,87% | Populer | 450.000 | Populer (peringkat 2) |
| 3 | lombok | Lombok-Gili Tramena | 129.000 | 10,96% | Populer | 110.000 | Dikenal (peringkat 5) |
| 4 | batam | Kepulauan Riau | 82.180 | 6,98% | Dikenal | 110.000 | Dikenal (peringkat 6) |
| 5 | raja ampat | Raja Ampat | 80.410 | 6,83% | Dikenal | 60.500 | Dikenal (peringkat 10) |
| 6 | labuan bajo | Labuan Bajo | 51.000 | 4,33% | Dikenal | 110.000 | Dikenal (peringkat 7) |
| 7 | bandung | Di luar 18 destinasi (Bandung) | 50.390 | 4,28% | Dikenal | 1.220.000 | Populer (peringkat 1) |
| 8 | gunung bromo / mount bromo | Bromo-Tengger-Semeru | 46.830 | 3,98% | Dikenal | 110.000 | Dikenal (peringkat 8) |
| 9 | yogyakarta | Borobudur-Yogyakarta-Prambanan | 46.770 | 3,97% | Dikenal | 368.000 | Populer (peringkat 3) |
| 10 | bintan | Kepulauan Riau | 30.900 | 2,63% | Dikenal | 18.100 | Dikenal (peringkat 13) |
| 11 | danau toba / lake toba | Danau Toba | 17.080 | 1,45% | Dikenal | 40.500 | Dikenal (peringkat 12) |
| 12 | manado | Manado-Likupang | 11.330 | 0,96% | Tumbuh | 110.000 | Dikenal (peringkat 9) |
| 13 | wakatobi | Wakatobi | 3.500 | 0,30% | Tumbuh | 18.100 | Dikenal (peringkat 14) |
| 14 | morotai | Morotai | 1.860 | 0,16% | Tumbuh | 8.100 | Tumbuh (peringkat 15) |
| 15 | bangka belitung | Bangka Belitung | 1.840 | 0,16% | Tumbuh | 49.500 | Dikenal (peringkat 11) |

**Kepulauan Riau.** Nama "Kepulauan Riau" tidak dicari sebagai kata kunci tersendiri. Proksinya adalah "batam" (82.180) dan "bintan" (30.900). Bila keduanya digabung, volumenya **113.080** pada 14 pasar wisman (9,61% dari Bali, kelas **Dikenal**) dan 128.100 di Nusantara. Penggabungan ini bersifat indikatif karena satu orang dapat mencari kedua nama.

**Catatan padanan.** "jakarta" dipakai sebagai proksi Greater Jakarta, "yogyakarta" sebagai proksi Borobudur-Yogyakarta-Prambanan, "manado" sebagai proksi Manado-Likupang, dan "gunung bromo/mount bromo" sebagai proksi Bromo-Tengger-Semeru. Bandung masuk daftar kata kunci destinasi, tetapi berada di luar 18 destinasi kajian. Manado berada tepat di bawah batas 1% (0,96%), sehingga kelasnya Tumbuh pada pasar wisman, tetapi Dikenal pada Nusantara.

**Tabel B.3-2. Popularitas kata kunci daya tarik wisata menurut volume pencarian Semrush (14 pasar wisman)**

| Peringkat | Kata kunci Semrush | Padanan destinasi | Volume 14 pasar wisman | Porsi terhadap Ubud | Usulan kelas (wisman) | Volume Nusantara | Kelas pembanding Nusantara | Pasar wisman dengan data |
|---:|---|---|---:|---:|---|---:|---|---:|
| 1 | ubud | Bali | 124.290 | 100,00% | Populer | 246.000 | Populer (peringkat 2) | 14 |
| 2 | nusa penida | Bali | 83.280 | 67,00% | Populer | 60.500 | Populer (peringkat 10) | 14 |
| 3 | uluwatu | Bali | 66.790 | 53,74% | Populer | 135.000 | Populer (peringkat 4) | 14 |
| 4 | seminyak | Bali | 48.810 | 39,27% | Populer | 90.500 | Populer (peringkat 6) | 14 |
| 5 | canggu | Bali | 48.760 | 39,23% | Populer | 165.000 | Populer (peringkat 3) | 14 |
| 6 | komodo island / pulau komodo | Labuan Bajo | 41.170 | 33,12% | Populer | 27.100 | Dikenal (peringkat 12) | 14 |
| 7 | borobudur | Borobudur-Yogyakarta-Prambanan | 36.320 | 29,22% | Populer | 74.000 | Populer (peringkat 7) | 14 |
| 8 | gili islands / pulau gili | Lombok-Gili Tramena | 35.910 | 28,89% | Populer | 590 | Tumbuh (peringkat 18) | 14 |
| 9 | kawah ijen | Di luar 18 destinasi (Jawa Timur; tercatat di DST-01 pada ref_dtw_v1) | 9.180 | 7,39% | Dikenal | 74.000 | Populer (peringkat 8) | 14 |
| 10 | prambanan | Borobudur-Yogyakarta-Prambanan | 8.670 | 6,98% | Dikenal | 74.000 | Populer (peringkat 9) | 14 |
| 11 | belitung | Bangka Belitung | 8.310 | 6,69% | Dikenal | 18.100 | Dikenal (peringkat 13) | 14 |
| 12 | dieng | Di luar 18 destinasi (Jawa Tengah) | 7.800 | 6,28% | Dikenal | 301.000 | Populer (peringkat 1) | 13 |
| 13 | mentawai | Di luar 18 destinasi (Sumatera Barat) | 6.480 | 5,21% | Dikenal | 18.100 | Dikenal (peringkat 14) | 14 |
| 14 | karimunjawa | Di luar 18 destinasi (Jawa Tengah) | 6.120 | 4,92% | Dikenal | 110.000 | Populer (peringkat 5) | 13 |
| 15 | mandalika | Lombok-Gili Tramena | 2.930 | 2,36% | Dikenal | 40.500 | Populer (peringkat 11) | 14 |
| 16 | bunaken | Manado-Likupang | 2.540 | 2,04% | Dikenal | 14.800 | Dikenal (peringkat 15) | 14 |
| 17 | tana toraja | Toraja (Kete Kesu) | 2.200 | 1,77% | Dikenal | 5.400 | Dikenal (peringkat 17) | 12 |
| 18 | derawan | Derawan | 500 | 0,40% | Tumbuh | 8.100 | Dikenal (peringkat 16) | 13 |

**Tabel B.3-3. Ringkasan popularitas Semrush untuk 18 destinasi**

| Destinasi | Kata kunci Semrush | Volume 14 pasar wisman | Usulan kelas (wisman) | Volume Nusantara | Keterangan |
|---|---|---:|---|---:|---|
| Bali | bali | 1.176.700 | Populer | 246.000 | DTW: Ubud, Nusa Penida, Uluwatu, Seminyak, Canggu semuanya Populer |
| Greater Jakarta | jakarta (proksi) | 328.000 | Populer | 450.000 | Proksi nama kota |
| Lombok-Gili Tramena | lombok | 129.000 | Populer | 110.000 | DTW Gili Islands Populer di pasar wisman, Tumbuh di Nusantara |
| Kepulauan Riau | batam + bintan (proksi) | 113.080 (gabungan) | Dikenal | 128.100 | Nama "Kepulauan Riau" tidak dicari; gabungan bersifat indikatif |
| Raja Ampat | raja ampat | 80.410 | Dikenal | 60.500 | Nama langsung |
| Labuan Bajo | labuan bajo | 51.000 | Dikenal | 110.000 | DTW Komodo Island Populer di pasar wisman |
| Bromo-Tengger-Semeru | mount bromo (proksi) | 46.830 | Dikenal | 110.000 | Volume Singapura 0 |
| Borobudur-Yogyakarta-Prambanan | yogyakarta (proksi) | 46.770 | Dikenal | 368.000 | DTW Borobudur Populer; Prambanan Dikenal |
| Danau Toba | lake toba / danau toba | 17.080 | Dikenal | 40.500 | Nama langsung |
| Manado-Likupang | manado (proksi) | 11.330 | Tumbuh | 110.000 | 0,96% dari Bali; Dikenal di Nusantara; DTW Bunaken Dikenal |
| Wakatobi | wakatobi | 3.500 | Tumbuh | 18.100 | Dikenal di Nusantara |
| Morotai | morotai | 1.860 | Tumbuh | 8.100 | Tumbuh juga di Nusantara |
| Bangka Belitung | bangka belitung | 1.840 | Tumbuh | 49.500 | Dikenal di Nusantara; DTW Belitung Dikenal di pasar wisman (8.310) |
| Toraja (Kete Kesu) | tana toraja (kata kunci DTW) | 2.200 | Dikenal | 5.400 | Tidak ada kata kunci destinasi tersendiri; tercatat di 12 pasar wisman |
| Derawan | derawan (kata kunci DTW) | 500 | Tumbuh | 8.100 | Tidak ada kata kunci destinasi tersendiri; tercatat di 13 pasar wisman; Dikenal di Nusantara |
| Taman Nasional Teluk Cenderawasih | tidak ada | – | Belum dapat dikelas | – | Tidak tersedia pada volume entitas Semrush |
| Pulau Weh | tidak ada | – | Belum dapat dikelas | – | Tidak tersedia pada volume entitas Semrush |
| Medan | tidak ada sebagai entitas | – | Belum dapat dikelas | – | Hanya muncul dalam frasa, misalnya "tempat menarik di medan indonesia" (Malaysia, 260) |

**Destinasi dan daya tarik yang tidak tersedia di volume entitas Semrush:** Taman Nasional Teluk Cenderawasih, Pulau Weh, dan Medan sebagai entitas. Sebagian besar DTW pada master `ref_dtw_v1` juga tidak memiliki kata kunci sendiri di Semrush, sehingga klasifikasi popularitas per DTW hanya dapat dilakukan untuk DTW yang menjadi kata kunci Semrush.

**Pembacaan.** Pada pasar wisman, Bali, Greater Jakarta, dan Lombok-Gili Tramena masuk kelas Populer. Kepulauan Riau, Raja Ampat, Labuan Bajo, Bromo-Tengger-Semeru, Borobudur-Yogyakarta-Prambanan, dan Danau Toba masuk kelas Dikenal, demikian pula Toraja melalui kata kunci "tana toraja". Manado-Likupang, Wakatobi, Morotai, Bangka Belitung, dan Derawan masuk kelas Tumbuh. Pada Nusantara, urutannya berbeda: Bandung menjadi yang teratas, dan Yogyakarta, Manado, Wakatobi, serta Bangka Belitung naik kelas. Kelas ini adalah usulan awal untuk ditinjau Galih.

### B.4 DTW unggulan dan pembeda utama per destinasi

Kolom ulasan Google pada tabel berikut hanya menjadi **konteks tambahan**, bukan ukuran popularitas. Ukuran popularitas utama adalah volume pencarian Semrush pada bagian B.3.

Kolom minat utama diambil dari matriks Minat × Destinasi (`ref_daya_tarik_minat_destinasi_v1`, Gambar 3.9), hanya untuk minat berstatus "Utama".

| Destinasi | DTW disebut dokumen kementerian | DTW dengan ulasan Google terbanyak (konteks tambahan) | Minat utama (matriks Minat × Destinasi) | Pembeda utama (usulan) | Kelompok pembeda |
|---|---|---|---|---|---|
| Bali | Desa Penglipuran (30.116), Jatiluwih (14.497), Sanur Beach (6.486), Nusa Dua Beach (tidak ada data) | Tanah Lot (103.514), Taman Budaya Garuda Wisnu Kencana (71.999), Mandala Suci Wenara Wana (60.260), Tegallalang (55.753), Pura Luhur Uluwatu (53.629) | Bahari; Budaya (situs); Budaya tak benda; Pedesaan; Kuliner; Wisata Perkotaan; Kebugaran; MICE | Perpaduan bahari, budaya, pedesaan, kebugaran, dan MICE dalam satu destinasi; pintu masuk *Bali Plus* | Lengkap/campuran (alam 63,3%) |
| Greater Jakarta | – (KTA Jabodetabek-Punjur berupa kawasan) | Taman Mini Indonesia Indah (175.334), Monumen Nasional (122.783), Taman Margasatwa Ragunan (118.005), Kebun Raya Bogor (105.632), Dunia Fantasi (80.585) | Budaya (situs); Kuliner; Wisata Perkotaan; MICE; Wisata Religi | Wisata perkotaan, MICE, belanja, dan wisata buatan/rekreasi keluarga | Kota/MICE/buatan |
| Kepulauan Riau | – (KTA berupa satuan administratif Batam, Bintan, Natuna, Anambas) | Welcome To Batam Monument (7.056), Batam Centre Park (5.835), Mega Mall Batam Centre (5.784), Masjid Agung Raja Hamidah (3.861) | Kuliner; Wisata Perkotaan; Kebugaran | Wisata perkotaan lintas batas, belanja, dan resor pulau (Bintan) | Kota/buatan (buatan 51,5%) |
| Borobudur-Yogyakarta-Prambanan | Candi Prambanan (111.021), Candi Borobudur (104.536), Keraton Ngayogyakarta Hadiningrat (39.736), Desa Wisata Nglanggeran (3.404), Desa Wisata Pentingsari (1.413) | Candi Prambanan (111.021), Candi Borobudur (104.536), Tebing Breksi (66.908), Keraton Ngayogyakarta Hadiningrat (39.736) | Budaya (situs); Budaya tak benda; Pedesaan; Kuliner | Warisan budaya dunia (candi), keraton, dan desa wisata | Budaya/warisan |
| Lombok-Gili Tramena | Pantai Kuta Lombok (11.827), Sirkuit Mandalika (4.943), Gili Trawangan (4.138), TN Gunung Rinjani (1.968), Gili Air (1.350), Pantai Senggigi (1.253) | Pantai Kuta Lombok (11.827), Pantai Selong Belanak (5.500), Pantai Tanjung Aan (4.977), Sirkuit Mandalika (4.943), Gili Trawangan (4.138) | Bahari; Petualangan; Geopark; Wisata Religi | Pantai selatan, Gili, Rinjani, dan geopark; lanjutan bahari dari Bali | Alam/bahari |
| Danau Toba | Danau Toba Parapat (4.767) | Pantai Bebas Parapat (8.592), Mikie Funland (7.887), Bukit Indah Simarjarunjung (7.295), Sidebuk Debuk (5.329) | Ekowisata; Budaya (situs); Budaya tak benda | Danau kaldera vulkanik dan budaya Batak | Alam danau + budaya |
| Labuan Bajo | Taman Nasional Komodo (7.185) | Taman Nasional Komodo (7.185), Pulau Padar (1.867), Pantai Merah (1.731), Gua Batu Cermin (1.684) | Bahari; Petualangan; Ekowisata | Komodo, pulau, dan bahari petualangan | Alam/bahari |
| Manado-Likupang | Taman Nasional Bunaken (3.278) | Manado Town Square (33.409), Tugu Zero Point (4.090), Monumen Yesus Memberkati (3.460), TN Bunaken (3.278) | Bahari | Selam dan taman laut Bunaken | Alam/bahari (selam) |
| Bangka Belitung | Pantai Tanjung Kelayang (4.405) | Replika Sekolah Laskar Pelangi (4.883), Pantai Tanjung Tinggi (4.662), Pantai Tanjung Kelayang (4.405), Danau Kaolin (3.218) | Bahari; Geopark | Pantai berbatu granit, geopark, dan jejak Laskar Pelangi | Alam/bahari + geopark |
| Raja Ampat | Pulau Wayag (204) | Piaynemo (2.283), Pulau Matan (323), Telaga Bintang (307), Sauwandarek Village (237) | Bahari; Ekowisata; Geopark | Selam kelas dunia dan gugusan pulau karst | Alam/bahari (selam) |
| Bromo-Tengger-Semeru | TN Bromo Tengger Semeru (47.320), Gunung Bromo (13.822), Gunung Semeru (3.248) | TN Bromo Tengger Semeru (47.320), Gunung Bromo (13.822), Lautan Pasir Bromo (11.293), Air Terjun Tumpak Sewu (10.131) | Petualangan; Ekowisata | Lanskap gunung api dan petualangan | Alam/petualangan |
| Wakatobi | TN Wakatobi (2.148) | TN Wakatobi (2.148), Pantai Cemara (475), Sombu Dive (283) | Bahari; Ekowisata | Taman laut dan selam | Alam/bahari (selam) |
| Morotai | – | Museum Trikora (463), Dodola (214), Pasir Timbul Dodola (189) | Bahari | Bahari dan sejarah Perang Dunia II | Alam/bahari + sejarah |
| Toraja (Kete Kesu) | Ke'te' Kesu' Toraja (6.763) | Ke'te' Kesu' Toraja (6.763), Londa (2.141), Bori' Kalimbuang (1.252) | tidak ada di matriks | Budaya megalitik dan rumah adat Toraja | Budaya/warisan |
| Taman Nasional Teluk Cenderawasih | TN Teluk Cenderawasih (259) | TN Teluk Cenderawasih (259) | tidak ada di matriks | Bahari dan hiu paus | Alam/bahari |
| Pulau Weh | – | Rubiah Beach (tidak ada data) | tidak ada di matriks | Selam dan pantai Sabang | Alam/bahari |
| Derawan | – | belum ada data | tidak ada di matriks | belum ada data DTW | belum ada data |
| Medan | – | tidak ada data ulasan | tidak ada di matriks | Wisata kota heritage (Istana Maimun, Masjid Raya Al-Mashun, Kesawan) dan pintu masuk Danau Toba | Kota/budaya |

### B.5 Peta pembeda dan pencegahan kanibalisasi promosi

| Kelompok pembeda | Destinasi | Peran dalam portofolio |
|---|---|---|
| Lengkap/campuran | Bali | Destinasi utama dan pintu masuk; paket *Bali Plus* menyalurkan wisatawan ke destinasi lain |
| Kota, MICE, dan buatan | Greater Jakarta, Kepulauan Riau, Medan | Pintu masuk udara, wisata perkotaan, MICE, belanja, dan kunjungan lintas batas |
| Budaya dan warisan | Borobudur-Yogyakarta-Prambanan, Toraja (Kete Kesu); Danau Toba (danau + budaya Batak) | Warisan dunia, keraton, desa wisata, dan budaya megalitik |
| Alam/bahari umum dan pulau | Lombok-Gili Tramena, Labuan Bajo, Bangka Belitung, Morotai | Pantai, pulau, dan geopark; Lombok-Gili dan Labuan Bajo sebagai lanjutan *Bali Plus* |
| Alam/bahari minat khusus selam | Raja Ampat, Wakatobi, Manado-Likupang, Pulau Weh, Taman Nasional Teluk Cenderawasih, Derawan (belum ada data DTW) | Selam dan ekowisata bahari untuk komunitas minat khusus |
| Alam/petualangan darat | Bromo-Tengger-Semeru | Lanskap gunung api |

**Pencegahan kanibalisasi (usulan):**
1. Beberapa destinasi sama-sama kuat pada bahari. Agar tidak saling berebut pesan yang sama, setiap destinasi diberi sudut pembeda: Lombok-Gili untuk pantai dan pulau yang mudah dijangkau dari Bali; Labuan Bajo untuk Komodo dan petualangan pulau; Raja Ampat dan Wakatobi untuk selam kelas dunia dan ekowisata bagi komunitas minat khusus; Bangka Belitung untuk pantai granit dan geopark; Morotai untuk bahari dan sejarah; Manado-Likupang untuk selam Bunaken.
2. Untuk penyebaran wisatawan ke luar Bali, destinasi Level 2 yang dekat dengan Bali (Lombok-Gili Tramena, Labuan Bajo) diposisikan sebagai **pelengkap** Bali dalam paket *Bali Plus*, bukan sebagai pesaing Bali. Destinasi budaya (BYP) dan danau (Danau Toba) ditawarkan sebagai pembeda pengalaman bagi wisatawan yang mencari budaya.
3. Greater Jakarta, Kepulauan Riau, dan Medan diposisikan sebagai pintu masuk dan destinasi kota, sehingga pesannya berbeda dari destinasi bahari dan budaya.
4. Pembeda ini menjadi bahan pesan promosi per destinasi dan konten ramah pencarian AI, agar platform AI dapat membedakan karakter tiap destinasi.

### B.6 Draf narasi untuk kolom `hasil_analisis_insight` (AN-B2-08)

Dari 1.363 baris DTW di `ref_dtw_v1`, sebanyak 667 baris terkait 18 destinasi. Setelah penggabungan duplikat dan penyaringan kelas atraksi/aktivitas, jumlahnya menjadi 544 objek DTW unik. Sesuai arahan Galih 25 Desember 2026, entri janggal "Parkir mobil Tamansari" dan "Hamzah Batik Malioboro" di Borobudur-Yogyakarta-Prambanan diabaikan dari hitungan, dan duplikat Ke'te' Kesu' serta Ke'te' Kesu' Toraja digabung menjadi satu objek. Entri tersebut tidak dihapus dari Teable. Hasilnya, terdapat **541 objek DTW unik**, terdiri atas 247 objek alam, 147 budaya, 67 buatan, dan 80 yang belum ditetapkan jenisnya. "Tugu Zero Point" tetap dihitung pada Manado-Likupang karena data koordinat dan label Tripadvisor menunjukkan objek tersebut berada di Kota Manado. Sebaran DTW terbanyak berada di Bali (133 objek) dan Borobudur-Yogyakarta-Prambanan (109 objek). Komposisi jenis menunjukkan pembeda yang jelas: Labuan Bajo (92,3%), Lombok-Gili Tramena (87,5%), Raja Ampat (85,7%), dan Bromo-Tengger-Semeru (84,6%) didominasi DTW alam; Borobudur-Yogyakarta-Prambanan memiliki porsi budaya terbesar di antara 13 destinasi prioritas (47,7%); sedangkan Kepulauan Riau didominasi DTW buatan (51,5%) dan Greater Jakarta memiliki porsi buatan 27,3% serta budaya 50,9%, sejalan dengan minat utama wisata perkotaan dan MICE. Bali memiliki komposisi campuran (alam 63,3%, budaya 25,8%, buatan 10,8%) dengan minat utama yang paling beragam.

Popularitas diukur dari volume pencarian Semrush pada 14 pasar wisatawan mancanegara (data ditarik 12 Desember 2026; Tiongkok daratan tidak tersedia di Semrush), dengan volume Indonesia (Nusantara) sebagai pembanding. Kelas diusulkan secara relatif terhadap entitas teratas pada daftar yang sama: Populer bila volume paling sedikit 10% dari entitas teratas, Dikenal bila paling sedikit 1% dan kurang dari 10%, dan Tumbuh bila kurang dari 1%. Ambang ini merupakan usulan tim, bukan ambang resmi kementerian. Pada tingkat destinasi, Bali (1.176.700), Greater Jakarta (328.000; proksi "jakarta"), dan Lombok-Gili Tramena (129.000) masuk kelas Populer. Kepulauan Riau (113.080 bila "batam" dan "bintan" digabung), Raja Ampat (80.410), Labuan Bajo (51.000), Bromo-Tengger-Semeru (46.830), Borobudur-Yogyakarta-Prambanan (46.770; proksi "yogyakarta"), dan Danau Toba (17.080) masuk kelas Dikenal. Manado-Likupang (11.330; 0,96% dari Bali), Wakatobi (3.500), Morotai (1.860), dan Bangka Belitung (1.840) masuk kelas Tumbuh. Toraja (2.200; kata kunci "tana toraja") masuk kelas Dikenal. Pada daya tarik wisata, Ubud, Nusa Penida, Uluwatu, Seminyak, Canggu, Komodo Island, Borobudur, dan Gili Islands masuk kelas Populer; Prambanan, Belitung, Mandalika, Bunaken, dan Tana Toraja masuk kelas Dikenal; Derawan masuk kelas Tumbuh. Taman Nasional Teluk Cenderawasih, Pulau Weh, dan Medan tidak tersedia pada volume entitas Semrush sehingga belum dapat dikelas. Pada pasar Nusantara urutannya berbeda, misalnya Yogyakarta, Manado, Wakatobi, dan Bangka Belitung naik kelas. Jumlah ulasan Google hanya dipakai sebagai konteks tambahan.

### B.7 Draf narasi untuk kolom `implikasi_atau_rekomendasi` (AN-B2-08)

1. Susun pesan promosi setiap destinasi berdasarkan pembeda utamanya: Bali sebagai destinasi lengkap dan pintu masuk; Greater Jakarta, Kepulauan Riau, dan Medan sebagai destinasi kota, MICE, dan pintu masuk; BYP dan Toraja sebagai warisan budaya; Lombok-Gili Tramena, Labuan Bajo, Bangka Belitung, dan Morotai sebagai bahari dan pulau; Raja Ampat, Wakatobi, Manado-Likupang, Pulau Weh, dan Taman Nasional Teluk Cenderawasih sebagai selam dan ekowisata minat khusus; Bromo-Tengger-Semeru sebagai lanskap gunung api dan petualangan.
2. Posisikan destinasi di luar Bali sebagai pelengkap dalam paket *Bali Plus*, bukan pesaing, untuk mendorong penyebaran wisatawan ke luar Bali.
3. Bedakan sudut pesan antar destinasi bahari agar tidak saling berebut segmen yang sama.
4. Siapkan konten faktual terstruktur ramah pencarian AI untuk setiap destinasi yang menonjolkan DTW unggulannya.
5. Lengkapi data DTW Derawan dan pemetaan jenis DTW yang belum ditetapkan.
6. Gunakan klasifikasi popularitas Semrush (Populer/Dikenal/Tumbuh) sebagai usulan awal: destinasi dan DTW Populer dipakai sebagai pintu masuk pesan promosi, sedangkan yang berstatus Dikenal dan Tumbuh diperkuat melalui penceritaan dan konten ramah pencarian AI. Ambang kelas perlu disepakati sebelum dipakai di Bab III.
7. Lengkapi volume pencarian Semrush untuk Taman Nasional Teluk Cenderawasih, Pulau Weh, dan Medan, serta DTW yang belum memiliki kata kunci Semrush.

---

## Bagian C — Catatan Data dan Hal untuk Reviu Galih

1. **Level kesiapan belum ditetapkan tim.** Semua 18 baris `klasifikasi_kesiapan_destinasi_v1` berstatus "Belum ditetapkan". Draf memakai level pemetaan tim sebelumnya sebagai rujukan. Apakah level tersebut dapat dipakai sebagai dasar AN-B2-07, atau penetapan level perlu dibahas lebih dulu?
2. **Ketidaksesuaian skor dan level.** Skor rerata 4A BYP (61,0) lebih tinggi daripada Greater Jakarta (58,8) dan Kepulauan Riau (54,4), dan Bangka Belitung (50,0) lebih tinggi daripada Lombok-Gili, Danau Toba, dan Labuan Bajo. Skor total 4A berstatus deskriptif/contoh. Draf menjelaskan hal ini sebagai peran strategis destinasi, bukan kesalahan pemetaan.
3. **Lima destinasi tambahan** belum memiliki level kesiapan dan skor 4A. Draf tidak mengusulkan level untuknya.
4. **Derawan** tidak memiliki baris DTW di `ref_dtw_v1`; Pulau Weh hanya 1 objek (Rubiah Beach); Taman Nasional Teluk Cenderawasih hanya 1 objek.
5. **Jenis DTW belum ditetapkan** pada 80 objek unik. Draf tidak menebak jenisnya. Sebagian di antaranya adalah DTW yang cukup dikenal, misalnya pantai-pantai Morotai (Dodola, Gorango, Sopi) dan Piaynemo di Raja Ampat.
6. **Entri janggal.** "Parkir mobil Tamansari" (pin parkir) dan "Hamzah Batik Malioboro" (toko) di BYP diabaikan dari hitungan sesuai arahan Galih, tetapi tidak dihapus dari Teable. Manado Town Square (pusat belanja) tetap tercatat sebagai konteks ulasan. Jumlah ulasan Google hanya menjadi konteks tambahan bagi popularitas.
7. **Tugu Zero Point** tetap dihitung pada Manado-Likupang karena koordinat Google (1,4907 LU; 124,8391 BT) dan label Tripadvisor "Zero Point Manado" menunjukkan objek ini berada di Kota Manado.
8. **Klasifikasi popularitas DTW** (`klasifikasi_popularitas_dtw_v1`) masih kosong. Popularitas disusun dari volume pencarian Semrush pada bagian B.3 sebagai usulan awal.
9. **Ambang popularitas Semrush** (10% dan 1% dari entitas teratas) adalah usulan tim dan perlu disepakati.
10. **Istilah Level 3.** Level 3 ditulis "Level 3 – Bertumbuh / Rintisan" karena, berdasarkan perbaikan dari Kementerian Pariwisata, istilah "Bertumbuh" direncanakan diganti menjadi "Rintisan".

## Bagian D — Sumber
- Teable `analisis_tim_peneliti_v1` (`tblWcynPfwViEoHvdxV`): baris `AN-B2-07`, `AN-B2-08`.
- Teable `status_elemen_pedoman_v1`: B2-28, B2-31.
- Teable `klasifikasi_kesiapan_destinasi_v1` (`tblRn5rOl3RTXYs9jBz`): 18 destinasi, kelompok, level rujukan.
- Teable `ref_destinasi`, `M04 destinasi`: daftar dan kelompok destinasi.
- Teable `skor_kesiapan_4a_v1` (`tbl8dTfAnyC9SqZpt3x`): skor aspek dan kelas 4A untuk 13 destinasi.
- Teable `destinasi_indikator_4a` (`tblP8KN7lipF4Yl92jy`): gerbang, rute internasional, kunjungan wisman melalui gerbang, kamar hotel bintang.
- Teable `ref_dtw_v1`: 1.363 DTW, jenis, kelas tempat, relasi induk.
- Teable `dtw_minat_v1`, `ref_minat_tema_v1`: minat DTW.
- Teable `ref_daya_tarik_minat_destinasi_v1`: matriks Minat × Destinasi dan level kesiapan pedoman.
- Teable `klasifikasi_popularitas_dtw_v1`: kosong.
- Teable `semrush_volume_entitas_v1` (`tbllwdnCkdAicBapEdn`): 648 baris volume pencarian entitas, ditarik 12 Desember 2026, 15 basis data.
- Catatan ekstraksi Semrush 12 Desember 2026 (`/mnt/bot/box/crawl-data/semrush-2026-12-12/ringkasan-semrush_2026-12-12.md`).
- Berkas kerja lokal `/workspace/tabel-destinasi-dtw-20261218/rincian-dtw-per-baris.csv`: objek wakil duplikat, jumlah ulasan Google, penyebutan dokumen kementerian.
- Pedoman Strategi Pemasaran Pariwisata, Kemenpar, Desember 2025, hlm. 22–27 dan 42–48 (`/workspace/audit-funnel/txt/pedoman.txt`).
- BRIEF proyek bagian 3.2 (18 destinasi) dan 3.4 (aturan jenis DTW).
