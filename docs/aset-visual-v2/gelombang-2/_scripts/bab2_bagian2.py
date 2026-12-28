#!/usr/bin/env python3
from bab2_dasar import *
import re

def v09():
 f=Fig("V-09_kinerja-indonesia-vs-6-pesaing","Kinerja Pariwisata Indonesia dan Enam Negara Pesaing",1800,1280)
 names=["Indonesia","Thailand","Malaysia","Singapura","Vietnam","Jepang","Korea Selatan"]
 arr={
 "Indonesia":(13886678,15386646),"Thailand":(35545714,32974321),"Malaysia":(37961485,42196892),
 "Singapura":(16526344,16912560),"Vietnam":(17583901,21168291),"Jepang":(36870148,42683837),"Korea Selatan":(16369629,18936562)}
 src=open("/workspace/persepsi-manca3/sekunder/raw/wef_ttdi2024.txt",encoding="utf-8").read().split("\n")[1960:2000]
 en={"Indonesia":"Indonesia","Thailand":"Thailand","Malaysia":"Malaysia","Singapura":"Singapore","Vietnam":"Viet Nam","Jepang":"Japan","Korea Selatan":"Korea, Rep."}
 tt={}
 for c in names:
  for l in src:
   if re.match(r"^"+re.escape(en[c])+r"\s+\d+\s",l):
    vals=l[len(en[c]):].split()
    tt[c]=(int(vals[0]),[float(x) for x in vals[1:]])
 pillars=[("Sumber daya alam",11),("Sumber daya budaya",12),("Daya saing harga",7),("Keberlanjutan lingkungan",14),
 ("SDM dan pasar tenaga kerja",3),("Kesiapan TIK",4),("Kesehatan dan kebersihan",2),("Layanan dan infrastruktur pariwisata",10)]
 f.text(56,125,"A. Kedatangan Wisatawan Internasional",21,600)
 f.legend([("2024",SLATE),("2025",BLUE)],56,160)
 L,R=190,650
 X=lambda v:L+v/50e6*(R-L)
 top=205;step=126
 for i,c in enumerate(names):
  y=top+i*step
  a,b=arr[c]
  star="*" if c=="Malaysia" else ("**" if c=="Thailand" else "")
  if c=="Korea Selatan":
   f.text(56,y+27,"Korea",16,400);f.text(56,y+47,"Selatan",16,400)
  else:f.text(56,y+37,c+star,16,700 if c=="Indonesia" else 400)
  f.rect(L,y+8,X(a)-L,27,SLATE)
  f.rect(L,y+39,X(b)-L,27,BLUE)
  f.text(X(a)+8,y+28,n(a/1e6,2),15,400,INK2)
  f.text(X(b)+8,y+59,n(b/1e6,2),15,600,INK)
  g=(b/a-1)*100
  f.text(L,y+88,"Pertumbuhan 2025: "+signed(g,1)+"%",14,400,INK2)
 f.line(L,top,L,top+step*7-35,"#64748B",1)
 f.text(L,top+step*7-8,"Juta kedatangan",15,400,INK2)

 f.line(704,110,704,1135,LIGHT,1)
 f.text(744,125,"B. Skor Pilar Indeks Pengembangan Pariwisata (TTDI) 2024",21,600)
 f.text(744,158,"Skala 1–7; peringkat TTDI 2024: Indonesia 22, Jepang 3, Singapura 13, Korea Selatan 14, Malaysia 35, Thailand 47, Vietnam 59.",15,400,INK2)

 for j,(p,idx) in enumerate(pillars):
  col=j%2;row=j//2
  x0=744+col*510
  y0=200+row*235
  f.text(x0,y0+18,p,17,600)
  f.line(x0,y0+29,x0+480,y0+29,RULE,1)
  bx=x0+112;bw=315
  for i,c in enumerate(names):
   y=y0+40+i*25
   v=tt[c][1][idx]
   f.text(bx-10,y+15,c,14,700 if c=="Indonesia" else 400,INK,"end")
   fill=BLUE if c=="Indonesia" else PG
   f.rect(bx,y+2,v/7*bw,17,fill,BLUE if c=="Indonesia" else SLATE,.7)
   f.text(bx+v/7*bw+7,y+15,n(v,2),13.5,700 if c=="Indonesia" else 400,INK)
  f.line(bx,y0+38,bx,y0+40+7*25-5,"#64748B",1)

 rows=[]
 for c in names:
  a,b=arr[c]
  r=dict(negara=c,kedatangan_2024=a,kedatangan_2025=b,pertumbuhan_2025_pct=round((b/a-1)*100,2),peringkat_ttdi_2024=tt[c][0])
  for p,idx in pillars:r["ttdi_"+p.lower().replace(" ","_")]=tt[c][1][idx]
  rows.append(r)
 f.save("*Malaysia mencakup wisatawan dan pengunjung harian. **Angka Thailand 2025 bersifat sementara. Definisi kedatangan berbeda antarnegara. Pada panel B, Indonesia ditandai dengan warna biru.",
 "BPS, Statistik Kunjungan Wisatawan Mancanegara 2025; MOTS Thailand; Tourism Malaysia; Singapore Tourism Board; VNAT/GSO Vietnam; JNTO Jepang; KTO Korea Selatan; WEF, Travel & Tourism Development Index 2024, diolah.",rows)

