# Analisis Konektivitas Dua Sisi dan Rekomendasi Dual Destination — Pasar #12 Amerika Serikat

**Disusun:** 25 Desember 2026 (WIB) · **Status:** bahan reviu Galih; belum ditulis ke `analisis_tim_peneliti_v1`.

**Istilah:** *hub* = negara/bandara transit yang menghubungkan AS dan Indonesia; *nonstop* = penerbangan langsung tanpa berhenti; *pp* = pulang-pergi (kedua arah dijumlahkan); *dual destination* = menjual dua negara sebagai satu perjalanan (negara hub + Indonesia); *BTS T-100* = statistik segmen penerbangan internasional Bureau of Transportation Statistics, Departemen Perhubungan AS.

## 1. Sumber data

| Sisi | Sumber | Cakupan |
| --- | --- | --- |
| Hub ↔ Indonesia, realisasi | Teable TFF `udara_kursi_negara` (Kemenhub, Statistik Angkutan Udara 2024 `kemenhub-2024-statistik-angkutan-udara-015` dan 2025 `...-016`), dicek silang dengan `udara_rute_ln_terpetakan_pasar` dan `udara_peringkat_negara_sta` | 2024, 2025 |
| Hub ↔ Indonesia, jadwal | Teable TFF `udara_jadwal_langsung_intl` (jadwal 27 Nov–3 Des 2026) | akhir Nov 2026 |
| Wisman AS ke negara kompetitor | Teable `kompetitor_pasar_utama_v1` (JNTO, KTO, STB, MOTS, VNAT, Tourism Malaysia) | 2024, 2025 |
| AS ↔ Hub | BTS T-100 International Segment (All Carriers), kelas F (penerbangan penumpang berjadwal), diunduh 25 Des 2026 | 2024, 2025, Jan–Sep 2026 |
| Wisman AS ke Taiwan, Hong Kong, Australia | Taiwan Tourism Administration (ODS resmi), Hong Kong C&SD (Hong Kong Annual Digest 2026, Tabel 11.20), Tourism Australia (Visitor economy profile 2025) | 2024, 2025 |
| Jadwal Singapore Airlines | Mainly Miles, rangkuman jadwal musim dingin SQ Nov 2026–Mar 2027 (sumber sekunder yang menyalin jadwal SQ) | NW 2026/27 |

Catatan data:
- Angka Kemenhub adalah penerbangan dan kursi **pulang-pergi**. Angka BTS juga dijumlahkan dua arah (dari AS dan menuju AS).
- BTS Singapura tampak kurang lapor pada **November 2025** (120 keberangkatan vs ±530–600 pada bulan lain) dan **Juli 2026** (124). Karena itu total Singapura 2025 dan Jan–Sep 2026 sedikit lebih rendah dari keadaan sebenarnya.
- Qatar pada 2026 turun tajam mulai Maret 2026, dan Agustus–September 2026 tercatat 0. Penyebabnya tidak diverifikasi di sini.
- Di `kompetitor_pasar_utama_v1` ada baris ganda `KPU-JP-2024-21` yang berlabel "United States of America" dengan 144.498 (2024). Angka itu sama dengan kunjungan AS ke Jepang pada **Desember 2024** menurut berkas JNTO, bukan angka tahunan. Angka tahunan yang dipakai adalah `KPU-JP-2024-04`: 2.724.594 (2024) dan 3.306.823 (2025). Baris ganda itu tidak diubah.

## 2. Sisi Hub ↔ Indonesia (Teable, Kemenhub)

