#!/usr/bin/env python3
import sys
sys.path.insert(0,"/workspace/aset-visual-v2/gelombang-2/_scripts")
from bab3_dasar import *
import xml.etree.ElementTree as ET

BLACK="#000000"
S="V-38h_wisata-makanan-minat-khusus-hall"
SRC="Diadaptasi dari Hall & Sharples (2003, Figur 1.1, hlm. 11; mengutip Hall & Mitchell, 2001a)."
OX,OY=142,1190
SX,SY=2.80,3.95

def P(x,y): return (OX+x*SX,OY+y*SY)

f=F(S,"Wisata Makanan sebagai Wisata Minat Khusus",1600,1360)

# Koordinat vektor PDF asli (sumbu diputar searah jarum jam).
raw=[
[201.933541,270.601585,202.817428,282.753073,208.527493,295.24873,217.63231,305.46036,246.800574,338.187638,307.061317,347.46845,351.779732,326.118281],
[145.931881,378.721279,146.815768,390.868856,152.525833,403.364513,161.630649,413.576143,190.798914,446.303421,251.059657,455.584232,295.774161,434.234064],
[100.33349,470.715905,101.217377,482.863482,106.927442,495.359139,116.032259,505.570769,145.200523,538.298047,205.461266,547.578859,250.179681,526.22869]
]
curves=[[(r[i+1]-132.374986,r[i]-367.290772) for i in range(0,len(r),2)] for r in raw]

def bezier(c,n=80):
 pts=[]
 for j in [0,3]:
  p0,p1,p2,p3=c[j:j+4]
  for k in range(n+1):
   t=k/n;u=1-t
   pts.append(tuple(u**3*p0[a]+3*u*u*t*p1[a]+3*u*t*t*p2[a]+t**3*p3[a] for a in [0,1]))
 return [P(*p) for p in pts]

samples=[]
for c in curves:
 pts=[P(*p) for p in c]
 d=f"M {pts[0][0]:.2f},{pts[0][1]:.2f} "
 for j in [1,4]:
  d+="C "+" ".join(f"{x:.2f},{y:.2f}" for x,y in pts[j:j+3])+" "
 f.path(d,"none","#475569",2.2)
 samples+=bezier(c)

top=P(0,100.509486-367.290772)
right=P(625.431296-132.374986,0)
diag=P(625.572092-132.374986,112.911278-367.290772)
f.line(*top,OX,OY,BLACK,1.8)
f.line(OX,OY,*right,BLACK,1.8)
f.line(OX,OY,*diag,BLACK,2.2)
for a,b in [(top,(OX,OY)),((OX,OY),right),((OX,OY),diag)]:
 for k in range(301):
  t=k/300
  samples.append((a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t))

def text(x,y,s,size=18,weight=400,anchor="start"):
 f.text(x,y,s,size,weight,BLACK,anchor)

def label(cx,cy,title,english,fill,stroke):
 w=max(E.tw(title,22,700),E.tw(english,17,400))+32
 h=62
 f.rect(cx-w/2,cy-h/2,w,h,fill,stroke,1.2,'rx="4"')
 text(cx,cy-5,title,22,700,"middle")
 text(cx,cy+20,english,17,400,"middle")
 return (cx-w/2,cy-h/2,cx+w/2,cy+h/2)

def desc(x,y,heads,body,width):
 for h in heads:
  text(x,y,h,19,700);y+=25
 y+=3
 for l in E.wrap_px(body,width,17.5,400):
  text(x,y,l,17.5,400);y+=23
 return y

text(*P(246,-258),"WISATA MAKANAN (FOOD TOURISM)",23,700,"middle")
text(122,OY-267*SY/2-5,"Jumlah",19,600,"end")
text(122,OY-267*SY/2+20,"wisatawan",19,600,"end")

labels=[]
labels.append(label(*P(48,-62),"Wisata Gourmet","(Gourmet tourism)",PA,AMBER))
labels.append(label(*P(108,-137),"Wisata Gastronomi","(Gastronomic tourism)",PR,ROSE))
labels.append(label(*P(108,-108),"Wisata Masakan Khas","(Cuisine tourism)",PR,ROSE))
labels.append(label(*P(222,-174),"Wisata Kuliner","(Culinary tourism)",PB,BLUE))
labels.append(label(*P(330,-228),"Wisata Pedesaan/Perkotaan","(Rural/urban tourism)",PS,SAGE))

D1="Misalnya, perjalanan ke destinasi dengan motif utama mengunjungi restoran, pasar, atau kilang anggur tertentu. Seluruh atau hampir seluruh kegiatan wisata berkaitan dengan makanan."
D2="Misalnya, mengunjungi pasar lokal, festival, restoran, atau kilang anggur setelah tiba di destinasi, sebagai bagian dari beragam kegiatan gaya hidup."
D3="Misalnya, mengunjungi pasar lokal, festival makanan, kilang anggur, atau restoran karena menawarkan pengalaman yang berbeda."
D4="Misalnya, mengunjungi restoran yang sudah dikenal selama perjalanan karena perlu makan."

