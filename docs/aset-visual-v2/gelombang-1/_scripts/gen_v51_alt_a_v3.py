#!/usr/bin/env python3
"""V-51 Kalender Dua Lapis v3 — setiap jendela promosi menyebut musim liburan yang dituju."""
import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from editorial_utils import *

SLUG = "V-51_kalender-jendela-promosi-12-bulan"
MONTHS = ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]

# Palet pastel konsisten
P_PROMO = "#DCEBFA"; S_PROMO = "#7DAEDB"; DOT = "#2F6FA8"
P_PEAK = "#FDECC8"; S_PEAK = "#D9A94C"
P_SEPI = "#EEF2F6"; S_SEPI = "#94A3B8"
ARROW = "#5E7F9E"
BLACK = "#000000"
GRP_BG = "#F1F5F9"

def sm(s):
    return int(math.floor(s + 1e-6))

# Baris: (nama, lead, peaks, promos)
# promos: (s, e, target_peak_index, lanjutan)  target = indeks musim liburan yang dituju
# data interval sama dengan gen_v51_alternatif.py
UTAMA = [
    ("Australia", "2–4 bln", [(6.0,9.0,"Musim Dingin Australia"),(12.0,13.0,"Natal & Libur Sekolah"),(1.0,1.8,"Natal & Libur Sekolah")],
        [(2.0,5.0,0,False),(8.0,11.0,1,False)]),
    ("Tiongkok", "2–3 bln / 3–6 mgg", [(1.5,2.6,"Imlek"),(5.0,5.4,"May Day"),(7.0,9.0,"Musim Panas"),(10.0,10.5,"Golden Week")],
        [(11.5,13.0,0,False),(3.0,4.8,1,False),(5.5,6.9,2,False),(8.0,9.8,3,False)]),
    ("Malaysia", "3–8 mgg", [(3.5,4.3,"Hari Raya"),(6.0,6.8,"Libur Sekolah"),(8.8,9.4,"Libur Sekolah"),(12.0,13.0,"Akhir Tahun")],
        [(2.2,3.4,0,False),(4.8,5.9,1,False),(10.5,11.9,3,False)]),
    ("Singapura", "3–6 mgg", [(3.3,3.8,"Libur Sekolah"),(6.0,7.0,"Libur Sekolah"),(9.0,9.5,"Libur Sekolah"),(11.7,13.0,"Libur Sekolah")],
        [(2.3,3.2,0,False),(4.8,5.9,1,False),(10.4,11.6,3,False)]),
    ("India", "2–3 bln", [(4.0,7.0,"Libur Musim Panas"),(10.0,13.0,"Diwali & Akhir Tahun")],
        [(1.0,4.0,0,False),(7.0,10.0,1,False)]),
    ("Korea Selatan", "2–4 bln", [(7.0,9.0,"Musim Panas"),(9.5,10.3,"Chuseok"),(12.0,13.0,"Libur Musim Dingin"),(1.0,2.8,"Libur Musim Dingin")],
        [(3.0,6.0,0,False),(8.0,11.0,2,False)]),
    ("Amerika Serikat", "4–6 bln", [(6.0,9.0,"Musim Panas"),(11.5,13.0,"Thanksgiving – Tahun Baru"),(1.0,1.5,"Thanksgiving – Tahun Baru")],
        [(12.0,13.0,0,False),(1.0,3.0,0,True),(5.0,8.0,1,False)]),
]
POTENSIAL = [
    ("Inggris", "4–6 bln", [(7.0,9.0,"Musim Panas"),(12.0,13.0,"Musim Dingin / Paskah"),(1.0,4.3,"Musim Dingin / Paskah")],
        [(1.0,4.0,0,False),(6.0,10.0,1,False)]),
    ("Prancis", "4–6 bln", [(4.3,5.3,"Libur Musim Semi"),(7.0,9.0,"Musim Panas"),(12.0,13.0,"Akhir Tahun")],
        [(1.0,4.0,0,False),(6.0,10.0,2,False)]),
    ("Jerman", "4–6 bln", [(7.0,9.0,"Libur Musim Panas"),(10.0,13.0,"Musim Gugur / Dingin"),(1.0,3.5,"Musim Gugur / Dingin")],
        [(1.0,4.0,0,False),(4.0,7.0,1,False)]),
    ("Jepang", "3–4 bln", [(4.8,5.4,"Golden Week"),(8.2,8.7,"Obon"),(9.5,9.9,"Silver Week"),(12.5,13.0,"Tahun Baru"),(1.0,1.4,"Tahun Baru")],
        [(1.0,3.5,0,False),(4.5,6.5,1,False),(8.5,10.5,3,False)]),
    ("Belanda", "4–6 bln", [(4.5,5.5,"Musim Semi"),(7.0,9.0,"Libur Musim Panas"),(10.0,10.8,"Musim Gugur")],
        [(1.0,4.0,0,False),(4.0,7.0,1,False)]),
    ("Rusia (liburan)", "4–6 bln / 3–4 bln", [(12.0,13.0,"Musim Dingin & Tahun Baru"),(1.0,3.0,"Musim Dingin & Tahun Baru"),(5.0,5.5,"May Holidays")],
        [(7.0,10.0,0,False),(1.0,3.0,2,False)]),
    ("Arab Saudi", "2–4 bln", [(3.5,4.2,"Idulfitri"),(6.0,9.0,"Musim Panas Teluk")],
        [(1.0,2.5,0,False),(2.0,5.0,1,False)]),
    ("Uni Emirat Arab", "2–4 bln", [(3.5,4.2,"Idulfitri"),(6.0,9.0,"Musim Panas Teluk"),(12.0,13.0,"Akhir Tahun")],
        [(2.0,5.0,0,False),(8.0,11.0,2,False)]),
]
NUSANTARA = [
    ("Idulfitri (2026–2027)", "Mitra 2–3 bln · 6–7 mgg", [(3.3,4.1,"Idulfitri")], [(1.0,3.2,0,False)]),
    ("Libur Sekolah", "4–6 mgg sebelum", [(6.6,7.4,"Libur Sekolah")], [(5.2,6.5,0,False)]),
    ("Nataru", "4–6 mgg sebelum", [(12.5,13.0,"Nataru"),(1.0,1.3,"Nataru")], [(11.0,12.4,0,False)]),
    ("Bulan Sepi", "3–4 mgg sebelum", [(2.0,3.0,"Bulan Sepi"),(8.0,9.5,"Bulan Sepi")], [(1.2,2.0,0,False),(7.2,8.0,1,False)]),
]

