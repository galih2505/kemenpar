#!/usr/bin/env python3
from bab3_dasar import *

V36=rd(OUT+"/V-36_matriks-minat-destinasi-wisman.csv")
V37=rd(OUT+"/V-37_matriks-minat-destinasi-wisnus.csv")
V38=rd(OUT+"/V-38_matriks-minat-pasar.csv")
V38C=rd(OUT+"/V-38c_tabel-pencocokan-pasar-nusantara.csv")

BALI="Bali"; DIY="Borobudur–Yogyakarta–Prambanan"; JKT="Greater Jakarta"
KEPRI="Kepulauan Riau"; BABEL="Bangka Belitung"; LOMBOK="Lombok–Gili Tramena"
BROMO="Bromo–Tengger–Semeru"; LBJ="Labuan Bajo"; MANADO="Manado–Likupang"
TOBA="Danau Toba"; RAJA="Raja Ampat"; WAK="Wakatobi"; MOR="Morotai"
PUNCAK="Puncak–Bogor–Bandung"; SUMBAR="Sumatera Barat"; PEG="Pegunungan Jawa Barat–Jawa Tengah"
DESTS=[r["Destinasi"] for r in V38C]
LEVEL={r["destinasi"]:r["kelompok_destinasi"] for r in V36}
LEVEL[PEG]="Destinasi lain di luar 13 destinasi prioritas"

GROUPS=[
 ("Pasar Utama Jawa",["Jawa Barat","Jawa Timur","Jawa Tengah","DKI Jakarta","Banten"]),
 ("Pasar Potensial",["Sumatera Utara","Sulawesi Selatan","Lampung","Sumatera Selatan","Bali","Riau"]),
]
CAT={
 "Perkotaan":"Wisata Perkotaan","Pegunungan":"Wisata Pegunungan",
 "Olahraga dan kesenian":"Wisata Olahraga dan Kesenian","Pedesaan":"Wisata Pedesaan",
 "Kuliner":"Wisata Kuliner","Edukasi":"Wisata Edukasi","Petualangan":"Wisata Petualangan",
 "Bisnis/MICE":"Wisata Bisnis (MICE)","Bahari":"Wisata Bahari","Ekowisata":"Ekowisata",
 "Kesehatan dan kebugaran":"Wisata Kesehatan dan Wellness"}
raw=json.load(open(OUT+"/_data/b3-wisnus-minat.json",encoding="utf-8"))
lookup={(r["provinsi"],r["kategori"]):r for r in raw}

SUPPLY={}
for r in V37:
 k=r["minat"]
 for d in DESTS:
  def has(text):
   if d==PEG:return "kawasan pegunungan di Jawa Barat dan Jawa Tengah" in text
   return d in text
  SUPPLY[d,k]=1.0 if has(r["daya_tarik_utama"]) else 0.5 if has(r["daya_tarik_pendukung"]) else 0.0

DEMAND={}
for _,ps in GROUPS:
 for p in ps:
  DEMAND[p]={}
  for r in V37:
   k=r["minat"]; rec=lookup[p,CAT[k]]
   assert rec["status_sel"]=="cocok_2x",(p,k)
   DEMAND[p][k]=float(rec["nilai_persen"])

# Destinasi Utama: koridor jarak dekat pada AN-B3-31.
# Destinasi Pengembangan: pasangan lain pada AN-B3-31 dan V-38c.
MAIN={
 "Jawa Barat":[JKT,DIY,PUNCAK,PEG],
 "Jawa Timur":[BROMO,DIY,BALI],
 "Jawa Tengah":[DIY,BROMO,PEG],
 "DKI Jakarta":[PUNCAK,PEG,DIY,BALI,JKT],
 "Banten":[PUNCAK,JKT],
 "Sumatera Utara":[TOBA],
 "Sulawesi Selatan":[],
 "Lampung":[],
 "Sumatera Selatan":[],
 "Bali":[BALI],
 "Riau":[SUMBAR,TOBA],
}
DEV={
 "Jawa Barat":[BALI,LOMBOK,LBJ,TOBA,MANADO,KEPRI,BABEL,RAJA,WAK,MOR],
 "Jawa Timur":[LOMBOK,KEPRI,LBJ,MANADO,TOBA,BABEL,RAJA,WAK,MOR],
 "Jawa Tengah":[BALI,LOMBOK,TOBA,KEPRI,BABEL,LBJ,MANADO,RAJA],
 "DKI Jakarta":[LOMBOK,LBJ,TOBA,MANADO,KEPRI,BABEL,RAJA,WAK,MOR],
 "Banten":[BALI,LOMBOK,LBJ,TOBA,MANADO,KEPRI,BABEL,RAJA,WAK,MOR],
 "Sumatera Utara":[],
 "Sulawesi Selatan":[MANADO,RAJA],
 "Lampung":[],
 "Sumatera Selatan":[],
 "Bali":[LBJ],
 "Riau":[],
}

def role(p,d):
 if d in MAIN[p]:return "Utama"
 if d in DEV[p]:return "Pengembangan"
 return "Tidak ditandai"