desc(*P(94,-41),["MINAT TINGGI"],D1,275)
desc(*P(216,-101),["MINAT SEDANG"],D2,245)
desc(*P(321,-157),["MINAT RENDAH"],D3,195)
desc(*P(414,-204),["MINAT RENDAH/","TIDAK BERMINAT"],D4,265)

text(*P(113,8),"UTAMA (PRIMARY)",19,700,"middle")
text(*P(260,8),"SEKUNDER (SECONDARY)",19,700,"middle")
text(*P(410,8),"PENDAMPING MINAT LAINNYA",19,700,"middle")
text(*P(260,17),"Tingkat kepentingan minat khusus terhadap makanan sebagai motivasi perjalanan",20,500,"middle")

rows=[]
data=[
 ("Kategori","Gourmet tourism","Wisata Gourmet","Minat tinggi","HIGH INTEREST",D1,"HIGH INTEREST e.g. travelling to a destination with the primary motive being to visit a specific restaurant, market or winery. All, or nearly all, tourist activities are food related."),
 ("Kategori","Gastronomic tourism","Wisata Gastronomi","Minat tinggi","HIGH INTEREST",D1,"HIGH INTEREST e.g. travelling to a destination with the primary motive being to visit a specific restaurant, market or winery. All, or nearly all, tourist activities are food related."),
 ("Kategori","Cuisine tourism","Wisata Masakan Khas","Minat tinggi","HIGH INTEREST",D1,"HIGH INTEREST e.g. travelling to a destination with the primary motive being to visit a specific restaurant, market or winery. All, or nearly all, tourist activities are food related."),
 ("Kategori","Culinary tourism","Wisata Kuliner","Minat sedang","MODERATE INTEREST",D2,"MODERATE INTEREST e.g. visiting a local market, festival, restaurant or winery once you have arrived at a destination as part of a wider range of lifestyle activities"),
 ("Kategori","Rural/urban tourism","Wisata Pedesaan/Perkotaan","Minat rendah","LOW INTEREST",D3,"LOW INTEREST e.g. visiting a local market, food festival, winery, or restaurant because it is 'something different'"),
 ("Kategori","Area di luar kurva terakhir","Area di luar kurva terakhir","Minat rendah/tidak berminat","LOW INTEREST/NO INTEREST",D4,"LOW INTEREST/NO INTEREST e.g. visiting a familiar restaurant while you are travelling because you have to eat."),
 ("Sumbu vertikal","No of tourists","Jumlah wisatawan","","","",""),
 ("Sumbu horizontal","Importance of a special interest in food as a travel motivation","Tingkat kepentingan minat khusus terhadap makanan sebagai motivasi perjalanan","","","",""),
 ("Sumbu horizontal - kiri","PRIMARY","Utama","","","",""),
 ("Sumbu horizontal - tengah","SECONDARY","Sekunder","","","",""),
 ("Sumbu horizontal - kanan","SUBSIDIARY TO OTHER INTERESTS","Pendamping minat lainnya","","","",""),
 ("Label keseluruhan","FOOD TOURISM","Wisata Makanan","","","","")
]
for d in data:
 rows.append(dict(zip(["Elemen","Label Asli","Label Indonesia","Tingkat Minat","Tingkat Minat Asli","Contoh","Contoh Asli"],d))|{"Sumber":SRC})

# Footer hitam murni, sesuai redaksi sumber yang ditetapkan.
f.h=1360
f.line(56,1300,1544,1300,RULE,1)
text(56,1332,SRC,16,400)

issues=[]
for i,a in enumerate(f.boxes):
 if a[0]<20 or a[1]<10 or a[2]>f.w-20 or a[3]>f.h-10: issues.append(("outside",a[4]))
 for b in f.boxes[i+1:]:
  if min(a[2],b[2])-max(a[0],b[0])>1 and min(a[3],b[3])-max(a[1],b[1])>2:
   issues.append(("text overlap",a[4],b[4]))
 for x,y in samples:
  if a[0]-3<=x<=a[2]+3 and a[1]-3<=y<=a[3]+3:
   issues.append(("line overlap",a[4]));break

svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {f.w} {f.h}" width="{f.w}" height="{f.h}"><rect width="{f.w}" height="{f.h}" fill="#FFFFFF"/>'+"\n".join(f.e)+"</svg>"
p=os.path.join(OUT,S)
with open(p+".svg","w",encoding="utf-8") as fh: fh.write(svg)
with open(p+".csv","w",encoding="utf-8-sig",newline="") as fh:
 wr=csv.DictWriter(fh,fieldnames=list(rows[0]));wr.writeheader();wr.writerows(rows)
print("issues:",issues)
if "--no-render" not in sys.argv: render(f)
