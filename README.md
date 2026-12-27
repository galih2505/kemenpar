# Strategi Pemasaran Pariwisata Indonesia — Repositori Serah Terima

Repositori ini berisi brief proyek, dokumen rancangan, salinan data awal, katalog base Teable, GeoJSON peta provinsi, serta catatan progres pekerjaan dan progres pembuatan dashboard untuk aplikasi **Strategi Pemasaran Pariwisata Indonesia** (klien: Kementerian Pariwisata).

**Posisi terakhir:** 27 Desember 2026 (WIB, UTC+7). Gelombang 1 (11/11) dan Gelombang 2 (42/42 visual aktif; V-08 digabungkan ke V-07) elemen visual Laporan Versi 2 telah disetujui Galih; langkah berikutnya Gelombang 3. Sebelumnya, pada 26 Desember 2026, seluruh Bab II (15 negara) dan Bab III (3.0–3.3, termasuk tinjauan final 15/15 negara & waktu promosi) telah dikunci Galih dan tercatat di Teable (`analisis_tim_peneliti_v1` = 56 baris `Draf`; `data_tambahan_segmen_pasar_v1` = 157 baris). Repositori ini disiapkan agar proyek mudah dilanjutkan ketika Galih berpindah platform AI.

> **Untuk platform AI penerus:** mulai dari [`BRIEF_PENERUS_CHIEF.md`](BRIEF_PENERUS_CHIEF.md). Dokumen itu memuat Langkah 0 untuk menduplikasi fungsi **Chief Bot** sebelum mulai bekerja, peran dan kapabilitas Chief, aturan kerja yang mengikat, serta titik lanjut persis. Katalog *skill* proyek ada di [`docs/skills-dan-kapabilitas-chief.md`](docs/skills-dan-kapabilitas-chief.md), dan salinan *skill* ada di [`skills/`](skills/).

## Cara membaca

1. Untuk menduplikasi fungsi Chief Bot, mulailah dari [`BRIEF_PENERUS_CHIEF.md`](BRIEF_PENERUS_CHIEF.md) dan kerjakan Langkah 0 di dalamnya.
2. Baca [`BRIEF.md`](BRIEF.md). Brief memuat tujuan proyek, aturan kerja, keputusan final, arsitektur Teable dan aplikasi, tautan sumber, status pekerjaan, serta prompt awal untuk platform AI baru.
3. Lanjutkan ke [`docs/cetak_biru_aplikasi_baru.md`](docs/cetak_biru_aplikasi_baru.md) untuk susunan 16 menu dan daftar permintaan data ke Kemenpar, lalu [`docs/prompt_app_baru_teable.txt`](docs/prompt_app_baru_teable.txt) untuk prompt pembangunan aplikasi.
4. Baca [`docs/log_progres_2026-12-25.md`](docs/log_progres_2026-12-25.md) untuk posisi pekerjaan analisis per 25 Desember 2026, dan [`docs/progres_dashboard.md`](docs/progres_dashboard.md) untuk status seluruh aplikasi dashboard serta keputusan desain yang sudah disetujui.
5. Gunakan [`data/katalog_teable_tff.json`](data/katalog_teable_tff.json) untuk mencari nama, ID, folder, dan jumlah baris setiap tabel di base *Tourism - Facts and Figures*.

## Struktur

```text
.
├── README.md
├── BRIEF.md
├── BRIEF_PENERUS_CHIEF.md   panduan platform AI penerus untuk menduplikasi fungsi Chief Bot
├── docs/    cetak biru, prompt aplikasi, ringkasan RPJMN, hasil penelusuran sumber publik,
│            log progres 25 Desember 2026, progres dashboard, katalog skill dan kapabilitas
│            Chief, serta arsip analisis peneliti
├── docs/aset-visual-v2/  manifes, catatan teks pendamping, dan versi Markdown tabel visual Gelombang 1–2
├── skills/  salinan skill kustom proyek (analisis-konten-dokumen, laporan-resmi-indonesia,
│            nilai-ekonomi-pasar-wisatawan)
├── data/    CSV data awal dan katalog tabel Teable
├── geo/     GeoJSON 38 provinsi BIG Edisi 2026 Semester 1 dan keterangan sumbernya
└── .gitignore
```

## Posisi proyek per 25 Desember 2026

