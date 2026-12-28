# -*- coding: utf-8 -*-
"""Membangun Matriks Ajudikasi Rekomendasi Gabungan (63 butir)."""
import json, csv, copy
from docx import Document
from docx.shared import Pt, Emu, Twips, RGBColor
from docx.enum.section import WD_ORIENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

SRC = "/home/box/agent-data/agents/1d31ac6e-c35b-4bce-a746-a5b742b167d4/attachments/1772e26fb80942861018e314be54fb551395fc58261fa463e6ce7e7f698a2a47.docx"
OUT = "/workspace/ajudikasi-cek/"

# ---------- 1. Baca 57 butir asli ----------
d = Document(SRC)
t = d.tables[1]
orig = []
section = None
for row in t.rows[2:]:
    cells = row.cells
    uniq = []
    for c in cells:
        if c._tc not in uniq:
            uniq.append(c._tc)
    if len(uniq) == 1:
        section = uniq[0].xpath("string(.)").strip()
        continue
    orig.append({
        "orig": cells[0].text.strip(),
        "section": section,
        "rek": cells[1].text.strip(),
        "src": [cells[i].text.strip() == "●" for i in range(2, 6)],
        "nilai": cells[6].text.strip(),
        "status": cells[7].text.strip(),
        "baru": False,
    })
assert len(orig) == 57, len(orig)
by = {r["orig"]: r for r in orig}

# ---------- 2. Penyesuaian pada butir asli ----------
def rep(key, field, old, new):
    r = by[key]
    assert old in r[field], (key, field, old)
    r[field] = r[field].replace(old, new)

rep("R03", "nilai", "dirinci dalam Arsitektur 10 Pilar", "dirinci dalam Arsitektur 10 Pilar.")
rep("R04", "nilai", "dengan tahap final 15 negara ditetapkan pada 26 Desember 2026.",
    "dengan tahap final 15 negara telah ditetapkan sesuai data terbaru.")
rep("R13", "nilai", "diperlukan.  Lama", "diperlukan. Lama")
rep("R13", "nilai", "Segmen premium difokuskan pada paket keluarga premium bagi UEA.",
    "Segmen premium diarahkan pada paket keluarga premium bagi UEA.")
rep("R18", "nilai", "skor kecocokan V-38a", "matriks kecocokan minat dan destinasi")

by["R19"]["rek"] = "Tiga minat khusus Pariwisata Naik Kelas: Wisata Gastronomi, Bahari, dan Kebugaran (Wellness)"
by["R19"]["nilai"] = ("Data minat BPS 2025 mendukung ketiganya. Bahari menjadi minat tertinggi di luar kuliner pada 7 pasar "
    "(Australia, Inggris, Jerman, Belanda, Prancis, AS, Rusia). Kuliner dilakukan 50,71–67,74% wisman sehingga berperan "
    "sebagai minat pendamping umum, sedangkan Wisata Gastronomi diposisikan sebagai segmen minat khusus bernilai tinggi. "
    "Kebugaran menonjol di Singapura (30,48%).")
by["R20"]["rek"] = "Wastra serta Seni dan Desain (Art Tourism)"

by["R37"]["nilai"] += (" Tagar #SafeDestinationatSereneArchipelago dari Paparan Pivot turut dilebur ke dalam informasi "
    "perjalanan tersebut.")
by["R50"]["nilai"] += (" Kerja sama terpadu dan co-branding Mayapada termasuk dalam bentuk kemitraan pemerintah–swasta ini, "
    "dengan lingkup dan indikator kinerja yang masih perlu dirinci.")
by["R53"]["nilai"] += (" Gagasan smart tourism hub dari kajian MarkPlus turut dipertimbangkan pada baris ini dan pada "
    "pusat data pariwisata nasional.")
by["R54"]["nilai"] = by["R54"]["nilai"].replace("antarlembaga .", "antarlembaga.")
by["R54"]["nilai"] += " Smart tourism hub juga bergantung pada ketersediaan data terpadu tersebut."
by["R52"]["nilai"] = by["R52"]["nilai"].replace("pesan .", "pesan.")
by["R55"]["nilai"] = by["R55"]["nilai"].replace("lintas K/L .", "lintas K/L.")
by["R55"]["nilai"] += (" Insentif konektivitas seperti diskon biaya bandara dan pengaturan slot time termasuk dalam "
    "koordinasi kebijakan rute tersebut.")

for k in ["R03", "R52", "R54", "R55"]:
    assert by[k]["nilai"].endswith("."), (k, by[k]["nilai"][-30:])
    assert " ." not in by[k]["nilai"]

