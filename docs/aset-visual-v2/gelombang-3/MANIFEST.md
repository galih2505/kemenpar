# Manifes Visual Gelombang 3

Gelombang 3 terdiri atas 10 visual aktif yang disetujui Galih (27 Desember 2026): V-01–V-03 dan V-58–V-64. V-65 (Realisasi Biaya / Bab VII) disimpan di `_arsip/` dan tidak dimasukkan ke Laporan Versi 2 saat ini. V-01 memiliki dua format, yaitu sampul potret dan pembuka bab lanskap.

Setiap visual tersedia dalam SVG, PNG (lebar 3.600 piksel, 300 DPI), JPG (kualitas 94), CSV, dan Markdown.

| Kode | Lokasi | Judul | Dimensi PNG | Berkas |
|---|---|---|---|---|
| V-01 | Bagian awal | Strategi Pemasaran Pariwisata Indonesia | 3600 × 2025 | V-01_identitas-visual-pembuka-bab.{svg,png,jpg,csv,md} |
| V-01 | Bagian awal | Strategi Pemasaran Pariwisata Indonesia | 3600 × 5091 | V-01_identitas-visual-sampul.{svg,png,jpg,csv,md} |
| V-02 | Bab I 1.7 | Kerangka Penyusunan Laporan | 3600 × 2025 | V-02_kerangka-penyusunan-laporan.{svg,png,jpg,csv,md} |
| V-03 | Bab I 1.6 | Dokumen Acuan dan Sumber Data | 3600 × 4095 | V-03_dokumen-acuan-sumber-data.{svg,png,jpg,csv,md} |
| V-58 | Bab IV 4.1 | Prinsip *V-Model* Strategi Pemasaran 2025–2027 | 3600 × 2025 | V-58_prinsip-v-model.{svg,png,jpg,csv,md} |
| V-59 | Bab IV 4.2 | Opsi Alur Peringatan Dini Evaluasi Triwulanan | 3600 × 2025 | V-59_alur-peringatan-dini-triwulanan.{svg,png,jpg,csv,md} |
| V-60 | Bab IV 4.4 | Opsi Indikator Monitoring dan Evaluasi per Tingkat | 3600 × 2795 | V-60_indikator-monitoring-evaluasi.{svg,png,jpg,csv,md} |
| V-61 | Bab IV 4.5 | Opsi Kalender Monitoring dan Evaluasi 2027 | 3600 × 2025 | V-61_kalender-monitoring-evaluasi-2027.{svg,png,jpg,csv,md} |
| V-62 | Bab V | Ringkasan Strategi Pemasaran Pariwisata | 3600 × 4503 | V-62_ringkasan-strategi-pemasaran.{svg,png,jpg,csv,md} |
| V-63 | Bab V 5.3 | Ringkasan Strategi per Wilayah Kerja dan Kelompok Pasar | 3600 × 2540 | V-63_ringkasan-strategi-wilayah-kerja.{svg,png,jpg,csv,md} |
| V-64 | Bab VI | Ajudikasi Materi Strategi Pemasaran 2025–2026 | 3600 × 4768 | V-64_ajudikasi-materi-strategi.{svg,png,jpg,csv,md} |
| V-65 | Bab VII (disimpan) | Realisasi Biaya Kegiatan Penyelarasan Strategi | 3600 × 3669 | _arsip/V-65_laporan-keuangan-kegiatan.{svg,png,jpg,csv,md} |

## Catatan

- Teks pendamping untuk naskah laporan dan aplikasi tersedia di CATATAN_TEKS_PENDAMPING_G3.md.
- V-59 dan V-60 tidak mencantumkan ambang atau target baru yang belum ditetapkan.
- V-64 memuat seluruh 28 materi ajudikasi dalam satu tabel memanjang agar tetap mudah dibaca.
- V-65 (Realisasi Biaya / Bab VII) disimpan di `_arsip/` dan tidak dimasukkan ke Laporan Versi 2 saat ini sesuai keputusan Galih pada 27 Desember 2026.

## Skrip

- _scripts/bab_g3_dasar.py — fungsi bersama.
- _scripts/bab_g3_bagian1.py — V-01–V-03.
- _scripts/bab_g3_bagian2.py — V-58–V-61.
- _scripts/bab_g3_bagian3.py — V-62–V-65.
- _scripts/bab_g3_audit.py — audit teks, format, resolusi, dan tata letak.
