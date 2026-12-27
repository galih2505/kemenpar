#!/usr/bin/env python3
from bab3_dasar import *

A_DIR="/workspace/strategi-pemasaran-pariwisata-repo/docs/arsip-analisis/"
V36=rd(OUT+"/V-36_matriks-minat-destinasi-wisman.csv")
V37=rd(OUT+"/V-37_matriks-minat-destinasi-wisnus.csv")
V38=rd(OUT+"/V-38_matriks-minat-pasar.csv")

BALI="Bali"; DIY="Borobudur–Yogyakarta–Prambanan"; JKT="Greater Jakarta"
KEPRI="Kepulauan Riau"; BABEL="Bangka Belitung"; LOMBOK="Lombok–Gili Tramena"
BROMO="Bromo–Tengger–Semeru"; LBJ="Labuan Bajo"; MANADO="Manado–Likupang"
TOBA="Danau Toba"; RAJA="Raja Ampat"; WAK="Wakatobi"; MOR="Morotai"
PUNCAK="Puncak–Bogor–Bandung"; SUMBAR="Sumatera Barat"

GROUPS=[
 ("Manca 1",["Malaysia","Singapura","India"]),
 ("Manca 2",["Australia","Tiongkok","Korea Selatan","Jepang"]),
 ("Manca 3",["Inggris","Jerman","Belanda","Prancis","Amerika Serikat","Arab Saudi","Uni Emirat Arab","Rusia"]),
]
COUNTRIES=[c for _,cs in GROUPS for c in cs]
GROUP={c:g for g,cs in GROUPS for c in cs}

# Utama: kolom "Destinasi utama yang cocok" pada matriks DTW Versi 2.
# Pengembangan: destinasi tambahan pada konsolidasi final 15 negara, serta destinasi
# yang secara eksplisit dicatat sebagai opsi atau lanjutan.
MAIN_D={
 "Malaysia":[KEPRI,JKT,PUNCAK,TOBA,BABEL],
 "Singapura":[KEPRI,BALI,JKT,PUNCAK,LBJ,LOMBOK],
 "India":[BALI,JKT,DIY],
 "Australia":[BALI,LOMBOK,LBJ,RAJA],
 "Tiongkok":[BALI,JKT,KEPRI,MANADO,LBJ],
 "Korea Selatan":[BALI,LOMBOK,LBJ,MANADO,JKT,KEPRI],
 "Jepang":[BALI,JKT,DIY],
 "Inggris":[BALI,LOMBOK,LBJ,RAJA],
 "Jerman":[BALI,LOMBOK,LBJ,RAJA,MANADO,BABEL,TOBA],
 "Belanda":[DIY,BALI,LOMBOK],
 "Prancis":[BALI,LOMBOK,LBJ,RAJA,DIY],
 "Amerika Serikat":[BALI,LBJ,LOMBOK,DIY,RAJA],
 "Arab Saudi":[JKT,PUNCAK,BALI,DIY],
 "Uni Emirat Arab":[BALI],
 "Rusia":[BALI],
}
DEV_D={
 "Malaysia":[BALI,DIY],
 "Singapura":[DIY],
 "India":[PUNCAK,LBJ],
 "Australia":[],
 "Tiongkok":[PUNCAK,BROMO],
 "Korea Selatan":[DIY],
 "Jepang":[LBJ,MANADO],
 "Inggris":[DIY],
 "Jerman":[DIY],
 "Belanda":[TOBA,BROMO,RAJA,LBJ,JKT,PUNCAK],
 "Prancis":[BROMO],
 "Amerika Serikat":[],
 "Arab Saudi":[LOMBOK],
 "Uni Emirat Arab":[LOMBOK,LBJ,JKT,PUNCAK],
 "Rusia":[LOMBOK],
}
# Destinasi di luar 15 kolom matriks V-36.
EXTRA_MAIN={"Malaysia":["Medan"],"Jerman":["Tana Toraja"]}
EXTRA_DEV={
 "Australia":["Mentawai","Sumba"],
 "Inggris":["Sumatera","Kalimantan"],
 "Belanda":["Sumatera"],
 "Prancis":["Tana Toraja"],
 "Amerika Serikat":["Sumba"],
}

DESTS=list(dict.fromkeys(r["destinasi"] for r in V36))
LEVEL={r["destinasi"]:r["kelompok_destinasi"] for r in V36}
SUPPLY={(r["destinasi"],r["minat"]):float(r["skor"]) for r in V36}
DEMAND={c:{} for c in COUNTRIES}
for r in V38:
 if r["pasar"] in DEMAND:
  DEMAND[r["pasar"]][r["minat"].replace(" (pendamping)","")]=float(r["persentase_2025"])

