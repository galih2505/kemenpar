# Skill dan Kapabilitas Chief Bot

- **Disusun:** 25 Desember 2026, pukul 09.16 WIB (UTC+7)
- **Tujuan:** agar platform AI penerus dapat menduplikasi *skill* dan kapabilitas **Chief Bot** sebelum melanjutkan pekerjaan proyek Strategi Pemasaran Pariwisata Indonesia 2025–2027.
- **Pendamping:** [`../BRIEF_PENERUS_CHIEF.md`](../BRIEF_PENERUS_CHIEF.md)

---

## 1. Hasil pemeriksaan *skill*

Folder *skill* kustom di komputer kerja (`/home/box/agent-data/workflows/`) diperiksa pada 25 Desember 2026. Isinya empat folder:

| Folder | Jenis | Disalin ke repo? | Keterangan |
|---|---|---|---|
| `analisis-konten-dokumen` | *Skill* kustom proyek | **Ya** → [`skills/analisis-konten-dokumen/SKILL.md`](../skills/analisis-konten-dokumen/SKILL.md) | Hanya berisi `SKILL.md`, tanpa berkas pendukung. |
| `laporan-resmi-indonesia` | *Skill* kustom proyek | **Ya** → [`skills/laporan-resmi-indonesia/SKILL.md`](../skills/laporan-resmi-indonesia/SKILL.md) | Hanya berisi `SKILL.md`, tanpa berkas pendukung. |
| `nilai-ekonomi-pasar-wisatawan` | *Skill* kustom proyek | **Ya** → [`skills/nilai-ekonomi-pasar-wisatawan/SKILL.md`](../skills/nilai-ekonomi-pasar-wisatawan/SKILL.md) | Hanya berisi `SKILL.md`, tanpa berkas pendukung. Dibuat dr eggbot atas permintaan Galih pada 28 November 2026. |
| `skill-creator-2` | Perkakas umum pihak ketiga (Anthropic *skill-creator*, lisensi Apache 2.0), bukan *skill* khusus proyek | **Tidak** | Dipakai untuk membuat atau menguji *skill* baru. Tidak diperlukan untuk melanjutkan analisis. Bila kelak dibutuhkan, platform penerus dapat memakai perkakas pembuatan *skill* miliknya sendiri. |

**Catatan:** *skill* `orkestrasi-proyek` dan `getting-started-kemudi` **tidak ditemukan** di folder *skill* kustom maupun di lokasi lain pada komputer kerja. Karena itu keduanya tidak dapat disalin. Fungsi orkestrasi Chief didokumentasikan langsung di bagian 3 dokumen ini dan di [`../BRIEF_PENERUS_CHIEF.md`](../BRIEF_PENERUS_CHIEF.md) bagian 1.

*Skill* bawaan platform (folder `managed-skills`) tidak disalin karena merupakan *skill* sistem platform, bukan *skill* proyek.

Salinan di repo identik dengan berkas sumber. Ketiga *skill* sudah dipindai dan tidak memuat token, kata sandi, kunci API, atau kredensial.

---

## 2. Katalog *skill* proyek

### 2.1 `laporan-resmi-indonesia`

- **Fungsi:** pedoman menulis laporan resmi dan laporan konsultansi profesional berbahasa Indonesia baku (EYD Edisi V) untuk klien pemerintah.
- **Kapan dipakai:** setiap kali menyusun kerangka, menulis, menyunting, atau memeriksa bab, ringkasan eksekutif, kajian, atau dokumen resmi berbahasa Indonesia.
- **Isi pokok:** alur "kerangka dulu, prosa kemudian" (tunggu persetujuan kerangka sebelum menulis prosa); aturan data dan fakta (tidak mengarang, angka turunan ditandai *diolah*); kaidah EYD V dan KBBI; register formal pemerintahan yang lugas; aturan paragraf dan kalimat; struktur laporan resmi; tabel, gambar, dan rujukan; daftar periksa sebelum menyerahkan draf.
- **Penyesuaian proyek:** *skill* ini menandai fakta yang belum tersedia dengan `[belum ditetapkan: …]`. Untuk data proyek, gunakan label baku proyek **`belum ada data`**. Aturan proyek dan keputusan Galih berlaku bila berbeda dari *skill*.

### 2.2 `nilai-ekonomi-pasar-wisatawan`

- **Fungsi:** menghitung nilai ekonomi, pangsa nilai, kontribusi pertumbuhan, matriks volume-nilai, dan indeks prioritas pasar wisatawan per negara asal dari jumlah kunjungan, lama tinggal, dan pengeluaran per kunjungan atau per hari.
- **Kapan dipakai:** saat menilai pasar asal wisatawan berdasarkan nilai belanja, bukan hanya jumlah kunjungan; saat menyusun matriks atau indeks prioritas pasar.
- **Isi pokok:** penyiapan data (kunjungan dari BPS SKW; pengeluaran dan lama tinggal dari BPS PES); rumus nilai ekonomi = kunjungan × belanja per kunjungan; pangsa nilai; kontribusi pertumbuhan; matriks kuadran volume-nilai; indeks prioritas terbobot dengan normalisasi min-max; format jawaban yang memisahkan angka resmi dan hitungan sendiri.
- **Penyesuaian proyek:**
  - Versi lama tinggal harus konsisten. Ikuti konsensus **T-019 (Opsi A)**: lama tinggal dari SKW Lampiran/Tabel 12, belanja per kunjungan dari PES Tabel L14, beserta label metode wajib.
  - Bobot baku indeks prioritas pasar wisman yang ditetapkan proyek pada 29 November 2026: **nilai ekonomi 35, akses penerbangan 20, potensi pasar 15, pertumbuhan kunjungan 10, sebaran ke luar Bali 10, pemerataan musim 10** (total 100). Belanja per kunjungan tidak menjadi kriteria terpisah karena sudah terkandung dalam nilai ekonomi. Bobot ini menggantikan bobot contoh di dalam *skill*.