| Peringkat kursi 2025 | Negara | Penerbangan pp 2024 | Kursi pp 2024 | Penerbangan pp 2025 | Kursi pp 2025 | Pangsa kursi 2025 | Rute 2025 | Jadwal akhir Nov 2026 (frekuensi/minggu, satu arah sesuai tabel) | Kota Indonesia yang terhubung (Nov 2026) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Malaysia | 65.422 | 11.858.208 | 68.304 | 12.561.354 | 25,87% | 29 | 718 (min) | CGK, KNO, DPS, SUB, PDG, PKU, BTJ, LOP, BTH, PNK, YIA, dll. (terluas) |
| 2 | Singapura | 45.214 | 9.086.167 | 48.106 | 9.656.294 | 19,88% | 15 | 386 (min) | CGK, DPS, KNO, YIA, SUB, LOP, MDC, LBJ, dll. |
| 3 | Australia | 24.659 | 5.193.536 | 25.992 | 5.541.951 | 11,41% | 14 | 282 (min) | DPS (257), CGK (25) |
| 4 | Tiongkok | 11.993 | 2.445.737 | 15.052 | 2.872.663 | 5,92% | 21 | 181 (min) | CGK, DPS, SUB, MDC |
| 5 | Thailand | 11.179 | 2.303.086 | 13.213 | 2.626.074 | 5,41% | 8 | 73 | CGK, DPS, KNO, SUB |
| 6 | Arab Saudi | 4.218 | 1.814.533 | 4.942 | 2.089.134 | 4,30% | 11 | 61 (min) | CGK, DPS |
| 7 | Uni Emirat Arab | 4.264 | 1.693.259 | 4.928 | 1.905.427 | 3,92% | 6 | 56 | CGK, DPS |
| 8 | Hong Kong | 5.326 | 1.508.397 | 6.165 | 1.748.141 | 3,60% | 4 | 56 (min) | CGK, DPS, SUB |
| 9 | Qatar | 4.744 | 1.614.336 | 5.050 | 1.659.203 | 3,42% | 2 | 35 | CGK, DPS |
| 10 | Korea Selatan | 4.056 | 1.120.284 | 5.712 | 1.484.153 | 3,06% | 5 | 54 | DPS, CGK, MDC |
| 11 | Vietnam | 5.346 | 1.077.035 | 5.921 | 1.213.022 | 2,50% | 4 | 50 (min) | CGK, DPS |
| 12 | Jepang | 4.611 | 1.100.700 | 4.864 | 1.187.572 | 2,45% | 3 | 46 | CGK (39), DPS (7) |
| 13 | Taiwan | 3.456 | 1.016.330 | 3.886 | 1.054.993 | 2,17% | 2 | 41 | CGK, DPS |

Total seluruh negara: 207.105 penerbangan pp dan 44.627.341 kursi pp (2024); 225.672 penerbangan pp dan 48.561.033 kursi pp (2025). Amerika Serikat: **0 rute langsung** pada 2023–2025 dan pada jadwal akhir November 2026.

**Jawaban atas pertanyaan "negara mana yang penerbangannya ke Indonesia paling banyak":** **Malaysia** (peringkat 1, ±30% penerbangan dan ±26% kursi), lalu **Singapura** (peringkat 2, ±21% penerbangan dan ±20% kursi). Keduanya bersama-sama menyumbang ±46% kursi internasional ke Indonesia pada 2025.

## 3. Sisi Amerika Serikat ↔ Negara Hub (BTS T-100, penerbangan penumpang berjadwal)

| Negara hub | Keberangkatan pp 2024 | Keberangkatan pp 2025 | Kursi pp 2025 | Penumpang pp 2025 | Keberangkatan pp Jan–Sep 2026 | Perkiraan frekuensi satu arah per minggu 2025* | Kota asal AS (2025–2026, ≥20 keberangkatan) | Maskapai utama (2025) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Jepang | 50.517 | 50.562 | 12.489.610 | 10.387.577 | 37.197 | ±486 | 19 bandara: LAX, HNL, SFO, JFK, ORD, SEA, DFW, IAH, IAD, EWR, BOS, dll. | JAL, United, ANA, Delta, American, Hawaiian, ZIPAIR |
| Korea Selatan | 25.874 | 27.919 | 8.204.150 | 6.701.298 | 19.832 | ±268 | 17 bandara: LAX, SFO, JFK, ATL, SEA, HNL, DFW, dll. | Korean Air, Asiana, Delta, Air Premia, Jin Air, Jeju Air, United |
| Taiwan | 14.127 | 15.919 | 5.160.712 | 3.932.536 | 12.800 | ±153 | SFO, LAX, SEA, JFK, ONT, IAH, ORD, DFW, PHX, IAD | EVA Air, China Airlines, STARLUX, United, Delta |
| Uni Emirat Arab | 12.527 | 13.162 | 5.178.246 | 4.008.261 | 8.251 | ±127 | JFK, ORD, IAD, BOS, ATL, DFW, SFO, SEA, LAX, IAH, MIA, dll. | Emirates, Etihad, United |
| Qatar | 11.675 | 11.408 | 3.726.068 | 3.391.860 | 4.032 | ±110 | 12 bandara: JFK, DFW, IAD, MIA, ORD, IAH, BOS, ATL, SFO, SEA, LAX, PHL | Qatar Airways, American |
| Hong Kong | 8.119 | 10.602 | 3.306.194 | 2.754.596 | 8.751 | ±102 | LAX, SFO, JFK, ORD, BOS, DFW, SEA | Cathay Pacific, United, Delta |
| Australia | 10.499 | 10.598 | 3.043.048 | 2.338.971 | 7.802 | ±102 | LAX, SFO, DFW, HNL, IAH | Qantas, United, Delta, American |
| **Singapura** | 7.004 | 6.189 | 1.526.655 | 1.079.474 | 4.490 | ±60 | SFO, LAX, JFK, EWR, SEA (IAH hanya sampai Maret 2025) | Singapore Airlines, United (SFO) |
| **Malaysia** | 0 | 0 | 0 | 0 | 0 | 0 | — | tidak ada penerbangan penumpang berjadwal |
| **Thailand** | 0 | 0 | 0 | 0 | 0 | 0 | — | tidak ada penerbangan penumpang berjadwal |
| Vietnam | 0 | 0 | 0 | 0 | 0 | 0 | — | tidak ada |
| Indonesia | 0 | 0 | 0 | 0 | 0 | 0 | — | tidak ada |

