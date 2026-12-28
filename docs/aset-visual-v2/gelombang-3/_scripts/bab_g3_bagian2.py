#!/usr/bin/env python3
from bab_g3_dasar import *

def v58():
    f = G("V-58_prinsip-v-model", "Prinsip V-Model Strategi Pemasaran 2025–2027", 1600, 900)
    f.text(56, 128, "Perencanaan", 23, 700, INK)
    f.text(1544, 128, "Evaluasi", 23, 700, INK, "end")
    data = [
        ("Penyusunan Strategi", "Fokus pasar, fokus produk, dan pencocokan produk–pasar",
         "Evaluasi Strategi", "Kunjungan, devisa, lama tinggal, dan citra merek", "Strategi", PB, PS),
        ("Perencanaan Program Promosi", "Tahap funnel dan kanal promosi per pasar",
         "Evaluasi Program Promosi", "Ingatan merek, persepsi, niat berkunjung, dan sentimen", "Program", PB, PS),
        ("Pelaksanaan Kegiatan Promosi", "Pameran, misi penjualan, famtrip, kerja sama, dan kampanye digital",
         "Evaluasi Pelaksanaan Kegiatan", "Keluaran kegiatan, kontak calon pembeli, dan transaksi", "Kegiatan", PB, PS),
    ]
    bw, bh = 490, 140
    ys = [150, 330, 510]
    offsets = [0, 85, 170]
    for i, (lt, lb, rt, rb, level, lc, rc) in enumerate(data):
        y = ys[i]
        lx = 56 + offsets[i]
        rx = 1544 - bw - offsets[i]
        f.block(lx, y, bw, bh, PB, lt, lb, 19, 24)
        f.block(rx, y, bw, bh, PS, rt, rb, 19, 24)
        x1, x2 = lx + bw + 12, rx - 12
        cy = y + bh / 2
        f.line(x1, cy, x2, cy, "#475569", 1.5, "7 5")
        f.arrow(x2, cy, x1, cy, "#475569", 9)
        f.arrow(x1, cy, x2, cy, "#475569", 9)
        f.text((x1 + x2) / 2, cy - 15, level, 18, 600, DARK, "middle")
    # Connecting arrows between planning levels and evaluation levels.
    for i in range(2):
        y1 = ys[i] + bh
        y2 = ys[i + 1]
        a = 56 + offsets[i] + 150
        b = 56 + offsets[i + 1] + 150
        f.arrowline(a, y1 + 4, b, y2 - 5, INK2, 1.5, 8)
        a = 1544 - offsets[i + 1] - 150
        b = 1544 - offsets[i] - 150
        f.arrowline(a, y2 - 4, b, y1 + 5, INK2, 1.5, 8)

    f.block(56, 680, 724, 104, PA, "Evaluasi Triwulanan", "Deteksi dini dan penyesuaian pelaksanaan", 19, 22, align="middle")
    f.block(820, 680, 724, 104, PR, "Evaluasi Tahunan", "Penilaian menyeluruh dan pemutakhiran strategi", 19, 22, align="middle")
    rows = [[d[4], d[0], d[1], d[2], d[3]] for d in data]
    f.finish_fig(0, "Setiap tingkat perencanaan berpasangan dengan satu tingkat evaluasi dalam siklus tahunan.",
                 PED + "; " + REN + ", diolah.",
                 ["Tingkat", "Perencanaan", "Muatan Perencanaan", "Evaluasi", "Indikator Evaluasi"], rows, fixed=True)

