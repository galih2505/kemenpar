#!/usr/bin/env python3
import sys, re, math
sys.path.insert(0,"/workspace/aset-visual-v2/gelombang-2/_scripts")
from bab3_dasar import *

BLACK="#000000"
C_LOW="#A84E72"
C_BASE="#2B5F8A"
C_ACC="#237A60"
C_TARGET="#8C6820"
SC_COLOR={"Rendah":C_LOW,"Dasar":C_BASE,"Akselerasi":C_ACC}
SC_DASH={"Rendah":"2.5 4.5","Dasar":"9 5","Akselerasi":"12 4 3 4"}
SC_FILL={"Rendah":PR,"Dasar":PB,"Akselerasi":PS}

def poly(f,pts,color,sw=2.5,dash=None):
 d="M"+" L".join(f"{x:.2f},{y:.2f}" for x,y in pts)
 extra=f' stroke-dasharray="{dash}"' if dash else ""
 f.path(d,"none",color,sw,'stroke-linejoin="round" stroke-linecap="round"'+extra)

def diamond(f,x,y,r,fill,stroke,sw=1.5):
 f.path(f"M{x:.2f},{y-r:.2f} L{x+r:.2f},{y:.2f} L{x:.2f},{y+r:.2f} L{x-r:.2f},{y:.2f} Z",fill,stroke,sw)

def T(f,x,y,s,size=16,weight=400,fill=INK,anchor="start",maxw=None,halo=False):
 if maxw is not None and E.tw(str(s),size,weight)>maxw+.5:
  raise ValueError(f"Terlalu lebar: {s!r}: {E.tw(str(s),size,weight):.1f} > {maxw:.1f}")
 f.text(x,y,s,size,weight,fill,anchor,halo=halo)

# ======================= V-06a =======================
years=list(range(2022,2030))
fy=[2026,2027,2028,2029]
panels=[
 dict(key="wisman",title="Wisman",unit="Juta kunjungan",dec=2,ymax=30,ticks=[0,5,10,15,20,25,30],
  hist=[5.89,11.68,13.886678,15.386646],
  target=[(16,17.6),(17.6,19.1),(19.2,20.9),(20,23.5)],
  rates={"Rendah":.0165,"Dasar":.0431,"Akselerasi":15.386646/13.886678-1},
  start={"Rendah":(13332397+(1199007+1405860)*1.0165)/1e6,
         "Dasar":(13332397+(1199007+1405860)*1.0431)/1e6}),
 dict(key="wisnus",title="Wisnus",unit="Juta perjalanan",dec=0,ymax=2500,ticks=[0,500,1000,1500,2000,2500],
  hist=[734.86,839.67,1021.08,1200.332559],
  target=[(1176,1176),(1275,1275),(1383,1383),(1500,1500)],
  rates={"Rendah":.0334,"Dasar":.04,"Akselerasi":1200.332559/1021.08-1},
  start={"Rendah":1200.332559*1.0334,"Dasar":1200.332559*1.04}),
 dict(key="devisa",title="Devisa",unit="US$ miliar",dec=2,ymax=45,ticks=[0,10,20,30,40],
  hist=[6.78,14.00,16.71,18.28],
  target=[(22,24.7),(25.5,28.6),(29.3,32.9),(32,39.4)],
  rates={"Rendah":.0288,"Dasar":.0347,"Akselerasi":18.28/16.71-1},
  start={"Rendah":18.28*1.0288,"Dasar":18.28*1.0347}),
]
expected={
 "wisman":{"Rendah":16.78,"Dasar":18.22,"Akselerasi":21.83},
 "wisnus":{"Rendah":1369,"Dasar":1404,"Akselerasi":2028},
 "devisa":{"Rendah":20.48,"Dasar":20.95,"Akselerasi":24.76},
}

a=F("V-06a_proyeksi-capaian-target-renstra-2026-2029","Proyeksi Capaian terhadap Target Renstra 2026–2029",1600)
a.defs.append('<pattern id="targetA" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="8" height="8" fill="#FDF3DC"/><line x1="0" y1="0" x2="0" y2="8" stroke="#F0DDB2" stroke-width="2.5"/></pattern>')