def market_legend(f,y=116):
 f.legend([("Pasar Utama",BLUE,"circle"),("Pasar Potensial",AMBER,"square")],56,y)

def v10():
 f=Fig("V-10_matriks-volume-nilai-15-negara","Matriks Volume dan Nilai 15 Negara Wisatawan Mancanegara, 2025",1600,1200)
 cs=countries()
 mx=statistics.median(c["v"] for c in cs);my=statistics.median(c["s"] for c in cs)
 f.legend([("Pasar Utama",BLUE,"circle")],56,116)
 f.circle(265,111,7,AMBER,"#8A6728",1.2);f.text(281,116,"Pasar Potensial",16,400,INK2)
 L,R,T,B=145,1535,160,1010
 lo,hi=math.log10(7000),math.log10(4500000)
 X=lambda v:L+(math.log10(v)-lo)/(hi-lo)*(R-L)
 Y=lambda v:B-(v-400)/(2200-400)*(B-T)
 f.rect(L,T,X(mx)-L,Y(my)-T,"#FCFCFD")
 f.rect(X(mx),T,R-X(mx),Y(my)-T,"#F7FAFD")
 f.rect(L,Y(my),X(mx)-L,B-Y(my),"#FFFFFF")
 f.rect(X(mx),Y(my),R-X(mx),B-Y(my),"#FCFCFD")
 for t in [10000,30000,100000,300000,1000000,3000000]:
  f.line(X(t),T,X(t),B,LIGHT,1)
  lab=n(t/1e6,0)+" juta" if t>=1e6 else n(t/1000)+" ribu"
  f.text(X(t),B+30,lab,15,400,INK2,"middle")
 for t in range(400,2201,200):
  f.line(L,Y(t),R,Y(t),LIGHT,1)
  f.text(L-14,Y(t)+5,n(t),15,400,INK2,"end")
 f.line(L,B,R,B,"#64748B",1);f.line(L,T,L,B,"#64748B",1)
 f.line(X(mx),T,X(mx),B,"#475569",1.5,"7 5")
 f.line(L,Y(my),R,Y(my),"#475569",1.5,"7 5")
 f.text((L+R)/2,B+59,"Jumlah kunjungan wisman (skala logaritmik)",16,600,INK,"middle")
 f.add(f'<text transform="translate(65 {(T+B)/2}) rotate(-90)" text-anchor="middle" font-family="{E.FAM}" font-size="16" font-weight="600" fill="{INK}">Pengeluaran per kunjungan (USD)</text>')
 f.text(L+14,T+28,"Volume rendah, pengeluaran tinggi",16,600,INK2,halo=True)
 f.text(R-14,T+28,"Volume tinggi, pengeluaran tinggi",16,600,INK2,"end",halo=True)
 f.text(L+14,B-15,"Volume rendah, pengeluaran rendah",16,600,INK2,halo=True)
 f.text(R-14,B-15,"Volume tinggi, pengeluaran rendah",16,600,INK2,"end",halo=True)

 maxv=max(c["value"] for c in cs)
 rad=lambda v:7+43*math.sqrt(v/maxv)
 # Use area proportional to value; minimum visibility handled by drawing outline.
 rad=lambda v:max(4.5,48*math.sqrt(v/maxv))
 f.obstacles=[]
 for c in sorted(cs,key=lambda c:-c["value"]):
  x,y=X(c["v"]),Y(c["s"]);r=rad(c["value"])
  if c["negara"] in MAIN:f.circle(x,y,r,BLUE,"#2B5F8A",1.4,'fill-opacity="0.62"')
  else:f.circle(x,y,r,AMBER,"#8A6728",1.4,'fill-opacity="0.68"')
 # legend markers: use circles for both in this chart
 f.e=[e for e in f.e]
 for c in cs:
  x,y=X(c["v"]),Y(c["s"]);r=rad(c["value"])
  f.obstacles.append((x-r*.8,y-r*.8,x+r*.8,y+r*.8,c["negara"]))
 manual={
 "Belanda":(-8,-43,"middle"),
 "Rusia":(-30,-4,"end"),
 "Jerman":(0,43,"middle"),
 "Prancis":(-45,-78,"middle"),
 "Amerika Serikat":(85,-65,"start"),
 "Inggris":(40,5,"start"),
 "Arab Saudi":(0,36,"middle"),
 }
 for c in sorted(cs,key=lambda c:c["value"]):
  name=c["negara"]
  if name in manual:
   dx,dy,an=manual[name]
   if name in ("Prancis","Amerika Serikat"):
    x,y=X(c["v"]),Y(c["s"]);r=rad(c["value"])
    if name=="Prancis":f.line(x-r*.35,y-r*.94,x+dx+12,y+dy+6,"#64748B",1)
    else:f.line(x+r*.65,y-r*.76,x+dx-5,y+dy-5,"#64748B",1)
   f.text(X(c["v"])+dx,Y(c["s"])+dy,name,16,600,INK,an,halo=True)
  else:
   f.auto_label(X(c["v"]),Y(c["s"]),name,rad(c["value"])*.85,16,600,(L+4,T+4,R-4,B-4))

 # bubble size legend in upper header area
 lx=650
 f.text(lx,116,"Nilai belanja:",16,400,INK2)
 lx+=110
 for val in [100,1000,2500]:
  rr=rad(val*1e6)
  # header space is limited vertically; draw small reference markers only if fit
 # place size legend below? use a compact inline representation
 f.text(lx-110,116,"",1)
 # remove previous size legend texts and rebuild with suitable placement
 while f.boxes and f.boxes[-1][4] in ("Nilai belanja:","",):
  f.boxes.pop()
 # The SVG elements are removed below by matching text content.
 f.e=[e for e in f.e if ">Nilai belanja:</text>" not in e and not e.endswith("></text>")]
 f.text(620,116,"Luas gelembung = nilai belanja",16,400,INK2)
 # Add reference values as text; actual reference circles are drawn in lower-left empty area.
 # Lower left quadrant has few points; put reference circles at bottom center-left later after visual check.
 rows=[]
 for c in cs:
  q=("Volume tinggi" if c["v"]>mx else "Volume rendah")+(", pengeluaran tinggi" if c["s"]>my else ", pengeluaran rendah")
  rows.append(dict(negara=c["negara"],kelompok_pasar=c["kelompok"],kunjungan_2024=c["v24"],pengeluaran_per_kunjungan_2024_usd=c["s24"],
   nilai_belanja_2024_usd_juta=round(c["v24"]*c["s24"]/1e6,2),kunjungan_2025=c["v"],pengeluaran_per_kunjungan_2025_usd=c["s"],
   nilai_belanja_2025_usd_juta=round(c["value"]/1e6,2),kuadran_2025=q,median_kunjungan_2025=mx,median_pengeluaran_2025_usd=my))
 # size legend inside plot: choose area around x 40k-100k, y 800-1100, likely empty
 cx=X(18000); 
 base_y=Y(1050)
 f.text(L+22,Y(1190),"Nilai belanja (USD juta)",15,600,INK2,halo=True)
 xx=L+65
 for val in [100,1000,2500]:
  rr=rad(val*1e6)
  xx+=rr
  f.circle(xx,Y(1000),rr,"none","#64748B",1.2)
  f.text(xx,Y(1000)+rr+20,n(val),14,400,INK2,"middle",halo=True)
  xx+=rr+38

 f.save("Nilai belanja = jumlah kunjungan × pengeluaran per kunjungan. Garis putus-putus menunjukkan median 15 negara: "+n(mx)+" kunjungan dan USD "+n(my,2)+" per kunjungan. Sumbu horizontal berskala logaritmik agar seluruh negara, termasuk Uni Emirat Arab, terbaca.",
 "BPS, Statistik Kunjungan Wisatawan Mancanegara 2025; BPS, Statistik Pengeluaran Wisatawan Mancanegara 2025, Lampiran 14, diolah.",rows)

