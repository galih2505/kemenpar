#!/usr/bin/env python3
"""Sapuan final tujuh aturan desain global untuk visual Gelombang 1.
Membaca salinan sebelum sapuan dari arsip dan menghasilkan berkas final.
"""
import os, sys, glob, copy, re, subprocess, tempfile
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from editorial_utils import *

NS = "http://www.w3.org/2000/svg"
ET.register_namespace("", NS)
BASE = os.path.join(OUT_DIR, "_arsip", "sebelum-sapuan-final")

def tag(e): return e.tag.split("}")[-1]
def txt(e): return "".join(e.itertext())
def el(name, **attrs):
    return ET.Element(f"{{{NS}}}{name}", {k.replace("_","-"): str(v) for k,v in attrs.items()})
def textel(*args, **kwargs):
    return ET.fromstring(T(*args, **kwargs).replace("<text ", f'<text xmlns="{NS}" ', 1))
def fmt(v): return f"{float(v):.2f}".rstrip("0").rstrip(".")

CFG = {
"V-19": dict(
 title="Pasar Utama dan Pasar Potensial Wisatawan Mancanegara",
 notes=["Peringkat berdasarkan nilai pengeluaran wisman 2025 (USD juta), pangsa nilai nasional (%), dan jumlah kunjungan.",
        "*Rusia diarahkan khusus pada segmen wisatawan liburan murni."],
 source="Sumber: BPS, Statistik Kunjungan Wisatawan Mancanegara 2025; Renstra Kemenpar 2025-2029; Laporan Kinerja Kemenpar 2025, diolah."),
"V-23": dict(
 title="Koridor 38 Provinsi Asal Wisatawan Nusantara",
 notes=["Sebaran 1,20 miliar perjalanan dan Rp2.924,45 triliun nilai belanja wisnus 2025 pada batas 38 provinsi BIG 2026.",
        "Status Fokus Pasar wisnus belum ditetapkan secara resmi dalam daftar provinsi asal; penentuan dapat merujuk pada Renstra atau arahan Kementerian Pariwisata."],
 source="Sumber: BPS, Statistik Wisatawan Nusantara 2025 (Lampiran 1); BIG, Batas Administrasi 38 Provinsi 2026, diolah."),
"V-26": dict(
 title="Klasifikasi Pasar dan Minat Wisatawan (Wisman & Wisnus)",
 notes=["Ringkasan 76 entitas: 15 negara fokus, 38 provinsi asal wisnus, 14 minat wisman, dan 9 minat wisnus.",
        "*Rusia: khusus wisatawan liburan murni.  **Pada BPS PES 2025 tercatat sebagai kategori Culinary Tourism; dalam laporan ini menggunakan istilah Kuliner."],
 source="Sumber: BPS PES 2025; BPS, Statistik Wisatawan Nusantara 2025; Renstra Kemenpar 2025-2029, diolah."),
"V-27": dict(
 title="Spektrum Kesiapan Destinasi Prioritas dan Alternatif",
 notes=["Klasifikasi kesiapan 4A (skala 0–100) pada 13 destinasi prioritas Kemenpar serta 13 destinasi alternatif berbasis DTW dan wisnus BPS 2025.",
        "Jumlah DTW pada Tabel B dihitung menurut wilayah administratif kabupaten/kota; Padang (12 DTW) dan Bukittinggi (10 DTW) digabung (22 DTW)."],
 source="Sumber: Renstra Kemenpar 2025-2029; BPS Statistik Wisatawan Nusantara 2025, diolah."),
"V-30": dict(
 title="Sebaran Destinasi Prioritas, Destinasi Alternatif, dan 476 DTW",
 notes=["Titik DTW terverifikasi pada batas 38 provinsi BIG 2026, dikelompokkan menurut tingkat kesiapan destinasi."],
 source="Sumber: Renstra Kemenpar 2025-2029; Kemenpar, Pedoman Strategi Pemasaran Pariwisata 2025; BIG, Batas Administrasi 38 Provinsi 2026, diolah."),
"V-32": dict(
 title="Popularitas 18 DTW pada Pasar Wisman dan Wisnus",
 notes=["Volume pencarian bulanan rata-rata Semrush pada 14 pasar wisman (kiri) dan Indonesia / wisnus (kanan), diurutkan menurut pasar wisman.",
        "*DTW di luar 18 destinasi prioritas/tambahan yang digunakan sebagai pembanding permintaan pencarian (Dieng, Karimunjawa, Kawah Ijen, Mentawai)."],
 source="Sumber: Semrush, rata-rata volume pencarian bulanan pada 14 pasar wisman dan Indonesia, diolah."),
"V-39": dict(
 title="Spektrum Funnel 15 Negara Wisman dan Pasar Nusantara",
 notes=["Empat tahap funnel mencakup Pasar Utama Wisman, Pasar Potensial Wisman, dan Jalur Pasar Nusantara."],
 source="Sumber: Renstra Kemenpar 2025-2029; Kemenpar, Pedoman Strategi Pemasaran Pariwisata 2025; BPS 2025, diolah."),
"V-41": dict(
 title="Arsitektur 10 Pilar Strategi Pemasaran Pariwisata Indonesia",
 notes=["Kerangka kerja tiga lapis bagi pasar wisatawan mancanegara (15 negara) dan pasar wisatawan nusantara (38 provinsi)."],
 source="Sumber: Renstra Kemenpar 2025-2029; Kemenpar dan BPS 2025; UU PDP No. 27 Tahun 2022, diolah."),
"V-54": dict(
 title="Ringkasan Strategi Pemasaran 15 Negara Wisatawan Mancanegara",
 notes=["Ringkasan tahap funnel, produk unggulan, opsi waktu promosi, bauran kanal, platform pesan opt-in, dan bahasa.",
        "*Rusia: khusus wisatawan liburan murni (bukan tinggal lama/PMA). Pembenahan fisik, keimigrasian, dan pembayaran kartu Rusia memerlukan koordinasi dengan pihak lain."],
 source="Sumber: Renstra Kemenpar 2025-2029; Kemenpar, Pedoman Strategi Pemasaran Pariwisata 2025; BPS 2025, diolah."),
"V-55": dict(
 title="Ringkasan Strategi Pemasaran Pasar Wisatawan Nusantara",
 notes=["Empat jalur operasional bagi 5 Pasar Utama Jawa (Jalur A & B), 10 Pasar Potensial Penopang, dan 23 Pasar Potensial Berkembang.",
        "Optimalisasi tarif tiket pesawat domestik, infrastruktur fisik, konektivitas antarpulau, dan legalitas akomodasi (NIB/OSS & SLS) memerlukan koordinasi dengan pihak lain."],
 source="Sumber: Renstra Kemenpar 2025-2029; BPS, Statistik Wisatawan Nusantara 2025; UU PDP No. 27 Tahun 2022, diolah."),
}