lx=56; ly=116
def leg_line(f,x,y,label,color,dash=None,kind="line"):
 if kind=="band":
  f.rect(x,y-13,32,17,"url(#targetA)","#D9BE86",1)
 elif kind=="target":
  f.line(x,y-5,x+32,y-5,C_TARGET,2)
  f.square(x+16,y-5,4.5,PA,C_TARGET,1.5)
 else:
  if kind!="est":f.line(x,y-5,x+32,y-5,color,3 if not dash else 2.7,dash)
  if kind=="hist": f.circle(x+16,y-5,4.5,INK,INK,1)
  if kind=="est": f.circle(x+16,y-5,4.5,"#FFFFFF",INK,1.7)
 f.text(x+41,y,label,16,400,INK)
 return x+41+E.tw(label,16,400)+34

for args in [
 ("Realisasi",INK,None,"hist"),
 ("Estimasi 2026",INK,None,"est"),
 ("Target Renstra",C_TARGET,None,"band"),
 ("Target Tunggal",C_TARGET,None,"target"),
 ("Rendah",C_LOW,SC_DASH["Rendah"],"line"),
 ("Dasar",C_BASE,SC_DASH["Dasar"],"line"),
 ("Akselerasi",C_ACC,SC_DASH["Akselerasi"],"line"),
]:
 lx=leg_line(a,lx,ly,*args)

rows_a=[]
top,bot=218,710
pw=(1488-2*36)/3

def spread(items,mingap=25):
 # items: dicts with y; preserve order and separate labels
 items=sorted(items,key=lambda z:z["y"])
 for z in items:z["ly"]=z["y"]
 for _ in range(200):
  changed=False
  for i in range(len(items)-1):
   p,q=items[i],items[i+1]
   need=(p.get("h",1)+q.get("h",1))*12.5
   need=max(mingap,need)
   gap=q["ly"]-p["ly"]
   if gap<need-.01:
    shift=(need-gap)/2
    p["ly"]-=shift;q["ly"]+=shift;changed=True
  if not changed:break
 return items

