# Strategi Pemasaran Pariwisata Indonesia — Repositori Serah Terima

Repositori ini berisi brief proyek, dokumen rancangan, salinan data awal, katalog base Teable, dan GeoJSON peta provinsi untuk aplikasi **Strategi Pemasaran Pariwisata Indonesia** (klien: Kementerian Pariwisata). Repositori ini disiapkan agar proyek mudah dilanjutkan ketika Galih berpindah platform AI.

## Cara membaca

1. Mulailah dari [`BRIEF.md`](BRIEF.md). Brief memuat tujuan proyek, aturan kerja, keputusan final, arsitektur Teable dan aplikasi, tautan sumber, status pekerjaan, serta prompt awal untuk platform AI baru.
2. Lanjutkan ke [`docs/cetak_biru_aplikasi_baru.md`](docs/cetak_biru_aplikasi_baru.md) untuk susunan 16 menu dan daftar permintaan data ke Kemenpar, lalu [`docs/prompt_app_baru_teable.txt`](docs/prompt_app_baru_teable.txt) untuk prompt pembangunan aplikasi.
3. Gunakan [`data/katalog_teable_tff.json`](data/katalog_teable_tff.json) untuk mencari nama, ID, folder, dan jumlah baris setiap tabel di base *Tourism - Facts and Figures*.

## Struktur

```text
.
├── README.md
├── BRIEF.md
├── docs/    cetak biru, prompt aplikasi, ringkasan RPJMN, hasil penelusuran sumber publik
├── data/    CSV data awal dan katalog tabel Teable
├── geo/     GeoJSON 38 provinsi BIG Edisi 2026 Semester 1 dan keterangan sumbernya
└── .gitignore
```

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
