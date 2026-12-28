#!/usr/bin/env python3
from bab2_dasar import *

def v04():
 f=Fig("V-04_capaian-indikator-kinerja-2025","Capaian Indikator Kinerja Pariwisata 2025 terhadap Target Renstra",1600,1180)
 f.defs.append(f'<pattern id="rentang" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><rect width="8" height="8" fill="{PG}"/><line x1="0" y1="0" x2="0" y2="8" stroke="{SLATE}" stroke-width="4"/></pattern>')
 # label, unit, low, high, actual, decimals, target text
 d=[
 ("Kunjungan wisman","juta kunjungan",14,15,15.386646,2,"14,0–15,0"),
 ("Perjalanan wisnus","juta perjalanan",1084,1084,1200.332559,2,"1.084"),
 ("Devisa pariwisata","USD miliar",17.1,18.3,18.28,2,"17,1–18,3"),
 ("Pengeluaran per kunjungan wisman","USD",1220,1220,1267.07,2,"1.220"),
 ("Kontribusi pariwisata terhadap PDB","persen",4.2,4.3,3.97,2,"4,2–4,3"),
 ("BAI total","indeks",2.5,2.5,3.32,2,"2,5"),
 ("BAI mancanegara","indeks",2.5,2.5,2.49,2,"2,5"),
 ]
 f.legend([("Target Renstra (batas bawah)",SLATE),("Rentang hingga batas atas target","url(#rentang)"),("Realisasi 2025",BLUE)])
 L,R=400,1110;top=190;step=112
 X=lambda v:L+v/140*(R-L)
 bottom=top+step*len(d)-12
 for t in range(0,141,20):
  f.line(X(t),top-12,X(t),bottom,LIGHT if t else "#64748B",1)
  f.text(X(t),bottom+28,n(t)+"%",15,400,INK2,"middle")
 f.text((L+R)/2,bottom+55,"Indeks terhadap batas bawah target (100%)",15,400,INK2,"middle")
 f.text(1200,top-25,"Target",16,600,INK,"middle")
 f.text(1320,top-25,"Realisasi",16,600,INK,"middle")
 f.text(1470,top-25,"Capaian",16,600,INK,"middle")
 rows=[]
 for i,(lab,unit,lo,hi,a,dec,tt) in enumerate(d):
  y=top+i*step
  f.text(56,y+30,lab,18,600)
  f.text(56,y+54,unit,15,400,INK2)
  f.rect(L,y+5,X(100)-L,29,SLATE)
  if hi>lo:f.rect(X(100),y+5,X(hi/lo*100)-X(100),29,"url(#rentang)",SLATE,.8)
  f.rect(L,y+38,X(a/lo*100)-L,29,BLUE)
  c1=a/hi*100;c2=a/lo*100
  cap=n(c1,1)+"%" if lo==hi else n(c1,1)+"–"+n(c2,1)+"%"
  f.text(1200,y+43,tt,17,400,INK,"middle")
  f.text(1320,y+43,n(a,dec),17,600,INK,"middle")
  f.text(1470,y+43,cap,17,600,INK,"middle")
  if i<len(d)-1:f.line(56,y+step-19,1544,y+step-19,LIGHT,1)
  rows.append(dict(indikator=lab,satuan=unit,target_bawah=lo,target_atas=hi,realisasi_2025=a,capaian_terhadap_batas_atas_pct=round(c1,2),capaian_terhadap_batas_bawah_pct=round(c2,2)))
 # redraw 100 line on top? would cross labels. leave grid.
 f.save("Setiap indikator dinormalkan terhadap batas bawah target Renstra (=100%); nilai asli dicantumkan pada kolom di sebelah kanan. Segmen acuan target BAI belum ditegaskan dalam Renstra, sehingga BAI total dan BAI mancanegara ditampilkan terpisah. Indikator tanpa nilai target tidak ditampilkan.",
 "BPS, 2025; Renstra Kementerian Pariwisata 2025–2029; Renstra Deputi Bidang Pemasaran 2025–2029; Laporan BAI 2025, diolah.",rows)