- **Tabel `analisis_tim_peneliti_v1`** (45 butir): `AN-B2-01` s.d. `AN-B2-05` berstatus **Draf** (diisi dari masukan Galih pada 24 Desember 2026); 40 butir lainnya, termasuk `AN-B2-06`, masih **Belum diisi**.
- **Rekomendasi taktis Bab III yang diparkir:** 16 butir, dipisahkan dari analisis Bab II.
- **Analisis segmen pasar per negara (Bab II Subbab 2.3, terkait `AN-B2-06`):** **5/15 negara fokus selesai**: 1. Malaysia, 2. Singapura, 3. Australia, 4. Tiongkok, 5. India. Pekerjaan **dijeda** atas permintaan Galih sebelum negara fokus **#6 Jepang**. Sisa 10 negara: Jepang, Korea Selatan, Inggris, Jerman, Belanda, Prancis, Amerika Serikat, Arab Saudi, Uni Emirat Arab, dan Rusia.
- **Arahan Bab III dari analisis per negara** (misalnya *last-minute deals* untuk Singapura, selancar dan kemitraan maskapai untuk Australia, *dual destination* dengan hub Kuala Lumpur dan Singapura untuk Tiongkok, serta *bleisure* dengan *extended promotion* untuk India) tersimpan bersama analisis tiap negara dan belum diberi nomor lanjutan pada daftar 16 butir.
- **Aturan tahap analisis:** basis data 2024 (BPS revisi) diperkuat data 2025–2026; konsensus lama tinggal ASEAN T-019 (Opsi A) beserta label metode; data pencarian penerbangan Amadeus dan *Intention Index* (*Search Volume*) selalu disajikan terpisah karena berbeda sumber dan satuan; setiap negara memakai templat baku 11 butir *Pertanyaan Inti Segmen Pasar*.
- **Dashboard:** aplikasi baru *Strategi Pemasaran Pariwisata Indonesia* (`appFSxPsMjKvP2BDoAW`, Published v2, termasuk Panel Sunting Tim Peneliti di `/ruang-kerja`); aplikasi lama *Kinerja Pariwisata Indonesia* (`appECdo6MclNeP9HZfy`, Published v29) dan *Editor Analisis Pariwisata* (`app4TgkXT0CUzcjtebq`, Published v6) dibiarkan utuh; *Teable App* lama berada di Trash. Rincian di [`docs/progres_dashboard.md`](docs/progres_dashboard.md).
- **GitHub:** pada 25 Desember 2026 Galih meminta catatan diperbarui dan diunggah ke GitHub. Repositori lokal ini **belum memiliki remote**, sehingga pembaruan baru di-*commit* secara lokal; pengunggahan menunggu Galih menentukan repositori tujuan.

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

**Mengunggah ke GitHub, GitLab, atau layanan Git lain** (hanya setelah Galih menyetujui dan menentukan repositori tujuan):

```bash
git remote add origin <URL-repositori-tujuan>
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

- Aplikasi publik: https://appfsxpsmjkvp2bdoaw.teable.app
- Editor aplikasi: https://app.teable.ai/base/bsemLeX4HiUacV4SzTO/app/appFSxPsMjKvP2BDoAW

## Posisi proyek per 26 Desember 2026 (malam WIB)

- **Bab II & Bab III 3.0–3.3 (15/15 Negara) selesai dikunci:** Seluruh 15 negara pasar sasaran (Malaysia #1 s.d. Rusia #15) telah rampung ditinjau dan dicatat ke Teable `analisis_tim_peneliti_v1` (**56 baris**, seluruhnya `Draf`, termasuk `AN-B3-38` konsolidasi final 15 negara dan `AN-B3-39` kerangka *lead time* & waktu terbaik promosi) serta `data_tambahan_segmen_pasar_v1` (**157 baris**, termasuk `DT-MSG-01` s.d. `DT-MSG-15`).
- **Arsip baru di `docs/arsip-analisis/`:** `konsolidasi_final_15_negara_bab3_dan_waktu_promosi.md` dan `kajian_platform_pesan_dan_newsletter_15_negara.md`.
- **Log progres terbaru:** [`docs/log_progres_2026-12-26.md`](docs/log_progres_2026-12-26.md).
- **Keputusan mengikat 26 Desember 2026:**
  1. **Nada konsultan halus** di seluruh analisis, rekomendasi, dan laporan (bebas kata imperatif/kaku; jelaskan singkat platform asing saat pertama disebut; selalu tulis *Prancis*).
  2. **Struktur laporan** mengikuti **format Laporan Versi 1 (15 Desember 2026, Google Drive `1xsGq0BARm-2uSp1_r1wtTgE3MQiOCyS7`)** — **TIDAK mengerjakan Bab IV** Pedoman, dan ide pesan promosi tidak diminta eksplisit di Bab III Pedoman.
  3. **Syarat paritas Laporan ↔ Aplikasi Teable (`appFSxPsMjKvP2BDoAW`):** aplikasi Teable perlu menghasilkan konten dan *insight* yang sama persis dengan laporan serta hasil telaah bersama — semua data, gambar, grafis, ilustrasi, serta penjelasan/analisis/*insight* tim penyusun dapat **diakses DAN diedit** di dalam aplikasi Teable.

## Posisi proyek per 27 Desember 2026 (WIB)

- **Langkah 4, elemen visual Laporan Versi 2:** Gelombang 1 (11/11) dan Gelombang 2 (42/42 visual aktif; V-08 digabungkan ke V-07) telah 100% disetujui Galih. Langkah berikutnya: Gelombang 3 (V-01–V-03 dan V-58–V-65).
- **Manifes dan catatan teks pendamping visual:** [`docs/aset-visual-v2/`](docs/aset-visual-v2/), termasuk `gelombang-2/CATATAN_TEKS_PENDAMPING_G2.md` yang memuat aturan global 26–27 Desember 2026.
- **Blueprint desain visual:** [`docs/arsip-analisis/blueprint_desain_visual_laporan_v2_26des2026.md`](docs/arsip-analisis/blueprint_desain_visual_laporan_v2_26des2026.md), diperbarui dengan status dan aturan global 27 Desember 2026.
- **Aturan global terbaru:** nada konsultan yang menyarankan dan memberi opsi; "Disarankan" diganti "Pertimbangkan untuk"; "Usulan"/"diusulkan" diganti "Opsi"; istilah "Gerbang" dan "Jembatan" serta subjudul setengah kalimat tidak digunakan; judul, subjudul, dan judul kolom ringkas dan efektif; "Kuliner" menggantikan "Gastronomi"; tanpa "Pending"; tujuh aturan desain visual global; ejaan "Prancis". Rincian ada di BRIEF.md bagian 6.9.
