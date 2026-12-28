#!/usr/bin/env python3
from bab_g3_dasar import *

GEO = json.load(open("/workspace/strategi-pemasaran-pariwisata-repo/geo/indonesia-38-provinsi-big-2026-ringan.geojson", encoding="utf-8"))

def archipelago(f, x, y, w):
    lon0, lon1, lat0, lat1 = 95.0, 141.03, -11.01, 5.91
    scale = w / (lon1 - lon0)
    h = (lat1 - lat0) * scale
    def pt(p):
        return (x + (p[0] - lon0) * scale, y + (lat1 - p[1]) * scale)
    paths = []
    for ft in GEO["features"]:
        g = ft["geometry"]
        polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
        for poly in polys:
            d = ""
            for ring in poly:
                if not ring:
                    continue
                pts = [pt(p) for p in ring]
                d += "M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in pts) + " Z "
            paths.append(d)
    uid = f.slug.split("_")[1]
    f.defs.append(f'<pattern id="lines{uid}" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(-35)"><rect width="9" height="9" fill="{PB}"/><line x1="0" y1="0" x2="0" y2="9" stroke="#5E96C4" stroke-width="1.4"/></pattern>')
    return paths, h, f"url(#lines{uid})"

def sea_lines(f, x, y, w, h, count=13):
    for k in range(count):
        pts = []
        for j in range(0, 121):
            t = j / 120
            xx = x + t * w
            yy = y + k * h / max(count - 1, 1) + 18 * math.sin(t * math.pi * 2 + k * .13) + 9 * math.sin(t * math.pi * 4 + .6)
            pts.append((xx, yy))
        d = "M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in pts)
        f.path(d, "none", "#DCE6EF", 1.3)

def bands(f, x, y, w, h):
    colors = [BLUE, SAGE, AMBER, ROSE, SLATE]
    weights = [4, 3, 2, 2, 1]
    cur = x
    for c, wt in zip(colors, weights):
        ww = w * wt / sum(weights)
        f.rect(cur, y, ww, h, c)
        cur += ww

def v01():
    # Portrait cover
    f = G("V-01_identitas-visual-sampul", "Strategi Pemasaran Pariwisata Indonesia", 1200, 1697)
    # Replace default title with a larger cover title, keeping the same header structure.
    f.e = []
    f.boxes = []
    f.text(56, 132, "Strategi Pemasaran", 76, 700, "#000000")
    f.text(56, 242, "Pariwisata Indonesia", 76, 700, "#000000")
    f.line(56, 286, 1144, 286, INK, 1.5)
    f.text(56, 350, "2026", 36, 500, INK)

    f.rect(56, 410, 1088, 650, "#F7FAFC")
    sea_lines(f, 56, 450, 1088, 560, 16)
    paths, h, fill = archipelago(f, 86, 540, 1028)
    for d in paths:
        f.path(d, fill, "#2B5F8A", 1.1, 'fill-rule="evenodd" stroke-linejoin="round"')
    bands(f, 56, 1060, 1088, 34)

    chapters = [
        ("Bab I", "Pendahuluan"),
        ("Bab II", "Analisis Situasi Pemasaran Pariwisata"),
        ("Bab III", "Formulasi Strategi Pemasaran Pariwisata"),
        ("Bab IV", "Monitoring dan Evaluasi Strategi Pemasaran Pariwisata"),
        ("Bab V", "Ringkasan Eksekutif"),
        ("Bab VI", "Penutup"),
    ]
    y = 1140
    for i, (a, b) in enumerate(chapters):
        yy = y + i * 57
        f.text(56, yy + 30, a, 22, 700, INK)
        f.text(210, yy + 30, b, 22, 400, DARK)
        f.line(56, yy + 47, 1144, yy + 47, LIGHT, 1)
    f.finish_fig(0, "Pola garis menggambarkan batas provinsi di Indonesia.", "Badan Informasi Geospasial, batas provinsi 2026, diolah.",
                 ["Bab", "Judul Bab"], chapters, fixed=True)

    # Landscape chapter opener
    g = G("V-01_identitas-visual-pembuka-bab", "Strategi Pemasaran Pariwisata Indonesia", 1600, 900)
    g.e = []
    g.boxes = []
    g.text(56, 148, "Strategi Pemasaran", 72, 700, "#000000")
    g.text(56, 252, "Pariwisata Indonesia", 72, 700, "#000000")
    g.line(56, 292, 1544, 292, INK, 1.5)
    g.rect(56, 326, 1488, 440, "#F7FAFC")
    sea_lines(g, 56, 350, 1488, 390, 12)
    paths, h, fill = archipelago(g, 270, 342, 1060)
    for d in paths:
        g.path(d, fill, "#2B5F8A", 1.1, 'fill-rule="evenodd" stroke-linejoin="round"')
    bands(g, 56, 766, 1488, 24)
    g.finish_fig(0, "Elemen pembuka bab; pola garis menggambarkan batas provinsi di Indonesia.",
                 "Badan Informasi Geospasial, batas provinsi 2026, diolah.",
                 ["Elemen", "Keterangan"], [["Pola garis", "Batas 38 provinsi Indonesia"], ["Pita warna", "Palet pastel laporan"]], fixed=True)

