# Strategi Pemasaran Pariwisata Indonesia — Repositori Serah Terima

Repositori ini berisi brief proyek, dokumen rancangan, salinan data awal, katalog base Teable, GeoJSON peta provinsi, serta catatan progres pekerjaan dan progres pembuatan dashboard untuk aplikasi **Strategi Pemasaran Pariwisata Indonesia** (klien: Kementerian Pariwisata).

**Posisi terakhir:** 27 Desember 2026, pukul 20.00 WIB (UTC+7). Laporan Versi 2 mencakup **Bab I–VI**, dengan **70 visual aktif** dan **103 baris** analisis di Teable `analisis_tim_peneliti_v1`. Rincian keputusan terkini ada pada [`BRIEF.md`](BRIEF.md) bagian 6.10. Repositori ini disiapkan agar proyek mudah dilanjutkan ketika Galih berpindah platform AI.

> **Untuk platform AI penerus:** Platform AI penerus membentuk dan mengonfigurasi ketujuh bot (**Chief, Library, Grafis, Statistisi, Strategist, Writer, Desainer**) sesuai folder [`bots/`](bots/) dan [`BRIEF_PENERUS_CHIEF.md`](BRIEF_PENERUS_CHIEF.md) bagian 0A, lalu menunggu konfirmasi Galih sebelum melanjutkan tugas proyek. Ketentuan ini merupakan prasyarat yang ditetapkan Galih pada 26 Desember 2026. Mulai dari [`BRIEF_PENERUS_CHIEF.md`](BRIEF_PENERUS_CHIEF.md). Dokumen itu memuat Langkah 0 untuk menduplikasi fungsi **Chief Bot** sebelum mulai bekerja, peran dan kapabilitas Chief, aturan kerja yang mengikat, serta titik lanjut persis. Katalog *skill* proyek ada di [`docs/skills-dan-kapabilitas-chief.md`](docs/skills-dan-kapabilitas-chief.md), dan salinan *skill* ada di [`skills/`](skills/).

## Cara membaca

1. Untuk menduplikasi fungsi Chief Bot, mulailah dari [`BRIEF_PENERUS_CHIEF.md`](BRIEF_PENERUS_CHIEF.md) dan kerjakan Langkah 0 di dalamnya. Bentuk dan konfigurasikan ketujuh bot terlebih dahulu sesuai [`bots/`](bots/).
2. Baca [`BRIEF.md`](BRIEF.md). Brief memuat tujuan proyek, aturan kerja, keputusan final, arsitektur Teable dan aplikasi, tautan sumber, status pekerjaan, serta prompt awal untuk platform AI baru.
3. Lanjutkan ke [`docs/cetak_biru_aplikasi_baru.md`](docs/cetak_biru_aplikasi_baru.md) untuk susunan 16 menu dan daftar permintaan data ke Kemenpar, lalu [`docs/prompt_app_baru_teable.txt`](docs/prompt_app_baru_teable.txt) untuk prompt pembangunan aplikasi.
4. Baca [`docs/log_progres_2026-12-27.md`](docs/log_progres_2026-12-27.md) untuk posisi pekerjaan terkini, log progres 25–26 Desember 2026 untuk riwayat, dan [`docs/progres_dashboard.md`](docs/progres_dashboard.md) untuk status aplikasi dashboard serta keputusan desain.
5. Gunakan [`data/katalog_teable_tff.json`](data/katalog_teable_tff.json) untuk mencari nama, ID, folder, dan jumlah baris setiap tabel di base *Tourism - Facts and Figures*.

## Struktur

```text
.
├── README.md
├── BRIEF.md
├── BRIEF_PENERUS_CHIEF.md   panduan platform AI penerus untuk menduplikasi fungsi Chief Bot
├── bots/    kapabilitas ketujuh bot (Chief, Library, Grafis, Statistisi, Strategist, Writer, Desainer)
├── docs/    cetak biru, prompt aplikasi, ringkasan RPJMN, hasil penelusuran sumber publik,
│            log progres 25 Desember 2026, progres dashboard, katalog skill dan kapabilitas
│            Chief, serta arsip analisis peneliti
├── docs/aset-visual-v2/  manifes dan catatan teks pendamping Gelombang 1–3, serta berkas visual tambahan V-38a–V-38g
├── skills/  salinan skill kustom proyek (analisis-konten-dokumen, laporan-resmi-indonesia,
│            nilai-ekonomi-pasar-wisatawan)
├── data/    CSV data awal dan katalog tabel Teable
├── geo/     GeoJSON 38 provinsi BIG Edisi 2026 Semester 1 dan keterangan sumbernya
└── .gitignore
```

