#!/usr/bin/env python3
import sys
sys.path.insert(0,"/workspace/aset-visual-v2/gelombang-2/_scripts")
from bab3_dasar import *
BLACK="#000000"

S1="V-21a_rekonsiliasi-fokus-pasar-15-7-15"
S2="V-47a_model-kampanye-nasional"
SRC1="Kementerian Pariwisata (Renstra 2025–2029; Strategi Pivot Juli 2026; Sintesis Oktober 2026), diolah."
SRC2="Kementerian Pariwisata (Pedoman Penyusunan Strategi Pemasaran Pariwisata 2025; Sintesis Oktober 2026), diolah."

def T(f,x,y,s,size=18,weight=400,fill=INK,anchor="start",maxw=None):
 if maxw is not None and E.tw(str(s),size,weight)>maxw+.5:
  raise ValueError(f"Terlalu lebar: {s!r}: {E.tw(str(s),size,weight):.1f} > {maxw:.1f}")
 f.text(x,y,s,size,weight,fill,anchor)

def box(f,x,y,w,h,fill,stroke="none",dash=None):
 extra='rx="4"'
 if dash: extra+=f' stroke-dasharray="{dash}"'
 f.rect(x,y,w,h,fill,stroke,1.3 if stroke!="none" else 1,extra)

def harrow(f,x1,x2,y):
 f.line(x1,y,x2-7,y,INK2,1.8)
 f.arrow(x1,y,x2,y,INK2,10)

def varrow(f,x,y1,y2):
 f.line(x,y1,x,y2-7,INK2,1.8)
 f.arrow(x,y1,x,y2,INK2,10)

asia=["Malaysia","Singapura","Australia","Tiongkok","India","Jepang","Korea Selatan"]
jauh=["Inggris","Jerman","Belanda","Prancis","Amerika Serikat","Arab Saudi","Uni Emirat Arab","Rusia"]
utama=[c for c in ORDER if c in MAIN]
potensial=[c for c in ORDER if c not in MAIN]
alt=["Italia","Spanyol","Kanada","Swiss","Filipina","Taiwan","Hong Kong"]

# ================= V-21a =================
a=F(S1,"Rekonsiliasi Fokus Pasar 15 → 7 → 15")
gap=58
cw=(1488-2*gap)/3
xs=[56+i*(cw+gap) for i in range(3)]

def mark(f,x,y,c):
 if c in MAIN:f.circle(x,y-6,5.5,BLUE,"#2B5F8A",1.3)
 else:f.square(x,y-6,5,PA,"#8A6728",1.3)

a.circle(63,116,5.5,BLUE,"#2B5F8A",1.3)
T(a,77,122,"Pasar Utama (7)",18)
a.square(255,116,5,PA,"#8A6728",1.3)
T(a,269,122,"Pasar Potensial (8)",18)

phases=[
 ("2025","15 Pasar","Renstra 2025–2029",PB,BLUE),
 ("2026","7 Pasar","Strategi Pivot Juli 2026",PA,AMBER),
 ("2027","15 Pasar","Pemulihan Bertahap",PS,SAGE),
]
for i,(yr,num,name,fill,stroke) in enumerate(phases):
 x=xs[i]
 box(a,x,145,cw,112,fill,stroke)
 T(a,x+22,190,yr,30,700,BLACK)
 T(a,x+cw-22,190,num,30,700,BLACK,"end")
 T(a,x+22,232,name,21,500,INK)
 if i<2:harrow(a,x+cw+10,xs[i+1]-10,201)

def countries(f,x,y,items,w):
 half=(w-44)/2
 per=math.ceil(len(items)/2)
 for j,c in enumerate(items):
  col=0 if j<per else 1
  row=j if j<per else j-per
  cx=x+22+col*half
  cy=y+row*35
  mark(f,cx+5,cy,c)
  label=c
  if c=="Rusia":label="Rusia*"
  if c=="Tiongkok":label="Tiongkok (R11)"
  T(f,cx+20,cy,label,18,400,INK,maxw=half-24)

