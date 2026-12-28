# Laporan Verifikasi Putaran 2 — Bab III Formulasi Strategi Pemasaran Pariwisata Versi 2

Tanggal: 28 Desember 2026 (WIB). Pemeriksaan ini membandingkan naskah revisi dengan laporan putaran 1, `/workspace/laporan-v2/rujukan-bab3-v2-20261228.md`. Nomor rujukan di bawah mengikuti penomoran baru [1]–[67], kecuali disebut sebagai nomor lama. Penghapusan rujukan lama [7] menggeser nomor sebagian besar rujukan berikutnya.

## 1. Kesimpulan

**LULUS BERSIH DENGAN CATATAN MINOR — 0 kritis, 0 mayor, 4 catatan minor tersisa.**

Keempat temuan mayor putaran 1 telah ditutup. M2 masih menyisakan catatan minor karena cakupan "matriks" belum dirinci. Seluruh 14 temuan minor sebelumnya telah ditutup atau hanya menyisakan catatan kecil. Rumus B2-863 sudah benar.

## 2. Audit Rujukan [1]–[67]

| Pemeriksaan | Hasil |
| --- | --- |
| Jumlah entri daftar pustaka | 67 |
| Kemunculan sitasi dalam teks | 481 |
| Urutan kemunculan pertama | Tepat [1]–[67], tanpa loncatan |
| Rujukan ganda, sitasi tanpa entri, entri tanpa sitasi | 0 |
| Sitasi Lakin 2024/2025 | 0, termasuk pada 51 SVG gambar dan log B3 |
| Rujukan ke berkas internal Excel, Teable, CSV, atau dokumen internal tim | 0 |
| DOI | 18; seluruhnya terkonfirmasi Crossref, tanpa catatan retraksi atau koreksi |
| URL dalam daftar pustaka | 51 rujukan memiliki URL; 16 tidak memiliki URL; seluruh URL mencantumkan tanggal akses |

Perubahan daftar pustaka: 8 rujukan baru ditambahkan dan 3 rujukan lama dihapus, sehingga 62 − 3 + 8 = 67. Rujukan yang dihapus adalah Proses Bisnis (lama [7]), Mediascope (lama [45]), dan Bisnis.com (lama [47]). Dari 59 rujukan yang bertahan, 33 tidak berubah, 11 hanya diseragamkan huruf kapitalnya, dan 15 mengalami perubahan lain. Tidak ada DOI baru; seluruh 18 DOI sama dengan putaran 1 dan diuji ulang.

### Rujukan baru dan URL yang berubah

| No. baru | Status | Sumber | Hasil uji |
| --- | --- | --- | --- |
| [33] | URL berubah | Forbes Travel Guide, halaman Destinations | HTTP 200; judul sesuai |
| [34] | URL berubah | Tatler, 20 restoran terbaik di Indonesia 2026 | HTTP 200; judul sesuai |
| [44] | Baru | Vedomosti, 23 Desember 2026, melaporkan data Mediascope tentang Telegram di Rusia | HTTP 200; artikel menulis "Это следует из данных Mediascope". Naskah menandainya sebagai sitasi sekunder: "Mediascope, sebagaimana dilaporkan Vedomosti [44]" |
| [46] | Baru | ACMA, Dealing with spam | Curl gagal karena kesalahan HTTP/2; halaman terbuka melalui pengambilan web lain; judul sesuai |
| [47] | Baru | ICO, panduan pemasaran langsung melalui surel | Curl 403; halaman terbuka melalui pengambilan web lain; judul sesuai |
| [48] | Baru | PDPC Singapura, panduan Do Not Call | HTTP 200; judul sesuai |
| [49] | Baru | YouGov, 26 Februari 2025 | HTTP 200; sumber primer; Traveloka 45% dan Tiket.com 40% |
| [52] | URL berubah | KCIC, pemesanan tiket Whoosh | HTTP 200; dialihkan ke halaman pemesanan Whoosh |
| [56] | Baru | Kementerian Sekretariat Negara, SKB 3 Menteri 2026 | HTTP 200; tanggal "Jumat, 19 September 2025" sesuai |
| [59] | Baru | Tribunnews, 8 Juni 2026, libur sekolah DKI Jakarta | Curl 403; halaman terbuka melalui pengambilan web lain; penulis, tanggal, dan kalender pendidikan DKI Jakarta 2025/2026 sesuai |
| [60] | Baru | KAI, cara pemesanan tiket | Curl 403; halaman terbuka melalui pengambilan web lain; "Tiket kereta antar kota komersial & PSO jarak jauh menengah dapat dipesan mulai H-45" |
| [51] | Tahun berubah; URL sama, diuji ulang | ASDP | HTTP 200; 16 September 2025 |