W = 2300
MX = 48
NAME_W = 210
RIGHT_W = 220
GX = MX + NAME_W
GR = W - MX - RIGHT_W
GW = GR - GX
MW = GW / 12.0
def mx_(m): return GX + (m - 1.0) * MW

RH = 108
PROMO_H = 44
PEAK_H = 30
LBL = 14.5

def build():
    parts = []
    body = []
    occupied = []   # boxes of labels/bars on each layer for collision checks, per row handled locally

    # ---------- header ----------
    parts.append(T(MX, 62, "Kalender Musim Liburan dan Waktu Promosi", 30, "700", BLACK))
    parts.append(f'<line x1="{MX}" y1="84" x2="{W-MX}" y2="84" stroke="{INK}" stroke-width="1.6"/>')

    # ---------- legend ----------
    ly = 112
    cx = MX
    # dot + bar
    parts.append(f'<rect x="{cx}" y="{ly-9}" width="46" height="18" rx="4" fill="{P_PROMO}" stroke="{S_PROMO}" stroke-width="1.1"/>')
    parts.append(f'<circle cx="{cx+2}" cy="{ly}" r="7" fill="{DOT}" stroke="#FFFFFF" stroke-width="1.6"/>')
    lab = "Lapis atas: jendela promosi; lingkaran = bulan mulai promosi"
    parts.append(T(cx + 56, ly + 5, lab, 13, "500", INK)); cx += 56 + tw(lab, 13, 500) + 34
    parts.append(f'<line x1="{cx}" y1="{ly}" x2="{cx+34}" y2="{ly}" stroke="{ARROW}" stroke-width="1.6"/>')
    parts.append(f'<path d="M{cx+34},{ly} l-7,-4 l0,8 z" fill="{ARROW}"/>')
    lab = "Panah: menuju musim liburan yang dituju"
    parts.append(T(cx + 42, ly + 5, lab, 13, "500", INK)); cx += 42 + tw(lab, 13, 500) + 34
    parts.append(f'<rect x="{cx}" y="{ly-9}" width="34" height="18" rx="4" fill="{P_PEAK}" stroke="{S_PEAK}" stroke-width="1.2"/>')
    lab = "Lapis bawah: musim liburan"
    parts.append(T(cx + 42, ly + 5, lab, 13, "500", INK)); cx += 42 + tw(lab, 13, 500) + 34
    parts.append(f'<rect x="{cx}" y="{ly-9}" width="34" height="18" rx="4" fill="{P_SEPI}" stroke="{S_SEPI}" stroke-width="1.2" stroke-dasharray="4,2.5"/>')
    lab = "Bulan Sepi wisnus"
    parts.append(T(cx + 42, ly + 5, lab, 13, "500", INK))

    # ---------- column header ----------
    hy = 138
    HH = 40
    parts.append(f'<line x1="{MX}" y1="{hy}" x2="{W-MX}" y2="{hy}" stroke="{INK}" stroke-width="1.2"/>')
    parts.append(T(MX + 4, hy + 26, "Pasar", 14, "700", INK))
    for i, mn in enumerate(MONTHS):
        x = GX + i * MW
        parts.append(T(x + MW / 2, hy + 26, mn, 14, "700", INK, "middle"))
    parts.append(T(GR + 18, hy + 26, "Bulan mulai promosi", 14, "700", INK))
    parts.append(f'<line x1="{MX}" y1="{hy+HH}" x2="{W-MX}" y2="{hy+HH}" stroke="{INK}" stroke-width="1.2"/>')
    y = hy + HH
    grid_top = y

    def group_header(y, text):
        body.append(f'<rect x="{MX}" y="{y}" width="{W-2*MX}" height="32" fill="{GRP_BG}"/>')
        body.append(T(MX + 4, y + 21.5, text, 13.5, "700", INK, letter_spacing="0.6"))
        body.append(f'<line x1="{MX}" y1="{y+32}" x2="{W-MX}" y2="{y+32}" stroke="{RULE}" stroke-width="0.8"/>')
        return y + 32

    def draw_row(y, nm, lead, peaks, promos, stripe=False):
        RH = 124 if nm == "Tiongkok" else 108
        out = []
        if stripe:
            out.append(f'<rect x="{MX}" y="{y}" width="{W-2*MX}" height="{RH}" fill="#FBFCFD"/>')
        out.append(f'<line x1="{MX}" y1="{y+RH}" x2="{W-MX}" y2="{y+RH}" stroke="{RULE_LIGHT}" stroke-width="0.9"/>')
        out.append(T(MX + 4, y + 58, nm, 17, "600", INK))

        py = y + 10
        qy = y + 68
        pcy = py + PROMO_H / 2
        qcy = qy + PEAK_H / 2

        # Bottom layer: holidays
        placed = []
        for s, e, lab in peaks:
            x0, x1 = mx_(s), mx_(e)
            sepi = lab == "Bulan Sepi"
            fill = P_SEPI if sepi else P_PEAK
            stroke = S_SEPI if sepi else S_PEAK
            dash = ' stroke-dasharray="4,2.5"' if sepi else ""
            out.append(f'<rect x="{x0:.1f}" y="{qy}" width="{max(5, x1-x0):.1f}" height="{PEAK_H}" rx="5" fill="{fill}" stroke="{stroke}" stroke-width="1.2"{dash}/>')
            placed.append([x0, x1, lab, s, e])

        for idx, (x0, x1, lab, s, e) in enumerate(placed):
            lw = tw(lab, LBL, 600)
            if lw + 14 <= (x1 - x0):
                out.append(T((x0 + x1) / 2, qcy + 5, lab, LBL, "600", INK, "middle"))
                continue
            others = [p for j, p in enumerate(placed) if j != idx]
            right_block = [p[0] for p in others if p[0] >= x1 - 0.5]
            right_lim = min(right_block) - 6 if right_block else GR
            left_block = [p[1] for p in others if p[1] <= x0 + 0.5]
            left_lim = max(left_block) + 6 if left_block else GX
            if x1 + 7 + lw <= right_lim:
                tx = x1 + 7
            elif x0 - 7 - lw >= left_lim:
                tx = x0 - 7 - lw
            else:
                raise ValueError(f"Holiday label does not fit: {nm} {lab}")
            out.append(T(tx, qcy + 5, lab, LBL, "600", INK))

        # Top layer: promotion windows. Time intervals remain unchanged.
        spans = [(mx_(s), mx_(e)) for s, e, t, c in promos]
        lanes = []
        for i, (s, e, tgt, cont) in enumerate(promos):
            a0, a1 = spans[i]
            overlap = any(j != i and b0 < a1 - 0.5 and a0 < b1 - 0.5 for j, (b0, b1) in enumerate(spans))
            if overlap:
                hh = (PROMO_H - 4) / 2
                # The earlier, shorter window sits below the later one so its arrow stays clear.
                yy = py + (hh + 4 if i % 2 == 0 else 0)
            else:
                hh, yy = PROMO_H, py
            lanes.append((yy, hh, overlap))

        def label(tx, cy, lines, size, anchor="start", italic=False):
            if len(lines) == 1:
                out.append(T(tx, cy + size * .35, lines[0], size, "600", INK, anchor, italic=italic))
            else:
                lh = size + 2.5
                first = cy - (len(lines)-1)*lh/2 + size*.35
                for k, ln in enumerate(lines):
                    out.append(T(tx, first+k*lh, ln, size, "600", INK, anchor, italic=italic))

        starts_for_summary = []
        for i, (s, e, tgt, cont) in enumerate(promos):
            x0, x1 = spans[i]
            yy, hh, overlap = lanes[i]
            dash = ' stroke-dasharray="5,3"' if cont else ""
            out.append(f'<rect x="{x0:.1f}" y="{yy:.1f}" width="{max(5,x1-x0):.1f}" height="{hh:.1f}" rx="4" fill="{P_PROMO}" stroke="{S_PROMO}" stroke-width="1.1"{dash}/>')

        for i, (s, e, tgt, cont) in enumerate(promos):
            x0, x1 = spans[i]
            yy, hh, overlap = lanes[i]
            cy = yy + hh/2
            holiday = peaks[tgt][2]
            full = f"Promosi untuk {holiday}"
            if not cont:
                starts_for_summary.append(sm(s))
                out.append(f'<circle cx="{x0:.1f}" cy="{cy:.1f}" r="{5.5 if overlap else 7.5}" fill="{DOT}" stroke="#FFFFFF" stroke-width="2"/>')

            if overlap:
                size = 14.5
                lw = tw(full, size, 600)
                if x0 + 11 + lw + 6 <= x1:
                    label(x0+11, cy, [full], size)
                else:
                    nxt = [spans[j][0] for j in range(len(spans)) if j != i and spans[j][0] >= x1-.5 and abs(lanes[j][0]-yy)<1]
                    lim = min(nxt)-10 if nxt else GR
                    if x1+9+lw > lim:
                        raise ValueError(f"Overlap label does not fit: {nm} {full}")
                    label(x1+9, cy, [full], size)
                continue

            left = x0 + (7 if cont else 12)
            avail = x1 - left - 6
            size = 14.5
            two = ["Promosi untuk", holiday]
            if tw(full, size, 600) <= avail:
                label(left, cy, [full], size)
                continue
            if max(tw(t, size, 600) for t in two) <= avail:
                label(left, cy, two, size)
                continue

            # Slightly smaller text only when the difference is minor.
            fitted = False
            for smaller in (14, 13.5, 13):
                if max(tw(t, smaller, 600) for t in two) <= avail:
                    label(left, cy, two, smaller)
                    fitted = True
                    break
            if fitted:
                continue

            # Three lines for a long holiday name, if the bar itself is wide enough.
            words = holiday.split()
            candidates = []
            if len(words) > 1:
                for k in range(1, len(words)):
                    candidates.append(["Promosi untuk", " ".join(words[:k]), " ".join(words[k:])])
            if candidates:
                best = min(candidates, key=lambda c: max(tw(t, 12.5, 600) for t in c))
                if max(tw(t, 12.5, 600) for t in best) <= avail:
                    # compact three-line spacing
                    for k, ln in enumerate(best):
                        out.append(T(left, yy + 12.5 + k*13.5, ln, 12.5, "600", INK))
                    continue

            # Place beside the bar without changing the promotion interval.
            lw = max(tw(t, size, 600) for t in two)
            nxt = [spans[j][0] for j in range(len(spans)) if j != i and spans[j][0] >= x1-.5]
            right_lim = min(nxt)-12 if nxt else GR
            prv = [spans[j][1] for j in range(len(spans)) if j != i and spans[j][1] <= x0+.5]
            left_lim = max(prv)+10 if prv else GX
            if x1 + 10 + lw <= right_lim:
                label(x1+10, cy, two, size)
            elif x0 - 14 - lw >= left_lim:
                label(x0-14, cy, two, size, "end")
            else:
                raise ValueError(f"Promotion label does not fit: {nm} {full}")

        # Arrows from promotion windows toward the corresponding holiday.
        for i, (s0, e0, tgt, cont) in enumerate(promos):
            if tgt is None:
                continue
            hs, he, hlab = peaks[tgt]
            hx0 = mx_(hs)
            yy, hh, overlap = lanes[i]
            bottom = yy + hh
            ymid = (py + PROMO_H + qy) / 2
            wrap = hs < s0 and hs < 3.0 and s0 >= 10.0

            if cont:
                continue

            if wrap:
                # Cross-year promotion: dashed arrow returns below the row and enters the next year's holiday from below.
                sx = (mx_(s0) + mx_(e0)) / 2
                tx = (hx0 + mx_(he)) / 2
                low = qy + PEAK_H + 12
                out.append(f'<path d="M{sx:.1f},{bottom:.1f} L{sx:.1f},{low:.1f} L{tx:.1f},{low:.1f} L{tx:.1f},{qy+PEAK_H+4:.1f}" fill="none" stroke="{ARROW}" stroke-width="1.4" stroke-dasharray="5,3"/>')
                out.append(f'<path d="M{tx:.1f},{qy+PEAK_H-1:.1f} l-4.2,6.5 l8.4,0 z" fill="{ARROW}"/>')
                continue

            end_e = e0
            if e0 >= 12.99:
                conts = [ee for _, ee, tt, c in promos if c and tt == tgt]
                if conts:
                    end_e = max(conts)
                    bottom = py + PROMO_H
            x1 = mx_(end_e)
            if hx0 >= x1 - 2:
                xb = hx0 + min(12, (mx_(he)-hx0)/2)
                # If the continuation ends after the holiday starts, handled below.
                d = f"M{x1:.1f},{bottom:.1f} L{x1:.1f},{ymid:.1f} L{xb:.1f},{ymid:.1f} L{xb:.1f},{qy-1:.1f}"
            else:
                xb = hx0 + min(12, (mx_(he)-hx0)/2)
                if xb > x1 - 4:
                    xb = (hx0 + mx_(min(he, end_e))) / 2
                d = f"M{xb:.1f},{bottom:.1f} L{xb:.1f},{qy-1:.1f}"
            out.append(f'<path d="{d}" fill="none" stroke="{ARROW}" stroke-width="1.7"/>')
            out.append(f'<path d="M{xb:.1f},{qy+4.5:.1f} l-4.2,-6.5 l8.4,0 z" fill="{ARROW}"/>')

        ms = sorted(set(starts_for_summary))
        names = [MONTHS[m-1] for m in ms]
        if len(names) == 1:
            summ = names[0]
        else:
            summ = ", ".join(names[:-1]) + " & " + names[-1]
        out.append(T(GR+20, y+49, summ, 15, "700", INK))
        out.append(T(GR+20, y+70, lead + " sebelum libur" if "sebelum" not in lead and "Mitra" not in lead else lead, 13.5, "400", INK2))
        return "\n".join(out), summ

    summaries = []
    y = group_header(y, "PASAR UTAMA")
    for i, r in enumerate(UTAMA):
        s, summ = draw_row(y, *r, stripe=(i % 2 == 1))
        body.append(s); summaries.append((r[0], summ)); y += 124 if r[0] == "Tiongkok" else RH
    y = group_header(y, "PASAR POTENSIAL")
    for i, r in enumerate(POTENSIAL):
        s, summ = draw_row(y, *r, stripe=(i % 2 == 1))
        body.append(s); summaries.append((r[0], summ)); y += 124 if r[0] == "Tiongkok" else RH
    y = group_header(y, "PASAR NUSANTARA")
    for i, r in enumerate(NUSANTARA):
        s, summ = draw_row(y, *r, stripe=(i % 2 == 1))
        body.append(s); summaries.append((r[0], summ)); y += 124 if r[0] == "Tiongkok" else RH
    grid_bot = y

    # grid lines
    grid = []
    for i in range(13):
        x = GX + i * MW
        grid.append(f'<line x1="{x:.1f}" y1="{grid_top}" x2="{x:.1f}" y2="{grid_bot}" stroke="{RULE_LIGHT}" stroke-width="0.9"/>')
    grid.append(f'<line x1="{GR:.1f}" y1="{grid_top}" x2="{GR:.1f}" y2="{grid_bot}" stroke="{RULE}" stroke-width="0.9"/>')
    grid.append(f'<line x1="{GX:.1f}" y1="{grid_top}" x2="{GX:.1f}" y2="{grid_bot}" stroke="{RULE}" stroke-width="0.9"/>')

    # notes
    ny = grid_bot + 26
    notes = [
        "Catatan: Lapis atas (biru) menunjukkan jendela promosi dan musim liburan yang dituju; lingkaran menandai awal promosi. Lapis bawah (kuning) menunjukkan musim liburan, sedangkan batang abu-abu putus-putus menandai Bulan Sepi wisnus.",
        "Panah putus-putus menunjukkan promosi Tiongkok pada November–Desember bagi Imlek tahun berikutnya. Batang biru putus-putus pada Amerika Serikat merupakan lanjutan promosi Desember untuk Musim Panas tahun berikutnya.",
        "Idulfitri mengacu pada 21 Maret 2026 dan 10–11 Maret 2027. Jadwal Pasar Nusantara merupakan opsi untuk 2026–2027. Rusia khusus segmen wisatawan liburan.",
        "Sumber: BPS, Statistik Kunjungan Wisatawan Mancanegara 2025; BPS, Statistik Wisatawan Nusantara 2025; SKB 3 Menteri tentang Hari Libur Nasional dan Cuti Bersama 2026–2027, diolah.",
    ]
    parts_notes = []
    parts_notes.append(f'<line x1="{MX}" y1="{ny-12}" x2="{W-MX}" y2="{ny-12}" stroke="{RULE}" stroke-width="1"/>')
    yy = ny + 6
    for k, line in enumerate(notes):
        weight = "600" if k == 0 else "400"
        # first line begins with Catatan:
        parts_notes.append(T(MX, yy, line, 13, "400", INK2))
        yy += 19
    H = int(yy + 14)

    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">']
    svg.append(f'<rect width="{W}" height="{H}" fill="{WHITE}"/>')
    svg.extend(parts)
    svg.extend(grid)
    svg.extend(body)
    svg.extend(parts_notes)
    svg.append("</svg>")
    content = "\n".join(svg)
    save_and_render(SLUG, content, W, H, scale=2.0)
    import shutil
    for ext in ("png", "svg", "jpg"):
        shutil.copyfile(os.path.join(OUT_DIR, f"{SLUG}.{ext}"), os.path.join(OUT_DIR, f"V-51_alt-a_kalender-dua-lapis_v3.{ext}"))
    for n, s in summaries:
        print(n, "=>", s)

build()
