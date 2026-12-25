---
name: nilai-ekonomi-pasar-wisatawan
description: >-
  Gunakan saat menghitung nilai ekonomi, pangsa nilai, kontribusi pertumbuhan,
  matriks volume-nilai, atau indeks prioritas pasar wisatawan (per negara asal)
  dari jumlah kunjungan, lama tinggal (LoS), dan pengeluaran per kunjungan atau
  per hari.
---
# Nilai ekonomi dan prioritas pasar wisatawan

Tujuan: menilai pasar asal wisatawan dengan memakai nilai belanja, tidak hanya jumlah kunjungan. Semua langkah hitung ditampilkan dan semua angka disertai sumbernya.

## 1. Siapkan data
- Kunjungan per negara: BPS *Statistik Kunjungan Wisatawan Mancanegara*.
- Pengeluaran per kunjungan (ASPA) dan LoS per negara: BPS *Statistik Pengeluaran Wisatawan Mancanegara*.
- Untuk setiap angka, catat tahun, judul publikasi, lampiran atau tabel, dan halaman.
- **Versi LoS.** LoS dari survei pengeluaran berbeda dengan LoS dari statistik kunjungan atau Imigrasi+MPD. Jangan mencampur kedua versi dalam satu rumus, dan sebutkan versi yang dipakai.
- **Antartahun.** LoS 2023 berasal dari survei, sedangkan LoS 2024–2025 berasal dari data Imigrasi. Beri catatan setiap kali tahun-tahun itu dibandingkan.
- Kalau ada data yang tidak tersedia, katakan bahwa datanya tidak ada. Jangan menebak atau mengisi angka sendiri.

## 2. Rumus inti
- Pengeluaran per kunjungan (ASPA) = LoS × pengeluaran per hari. Langkah ini hanya diperlukan kalau ASPA tidak tersedia langsung.
- Nilai ekonomi pasar = jumlah kunjungan × ASPA.
- Pangsa nilai = nilai pasar / total nilai semua pasar.
- Kontribusi pertumbuhan (volume) = Δ kunjungan pasar / Δ kunjungan nasional.
- Kontribusi pertumbuhan (nilai) = Δ nilai pasar / Δ nilai total.
- **Hindari hitung ganda.** Kalau ASPA sudah dipakai, LoS sudah ada di dalamnya, jadi LoS tidak boleh diberi bobot terpisah.

Contoh validasi dengan data BPS 2024:
- Malaysia: 2,28 juta × US$693 ≈ US$1,58 miliar.
- Australia: 1,67 juta × US$1.712 ≈ US$2,86 miliar.

Pakai kedua contoh ini untuk memeriksa ulang satuan dan urutan besarnya.

## 3. Matriks volume dan nilai per wisatawan
- Sumbu X adalah jumlah kunjungan. Sumbu Y adalah ASPA.
- Batas kuadran memakai median setiap sumbu, kecuali pengguna menetapkan batas lain. Sebutkan batas yang dipakai.

| Kuadran | Arah |
|---|---|
| Volume tinggi, nilai tinggi | Pertahankan |
| Volume rendah, nilai tinggi | Dorong jumlah kunjungan |
| Volume tinggi, nilai rendah | Naikkan LoS atau belanja |
| Volume rendah, nilai rendah | Prioritas rendah |

## 4. Indeks prioritas terbobot
1. Normalisasi setiap kriteria dengan min-max: (x − min) / (max − min).
2. Kalikan setiap kriteria dengan bobotnya, lalu jumlahkan.
3. **Bobot ditetapkan tim.** Tanyakan bobotnya ke pengguna. Kalau pengguna belum menetapkan, pakai contoh di bawah dan beri label **"contoh, bukan keputusan"**. Pembobotan bisa juga memakai AHP.
   - Contoh enam kriteria: nilai ekonomi 35, ASPA 20, pertumbuhan 15, sebaran di luar Bali 10, pemerataan musim 10, akses penerbangan 10.
   - Contoh dua kriteria: volume 40, ASPA 60.
4. Tampilkan tabel nilai mentah, nilai ternormalisasi, bobot, skor, dan peringkat.

## 5. Format jawaban
- Mulai dari temuan utama, misalnya peringkat atau nilai terbesar.
- Setelah itu tampilkan langkah hitung, tabel, versi LoS yang dipakai, dan sumber setiap angka (tahun, publikasi, lampiran, halaman).
- Pisahkan angka resmi dari angka hasil hitungan sendiri. Sebutkan juga keterbatasannya, misalnya kalau tahun yang dibandingkan memakai versi LoS yang berbeda.
- Jangan menyalin target, proyeksi, atau simulasi dari dokumen internal klien ke dalam rumus atau contoh, kecuali pengguna memintanya secara langsung.

## Rujukan metode
- Bank Indonesia, *Insight Report* 2024.
- Tourism Australia, *Corporate Plan 2026–2030*.
- BPS, *Statistik Pengeluaran Wisatawan Mancanegara* 2024.
- Gallego dkk. (2023), indeks komposit untuk memilih pasar sasaran.