for j,p in enumerate(panels):
 x0=56+j*(pw+36)
 if j: a.line(x0-18,151,x0-18,858,LIGHT,1)
 left=x0+(52 if p["key"]=="wisnus" else 38)
 right=x0+pw-72
 T(a,x0,164,p["title"],23,700,BLACK)
 T(a,x0,190,p["unit"],16,400,INK2)
 X=lambda yr:left+(yr-2022)/7*(right-left)
 Y=lambda v:bot-v/p["ymax"]*(bot-top)

 for t in p["ticks"]:
  a.line(left,Y(t),right+8,Y(t),RULE if t==0 else LIGHT,1)
  T(a,left-9,Y(t)+5,n(t),14.5,400,INK2,"end")

 # Pembeda periode proyeksi
 if p["key"]=="devisa":
  a.line(X(2025.5),top,X(2025.5),Y(39)-6,"#94A3B8",1,"3 4")
  a.line(X(2025.5),Y(39)+70,X(2025.5),bot,"#94A3B8",1,"3 4")
 else:
  a.line(X(2025.5),top,X(2025.5),bot,"#94A3B8",1,"3 4")
 T(a,right+14,190,"2029",15,600,INK2)

 single=all(lo==hi for lo,hi in p["target"])
 if not single:
  upper=[(X(y),Y(hi)) for y,(lo,hi) in zip(fy,p["target"])]
  lower=[(X(y),Y(lo)) for y,(lo,hi) in zip(fy,p["target"])]
  pts=upper+lower[::-1]
  d="M"+" L".join(f"{x:.2f},{y:.2f}" for x,y in pts)+" Z"
  a.path(d,"url(#targetA)","#C9A95F",1.1)
 else:
  poly(a,[(X(y),Y(lo)) for y,(lo,hi) in zip(fy,p["target"])],C_TARGET,2)
  for y,(lo,hi) in zip(fy,p["target"]):
   a.square(X(y),Y(lo),4.5,PA,C_TARGET,1.5)

 p["start"]["Akselerasi"]=p["start"]["Dasar"]
 vals={}
 for s in ["Rendah","Dasar","Akselerasi"]:
  vals[s]=[p["start"][s]*(1+p["rates"][s])**i for i in range(4)]
  assert abs(vals[s][-1]-expected[p["key"]][s]) < (1 if p["key"]=="wisnus" else .006),(p["key"],s,vals[s])

 for s in ["Rendah","Akselerasi","Dasar"]:
  pts=[(X(2025),Y(p["hist"][-1]))]+[(X(y),Y(v)) for y,v in zip(fy,vals[s])]
  poly(a,pts,SC_COLOR[s],2.6,SC_DASH[s])

 poly(a,[(X(y),Y(v)) for y,v in zip(years[:4],p["hist"])],INK,2.8)
 for y,v in zip(years[:4],p["hist"]):
  a.circle(X(y),Y(v),4.5,INK,"#FFFFFF",1.2)

 for s in ["Rendah","Akselerasi","Dasar"]:
  for i,(y,v) in enumerate(zip(fy,vals[s])):
   if i==0:
    if s!="Akselerasi":a.circle(X(y),Y(v),4,"#FFFFFF",SC_COLOR[s],1.8)
   elif i==3:
    a.circle(X(y),Y(v),4.5,SC_COLOR[s],"#FFFFFF",1.2)

 # Label realisasi awal dan 2025
 hd=2
 T(a,X(2022)+12,Y(p["hist"][0])+25,n(p["hist"][0],hd),15,600,INK,"start",halo=True)
 T(a,X(2025)-10,Y(p["hist"][-1])-14,n(p["hist"][-1],hd),15,600,INK,"end",halo=True)

 labels=[]
 for s in ["Rendah","Dasar","Akselerasi"]:
  labels.append(dict(y=Y(vals[s][-1]),text=n(vals[s][-1],p["dec"]),color=SC_COLOR[s],h=1))
 lo,hi=p["target"][-1]
 if single:
  labels.append(dict(y=Y(lo),text=n(lo),color=INK,h=2,target=True))
 else:
  tt=f"Target 2029: {n(lo,1)}–{n(hi,1)}"
  T(a,X(2029),Y(hi)-16,tt,15.5,600,INK,"end",halo=True)
 labels=spread(labels)

 for z in labels:
  ex=right+13
  col=C_TARGET if z.get("target") else z["color"]
  a.path(f"M{right+5:.2f},{z['y']:.2f} L{right+9:.2f},{z['ly']:.2f} L{ex-2:.2f},{z['ly']:.2f}","none",col,1)
  if z.get("target"):
   T(a,ex+2,z["ly"]-3,"Target",13.5,500,INK2,maxw=x0+pw-ex)
   T(a,ex+2,z["ly"]+15,z["text"],15.5,700,BLACK,maxw=x0+pw-ex+2)
  else:
   T(a,ex+2,z["ly"]+5,z["text"],16.5,700,BLACK,maxw=x0+pw-ex)

 if p["key"]=="devisa":
  # Penanda kesenjangan antara skenario tertinggi dan batas bawah target.
  gx=X(2028.55)
  # interpolasi batas bawah target dan skenario akselerasi
  frac=.55
  low_t=p["target"][2][0]+frac*(p["target"][3][0]-p["target"][2][0])
  acc=vals["Akselerasi"][2]+frac*(vals["Akselerasi"][3]-vals["Akselerasi"][2])
  y1,y2=Y(low_t)+5,Y(acc)-5
  a.line(gx,y1,gx,y2,INK2,1.2)
  a.arrow(gx,y1+8,gx,y1,INK2,7)
  a.arrow(gx,y2-8,gx,y2,INK2,7)
  # Label pada ruang kosong di kiri atas panel
  bw=280
  bx=left+8; by=Y(39)
  a.rect(bx,by,bw,64,PR,"none",0,'rx="3"')
  T(a,bx+14,by+26,"Kesenjangan Devisa 2029",16,700,BLACK,maxw=bw-24)
  T(a,bx+14,by+49,"Seluruh skenario di bawah target",15.5,400,INK,maxw=bw-24)

 for y in years:
  T(a,X(y),bot+27,str(y),14.5,700 if y==2024 else 400,INK if y==2024 else INK2,"middle")

 # Laju pertumbuhan skenario
 gy=bot+66
 a.line(x0,gy-17,x0+pw,gy-17,LIGHT,1)
 T(a,x0,gy+5,"Pertumbuhan Tahunan 2027–2029",15.5,600,BLACK)
 cw=pw/3
 for k,s in enumerate(["Rendah","Dasar","Akselerasi"]):
  cx=x0+k*cw
  a.line(cx,gy+31,cx+23,gy+31,SC_COLOR[s],2.7,SC_DASH[s])
  T(a,cx+30,gy+36,s,15,500,INK)
  T(a,cx+30,gy+59,"+"+n(p["rates"][s]*100,2)+"%",17,700,BLACK)

 for i,y in enumerate(years):
  r={"Indikator":p["title"],"Satuan":p["unit"],"Tahun":y,
     "Realisasi":"","Target Bawah":"","Target Atas":"",
     "Rendah":"","Dasar":"","Akselerasi":""}
  if y<=2025:r["Realisasi"]=round(p["hist"][i],6)
  else:
   k=y-2026
   r["Target Bawah"],r["Target Atas"]=p["target"][k]
   for s in ["Rendah","Dasar","Akselerasi"]:r[s]=round(vals[s][k],4)
  rows_a.append(r)