def v05():
 f=Fig("V-05_kunjungan-pengeluaran-wisman-2019-2025","Kunjungan dan Pengeluaran per Kunjungan Wisatawan Mancanegara, 2019–2025",1600,900)
 years=list(range(2019,2026))
 vis=[16106954,4052923,1557530,5889031,11677825,13886678,15386646]
 sp=[1145.64,2165.02,3097.41,1448.01,1625.36,1391.85,1267.07]
 L,R,T,B=145,1435,190,730
 X=lambda i:L+45+i*(R-L-90)/6
 Y=lambda v:B-v/20*(B-T)
 Y2=lambda v:B-v/4000*(B-T)
 f.legend([("Kunjungan wisman, juta (sumbu kiri)",BLUE,"line"),("Pengeluaran per kunjungan, USD (sumbu kanan)",ROSE,"dash")])
 f.rect(X(1)-55,T,X(2)-X(1)+110,B-T,"#F8FAFC")
 f.text((X(1)+X(2))/2,T+28,"Masa pembatasan perjalanan akibat pandemi",15,400,INK2,"middle")
 for k in range(5):
  v=k*5;y=Y(v)
  f.line(L,y,R,y,LIGHT if k else "#64748B",1)
  f.text(L-16,y+5,n(v),16,400,INK2,"end")
  f.text(R+16,y+5,n(k*1000),16,400,INK2,"start")
 f.text(L,T-22,"Juta kunjungan",16,600)
 f.text(R,T-22,"USD per kunjungan",16,600,INK,"end")
 for i,yr in enumerate(years):f.text(X(i),B+34,str(yr),17,600 if yr>=2024 else 400,INK,"middle")
 p1=" ".join(f"{X(i):.1f},{Y(v/1e6):.1f}" for i,v in enumerate(vis))
 p2=" ".join(f"{X(i):.1f},{Y2(v):.1f}" for i,v in enumerate(sp))
 f.add(f'<polyline points="{p1}" fill="none" stroke="{BLUE}" stroke-width="4"/>')
 f.add(f'<polyline points="{p2}" fill="none" stroke="{ROSE}" stroke-width="4" stroke-dasharray="12 6"/>')
 for i in range(7):
  x=X(i);y=Y(vis[i]/1e6);y2=Y2(sp[i])
  f.circle(x,y,7,BLUE,"#2B5F8A",1.5)
  f.square(x,y2,6.5,ROSE,"#9D5874")
  # visits below in 2020-2021, above otherwise
  if i in (0,):
   f.text(x,y-18,n(vis[i]/1e6,2),17,600,INK,"middle",halo=True)
   f.text(x,y2+32,n(sp[i],2),17,500,INK,"middle",halo=True)
  elif i in (1,2):
   f.text(x,y+32,n(vis[i]/1e6,2),17,600,INK,"middle",halo=True)
   f.text(x,y2-20,n(sp[i],2),17,500,INK,"middle",halo=True)
  else:
   f.text(x,y+34,n(vis[i]/1e6,2),17,600,INK,"middle",halo=True)
   f.text(x,y2-20,n(sp[i],2),17,500,INK,"middle",halo=True)
 rows=[dict(tahun=yr,kunjungan_wisman=vis[i],pengeluaran_per_kunjungan_usd=sp[i]) for i,yr in enumerate(years)]
 f.save("Kunjungan 2024 menggunakan angka revisi BPS (13.886.678 kunjungan). Pengeluaran per kunjungan pada 2020–2021 dipengaruhi pembatasan perjalanan dan jumlah kunjungan yang sangat kecil, sehingga kurang tepat untuk dibandingkan.",
 "BPS, Statistik Kunjungan Wisatawan Mancanegara 2025; BPS, Statistik Pengeluaran Wisatawan Mancanegara 2019–2025, diolah.",rows)