top=273
th=278
bot=567
bh=313
upper=[
 ("Asia Pasifik (7)","Jarak dekat–menengah",PB,BLUE),
 ("Asia Pasifik (7)","Prioritas Sementara",PB,BLUE),
 ("Asia Pasifik (7)","Promosi Berlanjut",PB,BLUE),
]
lower=[
 ("Jarak Jauh (8)","Pasar Sasaran",PA,AMBER),
 ("Jarak Jauh (8)","Pemantauan Aktif",PG,SLATE),
 ("Jarak Jauh (8)","Pembukaan Bertahap",PS,SAGE),
]
for i in range(3):
 x=xs[i]
 for (name,status,fill,stroke),y,h,items in [
   (upper[i],top,th,asia),(lower[i],bot,bh,jauh)]:
  box(a,x,y,cw,h,fill,stroke,"7 5" if (i==1 and y==bot) else None)
  T(a,x+22,y+37,name,22,700,BLACK)
  T(a,x+cw-22,y+36,status,17,500,INK2,"end")
  T(a,x+22,y+37,"",1) if False else None
  a.line(x+22,y+53,x+cw-22,y+53,"#FFFFFF",1.5)
  countries(a,x,y+88,items,cw)
  if i<2:
   harrow(a,x+cw+10,xs[i+1]-10,y+h/2)

# Rincian bawah tiap kelompok
a.line(xs[0]+22,top+222,xs[0]+cw-22,top+222,"#FFFFFF",1.5)
T(a,xs[0]+22,top+253,"Fokus strategis Renstra",18,400,INK2,maxw=cw-44)
a.line(xs[1]+22,top+222,xs[1]+cw-22,top+222,"#FFFFFF",1.5)
T(a,xs[1]+22,top+253,"Rute langsung; hub Asia (R13)",18,400,INK2,maxw=cw-44)
a.line(xs[2]+22,top+222,xs[2]+cw-22,top+222,"#FFFFFF",1.5)
T(a,xs[2]+22,top+253,"Fokus strategis 15 pasar",18,400,INK2,maxw=cw-44)

for i in range(3):
 a.line(xs[i]+22,bot+222,xs[i]+cw-22,bot+222,"#FFFFFF",1.5)
lower_notes=[
 ["*Rusia: wisata murni"],
 ["Dorman aktif","*Rusia: wisata murni"],
 ["Pembukaan sesuai konektivitas","*Rusia: wisata murni"],
]
for i,ns in enumerate(lower_notes):
 for j,s in enumerate(ns):
  T(a,xs[i]+22,bot+253+j*30,s,18,400,INK2,maxw=cw-44)

# Kondisi tiap fase
cy=896
ch=190
conds=[
 ("Klasifikasi Pasar",["7 Pasar Utama","8 Pasar Potensial","Tiongkok: Pasar Utama (R11)"]),
 ("Kondisi Krisis",["Gangguan rute Timur Tengah","Jarak dekat–menengah","Prioritas taktikal sementara (R13, R14)"]),
 ("Pemicu Pemulihan",["Konektivitas; evaluasi triwulanan (R13, R14)","Hub Asia (R62)","Multidestinasi 10–14 malam (R62)"]),
]
for i,(name,ls) in enumerate(conds):
 x=xs[i]
 box(a,x,cy,cw,ch,"#FFFFFF",RULE)
 T(a,x+22,cy+37,name,21,700,BLACK)
 for j,s in enumerate(ls):
  T(a,x+22,cy+78+j*34,s,18,400,INK,maxw=cw-44)