a.done(858,"","BPS (2022–2026); Kementerian Pariwisata (Lakin 2025; Renstra 2025–2029; devisa pariwisata triwulan III 2026), diolah.",rows_a)

# ======================= V-06b =======================
dest=[
 ("Bali",12665.99,9603.98),
 ("Jakarta",3439.37,3085.85),
 ("Kepulauan Riau",2870.43,1160.81),
 ("Borobudur–Yogyakarta–Prambanan",718.37,286.04),
 ("Labuan Bajo",283.52,245.00),
 ("Danau Toba",163.91,90.24),
 ("Lombok–Gili Tramena",800.60,872.43),
 ("Manado–Likupang",267.09,184.14),
 ("Bangka Belitung",41.54,163.12),
 ("Raja Ampat",42.44,178.75),
 ("Bromo–Tengger–Semeru",7.21,198.46),
 ("Wakatobi",9.38,18.91),
 ("Morotai",.78,2.34),
]
dest=sorted(dest,key=lambda z:-z[2]/z[1])
assert len(dest)==13
assert abs(sum(z[1] for z in dest)-21310.63)<.001
assert abs(sum(z[2] for z in dest)-16090.07)<.001
assert sum(z[2]>=z[1] for z in dest)==6

b=F("V-06b_capaian-devisa-destinasi-dan-pagu-pemasaran","Capaian Devisa 13 Destinasi dan Pagu Deputi Pemasaran",1600)
T(b,56,122,"Capaian Devisa Destinasi 2025",22,700,BLACK)
T(b,1010,122,"Pagu Deputi Pemasaran (Rp miliar)",22,700,BLACK)
b.line(980,108,980,930,LIGHT,1)

GREEN="#BFE5D6"; GREEN_S="#4D9C82"
ROSEF="#F5D3DF"; ROSE_S="#C9829D"
b.legend([("Tercapai (6 destinasi)",GREEN),("Belum tercapai (7 destinasi)",ROSEF)],x=56,y=158,size=16)

name_x=56
bar_x=326
bar_end=850
val_x=950
scale_max=500
XB=lambda v:bar_x+v/scale_max*(bar_end-bar_x)
r0=204; rh=43
bottom_b=r0+13*rh

for t in [0,100,200,300,400,500]:
 b.line(XB(t),r0-5,XB(t),bottom_b,RULE if t==0 else LIGHT,1)
 T(b,XB(t),bottom_b+25,f"{t}%",14.5,400,INK2,"middle")
T(b,XB(100),r0-13,"100%",15,700,BLACK,"middle")
T(b,val_x,r0-13,"Capaian",15,600,INK2,"end")