SCORE={}
for c in COUNTRIES:
 total=sum(DEMAND[c].values())
 for d in DESTS:
  SCORE[c,d]=100*sum(p*SUPPLY[d,k] for k,p in DEMAND[c].items())/total

def role(c,d):
 if d in MAIN_D[c]:return "Utama"
 if d in DEV_D[c]:return "Pengembangan"
 return "Tidak ditandai"

for c in COUNTRIES:
 assert not set(MAIN_D[c]) & set(DEV_D[c]),c
 assert len(DEMAND[c])==7,c

def label(c):
 return c+" (liburan murni)" if c=="Rusia" else c

SRC_W="BPS, Statistik Pengeluaran Wisatawan Mancanegara 2025; Renstra Kementerian Pariwisata 2025–2029; Semrush, diolah."

# ---------- V-38a ----------
f=F("V-38a_matriks-kecocokan-negara-destinasi","Kecocokan Minat 15 Negara dan Destinasi",1600)
cuts=[30,45,60,75]
colors=["#F1F5F9",PB,"#BBD7F0","#9CC4E6",BLUE]
def shade(v):
 for cut,col in zip(cuts,colors):
  if v<cut:return col
 return colors[-1]

f.legend([("< 30",colors[0]),("30–< 45",colors[1]),("45–< 60",colors[2]),("60–< 75",colors[3]),("≥ 75",colors[4])],x=56,y=116,size=15)
lx=850
f.rect(lx,103,30,20,"#FFFFFF",INK,2.6);f.text(lx+40,119,"Destinasi Utama",15,500)
lx=1040
f.rect(lx,103,30,20,"#FFFFFF",INK,2.2,'stroke-dasharray="6 4"');f.text(lx+40,119,"Destinasi Pengembangan",15,500)

L=300; R=1544; cw=(R-L)/len(DESTS)
y=142
# Kelompok kolom destinasi
colgroups=[
 (0,3,"Siap Jual",PS),
 (3,10,"Berkembang",PB),
 (10,13,"Bertumbuh",PA),
 (13,15,"Alternatif",PR),
]
for a,b,name,col in colgroups:
 f.rect(L+a*cw+1,y,(b-a)*cw-2,32,col)
 f.cell(L+a*cw,y,(b-a)*cw,32,name,14.5,700,INK,"middle",pad=3)
f.rect(56,y,L-56,32,PG)
y+=32
hh=112
f.rect(56,y,R-56,hh,PG)
f.cell(56,y,L-56,hh,"Negara",16,700)
headers={
 BALI:"Bali",DIY:"Borobudur–\nYogyakarta–\nPrambanan",JKT:"Greater\nJakarta",KEPRI:"Kepulauan\nRiau",
 BABEL:"Bangka\nBelitung",LOMBOK:"Lombok–\nGili\nTramena",BROMO:"Bromo–\nTengger–\nSemeru",
 LBJ:"Labuan\nBajo",MANADO:"Manado–\nLikupang",TOBA:"Danau\nToba",RAJA:"Raja\nAmpat",
 WAK:"Wakatobi",MOR:"Morotai",PUNCAK:"Puncak–\nBogor–\nBandung",SUMBAR:"Sumatera\nBarat"}
for j,d in enumerate(DESTS):
 f.cell(L+j*cw,y,cw,hh,headers[d],14,700,INK,"middle",pad=2)
y+=hh
rows=[]
for g,cs in GROUPS:
 f.rect(56,y,R-56,34,PG)
 f.text(68,y+23,g+f" ({len(cs)} negara)",15,700)
 y+=34
 for c in cs:
  rh=46
  f.cell(56,y,L-56,rh,label(c),16,600)
  for j,d in enumerate(DESTS):
   v=SCORE[c,d]; ro=role(c,d); x=L+j*cw
   f.rect(x+3,y+3,cw-6,rh-6,shade(v))
   if ro=="Utama":
    f.rect(x+3,y+3,cw-6,rh-6,"none","#000000",2.6)
   elif ro=="Pengembangan":
    f.rect(x+3,y+3,cw-6,rh-6,"none","#000000",2.2,'stroke-dasharray="6 4"')
   f.text(x+cw/2,y+rh/2+5.5,n(v,1),15,700 if ro!="Tidak ditandai" else 400,INK,"middle")
   rows.append({"Wilayah Kerja":g,"Negara":label(c),"Destinasi":d,"Kesiapan Destinasi":LEVEL[d],"Skor Kecocokan":f"{v:.4f}","Peran Destinasi":ro})
  y+=rh