Tidak ada URL yang menghasilkan 404. URL lain yang tidak berubah tidak diuji ulang seluruhnya pada putaran ini. [44] dan [59] merupakan sumber berita sekunder; keduanya ditandai demikian dalam catatan sumber gambar.

**Format Vancouver:** Seluruh 67 entri diperiksa. Judul artikel ilmiah kini konsisten memakai huruf kapital gaya kalimat, tempat terbit dan penerbit telah dilengkapi, dan tanggal akses tersedia pada semua sumber daring. Nama jurnal tetap ditulis lengkap secara konsisten. Tidak ditemukan masalah format yang perlu diperbaiki. [53] Natural Earth hanya mencantumkan nama penerbit tanpa kota; hal ini wajar untuk penerbit daring dan tidak menghalangi identifikasi sumber.

## 3. Penutupan Temuan Mayor

| Temuan | Status | Bukti |
| --- | --- | --- |
| M2 — Penyebut pangsa belanja | **Ditutup sebagai mayor; sisa catatan minor** | Baris 78: "Penyebut pangsa belanja adalah US$15.890,20 juta, yaitu jumlah nilai ekonomi pasar yang dihitung dalam matriks. Jumlah tersebut berbeda dari total nasional sebesar US$19.495,96 juta, yang diperoleh dari 15.386.646 kunjungan wisman dikalikan rata-rata pengeluaran nasional US$1.267,07 [4, 11]." Gambar 3.3 dan baris 76, 84, 86, 88, serta 126 tidak lagi menyebut penyebut ini sebagai nilai belanja nasional. |
| M3 — YouGov | **Ditutup** | Baris 875: "Traveloka sebagai pilihan 45% responden dan tiket.com 40% pada Pasar Nusantara [49]." B3-212 mencatat 40% dari YouGov [49]. |
| M4 — Atribusi sumber log | **Ditutup, 22/22** | Rincian di bawah. |
| M5 — Lokasi log | **Ditutup** | 0 dari 399 entri masih menunjuk ke Bab III atau Bab II sebagai lokasi sumber; sebelumnya 223 dari 376 menunjuk ke Bab III. |

**Sisa M2:** Naskah belum menjelaskan pasar mana yang termasuk dalam "matriks". Berdasarkan salinan lokal tabel portofolio pasar tim, US$15.890,20 juta adalah jumlah nilai 43 negara yang dirinci. Perhitungan ulang jumlah 43 negara tersebut menghasilkan tepat 15.890,20. Dengan demikian, angka penyebut dapat direproduksi, tetapi pembaca naskah belum mengetahui cakupannya. Usulan: tulis "jumlah nilai belanja 43 negara yang dirinci dalam matriks pasar", setelah memastikan bahwa daftar tersebut adalah cakupan yang dimaksud.

**Rincian M4:**
- B3-151 (52,60% bahari wisman) → [11], Statistik Pengeluaran Wisatawan Mancanegara 2025.
- B3-162–B3-167 dan B3-317–B3-318 (jumlah DTW) → olahan tim dari [3, 35, 36, 37], tidak lagi hanya BIG.
- B3-182–B3-184 (bobot 1; 0,5; 0), B3-190 (ambang 30 ulasan), dan B3-219 (paket 10–14 malam) → ketentuan tim penyusun.
- B3-188 (Spearman 0,57–0,71) → olahan [11] dan [37], disertai rumus.
- B3-209 (15 pasar) → [9] slide 3, periode 2025–2026.
- B3-225 (60 hari) → [51] ASDP.
- B3-248–B3-249 (Taiwan dan Hong Kong) → [10] PDF hlm. 70, periode 2024.
- B3-252 (Swiss 60.616 kunjungan) → [4] PDF hlm. 74.
- B3-276–B3-277 (pangsa belanja Korea Selatan dan Amerika Serikat) → [4] dan [11].