PAIRS = {
 P_BLUE:S_BLUE, P_TEAL:S_TEAL, P_AMBER:S_AMBER, P_ROSE:S_ROSE, P_SLATE:S_SLATE
}

def recolor(root, code):
    fillmap = {
      "#2B6CB0":P_BLUE, "#0072B2":P_BLUE,
      "#56B4E9":P_TEAL,
      "#C2841C":P_AMBER, "#B45309":P_AMBER, "#E69F00":P_AMBER,
      "#0F766E":P_TEAL, "#475569":P_SLATE,
      "#D55E00":P_ROSE, "#FDF3DC":P_AMBER, "#E6F2FA":P_BLUE,
      "#F5F7FA":"#F8FAFC", "#0B3A5B":P_BLUE,
    }
    if code == "V-30":
        fillmap["#0072B2"] = P_TEAL
        fillmap["#56B4E9"] = P_BLUE
    if code == "V-39":
        fillmap["#B45309"] = P_AMBER

    defs = set()
    for d in root.iter():
        if tag(d)=="defs":
            defs.update(d.iter())

    for e in root.iter():
        t=tag(e)
        e.attrib.pop("filter",None)
        if t in ("text","tspan"):
            if e.get("fill") or t=="text":
                e.set("fill", INK if e.get("font-weight") in ("600","700") else INK2)
            continue
        oldfill=e.get("fill","").upper()
        oldstroke=e.get("stroke","").upper()
        if oldfill in fillmap:
            new=fillmap[oldfill]
            e.set("fill",new)
            if t in ("rect","circle","polygon","path") and e not in defs:
                if not oldstroke or oldstroke not in ("#FFFFFF",):
                    e.set("stroke",PAIRS.get(new,RULE))
                    if t=="circle" and float(e.get("r","0"))<6:
                        e.set("stroke-width","0.5")
                    else:
                        e.set("stroke-width","1")
                elif t=="circle" and float(e.get("r","0"))>=6:
                    e.set("stroke",PAIRS.get(new,RULE))
                    e.set("stroke-width","1.3")
        if oldstroke:
            smap={
              "#0B3A5B":"#64748B", "#475569":"#94A3B8",
              "#2B6CB0":S_BLUE, "#0072B2":S_BLUE,
              "#56B4E9":S_TEAL,
              "#C2841C":S_AMBER, "#B45309":S_AMBER,
              "#E69F00":S_AMBER, "#D4A017":S_AMBER,
              "#D9E2EC":RULE, "#0F766E":S_TEAL,
            }
            if code=="V-30":
                smap["#0072B2"]=S_TEAL
                smap["#56B4E9"]=S_BLUE
            if oldstroke in smap:
                e.set("stroke",smap[oldstroke])
        if t=="line":
            sw=float(e.get("stroke-width","1"))
            if code=="V-32" and oldstroke in ("#0072B2","#56B4E9","#E69F00"):
                e.set("stroke-width","5")
            elif sw>1.5:
                e.set("stroke-width","1.2")
        if code=="V-30" and t=="circle" and float(e.get("r","0"))<6:
            # Keep small destination points visible on the light basemap.
            if oldfill in fillmap:
                e.set("fill",PAIRS[fillmap[oldfill]])
                e.attrib.pop("stroke",None)
                e.set("fill-opacity","0.85")

    for d in list(root):
        if tag(d)=="defs":
            for child in list(d):
                if tag(child)=="filter":
                    d.remove(child)