def v06():
 f=Fig("V-06_target-realisasi-wisnus-2020-2025","Target dan Realisasi Perjalanan Wisatawan Nusantara, 2020–2025",1600,900)
 years=list(range(2020,2026))
 target=[120,198,633,1200,1250,1084]
 real=[524.57,613.30,734.86,839.67,1021.08,1200.33]
 L,R,T,B=130,1530,170,700
 Y=lambda v:B-v/1500*(B-T)
 step=(R-L)/6
 X=lambda i:L+step*(i+.5)
 f.legend([("Realisasi perjalanan wisnus",BLUE),("Target perjalanan wisnus",ROSE,"line")])
 for t in range(0,1501,300):
  f.line(L,Y(t),R,Y(t),LIGHT if t else "#64748B",1)
  f.text(L-16,Y(t)+5,n(t),16,400,INK2,"end")
 f.text(L,T-15,"Juta perjalanan",16,600)
 for i in range(6):
  f.rect(X(i)-62,Y(real[i]),124,B-Y(real[i]),PB,BLUE,1)
  f.text(X(i),B+32,str(years[i]),17,600 if years[i]>=2024 else 400,INK,"middle")
 f.add('<polyline points='+'"'+" ".join(f"{X(i):.1f},{Y(t):.1f}" for i,t in enumerate(target))+f'" fill="none" stroke="{ROSE}" stroke-width="3.5"/>')
 rows=[]
 for i in range(6):
  x=X(i);yr=Y(real[i]);yt=Y(target[i])
  f.square(x,yt,7,ROSE,"#9D5874")
  if real[i]>=target[i]:
   f.text(x,yr-14,n(real[i],2),17,600,INK,"middle",halo=True)
   # target inside bar
   if abs(yt-yr)<45:
    f.text(x+15,yt+5,"",15)
   f.text(x,yt+(43 if years[i]==2022 else 29),"Target "+n(target[i]),15,500,INK,"middle",halo=True)
  else:
   f.text(x,yt-17,"Target "+n(target[i]),15,500,INK,"middle",halo=True)
   f.text(x,yr+29,n(real[i],2),17,600,INK,"middle",halo=True)
  cap=real[i]/target[i]*100
  f.text(x,B+60,"Capaian "+n(cap,1)+"%",15,400,INK2,"middle")
  rows.append(dict(tahun=years[i],target_juta_perjalanan=target[i],realisasi_juta_perjalanan=real[i],capaian_pct=round(cap,1)))
 f.save("Capaian adalah realisasi dibagi target pada tahun yang sama. Target 2020–2024 mengacu pada Renstra periode sebelumnya, sedangkan target 2025 mengacu pada Renstra Kementerian Pariwisata 2025–2029.",
 "BPS, Statistik Wisatawan Nusantara 2020–2025; Renstra Kementerian Pariwisata 2020–2024 dan 2025–2029, diolah.",rows)

def v07():
 f=Fig("V-07_bai-2025-per-negara","Indeks Kesadaran Merek Pariwisata Indonesia 2025 per Negara",1600,1120)
 raw=json.load(open(OUT+"/_data/bai.json",encoding="utf-8"))["rows"]
 d=sorted([("Inggris" if r["negara"]=="Inggris Raya" else r["negara"],float(r["bai_skor"]),r["n_responden"]) for r in raw],key=lambda x:(-x[1],x[0]))
 f.legend([("Pasar Utama",BLUE,"circle"),("Pasar Potensial",AMBER,"square"),("Rata-rata mancanegara (2,49)",INK2,"dash")])
 L,R,T=340,1450,185;step=55;B=T+step*len(d)-15
 X=lambda v:L+v/4*(R-L)
 for k in range(9):
  v=k*.5
  f.line(X(v),T-25,X(v),B,LIGHT if k else "#64748B",1)
  f.text(X(v),B+28,n(v,1),15,400,INK2,"middle")
 f.text((L+R)/2,B+54,"Indeks Kesadaran Merek (BAI)",15,400,INK2,"middle")
 f.line(X(2.49),T-30,X(2.49),B,INK2,1.6,"7 5")
 f.text(X(2.49),T-38,"Rata-rata mancanegara 2,49",15,600,INK,"middle")
 rows=[]
 for i,(c,v,resp) in enumerate(d):
  y=T+i*step+10
  rank=1+sum(1 for z in d if z[1]>v)
  f.text(56,y+6,str(rank),16,400,INK2)
  f.text(95,y+6,c,18,500)
  col=BLUE if c in MAIN else AMBER
  f.line(L,y,X(v),y,col,4)
  f.marker(X(v),y,10,c)
  lx=X(v)+22
  if X(v)<X(2.49) and X(v)+22+E.tw(n(v,2),17,600)>X(2.49)-5:
   lx=X(2.49)+12
  f.text(lx,y+6,n(v,2),17,600,INK,halo=True)
  rows.append(dict(peringkat=rank,negara=c,kelompok_pasar="Pasar Utama" if c in MAIN else "Pasar Potensial",bai_2025=v,jumlah_responden=resp,rata_rata_mancanegara=2.49))
 f.save("Survei BAI 2025 mencakup 14 dari 15 negara fokus; Rusia belum memiliki data BAI. Sampel Uni Emirat Arab relatif kecil (121 responden). Australia dan Belanda memiliki nilai yang sama.",
 "Kementerian Pariwisata, Laporan Brand Awareness Index (BAI) 2025, Tabel 6.4 dan Gambar 6.29; Satu Data Kementerian Pariwisata.",rows)