f.done(y,"Skor kecocokan 0–100. Rusia mencakup wisatawan liburan murni. Alternatif = destinasi di luar 13 destinasi prioritas.",
 "BPS, Statistik Pengeluaran Wisatawan Mancanegara 2025; Renstra Kementerian Pariwisata 2025–2029; ulasan Tripadvisor; data pengelola kawasan; IMTI, diolah.",rows)

# ---------- V-38b ----------
DTW_B={
 "Malaysia":"Belitung; Danau Toba; Monas, Kota Tua, TMII\nPengembangan: Ubud, Nusa Penida, Borobudur",
 "Singapura":"Ubud; Nusa Penida; Canggu; Uluwatu; Pulau Komodo; Kepulauan Gili\nPengembangan: Borobudur",
 "India":"Ubud; Nusa Penida; Borobudur; Prambanan\nPengembangan: Pulau Komodo",
 "Australia":"Uluwatu; Ubud; Seminyak; Kepulauan Gili; Pulau Komodo; Raja Ampat\nPengembangan: Mentawai",
 "Tiongkok":"Ubud; Pulau Komodo; Bunaken\nPengembangan: Gunung Bromo",
 "Korea Selatan":"Ubud; Canggu; Nusa Penida; Uluwatu; Pulau Komodo; Kepulauan Gili\nPengembangan: Borobudur",
 "Jepang":"Canggu; Borobudur; Ubud; Prambanan\nPengembangan: Pulau Komodo; Bunaken",
 "Inggris":"Ubud; Nusa Penida; Kepulauan Gili; Pulau Komodo; Raja Ampat\nPengembangan: Borobudur",
 "Jerman":"Ubud; Nusa Penida; Kepulauan Gili; Pulau Komodo; Raja Ampat; Tana Toraja\nPengembangan: Borobudur",
 "Belanda":"Borobudur; Prambanan; Ubud; Nusa Penida; Kepulauan Gili\nPengembangan: Pulau Komodo; Danau Toba; Raja Ampat",
 "Prancis":"Ubud; Nusa Penida; Uluwatu; Kepulauan Gili; Pulau Komodo; Raja Ampat; Borobudur\nPengembangan: Gunung Bromo; Tana Toraja",
 "Amerika Serikat":"Ubud; Pulau Komodo; Nusa Penida; Borobudur; Raja Ampat; Kepulauan Gili",
 "Arab Saudi":"Ubud; Seminyak; Canggu; Borobudur\nPengembangan: Kepulauan Gili",
 "Uni Emirat Arab":"Ubud; Uluwatu; Nusa Penida\nPengembangan: Kepulauan Gili; Pulau Komodo",
 "Rusia":"Nusa Penida; Ubud; Canggu; Uluwatu\nPengembangan: Kepulauan Gili",
}

def interests(c):
 top=sorted(((k,v) for k,v in DEMAND[c].items() if k!="Kuliner"),key=lambda x:-x[1])[:3]
 return "\n".join([", ".join(f"{k} ({n(v,2)}%)" for k,v in top),"Kuliner pendamping ("+n(DEMAND[c]["Kuliner"],2)+"%)"])

def render_table(f,y,widths,heads,rows,groups=None,size=16):
 groups=groups or {}
 x0=56; xs=[x0]
 for w in widths:xs.append(xs[-1]+w)
 f.rect(x0,y,sum(widths),54,PG)
 for j,h in enumerate(heads):f.cell(xs[j],y,widths[j],54,h,size,700)
 y+=54
 for i,row in enumerate(rows):
  if i in groups:
   name,col=groups[i]
   f.rect(x0,y,sum(widths),36,col)
   f.cell(x0,y,sum(widths),36,name,size,700)
   y+=36
  wrapped=[]
  for j,cval in enumerate(row):
   lines=[]
   for para in str(cval).split("\n"):
    weight=600 if j==0 else 400
    for line in E.wrap_px(para,widths[j]-24,size,weight):
     lines.append((line,weight))
   wrapped.append(lines)
  step=size*1.32
  h=max(50,max(len(w) for w in wrapped)*step+22)
  for j,lines in enumerate(wrapped):
   first=y+h/2-(len(lines)-1)*step/2+size*.32
   for k,(line,weight) in enumerate(lines):
    f.text(xs[j]+12,first+k*step,line,size,weight,INK)
  y+=h
  f.line(x0,y,xs[-1],y,LIGHT,1)
 return y