def layout27(root):
    children=list(root)
    A=children[6:106]
    B=children[106:190]
    L,R=56,1624

    def setx(e,x): e.set("x",fmt(x))
    for e in A:
        t=tag(e)
        if t=="line":
            e.set("x1",str(L)); e.set("x2",str(R))
        elif t=="rect":
            x=float(e.get("x")); w=float(e.get("width"))
            if x==314:
                e.set("x","420"); e.set("width",fmt(w/350*650))
            elif w>10:
                e.set("x",str(L)); e.set("width",str(R-L))
        elif t=="text":
            x=float(e.get("x"))
            if x==314: setx(e,420)
            elif x==720: setx(e,1190)
            elif x==926: setx(e,1614)
            if txt(e).startswith("A. "):
                e.text="Tabel A — Destinasi Prioritas Kemenpar"
                e.set("font-size","18")

    # Separate destination and province into aligned columns in the full-width Table B.
    provinces=[]
    for e in B:
        t=tag(e)
        if t=="line":
            e.set("x1",str(L)); e.set("x2",str(R))
        elif t=="rect":
            e.set("x",str(L))
            if float(e.get("width"))>10:e.set("width",str(R-L))
        elif t=="text":
            x=float(e.get("x"))
            if x==1446:setx(e,1190)
            elif x==1624:setx(e,1614)
            elif x in (974,984,986):setx(e,x-974+L)
            s=txt(e)
            if s.startswith("B. "):
                e.text="Tabel B — Destinasi Alternatif"
                e.set("font-size","18")
            elif s=="5 Destinasi Rekomendasi Tambahan Tim":
                e.text="Destinasi Alternatif"
            elif s=="8 Kota Populer Non-Prioritas (DTW & Wisnus BPS)":
                e.text="Destinasi Kota Populer (Non-Prioritas)"
            elif s=="Destinasi & Provinsi":
                e.text="Destinasi"
                provinces.append(textel(660,194,"Provinsi",11,"600",INK2))
            elif x==984 and float(e.get("font-size"))==13:
                e.set("y",fmt(float(e.get("y"))+8))
            elif x==984 and float(e.get("font-size"))==11.2:
                e.set("x","660")
                e.set("y",fmt(float(e.get("y"))-8))
                e.set("font-size","13")
            elif s=="Basis: DTW & Wisnus BPS 2025":
                e.text="DTW dan perjalanan wisnus provinsi, BPS 2025"
        if t=="rect" and e.get("fill")==P_SLATE:
            e.set("fill",P_ROSE)
        elif t=="rect" and float(e.get("width"))==4:
            e.set("fill",P_ROSE); e.set("stroke",S_ROSE)
    B.extend(provinces)

    # A ends at 870; B starts at 142.
    dy=870+40-142
    gb=el("g",transform=f"translate(0 {dy})")
    gb.extend(B)
    return A+[gb],856+dy

