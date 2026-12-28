#!/usr/bin/env python3
from bab_g3_dasar import *

KA = "Konversi & Advokasi"
PK = "Pertimbangan & Konversi"
IP = "Inspirasi & Pertimbangan"
FC = {KA: PS, PK: PB, IP: PA}

def section(f, y, title):
    f.text(56, y + 25, title, 24, 700, INK)
    return y + 40

def v62():
    f = G("V-62_ringkasan-strategi-pemasaran", "Ringkasan Strategi Pemasaran Pariwisata", 1400, 1980)
    W = 1288
    csvrows = []

    # Baseline strip
    stats = [
        ("13.886.678", "Kunjungan wisman 2024"),
        ("15.386.646", "Kunjungan wisman 2025"),
        ("15 negara", "Pasar mancanegara"),
        ("38 provinsi", "Pasar Nusantara"),
    ]
    sw = W / 4
    for i, (a, b) in enumerate(stats):
        x = 56 + i * sw
        f.rect(x + (2 if i else 0), 106, sw - (2 if i else 0), 112, PG)
        f.text(x + 22, 154, a, 34, 700, INK)
        f.text(x + 22, 192, b, 18, 400, DARK)
        csvrows.append(["Cakupan", b, a])

    y = section(f, 242, "Fokus Pasar dan Minat")
    headers = ["Pasar", "Pasar Utama", "Pasar Potensial"]
    rows = [
        ["Mancanegara", "Malaysia, Singapura, Australia, Tiongkok, India, Korea Selatan, Amerika Serikat",
         "Jepang, Inggris, Jerman, Belanda, Prancis, Arab Saudi, Uni Emirat Arab, Rusia (liburan murni)"],
        ["Nusantara", "Jawa Barat, Jawa Timur, Jawa Tengah, DKI Jakarta, Banten",
         "10 provinsi penopang dan 23 provinsi berkembang"],
    ]
    y = f.tbl(y, [190, 549, 549], headers, rows, size=18, minh=64, headh=44,
              fills=lambda i, j: PB if j == 1 else PA if j == 2 else None)
    for r in rows:
        csvrows += [["Pasar Utama", r[0], r[1]], ["Pasar Potensial", r[0], r[2]]]

    rows2 = [
        ["Minat mancanegara", "Kuliner, perkotaan, bahari, petualangan, budaya berwujud",
         "Ekowisata, pedesaan, kebugaran, religi, budaya tak benda, geopark, MICE, olahraga, medis"],
        ["Minat Nusantara", "Perkotaan, pegunungan, olahraga dan kesenian, pedesaan",
         "Petualangan, bisnis (MICE), bahari, ekowisata, kesehatan dan kebugaran"],
    ]
    y = f.tbl(y + 16, [190, 549, 549], ["Minat", "Minat Utama", "Minat Potensial"], rows2, size=18, minh=60, headh=44,
              fills=lambda i, j: PB if j == 1 else PA if j == 2 else None)
    for r in rows2:
        csvrows += [["Minat Utama", r[0], r[1]], ["Minat Potensial", r[0], r[2]]]

    y = section(f, y + 24, "Fokus Destinasi")
    dest = [
        ("Level 1 – Siap Jual", "Bali, Borobudur–Yogyakarta–Prambanan, Greater Jakarta", PS),
        ("Level 2 – Berkembang", "Kepulauan Riau, Bangka Belitung, Lombok–Gili Tramena, Bromo–Tengger–Semeru, Labuan Bajo, Manado–Likupang, Danau Toba", PB),
        ("Level 3 – Bertumbuh / Rintisan", "Raja Ampat, Wakatobi, Morotai", PA),
    ]
    for lab, body, col in dest:
        h = 62
        f.rect(56, y, 340, h - 4, col)
        f.cell(56, y, 340, h - 4, lab, 18, 700)
        f.rect(396, y, W - 340, h - 4, "#F8FAFC")
        f.cell(396, y, W - 340, h - 4, body, 18, 400)
        y += h
        csvrows.append(["Destinasi", lab, body])

    y = section(f, y + 20, "Tahap Funnel, Kanal, dan Waktu Promosi")
    headers3 = ["Tahap Funnel", "Pasar", "Opsi Kanal", "Opsi Waktu Promosi"]
    rows3 = [
        [KA, "Malaysia, Singapura, Australia, India",
         "Digital terukur, agen perjalanan daring, maskapai, kreator, WhatsApp, dan surel",
         "Malaysia dan Singapura: 3–8 minggu sebelumnya; Australia dan India: 2–4 bulan sebelumnya"],
        [PK, "Jepang, Arab Saudi, Uni Emirat Arab; petualang Jerman dan Prancis",
         "Kunjungan pengenalan agen perjalanan, kemitraan maskapai, platform pesan, dan surel",
         "Timur Tengah: 2–4 bulan sebelumnya; Jepang: 3–4 bulan sebelumnya; petualang Jerman dan Prancis: 4–6 bulan sebelumnya"],
        [IP, "Tiongkok, Korea Selatan, Inggris, Belanda, Amerika Serikat, Rusia; non-petualang Jerman dan Prancis",
         "Media sosial lokal, konten pencarian, kreator, dan media luar ruang selektif",
         "Tiongkok: 3–6 minggu sebelumnya (persiapan 2–3 bulan); Korea Selatan: 2–4 bulan sebelumnya; lainnya: 4–6 bulan sebelumnya"],
    ]
    y = f.tbl(y, [220, 350, 350, 368], headers3, rows3, size=17.5, minh=90, headh=44,
              fills=lambda i, j: FC[rows3[i][0]] if j == 0 else None)
    for r in rows3:
        csvrows.append(["Mancanegara", r[0], " | ".join(r[1:])])

    headers4 = ["Pasar Nusantara", "Tahap Funnel", "Opsi Kanal", "Opsi Waktu Promosi"]
    rows4 = [
        ["5 Pasar Utama — Jalur A (Jawa–Bali)", PK, "Agen perjalanan daring, kereta api, media dan kreator", "1–2 minggu sebelum akhir pekan; 4–6 minggu sebelum libur panjang"],
        ["5 Pasar Utama — Jalur B (luar Jawa)", IP, "Video digital, maskapai, agen perjalanan, media luar ruang bandara", "6–10 minggu sebelum libur panjang; 3–4 minggu di luar musim puncak"],
        ["10 Pasar Potensial penopang", PK + "; Advokasi di DI Yogyakarta dan Bali", "Maskapai regional, agen perjalanan daring, acara daerah, kreator lokal", "6–7 minggu sebelum Idulfitri; 4–6 minggu sebelum libur sekolah dan akhir tahun"],
        ["23 Pasar Potensial berkembang", IP, "Media sosial, kreator lokal, maskapai, penyeberangan, agen perjalanan lokal", "6–10 minggu sebelum libur panjang; 3–4 minggu untuk perjalanan reguler"],
    ]
    y = f.tbl(y + 16, [270, 300, 350, 368], headers4, rows4, size=17.5, minh=68, headh=44,
              fills=lambda i, j: (PB if i in (0, 2) else PA) if j == 1 else None)
    for r in rows4:
        csvrows.append(["Nusantara", r[0], " | ".join(r[1:])])

    f.finish_fig(y, "Waktu promosi dihitung sebelum periode perjalanan. Rusia mencakup wisatawan liburan murni. MICE = pertemuan, perjalanan insentif, konferensi, dan pameran.",
                 RPJMN + "; " + REN + "; " + PED + "; " + BPSW + "; " + BPSN + "; Kementerian Pariwisata, Laporan BAI 2025, diolah.",
                 ["Komponen", "Kategori", "Keterangan"], csvrows)