## Posisi proyek per 25 Desember 2026 — Arsip

- **Tabel `analisis_tim_peneliti_v1`** (45 butir): `AN-B2-01` s.d. `AN-B2-05` berstatus **Draf** (diisi dari masukan Galih pada 24 Desember 2026); 40 butir lainnya, termasuk `AN-B2-06`, masih **Belum diisi**.
- **Rekomendasi taktis Bab III yang diparkir:** 16 butir, dipisahkan dari analisis Bab II.
- **Analisis segmen pasar per negara (Bab II Subbab 2.3, terkait `AN-B2-06`):** **5/15 negara fokus selesai**: 1. Malaysia, 2. Singapura, 3. Australia, 4. Tiongkok, 5. India. Pekerjaan **dijeda** atas permintaan Galih sebelum negara fokus **#6 Jepang**. Sisa 10 negara: Jepang, Korea Selatan, Inggris, Jerman, Belanda, Prancis, Amerika Serikat, Arab Saudi, Uni Emirat Arab, dan Rusia.
- **Arahan Bab III dari analisis per negara** (misalnya *last-minute deals* untuk Singapura, selancar dan kemitraan maskapai untuk Australia, *dual destination* dengan hub Kuala Lumpur dan Singapura untuk Tiongkok, serta *bleisure* dengan *extended promotion* untuk India) tersimpan bersama analisis tiap negara dan belum diberi nomor lanjutan pada daftar 16 butir.
- **Aturan tahap analisis:** basis data 2024 (BPS revisi) diperkuat data 2025–2026; konsensus lama tinggal ASEAN T-019 (Opsi A) beserta label metode; data pencarian penerbangan Amadeus dan *Intention Index* (*Search Volume*) selalu ditampilkan terpisah karena berbeda sumber dan satuan; setiap negara memakai templat baku 11 butir *Pertanyaan Inti Segmen Pasar*.
- **Dashboard:** aplikasi baru *Strategi Pemasaran Pariwisata Indonesia* (`appFSxPsMjKvP2BDoAW`, Published v2, termasuk Panel Sunting Tim Peneliti di `/ruang-kerja`); aplikasi lama *Kinerja Pariwisata Indonesia* (`appECdo6MclNeP9HZfy`, Published v29) dan *Editor Analisis Pariwisata* (`app4TgkXT0CUzcjtebq`, Published v6) dibiarkan utuh; *Teable App* lama berada di Trash. Rincian di [`docs/progres_dashboard.md`](docs/progres_dashboard.md).
- **GitHub:** pada 25 Desember 2026 Galih meminta catatan diperbarui dan diunggah ke GitHub. Repositori tujuan yang kemudian ditetapkan adalah [`galih2505/kemenpar`](https://github.com/galih2505/kemenpar), branch `main`.

## Cara memulihkan repositori

**Dari berkas bundle** (`strategi-pemasaran-pariwisata-repo.bundle`):

```bash
git bundle verify strategi-pemasaran-pariwisata-repo.bundle
git clone strategi-pemasaran-pariwisata-repo.bundle strategi-pemasaran-pariwisata-repo
cd strategi-pemasaran-pariwisata-repo
git log --oneline
```

**Dari berkas ZIP** (`strategi-pemasaran-pariwisata-handover.zip`), yang sudah memuat folder `.git`:

```bash
unzip strategi-pemasaran-pariwisata-handover.zip
cd strategi-pemasaran-pariwisata-repo
git log --oneline
```

**Mengunggah ke GitHub** [`galih2505/kemenpar`](https://github.com/galih2505/kemenpar), branch `main`, setelah Galih menyetujui pengunggahan:

```bash
git remote add origin https://github.com/galih2505/kemenpar.git
git push -u origin main
```

## Aturan keselamatan utama

- Hanya gunakan data proyek; angka 2024 memakai BPS revisi 2024.
- Sitasi gaya Vancouver merujuk dokumen asli, bukan Excel konversi; selalu simpan `sumber_resmi` dan `tautan_sumber`.
- Data yang tidak tersedia diberi label `belum ada data`; jangan mengarang angka.
- Tanpa izin eksplisit Galih, jangan menghapus atau mengubah Google Drive, tabel terverifikasi, base cadangan `bselnkmeUKyrFBKjHgT`, atau aplikasi lama, dan jangan melakukan crawling baru.
- Jangan menyimpan token, kunci API, kata sandi, atau kredensial pribadi di repositori ini.
- Jangan menanyakan ulang keputusan yang sudah final (lihat BRIEF.md bagian 3) dan jelaskan istilah rancangan dengan bahasa sederhana.

## Tautan penting

- Halaman Tim (Canvas): https://cursor.com/canvas/store-a4756e86-f112-4c33-b3e1-16732657ce7a/c8294fe7-7af7-49f2-a889-7fe5daa66965
- Repositori GitHub: https://github.com/galih2505/kemenpar
- Aplikasi publik: https://appfsxpsmjkvp2bdoaw.teable.app
- Editor aplikasi: https://app.teable.ai/base/bsemLeX4HiUacV4SzTO/app/appFSxPsMjKvP2BDoAW

## Posisi proyek per 26 Desember 2026 (malam WIB) — Arsip

- **Bab II & Bab III 3.0–3.3 (15/15 Negara) selesai dikunci:** Seluruh 15 negara pasar sasaran (Malaysia #1 s.d. Rusia #15) telah rampung ditinjau dan dicatat ke Teable `analisis_tim_peneliti_v1` (**56 baris**, seluruhnya `Draf`, termasuk `AN-B3-38` konsolidasi final 15 negara dan `AN-B3-39` kerangka *lead time* & waktu terbaik promosi) serta `data_tambahan_segmen_pasar_v1` (**157 baris**, termasuk `DT-MSG-01` s.d. `DT-MSG-15`).
- **Arsip baru di `docs/arsip-analisis/`:** `konsolidasi_final_15_negara_bab3_dan_waktu_promosi.md` dan `kajian_platform_pesan_dan_newsletter_15_negara.md`.
- **Log progres terbaru:** [`docs/log_progres_2026-12-26.md`](docs/log_progres_2026-12-26.md).
- **Keputusan mengikat 26 Desember 2026:**
  1. **Nada konsultan halus** di seluruh analisis, rekomendasi, dan laporan (bebas kata imperatif/kaku; jelaskan singkat platform asing saat pertama disebut; selalu tulis *Prancis*).
  2. **Struktur laporan** mengikuti **format Laporan Versi 1 (15 Desember 2026, Google Drive `1xsGq0BARm-2uSp1_r1wtTgE3MQiOCyS7`)** — **TIDAK mengerjakan Bab IV** Pedoman, dan ide pesan promosi tidak diminta eksplisit di Bab III Pedoman.
  3. **Syarat paritas Laporan ↔ Aplikasi Teable (`appFSxPsMjKvP2BDoAW`):** aplikasi Teable perlu menghasilkan konten dan *insight* yang sama persis dengan laporan serta hasil telaah bersama — semua data, gambar, grafis, ilustrasi, serta penjelasan/analisis/*insight* tim penyusun dapat **diakses DAN diedit** di dalam aplikasi Teable.

## Posisi proyek per 27 Desember 2026, pukul 20.00 WIB

- **Cakupan laporan:** Laporan Versi 2 mencakup **Bab I–VI**; Bab IV adalah Monitoring dan Evaluasi. Bab VII / Realisasi Biaya (`V-65`) disimpan dalam arsip dan tidak masuk laporan saat ini.
- **Tahun data:** Bab II memakai baseline **2024** (13.886.678 wisman, BPS revisi 2024), dengan subbab terpisah di akhir bab untuk pengayaan data **2025 dan 2026**. Bab III dapat langsung memakai data **2025 dan 2026** untuk memperbaiki implementasi strategi tahun **2027**.
- **Minat Khusus:** analisis tambahan tepat setelah Minat Utama dan Minat Potensial untuk **Wisata Gastronomi**, **Bahari**, **Kebugaran (*Wellness*)**, **Wastra**, serta **Seni dan Desain**. Permintaan diuraikan secara deskriptif; data berfokus pada penyedia. `V-38f` dan `V-38g` mencatat **466 entri di 18 provinsi** (Bahari 124, Wisata Gastronomi 197, Kebugaran 85, Wastra 46, Seni dan Desain 14). Lihat [`docs/arsip-analisis/analisis_kelayakan_minat_khusus_kemenpar_v2.md`](docs/arsip-analisis/analisis_kelayakan_minat_khusus_kemenpar_v2.md).
- **Visual:** **70 visual aktif** — Gelombang 1: 11; Gelombang 2: 49; Gelombang 3: 10. Indeks: [`docs/aset-visual-v2/`](docs/aset-visual-v2/README.md). Blueprint: [`docs/arsip-analisis/blueprint_desain_visual_laporan_v2_26des2026.md`](docs/arsip-analisis/blueprint_desain_visual_laporan_v2_26des2026.md).
- **Teable:** `analisis_tim_peneliti_v1` berisi **103 baris**, termasuk `AN-B3-01` s.d. `AN-B3-76`, dengan 0 temuan audit bahasa.
- **Halaman Tim:** [Rujukan Konten Laporan Versi 2](https://cursor.com/canvas/store-a4756e86-f112-4c33-b3e1-16732657ce7a/c8294fe7-7af7-49f2-a889-7fe5daa66965).
- **Aturan global terbaru:** nada konsultan yang memberi saran dan opsi; gunakan "Pertimbangkan untuk", "Dapat dipertimbangkan untuk", dan "Opsi"; judul, subjudul, dan judul kolom ringkas dan lugas; bedakan wisata kuliner sebagai minat pendamping dari **Wisata Gastronomi** sebagai minat khusus; tujuh aturan desain visual editorial; ejaan "Prancis". Rincian ada pada `BRIEF.md` bagian 6.9 dan 6.10; pemeriksaan bahasa tersedia melalui [`docs/audit_bahasa_brief.py`](docs/audit_bahasa_brief.py).

**Pembaruan V-64 (28 Desember 2026).** V-64 kini berupa matriks ajudikasi 63 rekomendasi strategi dan ditempatkan pada **Bab V, subbab 5.5 Ajudikasi Materi dan Strategic Statement**, beserta justifikasinya. Sebelumnya, V-64 memuat 28 materi dan ditempatkan pada Bab VI. Hasil terbaru: 6 Diterima, 39 Diterima bersyarat, 1 Ditunda (R12), dan 17 Ditolak. Berkas tersedia di docs/aset-visual-v2/gelombang-3/V-64_matriks-ajudikasi-rekomendasi-63-butir.{csv,md,docx,svg,png,jpg}.

**Penyimpanan data ajudikasi di Teable (28 Desember 2026, 07.22 WIB).** Atas arahan Galih, matriks ajudikasi final 63 butir (`R01–R63`, `V-64`, Bab V subbab 5.5 Ajudikasi Materi dan Strategic Statement) disimpan di Teable base **Tourism - Facts and Figures** (`bsemLeX4HiUacV4SzTO`) pada tabel baru **`kem_rekomendasi_ajudikasi_63_v2`** (table ID `tblmTcsi1aJ8Yd3CVS8`) sebanyak **63 baris**: 6 Diterima, 39 Diterima bersyarat, 1 Ditunda (R12), dan 17 Ditolak. Tabel lama `kem_rekomendasi_ajudikasi_v1` (`tblmIBKpNobbDk61Lzv`, 26 butir sintesis Kemenpar 22 Oktober 2026) dibiarkan utuh. Kolom utama: `rek_id` (R01–R63, kolom utama), `urutan`, `bagian` (A–G), `rekomendasi`, `menpar_apr_2025`, `markplus_sep_2025`, `dentsu_2026`, `pivot_jul_2026` (centang asal dokumen), `penilaian_dan_alasan` (justifikasi lengkap), `opsi_status` (Diterima / Diterima bersyarat / Ditunda / Ditolak), `rujukan_bab_subbab`, `asal_butir` (Lampiran 57 butir / Tambahan V-64), `no_asli_lampiran`, `kode_visual` (V-64), `posisi_laporan` (Bab V, subbab 5.5), `sumber_resmi`, `tautan_sumber`. Setiap baris memuat `sumber_resmi` dan `tautan_sumber` sesuai aturan penyimpanan Teable proyek.