def v02():
    f = G("V-02_kerangka-penyusunan-laporan", "Kerangka Penyusunan Laporan", 1600, 900)
    f.block(56, 112, 1488, 66, PG, "", "Bab I — Pendahuluan: latar belakang, ruang lingkup, dokumen acuan, dan metode", 20, align="middle")
    cols = [
        ("Bab II", "Analisis Situasi", PB, BLUE,
         ["Dokumen strategis", "Evaluasi kinerja pemasaran", "Pasar wisatawan", "Produk pariwisata"]),
        ("Bab III", "Formulasi Strategi", PS, SAGE,
         ["Fokus pasar dan minat", "Fokus produk dan destinasi", "Pencocokan produk–pasar", "Funnel dan kanal pemasaran"]),
        ("Bab IV", "Monitoring dan Evaluasi", PA, AMBER,
         ["Kerangka V-Model", "Evaluasi triwulanan", "Evaluasi tahunan", "Indikator dan kalender 2027"]),
        ("Bab V–VI", "Ringkasan dan Penutup", PR, ROSE,
         ["Bab V — Ringkasan Eksekutif", "Bab V — Ajudikasi strategi", "Bab VI — Penutup"]),
    ]
    gap = 48
    w = (1488 - 3 * gap) / 4
    y = 218
    for i, (bab, title, fill, accent, items) in enumerate(cols):
        x = 56 + i * (w + gap)
        f.rect(x, y, w, 440, "#FFFFFF", RULE)
        f.rect(x, y, w, 132, fill)
        f.rect(x, y, w, 7, accent)
        f.text(x + 24, y + 48, bab, 19, 600, DARK)
        f.text(x + 24, y + 94, title, 24, 700, INK)
        for j, item in enumerate(items):
            iy = y + 151 + j * 69
            f.cell(x + 10, iy, w - 20, 58, item, 20, 400, INK, pad=14)
            if j < len(items) - 1:
                f.line(x + 24, iy + 63, x + w - 24, iy + 63, LIGHT)
        if i < 3:
            f.arrowline(x + w + 9, y + 68, x + w + gap - 9, y + 68, INK2, 1.6, 9)
    f.block(56, 690, 1488, 92, PG, "Penetapan Strategi",
            "Koordinasi dan penetapan melalui Keputusan Deputi Bidang Pemasaran setelah penyusunan laporan", 19, 21, align="middle")
    rows = [[a, b, "; ".join(items)] for a, b, _, _, items in cols]
    rows.insert(0, ["Bab I", "Pendahuluan", "Latar belakang, ruang lingkup, dokumen acuan, dan metode"])
    rows.append(["Tindak lanjut", "Penetapan Strategi", "Koordinasi dan penetapan melalui Keputusan Deputi Bidang Pemasaran"])
    f.finish_fig(0, "Bab V–VI merangkum dan menutup laporan; penetapan strategi merupakan tindak lanjut setelah laporan disusun.",
                 PED + ", diolah.", ["Bab", "Tahap", "Muatan"], rows, fixed=True)