def v63():
    f = G("V-63_ringkasan-strategi-wilayah-kerja", "Ringkasan Strategi per Wilayah Kerja dan Kelompok Pasar", 1600, 1100)
    headers = ["Wilayah Kerja", "Kelompok Pasar", "Tahap Funnel", "Produk dan Destinasi", "Opsi Kanal"]
    rows = [
        ["Manca 1", "Pasar Utama: Malaysia, Singapura, India", KA,
         "Kuliner, keluarga, akhir pekan, bulan madu, dan pertemuan di Bali, Jakarta–Bandung, Kepulauan Riau, dan DI Yogyakarta",
         "Digital terukur, kemitraan agen perjalanan daring dan maskapai, kreator, WhatsApp, dan surel"],
        ["Manca 2", "Pasar Utama: Australia", KA,
         "Bahari, selancar, keluarga, dan kebugaran di Bali, Lombok–Gili, Labuan Bajo, Mentawai, dan Sumba",
         "Digital terukur, aplikasi selancar dan selam, Messenger, WhatsApp, dan surel"],
        ["Manca 2", "Pasar Utama: Tiongkok, Korea Selatan", IP,
         "Bahari, alam, budaya, kuliner, dan belanja di Bali, Jakarta–Bandung, Manado–Likupang, Labuan Bajo, dan DI Yogyakarta",
         "Xiaohongshu, Douyin, WeChat, Naver, KakaoTalk, kreator, dan agen perjalanan daring"],
        ["Manca 2", "Pasar Potensial: Jepang", PK,
         "Budaya, kebugaran, bahari, dan kuliner di Bali, DI Yogyakarta, Jakarta, Labuan Bajo, dan Manado",
         "Kunjungan pengenalan agen perjalanan, LINE, dan surel"],
        ["Manca 3", "Pasar Utama: Amerika Serikat", IP,
         "Alam ikonik, budaya, kebugaran, dan bahari di Bali, Labuan Bajo, DI Yogyakarta, Raja Ampat, dan Sumba",
         "Media luar ruang selektif, perjalanan media dan kreator, surel, SMS, dan Messenger"],
        ["Manca 3", "Pasar Potensial: Inggris, Jerman, Belanda, Prancis, Rusia",
         IP + "; petualang Jerman dan Prancis: " + PK,
         "Alam, budaya, sejarah, petualangan, dan perjalanan lintas pulau di Bali, DI Yogyakarta, Lombok–Gili, Labuan Bajo, Sumatera, dan Raja Ampat",
         "Media luar ruang selektif, kunjungan pengenalan agen perjalanan, video digital, platform pesan, dan surel"],
        ["Manca 3", "Pasar Potensial: Arab Saudi, Uni Emirat Arab", PK,
         "Keluarga, resor, alam, belanja, dan wisata ramah muslim di Bali, Jakarta–Bandung, Puncak, Lombok, dan Labuan Bajo",
         "Kunjungan pengenalan agen perjalanan, kemitraan maskapai, WhatsApp, Telegram, dan surel"],
        ["Nusantara", "Pasar Utama: Jawa Barat, Jawa Timur, Jawa Tengah, DKI Jakarta, Banten",
         "Jalur A: " + PK + "; Jalur B: " + IP,
         "Jalur A ke koridor Jawa–Bali; Jalur B ke destinasi luar Jawa dengan penerbangan langsung atau satu kali transit",
         "Agen perjalanan daring, kereta api, maskapai, video digital, dan WhatsApp"],
        ["Nusantara", "Pasar Potensial: 10 provinsi penopang dan 23 provinsi berkembang",
         "Penopang: " + PK + "; berkembang: " + IP,
         "Destinasi prioritas, provinsi tetangga, dan daya tarik wilayah sendiri; advokasi di DI Yogyakarta dan Bali",
         "Maskapai regional, acara daerah, kreator lokal, media sosial, dan promosi bersama pemerintah daerah"],
    ]
    def fill(i, j):
        if j == 0:
            return {"Manca 1": PB, "Manca 2": PS, "Manca 3": PA, "Nusantara": PR}[rows[i][0]]
        return None
    y = f.tbl(108, [150, 310, 270, 470, 288], headers, rows, size=18, minh=80, headh=54, fills=fill)
    f.finish_fig(y, "Manca 1: ASEAN, Asia Tengah, dan Asia Selatan; Manca 2: Asia Timur, Australia, dan Oseania; Manca 3: Eropa, Timur Tengah, Amerika, dan Afrika. Rusia mencakup wisatawan liburan murni.",
                 REND + "; " + PED + "; " + BPSW + "; " + BPSN + ", diolah.", headers, rows)