# Pasar alternatif terpisah
ay=1110
box(a,56,ay,1488,146,"#FFFFFF","#64748B","8 6")
T(a,78,ay+39,"Pasar Alternatif",22,700,BLACK)
T(a,1522,ay+38,"Ditunda (R12)",20,600,INK,"end")
T(a,78,ay+80,"Italia   ·   Spanyol   ·   Kanada   ·   Swiss   ·   Filipina   ·   Taiwan   ·   Hong Kong   ·   dan lainnya",19,400,INK,maxw=1444)
T(a,78,ay+119,"Daftar Pantauan",18,600,INK2)
T(a,250,ay+119,"Tanpa anggaran promosi aktif",18,400,INK2)

rows1=[]
for c in asia+jauh:
 rows1.append({
  "Kelompok":"Pasar Sasaran","Pasar":c,
  "Klasifikasi":"Pasar Utama" if c in MAIN else "Pasar Potensial",
  "Wilayah":"Asia Pasifik" if c in asia else "Jarak Jauh",
  "Fase 1 - 2025":"Pasar sasaran Renstra 2025–2029",
  "Fase 2 - 2026":"Prioritas sementara" if c in asia else "Pemantauan aktif (dorman aktif)",
  "Fase 3 - 2027":"Promosi berlanjut" if c in asia else "Pembukaan bertahap",
  "Keterangan":("Khusus wisata murni" if c=="Rusia" else "Tetap Pasar Utama" if c=="Tiongkok" else
                "Rute langsung atau hub Asia stabil; respons terhadap gangguan rute Timur Tengah" if c in asia else
                "Pemicu konektivitas; evaluasi triwulanan; hub Asia; multidestinasi 10–14 malam"),
  "Rujukan":"R11; R13; R14" if c=="Tiongkok" else "R13; R14" if c in asia else "R13; R14; R62"
 })
for c in alt:
 rows1.append({"Kelompok":"Pasar Alternatif","Pasar":c,"Klasifikasi":"Daftar Pantauan","Wilayah":"",
  "Fase 1 - 2025":"Di luar 15 pasar sasaran","Fase 2 - 2026":"Ditunda","Fase 3 - 2027":"Ditunda",
  "Keterangan":"Tanpa anggaran promosi aktif","Rujukan":"R12"})
a.done(ay+146,None,SRC1,rows1)

# ================= V-47a =================
b=F(S2,"Model Kampanye Nasional")
L=56
X=282
R=1544
W=R-X

def layer(y,h,n,lines,fill):
 box(b,L,y,206,h,fill)
 T(b,L+20,y+38,str(n),18,700,INK2)
 for j,s in enumerate(lines):
  T(b,L+20,y+h/2+(j-(len(lines)-1)/2)*29+12,s,22,700,BLACK,maxw=170)

# Lapisan 1
y1=108; h1=166
layer(y1,h1,1,["Merek Induk"],PB)
bw=(W-20)/2
brands=[
 ("Wonderful Indonesia","Wisman","15 negara"),
 ("Di Indonesia Aja","Wisnus","38 provinsi"),
]
for i,(brand,aud,scope) in enumerate(brands):
 x=X+i*(bw+20)
 box(b,x,y1,bw,116,PB,BLUE)
 T(b,x+22,y1+48,brand,28,700,BLACK)
 T(b,x+22,y1+88,aud,19,600,INK)
 T(b,x+bw-22,y1+88,scope,19,400,INK,"end")
T(b,X,y1+153,"Tanpa slogan atau tagar terpisah",18,400,INK2)
T(b,R,y1+153,"R09, R36, R43",17,400,INK2,"end")

# Lapisan 2
y2=312; h2=330
layer(y2,h2,2,["Pesan","Tematik"],PS)
sw=390
mw=W-sw-24
sx=X+mw+24
box(b,X,y2,mw,h2,PS,SAGE)
box(b,sx,y2,sw,h2,PR,ROSE)
T(b,X+22,y2+37,"Minat Wisatawan",22,700,BLACK)