def v11():
 from bab2_v11 import v11 as render_v11
 render_v11()

def v12():
 f=Fig("V-12_sebaran-wisnus-kelompok-pulau","Sebaran Perjalanan dan Nilai Belanja Wisatawan Nusantara menurut Kelompok Pulau, 2025",1600,1000)
 gs=list(DATA["groups"])
 f.defs.append(f'<pattern id="maluku" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="8" height="8" fill="{PG}"/><line x1="0" y1="0" x2="0" y2="8" stroke="{SLATE}" stroke-width="3"/></pattern>')
 cols=[AMBER,BLUE,SAGE,ROSE,SLATE,"url(#maluku)"]
 agg={g:[0.,0.,0.] for g in gs}
 for g,ps in DATA["groups"].items():
  for p in ps:
   d=DATA["prov"][p]
   agg[g][0]+=d["Lampiran 1"];agg[g][1]+=d["Lampiran 9"];agg[g][2]+=d["Lampiran 1"]*d["Lampiran 23"]*1000
 totals=[sum(agg[g][k] for g in gs) for k in range(3)]
 f.legend([(g,cols[i]) for i,g in enumerate(gs)],56,120)
 L,R=290,1544
 series=[("Perjalanan menurut","daerah asal"),("Perjalanan menurut","daerah tujuan"),("Nilai belanja menurut","daerah asal")]
 for k,(a,b) in enumerate(series):
  y=175+k*125
  f.text(56,y+35,a,18,600);f.text(56,y+59,b,18,600)
  x=L
  for i,g in enumerate(gs):
   share=agg[g][k]/totals[k]*100;w=share/100*(R-L)
   f.rect(x,y,w,82,cols[i],"#FFFFFF",1.5)
   if w>48:f.text(x+w/2,y+48,n(share,1)+"%",18,600,INK,"middle")
   x+=w
 for t in range(0,101,20):
  x=L+t/100*(R-L)
  f.line(x,535,x,542,RULE,1)
  f.text(x,563,str(t)+"%",14,400,INK2,"middle")
 # detailed table
 y0=620
 f.line(56,y0-30,1544,y0-30,INK,1)
 heads=["Kelompok pulau","Perjalanan menurut asal","Perjalanan menurut tujuan","Nilai belanja menurut asal"]
 positions=[56,760,1110,1544]
 for i,h in enumerate(heads):f.text(positions[i],y0,h,16,600,INK,"start" if i==0 else "end")
 f.line(56,y0+13,1544,y0+13,RULE,1)
 rows=[]
 for i,g in enumerate(gs):
  y=y0+43+i*36
  f.rect(56,y-14,18,18,cols[i],SLATE if i==5 else "none",.5)
  f.text(84,y,g,16,500)
  a,b,c=agg[g]
  f.text(760,y,f"{n(a/1e6,2)} juta ({n(a/totals[0]*100,1)}%)",16,400,INK,"end")
  f.text(1110,y,f"{n(b/1e6,2)} juta ({n(b/totals[1]*100,1)}%)",16,400,INK,"end")
  f.text(1544,y,f"Rp{n(c/1e12,2)} triliun ({n(c/totals[2]*100,1)}%)",16,400,INK,"end")
  f.line(56,y+11,1544,y+11,LIGHT,1)
  rows.append(dict(kelompok_pulau=g,perjalanan_asal_2025=int(a),pangsa_perjalanan_asal_pct=round(a/totals[0]*100,2),perjalanan_tujuan_2025=int(b),pangsa_perjalanan_tujuan_pct=round(b/totals[1]*100,2),nilai_belanja_asal_2025_rp_triliun=round(c/1e12,3),pangsa_nilai_belanja_pct=round(c/totals[2]*100,2)))
 f.save("Nilai belanja dihitung dari jumlah perjalanan dikalikan rata-rata pengeluaran per perjalanan menurut provinsi asal. Jumlah persentase dapat berbeda tipis dari 100% karena pembulatan.",
 "BPS, Statistik Wisatawan Nusantara 2025, Lampiran 1, 9, dan 23, diolah.",rows)

if __name__=="__main__":
 for code,fn in [("09",v09),("10",v10),("11",v11),("12",v12)]:
  if selected(code):fn()
 finish()