def v59():
    f = G("V-59_alur-peringatan-dini-triwulanan", "Opsi Alur Peringatan Dini Evaluasi Triwulanan", 1600, 900)
    steps = [
        ("Pengumpulan Data", "Data BPS dan Pusdatin, laporan unit pelaksana, mitra penjualan, serta badan pengelola otorita", PB),
        ("Analisis Indikator", "Kunjungan kumulatif, pengeluaran, lama tinggal, sentimen, dan kapasitas kursi penerbangan", PB),
        ("Penilaian Kondisi", "Perbandingan dengan nilai dasar, target yang disepakati, pola musiman, dan rencana promosi", PB),
    ]
    gap = 64
    w = (1488 - 2 * gap) / 3
    for i, (t, b, c) in enumerate(steps):
        x = 56 + i * (w + gap)
        f.block(x, 112, w, 142, c, f"{i+1}. {t}", b, 19, 23, align="middle")
        if i < 2:
            f.arrowline(x + w + 12, 183, x + w + gap - 12, 183, INK2, 1.6, 9)

    headers = ["Kondisi", "Indikator", "Opsi Tindak Lanjut"]
    rows = [
        ["Sesuai jalur", "Capaian sesuai target dan pola musiman", "Pertahankan bauran aktivitas dan kanal; catat dalam laporan triwulanan"],
        ["Tertinggal", "Capaian di bawah target pada dua triwulan berturut-turut", "Peninjauan bauran aktivitas dan kanal promosi pada pasar terkait"],
        ["Peluang", "Permintaan wisatawan dan kursi penerbangan meningkat", "Penambahan promosi dari anggaran cadangan sesuai ketersediaan"],
        ["Krisis", "Penutupan wilayah udara, peringatan perjalanan, bencana", "Evaluasi khusus tanpa menunggu jadwal triwulanan, bersama pihak terkait"],
    ]
    # Use softer wording for the first option.
    rows[0][2] = "Pemeliharaan bauran aktivitas dan kanal; pencatatan dalam laporan triwulanan"
    fills = [PS, PA, PB, PR]
    y = f.tbl(282, [230, 558, 700], headers, rows, size=19, minh=88, headh=52,
              fills=lambda i, j: fills[i] if j == 0 else None)
    f.block(56, y + 24, 1488, 70, PG, "", "Keputusan Deputi Bidang Pemasaran dan pencatatan dalam Laporan Monitoring Triwulanan", 20, align="middle")
    f.finish_fig(0, "Ambang capaian dan porsi anggaran cadangan dapat ditetapkan bersama Deputi Bidang Pemasaran sesuai anggaran yang tersedia.",
                 PED + "; BPS, Statistik Kunjungan Wisatawan Mancanegara 2025, diolah.", headers, rows, fixed=True)

def v60():
    f = G("V-60_indikator-monitoring-evaluasi", "Opsi Indikator Monitoring dan Evaluasi per Tingkat", 1600, 1500)
    headers = ["Indikator", "Nilai Dasar", "Target 2027", "Sumber Data", "Frekuensi"]
    sections = [
        ("Tingkat Strategi", PB, [
            ["Kunjungan wisatawan mancanegara", "13.886.678 kunjungan (2024)", "17,6–19,1 juta", "BPS", "Triwulanan"],
            ["Pengeluaran per kunjungan wisatawan mancanegara", "US$1.391,85 (2024)", "US$1.447–1.497", "BPS", "Triwulanan"],
            ["Devisa pariwisata", "US$18,28 miliar (2025)", "US$25,5–28,6 miliar", "BPS; Bank Indonesia", "Triwulanan"],
            ["Perjalanan wisatawan nusantara", "1.021,08 juta (2024)", "1.275 juta", "BPS", "Triwulanan"],
            ["Kunjungan dan lama tinggal per negara", "Pemantauan 15 negara pasar sasaran", "Penetapan bersama Deputi", "BPS", "Triwulanan; tahunan"],
            ["Brand Awareness Index (BAI) mancanegara", "2,49 (2025)", "2,7", "Survei BAI", "Tahunan"],
        ]),
        ("Tingkat Program", PS, [
            ["Inspirasi: ingatan dan pengenalan merek per negara", "Survei BAI 2025; Rusia belum tercakup", "Penetapan bersama Deputi", "Survei BAI", "Tahunan"],
            ["Pertimbangan: persepsi dan niat berkunjung", "Survei BAI 2025 per negara", "Penetapan bersama Deputi", "Survei BAI", "Tahunan"],
            ["Konversi: kunjungan ke destinasi prioritas", "Data pintu masuk dan kunjungan destinasi", "Penetapan bersama Deputi", "BPS; badan pengelola otorita", "Tahunan"],
            ["Advokasi: sentimen, penilaian, dan niat berkunjung kembali", "Pengukuran awal sesuai ketersediaan data", "Penetapan bersama Deputi", "Survei BAI; ulasan daring", "Triwulanan"],
            ["Pasar Nusantara: perjalanan antarpulau dan lama tinggal", "Statistik wisatawan nusantara 2024–2025", "Penetapan bersama Deputi", "BPS", "Triwulanan"],
        ]),
        ("Tingkat Kegiatan", PA, [
            ["Kanal promosi: jangkauan, klik, dan kontak calon pembeli", "Pengukuran awal triwulan I 2027", "Penetapan per kegiatan", "Laporan unit; analitik digital", "Per kegiatan"],
            ["Kanal distribusi: transaksi mitra, paket perjalanan, dan tiket", "Pengukuran awal triwulan I 2027", "Penetapan per kanal", "Mitra penjualan; badan pengelola otorita", "Triwulanan"],
        ]),
    ]
    rows, groups, csvrows = [], {}, []
    for lab, col, items in sections:
        groups[len(rows)] = (lab, col)
        rows += items
        csvrows += [[lab] + r for r in items]
    y = f.tbl(108, [410, 310, 250, 318, 200], headers, rows, size=18, groups=groups, minh=62, headh=54)
    f.finish_fig(y, "Target angka mengacu pada Renstra. Indikator tanpa target resmi yang ditetapkan merupakan opsi pemantauan untuk dibahas bersama Deputi Bidang Pemasaran.",
                 RPJMN + "; " + REN + "; " + REND + "; BPS, Statistik Kunjungan Wisatawan Mancanegara 2025, Statistik Pengeluaran Wisatawan Mancanegara 2025, dan Statistik Wisatawan Nusantara 2025; Kementerian Pariwisata, Laporan BAI 2025, diolah.",
                 ["Tingkat"] + headers, csvrows)

