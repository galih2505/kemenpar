#!/usr/bin/env python3
import sys
sys.path.insert(0,"/workspace/aset-visual-v2/gelombang-2/_scripts")
from bab2_dasar import *

SLUG="V-11_lama-tinggal-pengeluaran-per-malam"
CLUSTERS={
 "Jarak dekat":(["Malaysia","Singapura"],AMBER,"#7A5818","square"),
 "Jarak menengah":(["Australia","Tiongkok","India","Jepang","Korea Selatan"],BLUE,"#2B5F8A","circle"),
 "Jarak jauh":(["Inggris","Jerman","Belanda","Prancis","Amerika Serikat","Arab Saudi","Uni Emirat Arab","Rusia"],SAGE,"#246B55","triangle"),
}
A=314.24
K=-0.344

def shape(f,x,y,r,kind,fill,stroke):
 if kind=="circle":f.circle(x,y,r,fill,stroke,1.8)
 elif kind=="square":f.square(x,y,r*.88,fill,stroke,1.8)
 else:
  pts=[(x,y-r*1.25),(x+r*1.12,y+r*.85),(x-r*1.12,y+r*.85)]
  f.add('<polygon points="'+ " ".join(f"{a:.2f},{b:.2f}" for a,b in pts)+f'" fill="{fill}" stroke="{stroke}" stroke-width="1.8" stroke-linejoin="round"/>')