def v64():
    import sys, shutil
    sys.path.insert(0, "/workspace/ajudikasi-cek")
    import pembaruan_28des2026 as P
    from collections import Counter

    slug = "V-64_matriks-ajudikasi-rekomendasi-63-butir"
    local = os.path.join(OUT, slug + ".csv")
    source_csv = "/workspace/ajudikasi-cek/matriks_ajudikasi_gabungan_63_item.csv"
    with open(source_csv if os.path.exists(source_csv) else local, encoding="utf-8-sig") as fh:
        data = list(csv.DictReader(fh))
    assert len(data) == 63
    f = G(slug, "Matriks Ajudikasi Rekomendasi Gabungan (63 Butir)", 1600, 1000)
    headers = ["Bagian", *P.STATUSES, "Jumlah"]
    rows = []
    for sec in dict.fromkeys(x["Bagian"] for x in data):
        c = Counter(x["Opsi Status"] for x in data if x["Bagian"] == sec)
        rows.append([sec] + [str(c[s]) for s in P.STATUSES] + [str(sum(c.values()))])
    c = Counter(x["Opsi Status"] for x in data)
    rows.append(["Jumlah"] + [str(c[s]) for s in P.STATUSES] + [str(len(data))])
    y = f.tbl(112, [588, 170, 220, 170, 170, 170], headers, rows, size=19,
              align=["start"] + ["middle"] * 5, minh=62, headh=58, boldcols=(0,))
    f.finish_fig(y, "",
                 "Kementerian Pariwisata, dokumen strategi pemasaran 2025–2026; MarkPlus (2025); Dentsu (2026), diolah.",
                 headers, rows)
    for ext in ("csv", "md", "docx"):
        src = "/workspace/ajudikasi-cek/matriks_ajudikasi_gabungan_63_item." + ext
        if os.path.exists(src):
            shutil.copy2(src, os.path.join(OUT, slug + "." + ext))