## 4. Audit Log Angka B3-001–B3-399

Terdapat 399 entri unik dan berurutan, semuanya memiliki 10 kolom: 203 olahan tim, 121 data sekunder, dan 75 data utama kementerian. Sebanyak 23 entri baru adalah B3-377–B3-399.

| Kolom lokasi | Jumlah | Persentase |
| --- | ---: | ---: |
| Halaman, slide, atau rentang halaman dokumen sumber | 253 | 63,41% |
| Bagian halaman web atau platform sumber | 49 | 12,28% |
| Ketentuan tim yang dijelaskan | 21 | 5,26% |
| "—" untuk tahun atau periode | 69 | 17,29% |
| "—" untuk ketentuan atau rancangan tim | 7 | 1,75% |
| Menunjuk ke Bab III | 0 | 0% |
| **Total** | **399** | **100%** |

Dengan demikian, 302 entri (75,69%) menunjuk langsung ke dokumen atau platform sumber. Seluruh 399 nilai ditemukan pada subbab Bab III yang dicatat. Nama sumber pada log sesuai dengan nomor rujukan baru, dan nomor rujukan pada kolom lokasi sesuai dengan kolom sumber. Pemeriksaan balik tidak menemukan angka data yang hilang dari log; angka yang tidak tercatat hanya berupa label tingkat, rujukan silang, dan tahun konteks. Pemeriksaan halaman sumber dilakukan secara otomatis dan melalui sampel; tidak semua skor hasil pengolahan dihitung ulang.

Tujuh entri bertanda "—" yang bukan tahun adalah B3-304, B3-305, B3-320, B3-346, B3-347, B3-363, dan B3-365. Ketujuhnya tercatat sebagai sintesis tim, tetapi rumusnya masih umum: "Penghitungan atau pengelompokan oleh tim penyusun sesuai uraian subbab."

## 5. Penutupan Temuan Minor dan B2-863