# ---------- 3. Enam butir tambahan dari V-64 ----------
def baru(rek, src, nilai, status):
    return {"orig": "V-64", "rek": rek, "src": src, "nilai": nilai, "status": status, "baru": True}

N_DEVISA = baru(
    "Target devisa 2029 US$30,0–34,0 miliar",
    [False, True, False, True],
    "Target ini tidak dipakai sebagai acuan resmi karena lebih rendah daripada target Renstra 2025–2029 sebesar "
    "US$32,0–39,4 miliar. Realisasi dan proyeksi 2026–2029 tetap dicatat karena membuka ruang evaluasi paruh waktu "
    "pada batas target devisa.",
    "Ditolak")
N_KUNJ = baru(
    "Target kunjungan wisman per negara (14 negara; Rusia belum tercantum)",
    [True, True, False, False],
    "Dipakai sebagai acuan awal target per pasar, dengan penyesuaian terhadap tren 2026 serta penambahan target "
    "untuk Rusia agar selaras dengan 15 fokus pasar.",
    "Diterima bersyarat")
N_IND = baru(
    "Indikator kinerja pemasaran Renstra (41 indikator)",
    [True, True, True, False],
    "Kerangka indikator tetap dipakai sebagai acuan kinerja. Namun, 30 dari 41 indikator belum memiliki nilai dasar, "
    "sehingga nilai dasar dan targetnya perlu ditetapkan pada triwulan I 2027.",
    "Diterima bersyarat")
N_PERSONA = baru(
    "Persona wisatawan nyaman kelas mewah untuk pasar Jerman",
    [True, False, False, False],
    "Data aktivitas wisman BPS menunjukkan profil wisatawan Jerman lebih menonjol pada minat bahari, alam, "
    "petualangan, dan ekowisata, bukan segmen mewah perkotaan. Persona per pasar dilebur ke minat berbasis data "
    "aktivitas BPS.",
    "Ditolak")
N_KAWASAN = baru(
    "Fokus 13 kawasan prioritas dan tema unggulannya",
    [True, True, True, True],
    "Sebanyak 13 kawasan prioritas dipertahankan sesuai RPJMN dan Renstra. Arah promosinya disesuaikan dengan tingkat "
    "kesiapan 4A masing-masing destinasi, serta ditambah tema kuliner dan kebugaran sesuai minat pasar.",
    "Diterima bersyarat")
N_MEREK = baru(
    "Pengelolaan terpisah dua merek pariwisata",
    [False, False, True, False],
    "Dua identitas merek yang dikelola terpisah berisiko memecah pesan dan ingatan merek. Seluruh kampanye disatukan "
    "di bawah satu arsitektur merek Wonderful Indonesia.",
    "Ditolak")

SEC = {
    "A": "A. Arah, Kerangka Strategi, dan Target Kinerja",
    "B": "B. Fokus Pasar dan Segmen",
    "C": "C. Produk, Destinasi, dan Minat Khusus",
    "D": "D. Merek dan Kampanye",
    "E": "E. Kanal Promosi dan Distribusi",
    "F": "F. Digital dan Data",
    "G": "G. Kebijakan Pendukung dan Anggaran",
}
def o(n):
    return by[f"R{n:02d}"]

order = []
order += [("A", o(i)) for i in range(1, 6)] + [("A", N_DEVISA), ("A", N_KUNJ), ("A", N_IND), ("A", o(6))]
order += [("B", o(i)) for i in range(7, 19)] + [("B", N_PERSONA)]
order += [("C", N_KAWASAN)] + [("C", o(i)) for i in range(19, 29)]
order += [("D", o(29)), ("D", N_MEREK)] + [("D", o(i)) for i in range(30, 40)]
order += [("E", o(i)) for i in range(40, 53)]
order += [("F", o(i)) for i in range(53, 55)]
order += [("G", o(i)) for i in range(55, 58)]
assert len(order) == 63, len(order)

items = []
for i, (s, r) in enumerate(order, start=1):
    x = dict(r)
    x["no"] = f"R{i:02d}"
    x["bagian"] = SEC[s]
    x["huruf"] = s
    items.append(x)

import sys
sys.path.insert(0, OUT)
import pembaruan_28des2026 as P
P.apply(items)

from collections import Counter
cnt = Counter(x["status"] for x in items)
assert sum(cnt.values()) == 63
new_ids = [x["no"] for x in items if x["baru"]]
print(cnt, new_ids)
json.dump(items, open(OUT + "_items63.json", "w"), ensure_ascii=False, indent=1)