\*Keberangkatan pp ÷ 2 ÷ 52; angka perkiraan.

Rincian Singapura–AS (BTS):
- 2025: SFO 2.100 keberangkatan pp (SQ 653 + UA 1.447), LAX 1.591 (SQ), JFK 1.306 (SQ), EWR 654 (SQ), SEA 412 (SQ), IAH 120 (SQ, Januari–Maret 2025 saja).
- Jan–Sep 2026: SFO 1.554, LAX 1.161, JFK 954, EWR 472, SEA 345.
- Jadwal SQ musim dingin 2026/27 (Mainly Miles): SFO 14/minggu, LAX nonstop 10/minggu (turun ke 7 pada dua minggu terakhir Maret 2027), JFK nonstop 7/minggu, EWR 7/minggu, SEA 5/minggu. Rute LAX via Tokyo dan JFK via Frankfurt tidak dihitung sebagai nonstop Singapura–AS.

Malaysia dan Thailand: pada 2024–September 2026 BTS hanya mencatat penerbangan kargo (kelas P) dan carter/jet pribadi (kelas L) antara AS dan kedua negara, tanpa satu pun penerbangan penumpang berjadwal (kelas F).

## 4. Wisman Amerika Serikat yang berkunjung ke negara hub

| Negara hub | Wisman AS 2024 | Wisman AS 2025 | Sumber |
| --- | --- | --- | --- |
| Jepang | 2.724.594 | 3.306.823 | JNTO (Teable KPU-JP-2024-04) |
| Korea Selatan | 1.320.108 | 1.483.240 | KTO (Teable KPU-KR-2024-04) |
| Thailand | 1.030.733 | 1.081.929 | MOTS (Teable KPU-TH-2024-09) |
| Hong Kong | 884.262 | 1.026.030 | C&SD Hong Kong |
| Vietnam | 779.795 | 848.727 | VNAT (Teable KPU-VN-2024-04) |
| Australia | ±709 ribu (turunan dari +5%) | 744.960 | Tourism Australia |
| Singapura | 692.434 | 716.973 | STB (Teable KPU-SG-2024-07) |
| Taiwan | 651.264 | 715.481 | Taiwan Tourism Administration |
| **Indonesia** | **415.883** | **412.115** | BPS (profil #12) |
| Malaysia | 304.880 | 330.149 | Tourism Malaysia (Teable KPU-MY-2024-14) |

Semua negara hub di atas, kecuali Malaysia, sudah menerima lebih banyak wisman AS daripada Indonesia. Jepang menerima sekitar 8 kali lipat.

## 5. Tabel perbandingan dan kelayakan dual destination

| Hub | (a) Hub → Indonesia 2025: penerbangan pp / kursi pp (peringkat kursi) | (b) Nonstop AS → Hub 2025–2026 | (c) Wisman AS ke hub 2024 / 2025 | (d) Kelayakan dual destination |
| --- | --- | --- | --- | --- |
| Singapura | 48.106 / 9.656.294 (#2) | Ada: SFO, LAX, JFK, EWR, SEA; ±60/minggu satu arah | 692.434 / 716.973 | **Tier 1** — satu-satunya hub besar ke Indonesia yang juga punya nonstop dari AS dan berada di jalur alami AS–Indonesia |
| Jepang | 4.864 / 1.187.572 (#12) | Sangat kuat: 19 bandara AS; ±486/minggu | 2.724.594 / 3.306.823 | **Tier 1 (pasar terbesar)** — magnet wisman AS terbesar, tetapi lanjutan ke Indonesia lebih kecil dan terpusat di Jakarta |
| Korea Selatan | 5.712 / 1.484.153 (#10) | Sangat kuat: 17 bandara AS; ±268/minggu | 1.320.108 / 1.483.240 | **Tier 2** — konektivitas AS kuat, lanjutan ke Indonesia sedang (ada Bali, Jakarta, Manado) |
| Taiwan | 3.886 / 1.054.993 (#13) | Kuat; ±153/minggu | 651.264 / 715.481 | **Tier 2** |
| Hong Kong | 6.165 / 1.748.141 (#8) | Kuat; ±102/minggu | 884.262 / 1.026.030 | **Tier 2** |
| Uni Emirat Arab | 4.928 / 1.905.427 (#7) | Kuat; ±127/minggu | tidak ditarik | **Tier 2 (stopover transit)** — jalur Timur Tengah, lebih cocok untuk tawaran singgah daripada dual destination wisata |
| Qatar | 5.050 / 1.659.203 (#9) | Ada, tetapi turun tajam pada 2026 | tidak ditarik | **Tier 3 / pantau** |
| Australia | 25.992 / 5.541.951 (#3) | Ada: LAX, SFO, DFW, HNL, IAH; ±102/minggu | — / 744.960 | **Tier 2 bersyarat** — kuat ke Bali, tetapi memutar jauh bagi sebagian besar kota asal AS |
| Malaysia | 68.304 / 12.561.354 (#1) | **Tidak ada** nonstop penumpang berjadwal | 304.880 / 330.149 | **Tidak layak sebagai pintu nonstop dari AS** — hanya bisa lewat hub lain (mis. Singapura/Jepang/Korea); wisman AS ke Malaysia lebih kecil daripada ke Indonesia |
| Thailand | 13.213 / 2.626.074 (#5) | **Tidak ada** nonstop penumpang berjadwal | 1.030.733 / 1.081.929 | **Pelengkap, bukan pintu nonstop** — Thailand sudah menarik ±1 juta wisman AS lewat transit; bisa jadi kombinasi tiga negara (mis. lewat Singapura/Jepang), bukan pintu masuk langsung dari AS |

## 6. Rekomendasi

1. **Tier 1 — Singapura.** Hub dengan koneksi ke Indonesia terbesar kedua, satu-satunya di antara tiga hub yang disebut Galih (Singapura, Malaysia, Thailand) yang punya penerbangan nonstop dari AS, dan berada di jalur alami menuju Indonesia. Lanjutan dari Singapura menjangkau Jakarta, Bali, Medan, Yogyakarta, Lombok, dan Labuan Bajo.
2. **Tier 1 — Jepang.** Jaringan nonstop dari AS paling luas dan jumlah wisman AS terbesar (3,31 juta pada 2025). Cocok untuk wisatawan AS yang sudah memilih Jepang dan bisa ditawari tambahan Indonesia. Kelemahannya: lanjutan Tokyo–Indonesia hanya ±46 penerbangan per minggu (Nov 2026), sebagian besar ke Jakarta.
3. **Tier 2 — Korea Selatan, Taiwan, Hong Kong, UEA (stopover), Australia (bersyarat).**
4. **Malaysia dan Thailand tidak bisa menjadi pintu nonstop dari AS** karena tidak ada penerbangan penumpang berjadwal nonstop AS–Malaysia maupun AS–Thailand pada 2024–September 2026. Keduanya tetap berguna sebagai bagian perjalanan lanjutan setelah transit di hub Tier 1.

### Contoh ide pesan dual destination (bahasa Inggris)

*Funnel Awareness / Inspirasi:*
- Singapura + Indonesia: *"Two Worlds, One Journey: Singapore and Indonesia."* / *"Start in Singapore. Wake Up in Bali."*
- Jepang + Indonesia: *"From Tokyo to Bali — Two Islands Stories, One Trip."*

*Funnel Consideration / Pertimbangan:*
- Singapura + Indonesia: *"Fly Nonstop to Singapore, Then Onward to Jakarta, Bali and Beyond."* / *"Singapore Stopover + Indonesia: Plan Your Two-Country Itinerary."*
- Jepang + Indonesia: *"Add Indonesia to Your Japan Trip — Tokyo to Jakarta and Bali."*
- Korea Selatan + Indonesia: *"Seoul and Bali in One Journey."*

Catatan: pesan tidak menjanjikan penerbangan langsung AS–Indonesia. Klaim "nonstop" hanya dipakai untuk ruas AS–Singapura/Jepang/Korea yang terverifikasi.

## 7. Entri data tambahan yang dicatat ke Teable

Lima entri baru ditambahkan ke `data_tambahan_segmen_pasar_v1` pada 25 Desember 2026. Jumlah baris tabel bertambah dari 51 menjadi 56; 51 baris lama tidak diubah.

| id_entri | Topik |
| --- | --- |
| DT-USA-08 | Penerbangan penumpang berjadwal nonstop AS–Singapura (BTS T-100) |
| DT-USA-09 | Tidak ada penerbangan penumpang berjadwal nonstop AS–Malaysia dan AS–Thailand (BTS T-100) |
| DT-USA-10 | Penerbangan penumpang berjadwal nonstop AS–Jepang dan AS–Korea Selatan (BTS T-100) |
| DT-USA-11 | Penerbangan penumpang berjadwal nonstop AS–Taiwan, Hong Kong, UEA, Qatar, Australia (BTS T-100) |
| DT-USA-12 | Wisman AS ke Taiwan, Hong Kong, dan Australia |