rows_b=[]
for i,(name,target,real) in enumerate(dest):
 pct=real/target*100
 cy=r0+i*rh+rh/2
 ok=pct>=100
 fill,stroke=(GREEN,GREEN_S) if ok else (ROSEF,ROSE_S)
 if name=="Borobudur–Yogyakarta–Prambanan":
  T(b,name_x,cy-3,"Borobudur–Yogyakarta–",16,500,INK,maxw=bar_x-name_x-12)
  T(b,name_x,cy+16,"Prambanan",16,500,INK,maxw=bar_x-name_x-12)
 else:
  T(b,name_x,cy+5.5,name,16.5,500,INK,maxw=bar_x-name_x-12)
 broken=pct>scale_max
 end=XB(485 if broken else pct)
 b.rect(bar_x,cy-13,end-bar_x,26,fill,stroke,1)
 if broken:
  cut=XB(455)
  b.path(f"M{cut-8:.2f},{cy+15:.2f} L{cut+1:.2f},{cy-15:.2f} L{cut+12:.2f},{cy-15:.2f} L{cut+3:.2f},{cy+15:.2f} Z","#FFFFFF")
  b.line(cut-8,cy+13,cut+1,cy-13,stroke,1.2)
  b.line(cut+3,cy+13,cut+12,cy-13,stroke,1.2)
 T(b,val_x,cy+5.5,n(pct,1)+"%",16.5,700,BLACK,"end")
 rows_b.append({"Panel":"Capaian Devisa Destinasi","Kategori":name,"Tahun":2025,
   "Target (US$ juta)":target,"Realisasi (US$ juta)":real,"Capaian (%)":round(pct,2),
   "Pagu (Rp miliar)":"","Status":"Tercapai" if ok else "Belum tercapai"})

b.line(XB(100),r0-5,XB(100),bottom_b,INK,1.5,"5 4")

# Total
ty=bottom_b+47
b.line(56,ty,950,ty,RULE,1)
b.rect(56,ty+14,894,62,PG)
T(b,72,ty+51,"Total 13 Destinasi",17,700,BLACK)
T(b,326,ty+51,"Realisasi US$16,09 miliar · Target US$21,31 miliar",16.5,400,INK)
T(b,934,ty+51,n(16090.07/21310.63*100,1)+"%",19,700,BLACK,"end")
rows_b.append({"Panel":"Capaian Devisa Destinasi","Kategori":"Total 13 Destinasi","Tahun":2025,
 "Target (US$ juta)":21310.63,"Realisasi (US$ juta)":16090.07,"Capaian (%)":round(16090.07/21310.63*100,2),
 "Pagu (Rp miliar)":"","Status":"Belum tercapai"})

# Legenda batang terputus
b.rect(56,ty+96,32,16,GREEN,GREEN_S,1)
b.path(f"M{68},{ty+113} L{73},{ty+95} L{79},{ty+95} L{74},{ty+113} Z","#FFFFFF")
T(b,97,ty+110,"Batang terputus: Bromo–Tengger–Semeru",15,400,INK2)

# Anggaran
budget=[
 ("2024",["Pagu","2024"],451.455030,BLUE,"#2B5F8A"),
 ("2025",["Pagu","2025"],201.728795,BLUE,"#2B5F8A"),
 ("2026",["Pagu","2026"],210.083784,BLUE,"#2B5F8A"),
 ("Renstra 2026",["Renstra","2026"],484.800,PA,C_TARGET),
]
b.legend([("Pagu tahunan",BLUE),("Rencana Renstra",PA)],x=1010,y=158,size=16)

bl,br=1058,1544
bt,bb=218,bottom_b
YB=lambda v:bb-v/600*(bb-bt)
for t in [0,100,200,300,400,500,600]:
 b.line(bl,YB(t),br,YB(t),RULE if t==0 else LIGHT,1)
 T(b,bl-10,YB(t)+5,n(t),14.5,400,INK2,"end")

slot=(br-bl)/4
centers=[bl+slot*(i+.5) for i in range(4)]
bw=76
for i,(key,lab,v,fill,stroke) in enumerate(budget):
 cx=centers[i]
 b.rect(cx-bw/2,YB(v),bw,bb-YB(v),fill,stroke,1)
 T(b,cx,YB(v)-12,n(v,1),19,700,BLACK,"middle",halo=True)
 T(b,cx,bb+27,lab[0],16.5,600,INK,"middle")
 T(b,cx,bb+49,lab[1],16.5,400,INK2,"middle")
 rows_b.append({"Panel":"Pagu Deputi Pemasaran","Kategori":"Rencana Renstra" if i==3 else "Pagu","Tahun":2026 if i>=2 else int(key),
 "Target (US$ juta)":"","Realisasi (US$ juta)":"","Capaian (%)":"","Pagu (Rp miliar)":round(v,6),"Status":""})

# Garis acuan Renstra menuju pagu 2026
refy=YB(484.8)
b.line(centers[2]-bw/2-8,refy,centers[3]-bw/2,refy,C_TARGET,1.5,"5 4")

def vbracket(f,x,y1,y2,color=INK2):
 f.line(x,y1,x,y2,color,1.3)
 f.line(x-6,y1,x+6,y1,color,1.3)
 f.line(x-6,y2,x+6,y2,color,1.3)