b_rows=[]; b_csv=[]
for c in COUNTRIES:
 main=MAIN_D[c]+EXTRA_MAIN.get(c,[])
 dev=DEV_D[c]+EXTRA_DEV.get(c,[])
 dest="Utama: "+", ".join(main)
 if dev:dest+="\nPengembangan: "+", ".join(dev)
 b_rows.append([label(c),interests(c),dest,DTW_B[c]])
 b_csv.append({"Wilayah Kerja":GROUP[c],"Pasar Negara":label(c),"Minat Wisatawan":interests(c).replace("\n","; "),"Destinasi Utama":", ".join(main),"Destinasi Pengembangan":", ".join(dev),"DTW Unggulan":DTW_B[c].replace("\n","; ")})

f=F("V-38b_tabel-pencocokan-pasar-negara","Pencocokan Produk dan Pasar Negara",1600)
gb={0:("Manca 1",PB),3:("Manca 2",PS),7:("Manca 3",PA)}
y=render_table(f,106,[220,350,470,448],["Pasar Negara","Minat Wisatawan","Destinasi","DTW Unggulan"],b_rows,gb,size=16)
note_b="DTW = daya tarik wisata. Minat utama ditampilkan untuk tiga minat tertinggi di luar kuliner; responden dapat memilih lebih dari satu kegiatan. Rusia mencakup wisatawan liburan murni. DTW Tiongkok mengacu pada gabungan pasar mancanegara karena data pencarian Tiongkok daratan belum tersedia."
f.done(y,note_b,SRC_W,b_csv,md=(["Pasar Negara","Minat Wisatawan","Destinasi","DTW Unggulan"],b_rows))

# ---------- V-38c ----------
PEG="Pegunungan Jawa Barat–Jawa Tengah"
ALL5="Jawa Barat, Jawa Timur, Jawa Tengah, DKI Jakarta, Banten"
JAK3="Jawa Barat, DKI Jakarta, Banten"

dom=[
 (BALI,ALL5,"Bali","Ubud; Canggu; Uluwatu"),
 (DIY,"Jawa Barat, Jawa Timur, Jawa Tengah, DKI Jakarta","DI Yogyakarta","Borobudur; Prambanan"),
 (JKT,"Jawa Barat, Banten, DKI Jakarta","","Monas; Kota Tua; TMII"),
 (KEPRI,ALL5,"Kepulauan Riau","Batam; Bintan"),
 (BABEL,JAK3+", Jawa Tengah\n1 transit: Jawa Timur","","Belitung"),
 (LOMBOK,ALL5,"Nusa Tenggara Barat, Nusa Tenggara Timur","Mandalika; Rinjani"),
 (BROMO,"Jawa Timur, Jawa Tengah","","Gunung Bromo"),
 (LBJ,JAK3+", Jawa Timur\n1 transit: Jawa Tengah","Nusa Tenggara Barat, Nusa Tenggara Timur; Bali","Pulau Komodo"),
 (MANADO,JAK3+", Jawa Timur\n1 transit: Jawa Tengah","Sulawesi Selatan; provinsi lain di Sulawesi","Taman Nasional Bunaken"),
 (TOBA,ALL5,"Sumatera Utara, Riau, Sumatera Barat, Kalimantan Selatan, Aceh","Danau Toba"),
 (RAJA,JAK3+"\n1 transit: Jawa Timur, Jawa Tengah","Sulawesi Selatan; Papua, Papua Barat","Raja Ampat"),
 (WAK,"1 transit: "+JAK3+", Jawa Timur","Sulawesi","Taman Nasional Wakatobi"),
 (MOR,"1 transit: "+JAK3+", Jawa Timur","Maluku Utara","Museum Perang Dunia II Morotai"),
 (PUNCAK,"DKI Jakarta, Jawa Barat, Banten","","Belum tersedia data DTW"),
 (SUMBAR,"","Sumatera Barat, Riau, Kalimantan Selatan, Aceh","Bukittinggi; dataran tinggi Sumatera Barat"),
 (PEG,"Jawa Barat, Jawa Tengah, DKI Jakarta","DI Yogyakarta","Dieng"),
]

def domestic_interests(d):
 main=[]; support=[]
 for r in V37:
  k=r["minat"]
  def has(s):
   if d==PEG:return "kawasan pegunungan di Jawa Barat dan Jawa Tengah" in s
   return d in s
  if has(r["daya_tarik_utama"]):main.append(k)
  elif has(r["daya_tarik_pendukung"]):support.append(k)
 def rename(k):
  if k=="Kuliner":return "Kuliner (pendamping)"
  if k=="Edukasi":return "Edukasi (bawaan)"
  if k=="Olahraga dan kesenian":return "Olahraga dan Kesenian"
  return k
 return [rename(k) for k in main],[rename(k) for k in support]