def v61():
    f = G("V-61_kalender-monitoring-evaluasi-2027", "Opsi Kalender Monitoring dan Evaluasi 2027", 1600, 900)
    months = ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des", "Jan", "Feb"]
    left = 56
    labelw = 350
    start = left + labelw
    gap = 12
    mw = (1544 - start - gap) / 14
    def mx(i):
        return start + i * mw + (gap if i >= 12 else 0)

    f.legend([("Persiapan", AMBER), ("Evaluasi triwulanan", BLUE), ("Evaluasi tahunan", SAGE)], 56, 122, 18)
    f.rect(left, 146, labelw, 82, PG)
    f.cell(left, 146, labelw, 82, "Kegiatan", 19, 700)
    f.rect(mx(0), 146, mw * 12, 38, PG)
    f.cell(mx(0), 146, mw * 12, 38, "2027", 18, 700, align="middle")
    f.rect(mx(12), 146, mw * 2, 38, PG)
    f.cell(mx(12), 146, mw * 2, 38, "2028", 18, 700, align="middle")
    for i, m in enumerate(months):
        f.rect(mx(i), 184, mw, 44, PG)
        f.cell(mx(i), 184, mw, 44, m, 17, 600, align="middle", pad=2)

    events = [
        ("Persiapan indikator dan pelaporan", [0, 1, 2], AMBER, "Januari–Maret 2027", "Matriks indikator 2027; petunjuk teknis dan format laporan"),
        ("Evaluasi triwulan I", [3], BLUE, "April 2027", "Laporan Monitoring Triwulan I"),
        ("Evaluasi triwulan II", [6], BLUE, "Juli 2027", "Laporan Monitoring Triwulan II"),
        ("Evaluasi triwulan III", [9], BLUE, "Oktober 2027", "Laporan Monitoring Triwulan III"),
        ("Evaluasi triwulan IV dan tahunan", [12, 13], SAGE, "Januari–Februari 2028", "Laporan Evaluasi Strategi Pemasaran Tahunan 2027"),
    ]
    y0, rh = 228, 62
    for j, (lab, ids, col, when, result) in enumerate(events):
        y = y0 + j * rh
        f.cell(left, y, labelw, rh, lab, 19, 600)
        for i in range(14):
            f.rect(mx(i) + 2, y + 5, mw - 4, rh - 10, "#F8FAFC")
        for i in ids:
            f.rect(mx(i) + 2, y + 10, mw - 4, rh - 20, col)
            cx, cy = mx(i) + mw / 2, y + rh / 2
            if col == AMBER:
                f.square(cx, cy, 5, INK, INK, 0)
            elif col == BLUE:
                f.circle(cx, cy, 5.5, INK, INK, 0)
            else:
                f.path(f"M{cx},{cy-7} L{cx+7},{cy} L{cx},{cy+7} L{cx-7},{cy} Z", INK)
        f.line(left, y + rh, 1544, y + rh, LIGHT)

    uses = [
        "Dasar penilaian yang objektif",
        "Penyesuaian anggaran promosi triwulan II",
        "Penyusunan anggaran 2028",
        "Penyusunan strategi siklus 2027–2029",
        "Pemutakhiran strategi, rencana kerja 2028, dan laporan kinerja",
    ]
    headers = ["Waktu", "Keluaran", "Pemanfaatan"]
    rows = [[e[3], e[4], uses[i]] for i, e in enumerate(events)]
    y = f.tbl(566, [300, 560, 628], headers, rows, size=17, minh=36, headh=40)
    f.finish_fig(0, "Jadwal ini merupakan opsi untuk dibahas dalam koordinasi internal Deputi Bidang Pemasaran.",
                 PED + "; " + REN + ", diolah.",
                 ["Waktu", "Kegiatan", "Keluaran", "Pemanfaatan"],
                 [[e[3], e[0], e[4], uses[i]] for i, e in enumerate(events)], fixed=True)

if __name__ == "__main__":
    run(globals())