# Ringkasan selisih anggaran
sy=ty+14
half=(1544-1010-14)/2
changes=[
 ("2025 terhadap 2024",201.728795/451.455030-1),
 ("2026 terhadap Renstra 2026",210.083784/484.8-1),
]
for k,(lab,ch) in enumerate(changes):
 cx=1010+k*(half+14)
 b.rect(cx,sy,half,62,PR if k==0 else PA)
 T(b,cx+14,sy+25,lab,15,500,INK,maxw=half-24)
 T(b,cx+14,sy+51,n(ch*100,1)+"%",23,700,BLACK)

# Anotasi langsung pada grafik
# 2024 -> 2025
y24=YB(451.455030)
b.line(centers[0]+bw/2,y24,centers[1]+12,y24,"#64748B",1.2,"4 4")
ax1=centers[1]
vbracket(b,ax1,y24,YB(201.728795)-39)
mid=(y24+YB(201.728795)-39)/2
T(b,ax1+12,mid+6,"−55,3%",17,700,BLACK,halo=True)

ax2=centers[2]
vbracket(b,ax2,refy,YB(210.083784)-39)
mid2=(refy+YB(210.083784)-39)/2
T(b,ax2+12,mid2+6,"−56,7%",17,700,BLACK,halo=True)

b.done(ty+116,"","Kementerian Pariwisata (Lakin Deputi Bidang Pemasaran 2025, versi Mei 2026; Renstra Deputi Bidang Pemasaran 2025–2029; Program Prioritas Kemenpar TA 2026), diolah.",rows_b)

# ======================= V-06c =======================
c=F("V-06c_siklus-penetapan-target-dan-pemisahan-kpi","Siklus Penetapan Target dan Pemisahan KPI Pemasaran",1600)
T(c,56,122,"Siklus Tahunan",22,700,BLACK)

steps=[
 (["Proyeksi Dasar"],["Deret waktu","Ekonometrika","Penggabungan model"],"Song & Li (2008)"),
 (["Portofolio Pasar"],["Daya saing destinasi","Pangsa pasar","Kunjungan × belanja"],"Dwyer & Kim (2003)"),
 (["Uji Kapasitas","dan Anggaran"],["Anggaran pemasaran","Transportasi & akomodasi","Daya dukung destinasi"],"UNWTO (2004)"),
 (["Rentang Target","Berlapis"],["Minimum","Kerja","Aspiratif"],"Locke & Latham (2002)"),
 (["Tinjauan Berkala"],["Pemantauan triwulanan","Evaluasi kesenjangan","Penyesuaian tahunan"],"UNWTO (2007)"),
]
gap=38
sw=(1488-4*gap)/5
st=151; sh=250
for i,(head,items,ref) in enumerate(steps):
 x=56+i*(sw+gap)
 c.rect(x,st,sw,sh,PB,"#A9C8E5",1,'rx="4"')
 c.circle(x+30,st+32,16,"#FFFFFF","#7DAEDB",1)
 T(c,x+30,st+38,str(i+1),16,700,BLACK,"middle")
 if len(head)==1:
  T(c,x+18,st+78,head[0],21,700,BLACK,maxw=sw-32)
 else:
  T(c,x+18,st+78,head[0],21,700,BLACK,maxw=sw-32)
  T(c,x+18,st+104,head[1],21,700,BLACK,maxw=sw-32)
 c.line(x+18,st+121,x+sw-18,st+121,"#B6D0E8",1)
 if i==3:
  # Tiga lapisan target
  tier_colors=["#FFFFFF","#FDF3DC","#F9DFE9"]
  tw3=(sw-36-12)/3
  for k,it in enumerate(items):
   # stacked rows are more readable than narrow columns
   pass
  for k,it in enumerate(items):
   yy=st+145+k*25
   c.rect(x+18,yy-12,12,12,[ "#FFFFFF", "#D9A94C", "#D38FA9"][k],"#64748B",.8)
   T(c,x+39,yy,it,16.5,500,INK,maxw=sw-52)
 else:
  for k,it in enumerate(items):
   yy=st+145+k*25
   c.circle(x+23,yy-5,2.6,INK2,INK2,0)
   T(c,x+34,yy,it,16.5,400,INK,maxw=sw-48)
 T(c,x+18,st+sh-17,ref,14,400,INK2,maxw=sw-32)
 if i<4:
  c.arrowline(x+sw+7,st+sh/2,x+sw+gap-7,st+sh/2,INK2,1.5,9)