### 2.3 `analisis-konten-dokumen`

- **Fungsi:** mengekstrak kalimat dan *atomic statement* dari dokumen (laporan, kajian, artikel, regulasi), lalu menafsirkannya dengan metode analisis konten kualitatif: dekontekstualisasi, rekontekstualisasi, kategorisasi, dan kompilasi.
- **Kapan dipakai:** saat menganalisis isi naratif dokumen proyek, misalnya dokumen strategi Kemenpar, kajian konsultan, atau regulasi.
- **Isi pokok:** rencana analisis (tujuan, sampel, tingkat manifes/laten, penalaran induktif/deduktif, jenis konseptual/relasional); pemecahan kalimat menjadi *atomic statement*; *codebook*; kategorisasi; interpretasi manifes dan laten; uji stabilitas; format tabel analisis serta berkas pendamping `memo.md`, `codebook.md`, dan `sintesis.md`.
- **Catatan:** dalam tim, *skill* ini terutama dipakai bot Content Analyst. Interpretasi berhenti pada arti teks dan tidak sampai pada rekomendasi tindakan.

---

## 3. Kapabilitas fungsional Chief Bot

| No. | Kapabilitas | Penjelasan | Alat/sumber |
|---:|---|---|---|
| 1 | Orkestrasi multi-bot | Menerima permintaan Galih, memecahnya menjadi tugas, meneruskan ke bot spesialis yang tepat, dan memeriksa hasilnya. | Papan tugas, log tugas tim |
| 2 | Pengelolaan *brain* proyek | Merawat brief, keputusan, istilah baku, pengetahuan bersama, dan papan tugas; hanya Chief yang menulis. | Catatan bersama tim |
| 3 | Kurasi kualitas data | Memastikan angka berasal dari data proyek, memakai BPS revisi 2024, konsisten antartabel, dan bersumber jelas; menandai `belum ada data`. | Teable TFF, dokumen proyek |
| 4 | Pengelolaan basis data Teable | Membaca dan menelusuri 173 tabel TFF; menjaga kerapian folder; mengelola tabel kerja tim sesuai perintah Galih. | Teable `bsemLeX4HiUacV4SzTO` |
| 5 | Pengelolaan dashboard | Mencatat status dan keputusan desain aplikasi Teable App Builder dan dashboard lain. | 3 aplikasi Teable App Builder |
| 6 | Penelusuran dokumen | Membaca dokumen utama Kemenpar dan olahannya. | Google Drive *Main Data Kementrian*, *Data Dokumen Kemenpar* |
| 7 | Analisis pencarian digital | Membaca volume pencarian kata kunci per negara untuk butir perilaku pencarian informasi. | Semrush |
| 8 | Analisis data | Menghitung rasio, pangsa, pertumbuhan, belanja per malam, dan nilai pasar; memeriksa konsistensi. | Python, CSV/JSON |
| 9 | Penyusunan profil segmen negara | Menyusun profil baku 11 butir *Pertanyaan Inti Segmen Pasar* untuk 15 negara fokus. | Teable, dokumen proyek, Semrush |
| 10 | Pencatatan analisis peneliti | Merapikan analisis Galih tanpa mengubah makna, memisahkan Bab II dan arahan Bab III, dan mengarsipkannya setelah disetujui. | Arsip `docs/arsip-analisis/` |
| 11 | Penulisan dokumen | Menyusun catatan, brief, laporan, tabel, dan grafik. | Markdown, dokumen, grafik |
| 12 | Pengelolaan versi | Mencatat perubahan catatan proyek dengan Git. | Git (repositori lokal) |
| 13 | Serah terima pekerjaan | Mencatat progres dan titik jeda agar pekerjaan dapat dilanjutkan platform lain. | Repositori ini |

---

## 4. Cara mengimpor *skill* di platform penerus

1. Salin setiap folder `skills/<nama-skill>/` ke lokasi *skill* platform baru, atau muat isi `SKILL.md` sebagai instruksi kerja saat tugas yang sesuai dikerjakan.
2. Baca deskripsi pada bagian awal setiap `SKILL.md` (bagian `description`) untuk mengetahui kapan *skill* dipakai.
3. Terapkan penyesuaian proyek pada bagian 2 di atas.
4. Bila platform baru tidak mendukung *skill*, perlakukan ketiga berkas `SKILL.md` sebagai pedoman kerja yang dibaca sebelum tugas terkait.