def v03():
    f = G("V-03_dokumen-acuan-sumber-data", "Dokumen Acuan dan Sumber Data", 1200, 1697)
    headers = ["Dokumen / Sumber", "Muatan"]
    groups_data = [
        ("Perencanaan dan Kebijakan", PB, [
            ["RPJMN 2025–2029 (Perpres Nomor 12 Tahun 2025)", "Arah kebijakan nasional dan target makro pariwisata"],
            ["Renstra Kementerian Pariwisata 2025–2029; Renstra Deputi Bidang Pemasaran 2025–2029", "Target kinerja, fokus pasar, dan wilayah kerja"],
            ["Pedoman Strategi Pemasaran Pariwisata 2025", "Tahapan penyusunan strategi, monitoring, dan evaluasi"],
        ]),
        ("Strategi Pemasaran 2025–2026", PS, [
            ["Strategi Pemasaran versi Menteri Pariwisata (April 2025)", "Arah strategi awal, target kunjungan, dan persona wisatawan"],
            ["Kajian Strategi Pemasaran Pariwisata, MarkPlus (September 2025)", "Profil pasar, minat wisatawan, dan rekomendasi strategi"],
            ["Strategi Komunikasi Pemasaran Pariwisata 2026, Dentsu", "Arsitektur kampanye, merek, dan segmentasi pasar"],
            ["Paparan Pivot Strategi Pemasaran (Juli 2026)", "Penyesuaian fokus pasar dan kegiatan taktis 2026"],
        ]),
        ("Statistik dan Survei", PA, [
            ["BPS: statistik kunjungan dan pengeluaran wisatawan mancanegara", "Kunjungan, pengeluaran, dan lama tinggal; nilai dasar 2024 serta data 2025–2026"],
            ["BPS: statistik wisatawan nusantara", "Perjalanan wisatawan nusantara menurut provinsi asal dan tujuan"],
            ["Laporan Brand Awareness Index (BAI) 2025", "Kesadaran merek, persepsi, dan pola penggunaan kanal"],
        ]),
        ("Data Pendukung", PR, [
            ["Kementerian Perhubungan: statistik angkutan udara", "Konektivitas penerbangan internasional dan domestik"],
            ["World Economic Forum: Travel & Tourism Development Index", "Daya saing Indonesia dan negara pesaing"],
            ["Semrush; DataReportal", "Pencarian daring dan penggunaan media digital"],
            ["Badan Informasi Geospasial: batas provinsi 2026", "Pemetaan sebaran pasar dan destinasi"],
        ]),
    ]
    rows = []
    groups = {}
    for label, color, items in groups_data:
        groups[len(rows)] = (label, color)
        rows.extend(items)
    y = f.tbl(108, [560, 528], headers, rows, size=19, groups=groups, minh=64, headh=54)
    # CSV includes group information.
    csvrows = [[label, a, b] for label, _, items in groups_data for a, b in items]
    f.finish_fig(y, "Nilai dasar kunjungan wisatawan mancanegara menggunakan data BPS revisi 2024; data 2025–2026 menjadi penguat analisis.",
                 RPJMN + "; " + REN + "; BPS; dokumen dan publikasi yang tercantum pada tabel, diolah.",
                 ["Kelompok", "Dokumen / Sumber", "Muatan"], csvrows)

if __name__ == "__main__":
    run(globals())