| Temuan | Status | Bukti |
| --- | --- | --- |
| M1 — Gambar 3.3 | Ditutup | Baris 84: "Sumber: BPS [4, 11]; Renstra Kemenpar 2025–2029 [3], diolah." [11] sekarang adalah Statistik Pengeluaran Wisatawan Mancanegara 2025, sebelumnya [12]. Gambar tidak lagi memuat Lakin. |
| M6 — Tabel 3.5 | Ditutup | Tabel menambahkan kolom Jumlah Ulasan; baris 523 menyebut "diolah oleh tim penyusun"; baris 525 menjelaskan pengumpulan 28 November 2026, 124 DTW di 13 kawasan, pengodean tema, dan korelasi Spearman. |
| M7 — URL platform | Ditutup | Forbes [33] dan Tatler [34] memakai halaman spesifik; Mediascope diganti artikel spesifik [44]; KAI memiliki rujukan ketentuan pemesanan [60]. Baris 326 menjelaskan pengambilan data Semrush. Google Maps, Tripadvisor, dan Semrush tetap memakai alamat platform, yang dapat diterima untuk pengumpulan dari banyak halaman. |
| M8 — ASDP | Ditutup | [51]: "16 September 2025 [diakses 28 Desember 2026]". |
| M9 — KCIC | Ditutup | [52] https://ticket.kcic.co.id/ menghasilkan HTTP 200. |
| M10 — Proses Bisnis | Ditutup | Rujukan lama [7] dihapus. Baris 27 kini merujuk [6, 7], yaitu Pedoman dan Permenpar Nomor 1 Tahun 2025. |
| M11 — Catatan sumber | Ditutup dengan sisa catatan minor | Inventaris DTW, peraturan pemasaran elektronik, dan kalender pendidikan kini bernomor. Baris 449 dan 469 masih menyebut "informasi pengelola kawasan tentang ciri daya tarik destinasi (pengolahan 2026)"; baris 727 menyebut "informasi publik tentang agen perjalanan dan operator tur di 15 negara, diolah pada 2026." Seluruh 69 catatan sumber tetap tersedia. |
| M12 — Label gambar | Ditutup | Pemindaian 51 SVG tidak menemukan label lama "Bertumbuh / Rintisan" atau kategori "Tumbuh". Teks tetap memakai "Destinasi Pariwisata Prioritas (DPP) pengembangan" (baris 284). |
| M13 — Gambar 3.11 | Ditutup | Baris 224: "Sumber: Diadaptasi dari Hall dan Sharples (2003, Figur 1.1, hlm. 11) [26]." |
| M14 — Halaman PES | Ditutup | Baris 198: "Lampiran 7, halaman 98 [11]". |
| M15 — Rusia 2024 | Ditutup | Baris 146: "Menurut data revisi BPS, Rusia mencatat 180.125 kunjungan pada 2024 [4]." |
| M16 — V-23 | Ditutup | Baris 102 menetapkan Rp2.924,44 triliun sebagai angka nasional dan menjelaskan Rp2.924,45 triliun sebagai jumlah 38 provinsi, dengan selisih sekitar Rp2,87 miliar. B3-282 dan B3-283 memuat rumus spesifik. |
| M17 — Periode dan satuan log | Ditutup | B3-025, B3-053–B3-054, B3-062–B3-063, B3-087, B3-097–B3-098, B3-102, dan B3-255–B3-256 sudah diperbaiki. |
| M18 — Format dan redaksi | Ditutup | Format diseragamkan; baris 230 kini terbagi menjadi kalimat yang gramatikal. |
| B2-863 | Ditutup | Rumus: "1.200.332.559 perjalanan × Rp2.436.360 = Rp2.924,442233 triliun, dibulatkan menjadi Rp2.924,44 triliun". |

## 6. Catatan Minor yang Tersisa

1. **Cakupan penyebut belanja wisman:** jelaskan bahwa matriks mencakup 43 negara, jika sesuai dengan cakupan yang digunakan.
2. **Tujuh entri log tim:** B3-304, B3-305, B3-320, B3-346, B3-347, B3-363, dan B3-365 masih memakai rumus umum dan tidak memiliki lokasi. Tambahkan keterangan singkat.
3. **Informasi pelengkap pada catatan gambar:** baris 449, 469, dan 727 masih menyebut informasi pengelola kawasan serta agen perjalanan secara umum. Waktunya sudah dicantumkan, tetapi sumber spesifiknya belum.
4. **Kutipan lama dalam log:** B3-270 masih mengutip redaksi sebelumnya, "sekurang-kurangnya 5% dari nilai belanja wisman nasional", sedangkan baris 76 naskah kini menulis "sekurang-kurangnya 5% dari nilai ekonomi pasar dalam matriks". Nilai ambang 5% tetap sama.

Catatan-catatan ini dapat diperbaiki saat penyuntingan akhir dan tidak menghalangi kelulusan.

## 7. Integritas Berkas

SHA-256 berkas yang diperiksa:
- `/workspace/laporan-v2/bab3_strategi_pemasaran_v2.md`: `32971b44286fb005f661a9cc3783c251c21fb84aeb556c049432d794db15bda7`
- `/workspace/laporan-v2/log-angka.md`: `ff21a19ada36e79c0d595f0c3e9a7f12286365395a3b70e2ce98af584cb7cb48`
- `/workspace/laporan-v2/rujukan-bab3-v2-20261228.md`: `8e4f1647290771f97f126139bcc5cba612a7b39528cdf7b32f1a47d550917df7`
- `/workspace/laporan-v2/bank_literatur_consensus.md`: `8a1326311730bf3af315414fd25a8dc6ea9aedba5f583fe32e7da73f83184138`
- `/workspace/laporan-v2/bab2_analisis_situasi_v2.md`: `b5fd7d9f4e3e5cc94123769b0f40174dddc63ed134ac00ee9b878d0ed006a34c`