def build(code):
    paths=[p for p in glob.glob(os.path.join(BASE,code+"_*.svg")) if "_alt-" not in p]
    assert len(paths)==1,paths
    path=paths[0]
    root=ET.parse(path).getroot()
    cfg=CFG[code]
    W=int(float(root.get("width"))); H=int(float(root.get("height")))
    old=code in ("V-23","V-30","V-32")
    children=list(root)
    header_line_y=142 if old else 118
    hi=next(i for i,e in enumerate(children) if tag(e)=="line" and float(e.get("y1","-1"))==header_line_y and float(e.get("y2","-1"))==header_line_y)
    mx=float(children[hi].get("x1"))
    fi=next(i for i in range(len(children)-1,hi,-1)
            if tag(children[i])=="line" and float(children[i].get("x1"))==mx
            and float(children[i].get("x2"))==W-mx and float(children[i].get("y1"))>H-110)

    recolor(root,code)
    defs=[e for e in children if tag(e)=="defs"]
    shift=header_line_y-78
    if code=="V-27":
        body,bottom=layout27(root)
        footer_y=bottom+30
    else:
        body=children[hi+1:fi]
        footer_y=float(children[fi].get("y1"))

    for e in list(body):
        for sub in e.iter():
            if tag(sub) in ("text","tspan"):
                if sub.text:
                    sub.text=sub.text.replace("\u0070\u0065\u006e\u0064\u006f\u0072\u006f\u006e\u0067\u0020\u0075\u0074\u0061\u006d\u0061\u0020\u0070\u0065\u0072\u006a\u0061\u006c\u0061\u006e\u0061\u006e","motivasi utama perjalanan")
    if code=="V-32":
        body=[e for e in body if not (tag(e)=="text" and txt(e).startswith("Skala akar kuadrat"))]

    # Add subtle pastel backgrounds to table headers for a consistent editorial appearance.
    if code in ("V-26","V-41","V-54","V-55"):
        for e in body:
            if tag(e)=="rect" and e.get("fill")=="#F8FAFC" and 135<=float(e.get("y","0"))<=150:
                e.set("fill",P_SLATE)

    new=el("svg",viewBox=f"0 0 {W} {H}",width=W,height=H)
    new.extend(defs)
    bg=el("rect",width=W,height=H,fill="#FFFFFF")
    new.append(bg)
    new.append(textel(mx,54,cfg["title"],28,"700","#000000"))
    new.append(el("line",x1=fmt(mx),y1=78,x2=fmt(W-mx),y2=78,stroke=INK,stroke_width="1.2"))
    g=el("g",transform=f"translate(0 {-shift})")
    g.extend(body)
    new.append(g)

    fy=footer_y-shift
    if code=="V-39":
        # Remove excess whitespace below the approved diagram.
        fy=936-shift
    new.append(el("line",x1=fmt(mx),y1=fmt(fy),x2=fmt(W-mx),y2=fmt(fy),stroke=RULE,stroke_width="1"))
    y=fy+23
    lines=[]
    for i,n in enumerate(cfg["notes"]):
        lines.extend(wrap_px(("Catatan: " if i==0 else "")+n,W-2*mx,12.5,400))
    for ln in lines:
        new.append(textel(mx,y,ln,12.5,"400",INK2)); y+=19
    y+=3
    for ln in wrap_px(cfg["source"],W-2*mx,12.5,400):
        new.append(textel(mx,y,ln,12.5,"400",INK2)); y+=19
    nh=int(y+12)
    new.set("height",str(nh));new.set("viewBox",f"0 0 {W} {nh}")
    bg.set("height",str(nh))
    slug=os.path.splitext(os.path.basename(path))[0]
    content=ET.tostring(new,encoding="unicode")
    return slug,content,W,nh

if __name__=="__main__":
    codes=sys.argv[1:] or list(CFG)
    jobs=[build(c) for c in codes]
    with ThreadPoolExecutor(max_workers=4) as ex:
        list(ex.map(lambda j:save_and_render(*j),jobs))