def v11():
 f=Fig(SLUG,"Lama Tinggal dan Pengeluaran per Malam 15 Negara, 2025",1600,1200)
 with open(os.path.join(OUT,SLUG+".csv"),encoding="utf-8-sig") as fh:
  cs=list(csv.DictReader(fh))
 L,R,T,B=145,1390,155,1000
 X=lambda v:L+v/28*(R-L)
 Y=lambda v:B-v/240*(B-T)
 trend=lambda v:A*v**K

 x=56
 for name,(members,fill,stroke,kind) in CLUSTERS.items():
  shape(f,x+10,111,8,kind,fill,stroke)
  label=f"{name} ({len(members)})"
  f.text(x+29,117,label,17,400,INK2)
  x+=29+E.tw(label,17,400)+34
 x+=15
 f.line(x,111,x+36,111,"#0F172A",3.5)
 f.text(x+46,117,"Kurva tren pangkat",17,400,INK2)
 x+=46+E.tw("Kurva tren pangkat",17,400)+34
 f.line(x,111,x+36,111,"#64748B",1.5,"7 5")
 f.text(x+46,117,"Garis iso-belanja",17,400,INK2)

 for t in range(0,29,4):
  f.line(X(t),T,X(t),B,"#F1F5F9",1)
  f.text(X(t),B+30,n(t),16,400,INK2,"middle")
 for t in range(0,241,40):
  f.line(L,Y(t),R,Y(t),"#E8EDF2",1)
  f.text(L-14,Y(t)+5,n(t),16,400,INK2,"end")
 f.line(L,B,R,B,"#64748B");f.line(L,T,L,B,"#64748B")
 f.text((L+R)/2,B+62,"Rata-rata lama tinggal (malam)",17,600,INK,"middle")
 f.add(f'<text transform="translate(65 {(T+B)/2}) rotate(-90)" text-anchor="middle" font-family="{E.FAM}" font-size="17" font-weight="600" fill="{INK}">Pengeluaran per malam (USD)</text>')

 curves=[]
 def curve(fn,start,end,color,width,dash=None):
  pts=[]
  for i in range(601):
   v=start+(end-start)*i/600
   pts.append((X(v),Y(fn(v))))
  d="M"+" L".join(f"{a:.2f},{b:.2f}" for a,b in pts)
  extra=f'stroke-dasharray="{dash}"' if dash else ""
  f.path(d,"none",color,width,extra+' stroke-linejoin="round" stroke-linecap="round"')
  curves.append(pts)

 for c in [600,1200,1800]:
  curve(lambda v,c=c:c/v,c/240,28,"#8491A1",1.5,"7 5")
  f.text(R+12,Y(c/28)+5,"US$"+n(c),16,500,INK2)
 curve(trend,3.29,28,"#0F172A",3.5)
 f.text(R-8,Y(trend(28))-24,"Kurva tren pangkat",17,600,INK,"end")

 cluster_of={m:name for name,(members,*_) in CLUSTERS.items() for m in members}
 rows=[]
 points={}
 for c in cs:
  name=c["negara"];l=float(c["lama_tinggal_2025_malam"]);k=float(c["pengeluaran_per_kunjungan_2025_usd"])
  s=k/l;fit=trend(l);cl=cluster_of[name]
  points[name]=(X(l),Y(s))
  rows.append(dict(negara=name,kelompok_pasar=c["kelompok_pasar"],klaster_jarak=cl,
   lama_tinggal_2025_malam=l,pengeluaran_per_kunjungan_2025_usd=k,
   pengeluaran_per_malam_2025_usd=round(s,2),estimasi_kurva_pangkat_usd=round(fit,2),
   selisih_terhadap_kurva_pct=round((s/fit-1)*100,2),
   sumber_lama_tinggal=c["sumber_lama_tinggal"],
   sumber_pengeluaran="BPS, Statistik Pengeluaran Wisatawan Mancanegara 2025, Lampiran 14"))

 # Label offsets: dx, dy, anchor.
 labels={
 "Malaysia":(18.0, 4.93, 'start'),
 "Singapura":(-18.0, 4.93, 'end'),
 "Australia":(18.0, 4.93, 'start'),
 "Tiongkok":(0, 36, 'middle'),
 "India":(-18.0, 4.93, 'end'),
 "Jepang":(16.97, 24.45, 'start'),
 "Korea Selatan":(-35, -21, "middle"),
 "Inggris":(18, -8, "start"),
 "Jerman":(18.0, 4.93, 'start'),
 "Belanda":(18.0, 4.93, 'start'),
 "Prancis":(22.63, -21.09, 'start'),
 "Amerika Serikat":(18.0, 4.93, 'start'),
 "Arab Saudi":(0, 65, "middle"),
 "Uni Emirat Arab":(18.0, 4.93, 'start'),
 "Rusia":(0, -24, 'middle'),
 }
 for c in cs:
  name=c["negara"];px,py=points[name]
  _,fill,stroke,kind=CLUSTERS[cluster_of[name]]
  shape(f,px,py,8.5,kind,fill,stroke)

 sx,sy=points["Arab Saudi"]
 f.line(sx,sy+10,sx,sy+46,"#475569",1.1)
 start=len(f.boxes)
 for c in cs:
  name=c["negara"];px,py=points[name];dx,dy,anchor=labels[name]
  f.text(px+dx,py+dy,name+("*" if name=="Uni Emirat Arab" else ""),17,500,INK,anchor,halo=True)

 for b in f.boxes[start:]:
  for pts in curves:
   if any(b[0]-2<=px<=b[2]+2 and b[1]-2<=py<=b[3]+2 for px,py in pts):
    print("curve/label",b[4]);break
  for name,(px,py) in points.items():
   if b[0]-12<px<b[2]+12 and b[1]-12<py<b[3]+12:
    print("point/label",b[4],name)

 f.save("Garis putus-putus: pengeluaran per kunjungan yang sama. *Lama tinggal Uni Emirat Arab: Statistik Pengeluaran Wisatawan Mancanegara 2025, Lampiran 27.",
 "BPS, Statistik Kunjungan Wisatawan Mancanegara 2025 (Lampiran 12); BPS, Statistik Pengeluaran Wisatawan Mancanegara 2025 (Lampiran 14 dan 27), diolah.",rows)

if __name__=="__main__":
 v11()
 finish()