c_rows=[];c_csv=[]
for d,utama,pot,dtw in dom:
 mi,su=domestic_interests(d)
 interest=", ".join(mi)
 # Tampilkan minat utama; minat pendukung dicatat lengkap pada CSV.
 market=[]
 if utama:market.append("Utama: "+utama)
 if pot:market.append("Potensial: "+pot)
 market="\n".join(market)
 c_rows.append([d,interest,market,dtw])
 c_csv.append({"Destinasi":d,"Kategori Destinasi":"Prioritas" if d in DESTS[:13] else "Alternatif",
  "Minat Utama":", ".join(mi),"Minat Pendukung":", ".join(su),
  "Pasar Utama":utama,"Pasar Potensial":pot,"DTW Unggulan":dtw})

f=F("V-38c_tabel-pencocokan-pasar-nusantara","Pencocokan Produk dan Pasar Nusantara",1600)
gc={0:("Destinasi Prioritas",PS),13:("Destinasi Alternatif",PR)}
y=render_table(f,106,[290,390,500,308],["Destinasi","Minat Wisatawan","Pasar Provinsi","DTW Unggulan"],c_rows,gc,size=16)
note_c="Kolom Minat Wisatawan memuat minat dengan daya tarik utama di setiap destinasi. Utama dan Potensial pada kolom Pasar Provinsi menunjukkan kelompok pasar asal. DTW = daya tarik wisata; MICE = pertemuan, perjalanan insentif, konferensi, dan pameran."
f.done(y,note_c,"BPS, Statistik Wisatawan Nusantara 2025; Kementerian Perhubungan, Statistik Angkutan Udara 2025; Renstra Kementerian Pariwisata 2025–2029; Semrush, diolah.",c_csv,
 md=(["Destinasi","Minat Wisatawan","Pasar Provinsi","DTW Unggulan"],c_rows))

# ---------- V-38d ----------
d_rows=[
 ["Inspirasi","Digital dan media sosial; video promosi terukur; konten untuk pencarian berbasis kecerdasan buatan; media luar ruang sangat selektif dengan kode QR",
  "Tiongkok, Korea Selatan, Inggris, Belanda, Amerika Serikat, Rusia (liburan murni); Jerman dan Prancis (non-petualang)",
  "5 Pasar Utama Jawa menuju luar Jawa; 23 Pasar Potensial berkembang"],
 ["Pertimbangan","Konten narasi tematik; panduan rute; situs resmi Kementerian Pariwisata; panduan agen perjalanan daring; buletin surel",
  "Tiongkok, Korea Selatan, Inggris, Belanda, Amerika Serikat, Rusia (liburan murni), Jepang, Arab Saudi, Uni Emirat Arab, Jerman, Prancis",
  "5 Pasar Utama Jawa; 10 Pasar Potensial penopang; 23 Pasar Potensial berkembang"],
 ["Konversi","Agen perjalanan daring; iklan digital bertarget; promosi bersama maskapai; pesan langsung dengan persetujuan penerima; misi penjualan dan bursa pariwisata",
  "Malaysia, Singapura, Australia, India, Jepang, Arab Saudi, Uni Emirat Arab; Jerman dan Prancis (petualang)",
  "5 Pasar Utama Jawa; 10 Pasar Potensial penopang; kantong berdaya beli sangat tinggi"],
 ["Advokasi","Kunjungan pengenalan agen perjalanan; perjalanan media; konten kreator; ulasan wisatawan; penyebaran konten digital",
  "Malaysia, Singapura, Australia, India",
  "DI Yogyakarta; Bali"],
]
f=F("V-38d_tabel-fokus-kanal-aktivitas","Fokus Kanal per Aktivitas Pemasaran",1600)
hd=["Aktivitas","Fokus Kanal","Pasar Negara","Pasar Nusantara"]
y=render_table(f,106,[170,480,458,380],hd,d_rows,size=17)
note_d="Satu pasar dapat berada pada dua tahap. Kunjungan pengenalan agen perjalanan juga dapat dipertimbangkan sebelum tahap Konversi pada pasar lain. Seluruh kanal dapat dihubungkan dengan tautan pelacakan."
f.done(y,note_d,"Kementerian Pariwisata, Pedoman Strategi Pemasaran Pariwisata 2025; BPS, Statistik Kunjungan Wisatawan Mancanegara 2025; BPS, Statistik Wisatawan Nusantara 2025, diolah.",
 [dict(zip(hd,r)) for r in d_rows],md=(hd,d_rows))

finish()