# ---------- 4. Markdown ----------
SRCNAME = ["Menpar Apr 2025", "MarkPlus Sep 2025", "Dentsu 2026", "Pivot Jul 2026"]
def md_escape(s):
    return s.replace("|", "\\|")

def add_table(headers, rows):
    L.append("| " + " | ".join(headers) + " |")
    L.append("|" + "---|" * len(headers))
    for r in rows:
        L.append("| " + " | ".join(md_escape(str(c)) for c in r) + " |")
    L.append("")

L = []
L.append("# " + P.TITLE)
L.append("")
for para in P.intro(items):
    L += [para, ""]
L.append("## Ringkasan Status")
L.append("")
add_table(["Jumlah Rekomendasi", *P.STATUSES], [["63"] + [cnt[s] for s in P.STATUSES]])
add_table(P.SUM_HEADERS, P.section_summary(items))
L.append("## Perbandingan dengan Kemenpar")
L.append("")
L += [P.COMP_NOTE, ""]
add_table(P.COMP_HEADERS, P.comparison(items))
L.append("Keterangan: ● = rekomendasi tercantum dalam dokumen tersebut. Rekomendasi yang sama dari beberapa dokumen digabung dalam satu baris. "
         "Tanda ✚ pada kolom No. menandai butir tambahan dari tabel ajudikasi materi strategi sebelumnya (V-64).")
L.append("")
L.append("## Butir Tambahan")
L.append("")
L.append("| No. Baru | Bagian | Butir | Opsi Status |")
L.append("|---|---|---|---|")
for x in items:
    if x["baru"]:
        L.append(f"| {x['no']} | {x['bagian']} | {x['rek']} | {x['status']} |")
L.append("")
L.append("## Pemetaan Nomor")
L.append("")
L.append("| No. Asli (57 butir) | No. Baru | No. Asli (57 butir) | No. Baru | No. Asli (57 butir) | No. Baru |")
L.append("|---|---|---|---|---|---|")
mp = [(x["orig"], x["no"]) for x in items if not x["baru"]]
third = (len(mp) + 2) // 3
cols = [mp[i*third:(i+1)*third] for i in range(3)]
for i in range(third):
    cells = []
    for c in cols:
        cells += [c[i][0], c[i][1]] if i < len(c) else ["", ""]
    L.append("| " + " | ".join(cells) + " |")
L.append("")
L.append("## Matriks")
L.append("")
cur = None
for x in items:
    if x["bagian"] != cur:
        if cur is not None:
            L.append("")
        cur = x["bagian"]
        L.append(f"### {cur}")
        L.append("")
        L.append("| No. | Rekomendasi | Menpar Apr 2025 | MarkPlus Sep 2025 | Dentsu 2026 | Pivot Jul 2026 | Penilaian dan Alasan | Opsi Status | Rujukan Bab / Subbab |")
        L.append("|---|---|---|---|---|---|---|---|---|")
    mark = " ✚" if x["baru"] else ""
    dots = ["●" if s else "" for s in x["src"]]
    L.append(f"| {x['no']}{mark} | {md_escape(x['rek'])} | " + " | ".join(dots) +
             f" | {md_escape(x['nilai'])} | {x['status']} | {md_escape(x['rujukan'])} |")
L.append("")
L.append("Sumber: Matriks Ajudikasi Rekomendasi (57 butir); tabel ajudikasi materi strategi sebelumnya (V-64); Kementerian Pariwisata, presentasi sintesis (22 Oktober 2026); BPS, Statistik Kunjungan Wisatawan Mancanegara 2025 dan Statistik Pengeluaran Wisatawan Mancanegara 2025; Kementerian Pariwisata, dokumen strategi pemasaran 2025–2026; MarkPlus (2025); Dentsu (2026); Paparan Pivot (Juli 2026), diolah.")
open(OUT + "matriks_ajudikasi_gabungan_63_item.md", "w").write("\n".join(L) + "\n")

# ---------- 5. CSV ----------
with open(OUT + "matriks_ajudikasi_gabungan_63_item.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f)
    w.writerow(["No.", "Bagian", "Rekomendasi", *SRCNAME, "Penilaian dan Alasan", "Opsi Status", P.REF_HEADER,
                "Asal Butir", "No. Asli Lampiran"])
    for x in items:
        w.writerow([x["no"], x["bagian"], x["rek"], *["●" if s else "" for s in x["src"]], x["nilai"], x["status"], x["rujukan"],
                    "Tambahan V-64" if x["baru"] else "Lampiran 57 butir", "" if x["baru"] else x["orig"]])
print("md csv ok")