first=56+sw/2
last=56+4*(sw+gap)+sw/2
fb=st+sh+43
c.path(f"M{last:.2f},{st+sh:.2f} L{last:.2f},{fb:.2f} L{first:.2f},{fb:.2f} L{first:.2f},{st+sh+2:.2f}","none",INK2,1.5,'stroke-linejoin="round"')
c.arrow(first,st+sh+10,first,st+sh+1,INK2,9)
fbt="Umpan Balik Tahunan"
fw=E.tw(fbt,16,600)
c.rect(800-fw/2-16,fb-13,fw+32,25,"#FFFFFF")
T(c,800,fb+5,fbt,16,600,INK,"middle")

low=fb+65
T(c,56,low,"Pemisahan Indikator",22,700,BLACK)
cy0=low+25
cw2=(1488-28)/2
cards=[
 ("Indikator Pemasaran","Kendali Deputi Pemasaran",PS,"#8FCDB8",
  ["Kesadaran Merek","Konversi Kampanye","Kunjungan Tambahan","Nilai Belanja Teratribusi"]),
 ("Indikator Makro Nasional","Lintas Kementerian",PA,"#E2C78F",
  ["Jumlah Wisman","Jumlah Wisnus","Devisa Pariwisata","Kontribusi PDB"]),
]
ch=244
for j,(head,owner,fill,stroke,items) in enumerate(cards):
 x=56+j*(cw2+28)
 c.rect(x,cy0,cw2,ch,fill,stroke,1,'rx="4"')
 T(c,x+24,cy0+39,head,22,700,BLACK)
 T(c,x+cw2-24,cy0+38,owner,16.5,500,INK,"end")
 iw=(cw2-48-14)/2
 for k,it in enumerate(items):
  col=k%2; row=k//2
  ix=x+24+col*(iw+14); iy=cy0+64+row*82
  c.rect(ix,iy,iw,68,"#FFFFFF","none",0,'rx="3"')
  T(c,ix+20,iy+41,it,19,600,INK,maxw=iw-36)

rows_c=[]
refs=[
 "Song & Li (2008); Song, Qiu & Park (2019); Li, Song & Witt (2005)",
 "Dwyer & Kim (2003); Mazanec (1986); Johar dkk. (2021)",
 "Mazanec (1986); Pásková dkk. (2021); UNWTO (2004)",
 "Locke & Latham (2002); Ordóñez dkk. (2009)",
 "UNWTO (2007); OECD (2024)",
]
for i,(head,items,ref) in enumerate(steps):
 rows_c.append({"Bagian":"Siklus Tahunan","Urutan":i+1,"Elemen":" ".join(head),"Rincian":"; ".join(items),"Rujukan":refs[i]})
rows_c.append({"Bagian":"Siklus Tahunan","Urutan":6,"Elemen":"Umpan Balik Tahunan","Rincian":"Tinjauan Berkala ke Proyeksi Dasar","Rujukan":"UNWTO (2007)"})
for j,(head,owner,fill,stroke,items) in enumerate(cards):
 for k,it in enumerate(items):
  rows_c.append({"Bagian":head,"Urutan":k+1,"Elemen":it,"Rincian":owner,
   "Rujukan":"Pratt dkk. (2010); Pike & Page (2014); OECD (2024)" if j==0 else "Perpres 12/2025; OECD (2024)"})

c.done(cy0+ch,"","Song & Li (2008); Dwyer & Kim (2003); Mazanec (1986); UNWTO (2004, 2007); Locke & Latham (2002); Pratt dkk. (2010); Pike & Page (2014); Pásková dkk. (2021); OECD (2024); Perpres 12/2025.",rows_c)

for fig in (a,b,c):
 txt=" ".join(z[4] for z in fig.boxes)
 bad=re.findall(r'\b(?:usulan|diusulkan|disarankan|gerbang|jembatan|wajib|harus|utamakan|dorong|alihkan|kemas|lengkapi|sajikan|fokuskan|perancis)\b|teable|V-06|BAB II',txt,re.I)
 assert not bad,bad

finish()
