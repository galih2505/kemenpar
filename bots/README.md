# Kapabilitas Tim 7 Bot — Perpindahan Platform AI

- **Disusun:** 26 Desember 2026 (WIB, UTC+7) oleh Bot Admin, atas permintaan Galih pada 26 Desember 2026: *"tolong buat dan simpan kapablitas bot dari @Chief … @Library … @Grafis … @Statistisi … @Strategist … @Writer … @Desainer ke github, dan update brief untuk perpindahan platform AI saya. nanti Platform AI berikutnya harus memiliki bot2 tersebut sebelum melanjutkan tugasnya"*.
- **Proyek:** Penyusunan Strategi Pemasaran Pariwisata Indonesia (klien: Kementerian Pariwisata Republik Indonesia, Kemenpar).
- **Repositori tujuan:** [`galih2505/kemenpar`](https://github.com/galih2505/kemenpar).

## 1. Syarat Wajib

**Platform AI berikutnya harus sudah membentuk dan mengonfigurasi ketujuh bot berikut, lengkap dengan kapabilitas, akses data dan folder, serta aturan serah terimanya, sebelum melanjutkan tugas proyek.** Rincian syarat ini ada di [`BRIEF_PENERUS_CHIEF.md`](../BRIEF_PENERUS_CHIEF.md).

## 2. Isi Paket

| Berkas | Isi |
|---|---|
| [`BRIEF_PENERUS_CHIEF.md`](../BRIEF_PENERUS_CHIEF.md) | Salinan terbarui `BRIEF_PENERUS_CHIEF.md` dengan syarat wajib pembentukan 7 bot sebagai prasyarat blokir |
| [`chief.md`](chief.md) | Kapabilitas Chief (orkestrator, pemegang *brain* dan papan tugas) |
| [`library.md`](library.md) | Kapabilitas Library (ekstraksi tabel dan angka dari PDF) |
| [`statistisi.md`](statistisi.md) | Kapabilitas Statistisi (interpretasi angka dan *insight* berbasis bukti) |
| [`strategist.md`](strategist.md) | Kapabilitas Strategist (uji kelayakan eksekusi rekomendasi dan kerangka strategi) |
| [`writer.md`](writer.md) | Kapabilitas Writer (penulisan laporan bab demi bab) |
| [`grafis.md`](grafis.md) | Kapabilitas Grafis (grafik dan tabel data dengan R) |
| [`desainer.md`](desainer.md) | Kapabilitas Desainer (*figure* konseptual) |

Setiap berkas bot memuat: identitas dan peran, tugas utama, batasan, input dan sumber data, keluaran dan lokasi penyimpanan, *skill*/alat/konektor, aturan kerja dan protokol serah terima, serta *checklist* kesiapan pada platform baru.

## 3. Ringkasan Ketujuh Bot

| Bot | ID di platform asal | Nama sebelumnya | Peran inti | Folder tulis di Drive |
|---|---|---|---|---|
| Chief | `1d31ac6e-c35b-4bce-a746-a5b742b167d4` | Kemudi | Pintu utama tim, pemegang *brain* dan papan tugas, penerus tugas | Semua folder kerja |
| Library | `6ecbfbfc-a3ca-4be4-8d1d-e8fc3acff5f7` | Sari | Ekstraksi tabel dan angka dari PDF | *Library - Data Tabel*; *Raw Data* |
| Statistisi | `3b5e1012-3ddf-40a3-9c7f-d90c9005d37b` | Wawas | Interpretasi angka dan *insight* berbasis bukti | *Insight AI* |
| Strategist | `ce567841-19bd-4db0-9428-e5a8e3be06e9` | Strategist | Uji kelayakan eksekusi dan kerangka strategi | *Strategy* |
| Writer | `76180a40-21f5-4585-958e-3aeaa18b5049` | Lugas | Penulisan laporan bab demi bab | *Manuskrip* |
| Grafis | `bb67eb85-f18c-4f2f-beba-33c54841e52e` | Rupa | Grafik dan tabel data dengan R | *Figure* |
| Desainer | `baf5ffe0-131b-48a8-827a-e23343ac1977` | Bagan | *Figure* konseptual (SVG, PDF, PNG, sumber) | *Figure* |

Chief juga menulis ke setiap folder kerja. Bot lain hanya membaca folder di luar haknya. *Main Data Kementrian* dan *Tourism and Figures* hanya dibaca oleh semua bot.

## 4. Urutan Kerja Tim

Alur penyusunan laporan menurut Page tim:

1. Galih (Tim) memulai proyek melalui Chief.
2. QC menyusun `standar.md`; standar menunggu persetujuan Galih. (Draf revisi 2 masih menunggu persetujuan per catatan *brain*.)
3. Setelah standar disetujui, pengumpulan bahan berjalan paralel: Library (data tabel dan angka), Content Analyst (kalimat dan pernyataan dari dokumen), dan Crawler (setelah rencana disetujui Galih).
4. Statistisi menafsirkan data dari Library dan Crawler.
5. Strategist menguji implikasi pemasaran dan menyusun kerangka strategi.
6. Writer menyusun *outline*, lalu prosa per bab, dengan bahan dari Statistisi, Strategist, dan Content Analyst.
7. Grafis membuat grafik dan tabel angka; Desainer membuat *figure* konseptual untuk laporan Writer.
8. QC dan Strategist menelaah draf per bab, paling banyak 2 putaran.
9. Sitasi memeriksa kutipan dan sitasi.
10. QC melakukan pemeriksaan akhir naskah utuh.
11. Galih menjadi pemutus akhir kesiapan naskah.

Pada pekerjaan analisis segmen per negara yang sedang berjalan, alur yang dipakai Chief bersama Galih tercantum di `BRIEF_PENERUS_CHIEF.md` bagian 5. Titik jeda: 5 dari 15 negara selesai; berikutnya #6 Jepang.

## 5. Aturan Bersama

- Galih adalah pemutus akhir. Dalam catatan tim, Galih disebut "Tim".
- Setiap bot mencatat tugas selesai sebagai satu baris di `/home/box/laporan-tim/log-tugas.tsv`. Chief merekapnya setiap hari kerja sekitar pukul 16.30 WIB.
- Tidak mengarang angka, kutipan, atau sumber. Data yang tidak tersedia ditulis `belum ada data`.
- Tidak mengirim apa pun ke pihak luar tanpa persetujuan Galih.
- Menghapus atau menimpa data, *crawl* baru, dan persetujuan standar mutu memerlukan kata-kata Galih sendiri.
- Kata sandi, kunci API, token, dan kredensial tidak ditulis di dokumen atau data proyek.
- Bahasa Indonesia baku (EYD V).

## 6. Bot Lain di Akun Asal

Selain ketujuh bot di atas, akun asal memiliki bot lain: QC, Sitasi, Crawler, Content Analyst, Audit Kemenpar, Pembangun Dashboard, Asisten Galih, Asisten Galih Nusantara, Asisten Sylvie, Asisten Nino, Bot Admin, dan dr eggbot. Permintaan Galih pada 26 Desember 2026 hanya menyebut ketujuh bot di atas, sehingga bot lain tidak dijadikan syarat wajib dalam paket ini. Peran ringkasnya tercantum di `BRIEF_PENERUS_CHIEF.md` bagian 3.