def v65():
    f = G("V-65_laporan-keuangan-kegiatan", "Realisasi Biaya Kegiatan Penyelarasan Strategi", 1200, 1697)
    # (group, item, date, currency, amount, evidence)
    items = [
        ("Tenaga Ahli", "Ketua proyek", "11 Desember 2026", "IDR", 27000000, "Bukti transfer"),
        ("Tenaga Ahli", "Analisis pariwisata", "7 Desember 2026", "IDR", 14000000, "Kwitansi"),
        ("Tenaga Ahli", "Analisis pemasaran", "7 Desember 2026", "IDR", 11000000, "Kwitansi"),
        ("Tenaga Ahli", "Penginputan data", "7 Desember 2026", "IDR", 8000000, "Kwitansi"),
        ("Tenaga Ahli", "Desain grafis dan tata letak visual", "7 Desember 2026", "IDR", 7150000, "Kwitansi"),
        ("Operasional dan Peralatan", "Alat tulis kantor dan perlengkapan kerja", "7 Desember 2026", "IDR", 2500000, "Kwitansi"),
        ("Operasional dan Peralatan", "Komunikasi", "7 Desember 2026", "IDR", 3500000, "Kwitansi"),
        ("Operasional dan Peralatan", "Hard disk eksternal 2 TB", "11 Desember 2026", "IDR", 2227300, "Nota pesanan"),
        ("Operasional dan Peralatan", "Penggandaan laporan pekerjaan", "14 Desember 2026", "IDR", 800000, "Faktur"),
        ("Layanan Digital", "Langganan Claude Pro, bulan 1", "1 November 2026", "USD", 22.20, "Tanda terima"),
        ("Layanan Digital", "Langganan Claude Pro, bulan 2", "1 Desember 2026", "USD", 22.20, "Tanda terima"),
        ("Layanan Digital", "Langganan Apify, bulan 1", "28 November 2026", "USD", 9.50, "Faktur"),
        ("Layanan Digital", "Langganan Grok, bulan 1", "8 November 2026", "IDR", 974500, "Faktur"),
        ("Layanan Digital", "Langganan Grok, bulan 2", "20 November 2026", "IDR", 974500, "Faktur"),
    ]
    headers = ["No.", "Komponen Biaya", "Tanggal", "Biaya (Rp)", "Biaya (US$)"]
    rows, groups, csvrows = [], {}, []
    colors = {"Tenaga Ahli": PB, "Operasional dan Peralatan": PS, "Layanan Digital": PA}
    last = None
    for i, (g, name, date, cur, amount, ev) in enumerate(items, 1):
        if g != last:
            groups[len(rows)] = (g, colors[g])
            last = g
        rp = n(amount) if cur == "IDR" else "–"
        usd = n(amount, 2) if cur == "USD" else "–"
        rows.append([str(i), name, date, rp, usd])
        csvrows.append([str(i), g, name, date, cur, str(amount), ev])
    y = f.tbl(108, [62, 414, 210, 212, 190], headers, rows, size=18,
              align=["middle", "start", "start", "end", "end"], groups=groups, minh=54, headh=54, boldcols=(1,))
    tidr = sum(it[4] for it in items if it[3] == "IDR")
    tusd = sum(it[4] for it in items if it[3] == "USD")
    widths = [62, 414, 210, 212, 190]
    f.rect(56, y, sum(widths), 64, PG)
    f.cell(56, y, 686, 64, "Jumlah menurut mata uang", 19, 700, pad=14)
    f.cell(56 + 686, y, 212, 64, n(tidr), 19, 700, align="end")
    f.cell(56 + 898, y, 190, 64, n(tusd, 2), 19, 700, align="end")
    y += 64
    f.line(56, y, 1144, y, INK, 1.2)
    csvrows += [
        ["", "Jumlah", "Jumlah pembayaran rupiah", "", "IDR", str(tidr), ""],
        ["", "Jumlah", "Jumlah pembayaran dolar AS", "", "USD", f"{tusd:.2f}", ""],
    ]
    f.finish_fig(y, "Pembayaran dalam rupiah dan dolar AS dijumlahkan secara terpisah karena bukti pembayaran tidak mencantumkan kurs konversi. Tanda – berarti tidak ada pembayaran pada mata uang tersebut.",
                 "PT Presisi Sinergi Utama, bukti pembayaran kegiatan tahun anggaran 2026, diolah.",
                 ["No.", "Kelompok", "Komponen Biaya", "Tanggal", "Mata Uang", "Jumlah", "Bukti"], csvrows)

if __name__ == "__main__":
    run(globals())