# Empat minat utama per pasar
inner=mw-44
half=(inner-14)/2
for i,(aud,items) in enumerate([
 ("4 Minat Utama — Wisman",["Perkotaan","Bahari","Budaya Berwujud","Petualangan"]),
 ("4 Minat Utama — Wisnus",["Perkotaan","Pegunungan","Olahraga & Kesenian","Pedesaan"])
]):
 x=X+22+i*(half+14)
 box(b,x,y2+54,half,142,"#FFFFFF")
 T(b,x+16,y2+84,aud,18,700,BLACK,maxw=half-32)
 for j,it in enumerate(items):
  col=j%2; row=j//2
  T(b,x+16+col*(half-32)/2,y2+124+row*36,it,17,400,INK,maxw=(half-32)/2-6)

# Baris bawah pesan
cols=[
 ("Minat Potensial",["Ekowisata, religi, MICE","dan minat lainnya"]),
 ("Keberlanjutan (R41)",["Destinasi siap"]),
 ("Keamanan Perjalanan",["Informasi praktis (R43)"]),
]
tw3=(inner-28)/3
for i,(name,ls) in enumerate(cols):
 x=X+22+i*(tw3+14)
 box(b,x,y2+210,tw3,100,"#FFFFFF")
 T(b,x+14,y2+242,name,18,700,BLACK,maxw=tw3-28)
 for j,s in enumerate(ls):
  T(b,x+14,y2+272+j*24,s,17,400,INK,maxw=tw3-28)

T(b,sx+22,y2+37,"5 Minat Khusus",22,700,BLACK)
T(b,sx+22,y2+68,"Jalur Terpisah",18,500,INK2)
special=["Wisata Gastronomi","Bahari","Kebugaran","Wastra","Seni dan Desain"]
for j,s in enumerate(special):
 T(b,sx+22,y2+103+j*31,s,19,500,INK)
b.line(sx+22,y2+258,sx+sw-22,y2+258,"#FFFFFF",1.5)
T(b,sx+22,y2+285,"~2–5% audiens",18,600,INK)
T(b,sx+22,y2+310,"Berpenghasilan tertinggi",18,400,INK)

# Lapisan 3
y3=680; h3=238
layer(y3,h3,3,["Through","the Line"],PA)
T(b,X,y3+23,"Alur Promosi Luas – Terpadu",21,700,BLACK)
steps=[
 ("Promosi Luas",["Media massa","Pameran","Duta/kreator lokal (R53)"]),
 ("Promosi Terarah",["Pencarian digital & AI","Media sosial","Konten bahasa pasar"]),
 ("Tautan Pelacakan",["Tautan terukur (R52)","indonesia.travel"]),
 ("Mitra Transaksi",["OTA","Maskapai","Agen mitra"]),
]
ag=38
stw=(W-3*ag)/4
for i,(name,ls) in enumerate(steps):
 x=X+i*(stw+ag)
 box(b,x,y3+40,stw,158,PA,AMBER)
 T(b,x+18,y3+76,name,21,700,BLACK,maxw=stw-36)
 b.line(x+18,y3+91,x+stw-18,y3+91,"#FFFFFF",1.5)
 for j,s in enumerate(ls):
  T(b,x+18,y3+122+j*28,s,18,400,INK,maxw=stw-36)
 if i<3:harrow(b,x+stw+7,x+stw+ag-7,y3+119)
T(b,R,y3+229,"Transaksi melalui mitra, bukan situs kementerian",17,400,INK2,"end")

# Lapisan 4
y4=956; h4=150
layer(y4,h4,4,["Indikator","Capaian"],PG)
kw=278
kg=34
mainw=W-kw-24
iw=(mainw-2*kg)/3
inds=[
 ("Kesadaran Merek","BAI"),
 ("Keterlibatan","Pencarian"),
 ("Konversi Mitra","Terukur (V-06c)"),
]
for i,(name,detail) in enumerate(inds):
 x=X+i*(iw+kg)
 box(b,x,y4,iw,h4,PB,BLUE)
 T(b,x+iw/2,y4+62,name,21,700,BLACK,"middle",maxw=iw-24)
 T(b,x+iw/2,y4+101,detail,19,400,INK,"middle",maxw=iw-24)
 if i<2:harrow(b,x+iw+6,x+iw+kg-6,y4+h4/2)