# Pastikan penanda sesuai dengan pasangan pada V-38c.
for r in V38C:
 d=r["Destinasi"]
 listed=set()
 for field in ["Pasar Utama","Pasar Potensial"]:
  text=r[field].replace("1 transit:","").replace(";",",")
  for token in text.replace(chr(10),",").split(","):
   listed.add(token.strip())
 for _,ps in GROUPS:
  for p in ps:
   assert not (d in MAIN[p] and d in DEV[p])
   assert (role(p,d)!="Tidak ditandai") == (p in listed),(p,d,listed)

SCORE={}
for _,ps in GROUPS:
 for p in ps:
  total=sum(DEMAND[p].values())
  for d in DESTS:
   SCORE[p,d]=100*sum(v*SUPPLY[d,k] for k,v in DEMAND[p].items())/total

f=F("V-38e_matriks-kecocokan-provinsi-destinasi","Kecocokan Minat 11 Provinsi dan Destinasi",1600)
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

L=260; R=1544; cw=(R-L)/len(DESTS)
y=142
colgroups=[
 (0,3,"Siap Jual",PS),
 (3,10,"Berkembang",PB),
 (10,13,"Bertumbuh",PA),
 (13,16,"Alternatif",PR),
]
for a,b,name,col in colgroups:
 f.rect(L+a*cw+1,y,(b-a)*cw-2,32,col)
 f.cell(L+a*cw,y,(b-a)*cw,32,name,14.5,700,INK,"middle",pad=3)
f.rect(56,y,L-56,32,PG)
y+=32
hh=112
f.rect(56,y,R-56,hh,PG)
f.cell(56,y,L-56,hh,"Provinsi Asal",16,700)
headers={
 BALI:"Bali",DIY:"Borobudur–\nYogyakarta–\nPrambanan",JKT:"Greater\nJakarta",KEPRI:"Kepulauan\nRiau",
 BABEL:"Bangka\nBelitung",LOMBOK:"Lombok–\nGili\nTramena",BROMO:"Bromo–\nTengger–\nSemeru",
 LBJ:"Labuan\nBajo",MANADO:"Manado–\nLikupang",TOBA:"Danau\nToba",RAJA:"Raja\nAmpat",
 WAK:"Wakatobi",MOR:"Morotai",PUNCAK:"Puncak–\nBogor–\nBandung",SUMBAR:"Sumatera\nBarat",
 PEG:"Pegunungan\nJawa Barat–\nJawa Tengah"}
for j,d in enumerate(DESTS):
 f.cell(L+j*cw,y,cw,hh,headers[d],14,700,INK,"middle",pad=2)
y+=hh
rows=[]
for g,ps in GROUPS:
 f.rect(56,y,R-56,34,PG)
 f.text(68,y+23,g+f" ({len(ps)} provinsi)",15,700)
 y+=34
 for p in ps:
  rh=48
  f.cell(56,y,L-56,rh,p,16,600)
  for j,d in enumerate(DESTS):
   v=SCORE[p,d]; ro=role(p,d); x=L+j*cw
   f.rect(x+3,y+3,cw-6,rh-6,shade(v))
   if ro=="Utama":
    f.rect(x+3,y+3,cw-6,rh-6,"none","#000000",2.6)
   elif ro=="Pengembangan":
    f.rect(x+3,y+3,cw-6,rh-6,"none","#000000",2.2,'stroke-dasharray="6 4"')
   f.text(x+cw/2,y+rh/2+5.5,n(v,1),15,700 if ro!="Tidak ditandai" else 400,INK,"middle")
   rows.append({"Kelompok Pasar":g,"Provinsi Asal":p,"Destinasi":d,"Kesiapan Destinasi":LEVEL[d],"Skor Kecocokan":f"{v:.4f}","Peran Destinasi":ro})
  y+=rh

f.done(y,"Skor kecocokan 0–100. Alternatif = destinasi di luar 13 destinasi prioritas. Kotak tanpa garis tegas atau putus-putus belum memiliki pasangan pasar dan destinasi yang tercatat.",
 "BPS, Statistik Wisatawan Nusantara 2025; Kementerian Perhubungan, Statistik Angkutan Udara 2025; Renstra Kementerian Pariwisata 2025–2029, diolah.",rows)
finish()

if "--print" in sys.argv:
 for _,ps in GROUPS:
  for p in ps:
   top=sorted(DESTS,key=lambda d:-SCORE[p,d])[:4]
   print(p,[(d,round(SCORE[p,d],1)) for d in top])
 for d in DESTS:
  vals=[SCORE[p,d] for _,ps in GROUPS for p in ps]
  print(d,round(min(vals),1),round(max(vals),1),round(sum(vals)/len(vals),1))
 for ro in ["Utama","Pengembangan","Tidak ditandai"]:
  vals=[SCORE[k] for k in SCORE if role(*k)==ro]
  print(ro,len(vals),round(sum(vals)/len(vals),1))