def v08():
 f=Fig("V-08_perubahan-bai-2024-2025","Perubahan Indeks Kesadaran Merek, 2024–2025",1600,1120)
 d=[("India",2.38,3.08,BLUE),("Tiongkok",2.08,2.67,SAGE),("Australia",2.11,2.03,ROSE)]
 L,R,T,B=440,1080,190,900
 Y=lambda v:B-(v-1.5)/(3.5-1.5)*(B-T)
 f.legend([("Meningkat",BLUE,"line"),("Menurun",ROSE,"line")])
 # fix legend: use neutral description
 f.e=f.e[:2];f.boxes=f.boxes[:1]
 f.legend([("India",BLUE,"line"),("Tiongkok",SAGE,"line"),("Australia",ROSE,"line")])
 for k in range(9):
  v=1.5+k*.25
  f.line(300,Y(v),1210,Y(v),LIGHT,1)
  f.text(280,Y(v)+5,n(v,2),15,400,INK2,"end")
 for x,yr in [(L,"2024"),(R,"2025")]:
  f.line(x,T-15,x,B+10,RULE,1.2)
  f.text(x,T-35,yr,22,700,INK,"middle")
 f.text(1280,T-35,"Perubahan",18,600,INK,"start")
 rows=[]
 for c,a,b,col in d:
  f.line(L,Y(a),R,Y(b),col,6,extra='stroke-linecap="round"')
  f.circle(L,Y(a),11,col,"#FFFFFF",2)
  f.circle(R,Y(b),11,col,"#FFFFFF",2)
  ya=Y(a)+6;yb=Y(b)+6
  if c=="Australia":ya-=10
  if c=="Tiongkok":ya+=12
  f.text(L-25,ya,f"{c}  {n(a,2)}",19,600,INK,"end",halo=True)
  f.text(R+25,yb,f"{n(b,2)}  {c}",19,600,INK,"start",halo=True)
  delta=b-a
  f.text(1280,yb,signed(delta,2)+" poin",18,600)
  rows.append(dict(negara=c,bai_2024=a,bai_2025=b,perubahan_poin=round(delta,2)))
 f.save("Perbandingan antartahun bersifat indikatif karena sampel dan kriteria responden berbeda: survei 2024 mencakup 6.400 responden di 3 negara, sedangkan survei 2025 mencakup 36.747 responden di 14 negara serta pasar nusantara. Sumbu vertikal dimulai pada 1,50.",
 "Renstra Deputi Bidang Pemasaran 2025–2029, hlm. 9; Kementerian Pariwisata, Laporan BAI 2025, hlm. 34 dan 50, diolah.",rows)

if __name__=="__main__":
 for code,fn in [("04",v04),("05",v05),("06",v06),("07",v07),("08",v08)]:
  if selected(code):fn()
 finish()