kx=R-kw
box(b,kx,y4,kw,h4,PG,SLATE,"7 5")
T(b,kx+kw/2,y4+48,"KPI Terpisah",21,700,BLACK,"middle",maxw=kw-24)
T(b,kx+kw/2,y4+84,"Cross-Border Event",19,400,INK,"middle",maxw=kw-24)
T(b,kx+kw/2,y4+116,"R19",17,400,INK2,"middle")

# Penghubung vertikal antarlapisan
mid=X+mw/2
varrow(b,mid,y1+h1+5,y2-6)
varrow(b,sx+sw/2,y1+h1+5,y2-6)
varrow(b,mid,y2+h2+5,y3-6)
varrow(b,sx+sw/2,y2+h2+5,y3-6)
varrow(b,mid,y3+h3+5,y4-6)

data2=[
 ("1 Merek Induk","Merek wisman","Wonderful Indonesia","15 negara","R09; R36; R43"),
 ("1 Merek Induk","Merek wisnus","Di Indonesia Aja","38 provinsi","R09; R36; R43"),
 ("1 Merek Induk","Kesatuan merek","Tanpa slogan atau tagar kampanye terpisah","Wisman dan wisnus","R09; R36; R43"),
 ("2 Pesan Tematik","4 Minat Utama","Perkotaan; Bahari; Budaya Berwujud; Petualangan","Wisman","3.1.3.1"),
 ("2 Pesan Tematik","4 Minat Utama","Perkotaan; Pegunungan; Olahraga & Kesenian; Pedesaan","Wisnus","3.1.3.1"),
 ("2 Pesan Tematik","Minat Potensial","Ekowisata; religi; MICE; minat potensial lainnya","Wisman dan wisnus","3.1.3.2"),
 ("2 Pesan Tematik","Keberlanjutan","Destinasi siap","Wisman dan wisnus","R41"),
 ("2 Pesan Tematik","Keamanan Perjalanan","Informasi perjalanan praktis","Wisman dan wisnus","R43"),
 ("2 Pesan Tematik","5 Minat Khusus","Wisata Gastronomi; Bahari; Kebugaran; Wastra; Seni dan Desain","Jalur terpisah; sekitar 2–5% audiens berpenghasilan tertinggi","3.1.3.3"),
 ("3 Through the Line","Promosi Luas","Media massa; pameran; duta/kreator lokal per pasar","Wisman dan wisnus","R53"),
 ("3 Through the Line","Promosi Terarah","Pencarian digital dan AI; media sosial; konten bahasa pasar","Wisman dan wisnus",""),
 ("3 Through the Line","Tautan Pelacakan","indonesia.travel menuju mitra","Wisman dan wisnus","R52"),
 ("3 Through the Line","Mitra Transaksi","OTA; maskapai; agen mitra; bukan situs transaksi kementerian","Wisman dan wisnus","R52"),
 ("4 Indikator Capaian","Kesadaran Merek","BAI","Wisman dan wisnus","V-06c"),
 ("4 Indikator Capaian","Keterlibatan","Keterlibatan dan pencarian","Wisman dan wisnus","V-06c"),
 ("4 Indikator Capaian","Konversi Mitra","Konversi mitra terukur","Wisman dan wisnus","V-06c"),
 ("4 Indikator Capaian","KPI Terpisah","Cross-border event","Pasar perbatasan","R19"),
]
rows2=[dict(zip(["Lapisan","Elemen","Rincian","Cakupan","Rujukan"],r)) for r in data2]
b.done(y4+h4,None,SRC2,rows2)
finish()
