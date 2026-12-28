#!/usr/bin/env python3
from bab3_dasar import *

def scores():
 out=[]
 d={norm(r["nama"]):r for r in DATA["dest"]}
 live={norm(r["nama_destinasi"]):r for r in js("klasifikasi"+"_kesiapan_destinasi"+"_v"+"1")["rows"]}
 for r in PRI:
  name=r["nama_destinasi"];sc=d[name]["skor"]
  m=re.search(r"skor 4A.*?(\d+,\d) / (\d+,\d) / (\d+,\d) / (\d+,\d); skor total (\d+,\d)",live[name]["penciri_destinasi"])
  vals=[float(x.replace(",",".")) for x in m.groups()]
  assert vals[:4]==sc,(name,vals,sc)
  assert abs(vals[4]-float(r["skor_4a"]))<.001
  assert live[name]["penetapan_tim"] in r["status_klasifikasi"]
  out.append(dict(nama=name,level=r["status_klasifikasi"],skor=sc,total=float(r["skor_4a"])))
 return out

def v28():
 f=F("V-28_skor-4a-13-destinasi-prioritas","Rincian Skor 4A pada 13 Destinasi Prioritas menurut Tingkat Kesiapan",1600)
 ds=scores()
 comps=[("Daya tarik",BLUE),("Amenitas",SAGE),("Aksesibilitas",AMBER),("Layanan pendukung",ROSE)]
 f.legend(comps)
 L=370;pw=250;gap=30
 f.text(56,158,"Destinasi",16,700)
 for j,(lab,col) in enumerate(comps):
  f.text(L+j*(pw+gap),158,lab,16,700)
 f.text(1510,158,"Total",16,700,INK,"middle")
 y=176;rows=[]
 for lev in LV:
  group=[d for d in ds if d["level"]==lev]
  f.rect(56,y,1488,36,LC[lev][1])
  f.text(70,y+24,f"{lev} ({len(group)} destinasi)",16,700)
  y+=36
  for d in group:
   f.text(70,y+36,d["nama"],16,500)
   for j,v in enumerate(d["skor"]):
    x=L+j*(pw+gap);bw=pw-60
    f.rect(x,y+17,bw,22,"#F1F5F9")
    f.rect(x,y+17,bw*v/100,22,comps[j][1])
    f.text(x+pw,y+34,n(v,1),15,500,INK,"end")
   f.text(1510,y+36,n(d["total"],1),18,700,INK,"middle")
   y+=56
   f.line(56,y,1544,y,LIGHT)
   rows.append(dict(destinasi=d["nama"],tingkat_kesiapan=lev,daya_tarik=d["skor"][0],amenitas=d["skor"][1],aksesibilitas=d["skor"][2],layanan_pendukung=d["skor"][3],skor_total=d["total"]))
 f.done(y,"Setiap batang menunjukkan skor aspek pada skala 0–100. Skor total merupakan rata-rata empat aspek: daya tarik, amenitas, aksesibilitas, dan layanan pendukung. Destinasi diurutkan sesuai tingkat kesiapan yang telah ditetapkan.",
 PED+"; "+REN+"; BPS; ulasan daring wisatawan, diolah.",rows)

def v29():
 f=F("V-29_matriks-kesiapan-4a-popularitas-destinasi","Matriks Kesiapan 4A dan Popularitas 13 Destinasi Prioritas",1600)
 ds=scores()
 sem={r["konsep_kata_kunci_en"]:r for r in js("semrush-dest")}
 keys={"Bali":["bali"],"Borobudur–Yogyakarta–Prambanan":["yogyakarta"],"Greater Jakarta":["jakarta"],"Kepulauan Riau":["batam","bintan"],"Bangka Belitung":["bangka belitung"],"Lombok–Gili Tramena":["lombok"],"Bromo–Tengger–Semeru":["mount bromo"],"Labuan Bajo":["labuan bajo"],"Manado–Likupang":["manado"],"Danau Toba":["lake toba"],"Raja Ampat":["raja ampat"],"Wakatobi":["wakatobi"],"Morotai":["morotai"]}
 for d in ds:
  rr=[r for r in DTW if norm(r["destinasi"])==d["nama"]]
  d["dtw"]=[DTWN.get(r["nama_dtw"],r["nama_dtw"]) for r in rr if r["kelas_wisman"] in ("Populer","Dikenal") or r["kelas_wisnus"] in ("Populer","Dikenal")]
  d["a"]=sum(float(sem[k]["wisman"]) for k in keys[d["nama"]])
  d["b"]=sum(float(sem[k]["wisnus"]) for k in keys[d["nama"]])
  d["vol"]=d["a"]+d["b"]
 # Destination-level search covers all 13 destinations; DTW counts remain in the side table.
 f.legend([(lev,LC[lev][0],"circle") for lev in LV])
 L,R,T,B=125,1030,165,935
 lo,hi=math.log10(5000),math.log10(3000000)
 X=lambda v:L+(math.log10(v)-lo)/(hi-lo)*(R-L)
 Y=lambda v:B-(v-25)/(80-25)*(B-T)
 mx=statistics.median(d["vol"] for d in ds);my=statistics.median(d["total"] for d in ds)
 f.rect(L,T,X(mx)-L,Y(my)-T,"#FFFBF2")
 f.rect(X(mx),T,R-X(mx),Y(my)-T,"#F5FBF8")
 f.rect(L,Y(my),X(mx)-L,B-Y(my),"#F8FAFC")
 f.rect(X(mx),Y(my),R-X(mx),B-Y(my),"#F5F9FD")
 for t,l in [(10000,"10.000"),(30000,"30.000"),(100000,"100.000"),(300000,"300.000"),(1000000,"1.000.000"),(3000000,"3.000.000")]:
  f.line(X(t),T,X(t),B,LIGHT)
  f.text(X(t),B+27,l,14,400,INK2,"middle")
 for t in range(30,81,10):
  f.line(L,Y(t),R,Y(t),LIGHT)
  f.text(L-12,Y(t)+5,str(t),15,400,INK2,"end")
 f.line(X(mx),T,X(mx),B,INK2,1.5,"7 5");f.line(L,Y(my),R,Y(my),INK2,1.5,"7 5")
 f.rect(L,T,R-L,B-T,"none","#64748B")
 f.text((L+R)/2,B+57,"Volume pencarian bulanan nama destinasi, wisatawan mancanegara dan nusantara (skala logaritmik)",15,600,INK,"middle")
 f.add(f'<text transform="translate(65 {(T+B)/2}) rotate(-90)" text-anchor="middle" font-family="{E.FAM}" font-size="16" font-weight="600" fill="{INK}">Skor total kesiapan 4A (0–100)</text>')
 f.text(L+14,T+28,"Kesiapan lebih tinggi, pencarian lebih rendah",15,600,INK2,halo=True)
 f.text(R-14,T+28,"Kesiapan lebih tinggi, pencarian lebih tinggi",15,600,INK2,"end",halo=True)
 f.text(L+14,B-15,"Kesiapan lebih rendah, pencarian lebih rendah",15,600,INK2,halo=True)
 f.text(R-14,B-15,"Kesiapan lebih rendah, pencarian lebih tinggi",15,600,INK2,"end",halo=True)
 f.obstacles=[]
 for d in ds:
  x,y=X(d["vol"]),Y(d["total"])
  f.circle(x,y,10,LC[d["level"]][0],INK2,1.2)
  f.obstacles.append((x-12,y-12,x+12,y+12,d["nama"]))
 for d in ds:
  lab="Borobudur–Yogyakarta" if d["nama"].startswith("Borobudur") else d["nama"]
  f.auto_label(X(d["vol"]),Y(d["total"]),lab,11,15,500,(L+5,T+38,R-5,B-30))
 # side table
 x=1060
 f.text(x,181,"Rincian Destinasi",18,700)
 f.rect(x,198,484,58,PG)
 f.cell(x,198,244,58,"Destinasi",14,700,pad=8)
 f.cell(x+244,198,120,58,"Pencarian per Bulan",14,700,INK,"middle",pad=6)
 f.cell(x+364,198,120,58,"DTW Populer/ Dikenal",14,700,INK,"middle",pad=6)
 y=256;rows=[]
 for d in ds:
  f.rect(x,y+20,9,9,LC[d["level"]][0])
  lab="Borobudur–Yogyakarta–Prambanan" if d["nama"].startswith("Borobudur") else d["nama"]
  f.cell(x+12,y,232,50,lab,14,500,pad=6)
  f.cell(x+244,y,120,50,n(d["vol"]),14,400,INK,"middle",pad=4)
  f.cell(x+364,y,120,50,str(len(d["dtw"])) if d["dtw"] else "—",14,400,INK,"middle",pad=4)
  y+=50;f.line(x,y,1544,y,LIGHT)
  rows.append(dict(destinasi=d["nama"],tingkat_kesiapan=d["level"],skor_total_4a=d["total"],kata_kunci_destinasi="; ".join(keys[d["nama"]]),pencarian_bulanan_wisman=int(d["a"]),pencarian_bulanan_wisnus=int(d["b"]),pencarian_bulanan_gabungan=int(d["vol"]),jumlah_dtw_populer_atau_dikenal=len(d["dtw"]) if d["dtw"] else "",dtw_populer_atau_dikenal="; ".join(d["dtw"]),kuadran=("Kesiapan lebih tinggi" if d["total"]>=my else "Kesiapan lebih rendah")+", "+("pencarian lebih tinggi" if d["vol"]>=mx else "pencarian lebih rendah")))
 f.done(B+60,f"Garis putus-putus menunjukkan median 13 destinasi: skor 4A {n(my,1)} dan {n(mx)} pencarian per bulan. Volume pencarian nama destinasi digunakan agar seluruh 13 destinasi dapat dibandingkan; Kepulauan Riau merupakan jumlah Batam dan Bintan. Tanda — berarti tidak ada daya tarik wisata destinasi tersebut dalam daftar 18 daya tarik yang diklasifikasikan. DTW = daya tarik wisata; dihitung satu kali apabila Populer atau Dikenal pada sekurang-kurangnya satu pasar.",
 "Semrush, volume pencarian bulanan, Desember 2026; "+PED+"; "+REN+", diolah.",rows)

def v31():
 f=F("V-31_tabel-kesiapan-18-destinasi","Ringkasan Kesiapan dan Arah Promosi Destinasi Prioritas dan Alternatif",1600)
 ds=scores()
 info={
 "Bali":("Skor total tertinggi; 41 rute internasional terjadwal (November–Desember 2026)","Pertimbangkan untuk memperluas pasar dan segmen melalui kampanye nasional dan internasional bersama maskapai serta agen perjalanan."),
 "Borobudur–Yogyakarta–Prambanan":("Situs Warisan Dunia Borobudur dan Prambanan","Pertimbangkan untuk memperkuat posisi wisata budaya melalui pameran, promosi digital, dan paket bersama mitra perjalanan."),
 "Greater Jakarta":("Aksesibilitas tertinggi (88,8); pintu masuk perjalanan, wisata kota, dan MICE","Pertimbangkan untuk mengembangkan promosi wisata kota dan MICE serta paket lanjutan ke destinasi lain."),
 "Kepulauan Riau":("Akses dan amenitas relatif baik; skor daya tarik 23,1","Pertimbangkan promosi bertahap bagi pasar lintas batas yang telah menjadi sumber kunjungan."),
 "Bangka Belitung":("UNESCO Global Geopark Belitong; Kawasan Ekonomi Khusus Tanjung Kelayang","Pertimbangkan promosi selektif wisata bahari dan geopark sesuai kapasitas layanan."),
 "Lombok–Gili Tramena":("Daya tarik bahari dan pegunungan; terdapat keluhan kebersihan pada ulasan","Pertimbangkan promosi bertahap; penanganan kebersihan dapat dikoordinasikan dengan pemerintah daerah dan pengelola."),
 "Bromo–Tengger–Semeru":("Ikon alam; aksesibilitas 35,6","Pertimbangkan promosi wisata alam dan petualangan dengan informasi akses yang jelas."),
 "Labuan Bajo":("Taman Nasional Komodo (Warisan Dunia); amenitas 24,4","Pertimbangkan promosi selektif bagi segmen premium dan penyelam sesuai kapasitas destinasi."),
 "Manado–Likupang":("Rute langsung dari Asia Timur; amenitas 27,6","Pertimbangkan promosi bertahap wisata bahari bagi pasar Asia Timur bersama mitra perjalanan."),
 "Danau Toba":("UNESCO Global Geopark Kaldera Toba; amenitas 21,7","Pertimbangkan perjalanan pengenalan bagi media dan industri serta promosi bersama melalui Medan."),
 "Raja Ampat":("UNESCO Global Geopark; belum ada rute internasional terjadwal","Pertimbangkan promosi terbatas bagi penyelam dan pencinta alam dengan memperhatikan daya dukung."),
 "Wakatobi":("Wisata bahari; belum ada rute internasional terjadwal","Pertimbangkan pengenalan terbatas bagi penyelam melalui media milik sendiri dan penyelenggara perjalanan khusus."),
 "Morotai":("Kawasan Ekonomi Khusus; skor daya tarik 12,2","Pertimbangkan untuk membangun pengenalan awal secara bertahap bersama pemerintah daerah.")}
 headers=["Destinasi","Skor 4A","Penciri Destinasi","Pertimbangan Arah Promosi"]
 widths=[330,110,480,568]
 vals=[];rows=[];groups={}
 for lev in LV:
  groups[len(vals)]=(lev,LC[lev][1])
  for d in ds:
   if d["level"]!=lev:continue
   a,b=info[d["nama"]]
   vals.append([d["nama"],n(d["total"],1),a,b])
   rows.append(dict(destinasi=d["nama"],kelompok="Destinasi Prioritas Kemenpar",tingkat_kesiapan=lev,skor_4a=d["total"],penciri=a,arah_promosi=b))
 alt={
 "Medan":("Sumatera Utara; 16 DTW; pintu masuk menuju Danau Toba","Dapat dipertimbangkan sebagai pintu masuk dalam paket perjalanan bersama Danau Toba."),
 "Tana Toraja (Kete Kesu)":("Sulawesi Selatan; 13 DTW; wisata budaya","Dapat dipertimbangkan bagi peminat budaya, dengan akses melalui Makassar."),
 "Pulau Weh (Sabang)":("Aceh; 1 DTW; wisata bahari","Dapat dipertimbangkan bagi peminat wisata bahari dan penyelaman."),
 "TN Teluk Cenderawasih":("Papua Barat / Tengah; 1 DTW; wisata bahari","Dapat dipertimbangkan bagi wisata bahari dan alam dalam kelompok terbatas."),
 "Derawan":("Kalimantan Timur; kawasan bahari","Dapat dipertimbangkan bagi peminat wisata bahari minat khusus.")}
 groups[len(vals)]=("Destinasi Alternatif — rekomendasi tim; tingkat kesiapan belum ditetapkan",PR)
 for r in DEST[13:18]:
  name=r["nama_destinasi"];a,b=alt[name]
  vals.append([name,"—",a,b])
  rows.append(dict(destinasi=name,kelompok="Destinasi Alternatif",tingkat_kesiapan="Belum ditetapkan",skor_4a="",penciri=a,arah_promosi=b))
 y=table(f,112,widths,headers,vals,15.5,["start","middle","start","start"],None,groups,minh=58,headh=52)
 f.done(y,"DTW = daya tarik wisata; MICE = pertemuan, perjalanan insentif, konferensi, dan pameran. Lima destinasi alternatif belum memiliki skor 4A; arah promosinya merupakan opsi awal untuk dipertimbangkan. Kota populer non-prioritas (Bandung, Semarang, Surabaya, Malang, Solo / Surakarta, Makassar, Padang & Bukittinggi, dan Bogor) tidak termasuk dalam 18 destinasi pada tabel ini.",
 PED+"; "+REN+"; BPS, Statistik Wisatawan Nusantara 2025, diolah.",rows,(["Destinasi","Tingkat Kesiapan","Skor 4A","Penciri Destinasi","Pertimbangan Arah Promosi"],[[r["destinasi"],r["tingkat_kesiapan"],v[1],v[2],v[3]] for r,v in zip(rows,vals)]))

def dtw_dest(s):
 s=norm(s)
 return s.replace("Toraja (Kete Kesu), di luar 13 destinasi prioritas","Tana Toraja (Kete Kesu)").replace("Derawan, di luar 13 destinasi prioritas","Derawan")

def v33():
 f=F("V-33_spektrum-popularitas-dtw","Spektrum Popularitas Daya Tarik Wisata pada Pasar Mancanegara dan Nusantara",1600)
 y=112;rows=[]
 for seg,title in [("wisman","Wisatawan Mancanegara"),("wisnus","Wisatawan Nusantara")]:
  top=max(DTW,key=lambda r:int(r["vol_"+seg]));mx=int(top["vol_"+seg])
  f.text(56,y+25,title,22,700)
  f.text(1544,y+25,f"Acuan: {top['nama_dtw']} — {n(mx)} pencarian per bulan",16,400,INK2,"end")
  y+=43
  w=(1488-32)/3
  maxlines=0
  cols=[]
  for k,cl in enumerate(["Populer","Dikenal","Tumbuh"]):
   rr=sorted([r for r in DTW if r["kelas_"+seg]==cl],key=lambda r:-int(r["vol_"+seg]))
   cols.append(rr);maxlines=max(maxlines,len(rr))
  hh=82+maxlines*34+12
  for k,cl in enumerate(["Populer","Dikenal","Tumbuh"]):
   x=56+k*(w+16);rr=cols[k]
   f.rect(x,y,w,hh,"#FFFFFF",RULE)
   f.rect(x,y,w,76,PC[cl][1])
   f.text(x+18,y+31,f"{cl} ({len(rr)})",20,700)
   if cl=="Populer":desc=f"≥ 10% dari acuan  |  ≥ {n(math.ceil(mx*.1))}"
   elif cl=="Dikenal":desc=f"1% hingga < 10%  |  {n(math.ceil(mx*.01))}–{n(math.ceil(mx*.1)-1)}"
   else:desc=f"< 1% dari acuan  |  < {n(math.ceil(mx*.01))}"
   f.text(x+18,y+59,desc,15,400,INK2)
   for j,r in enumerate(rr):
    yy=y+76+j*34
    name=DTWN.get(r["nama_dtw"],r["nama_dtw"])
    if seg=="wisnus" and name=="Kepulauan Gili":name+=" *"
    v=int(r["vol_"+seg])
    f.text(x+18,yy+24,name,16,500)
    f.text(x+w-18,yy+24,f"{n(v)}  ({n(v/mx*100,2)}%)",15,400,INK2,"end")
    if j<len(rr)-1:f.line(x+18,yy+34,x+w-18,yy+34,LIGHT)
    rows.append(dict(pasar=title,daya_tarik_wisata=DTWN.get(r["nama_dtw"],r["nama_dtw"]),kelas_popularitas=cl,pencarian_bulanan=v,acuan=top["nama_dtw"],persentase_terhadap_acuan=round(v/mx*100,2)))
  y+=hh+32
 f.done(y-32,"Ambang dihitung terpisah untuk setiap pasar terhadap daya tarik wisata dengan volume pencarian tertinggi. Angka dalam kurung pada daftar menunjukkan persentase terhadap acuan. Data mancanegara mencakup 14 pasar; data nusantara mencakup Indonesia. * Kata kunci \"pulau gili\" pada pasar nusantara merupakan anomali dan tetap dihitung sesuai data tercatat.",
 "Semrush, rata-rata volume pencarian bulanan, Desember 2026; "+PED+", diolah.",rows)

def v34():
 f=F("V-34_tabel-klasifikasi-popularitas-18-dtw","Klasifikasi Popularitas 18 Daya Tarik Wisata pada Pasar Mancanegara dan Nusantara",1600)
 headers=["Daya Tarik Wisata","Destinasi","Pencarian Wisman","% Acuan Wisman","Kelas Wisman","Pencarian Wisnus","% Acuan Wisnus","Kelas Wisnus"]
 widths=[210,330,150,140,150,150,140,218]
 # sum check later
 vals=[];rows=[]
 ma=max(int(r["vol_wisman"]) for r in DTW);mb=max(int(r["vol_wisnus"]) for r in DTW)
 for r in DTW:
  name=DTWN.get(r["nama_dtw"],r["nama_dtw"]);a=int(r["vol_wisman"]);b=int(r["vol_wisnus"])
  dest=dtw_dest(r["destinasi"])
  vals.append([name+(" *" if name=="Kepulauan Gili" else ""),dest,n(a),n(a/ma*100,2)+"%",r["kelas_wisman"],n(b),n(b/mb*100,2)+"%",r["kelas_wisnus"]])
  for seg,v,m in [("wisman",a,ma),("wisnus",b,mb)]:
   rows.append(dict(daya_tarik_wisata=name,destinasi=dest,pasar="Wisatawan mancanegara" if seg=="wisman" else "Wisatawan nusantara",pencarian_bulanan=v,persentase_terhadap_acuan=round(v/m*100,2),kelas_popularitas=r["kelas_"+seg],catatan='Anomali kata kunci "pulau gili"; tetap dihitung sesuai data tercatat' if seg=="wisnus" and name=="Kepulauan Gili" else ""))
 assert sum(widths)==1488,sum(widths)
 def fill(i,j):
  if j in (4,7):return PC[vals[i][j]][1]
 y=table(f,112,widths,headers,vals,15,["start","start","end","end","middle","end","end","middle"],fill,minh=45,headh=64)
 f.done(y,"Populer: sekurang-kurangnya 10% dari volume tertinggi; Dikenal: 1% hingga kurang dari 10%; Tumbuh: kurang dari 1%. Acuan wisman adalah Ubud (124.290), acuan wisnus adalah Dieng (301.000). * Anomali kata kunci \"pulau gili\": pencarian pada pasar wisnus hanya 590 per bulan, jauh di bawah \"lombok\" (110.000) dan pencarian Gili pada pasar wisman (35.910). Wisnus kemungkinan memakai nama lain, seperti \"gili trawangan\"; angka tetap dihitung sesuai data tercatat.",
 "Semrush, rata-rata volume pencarian bulanan, Desember 2026; "+PED+", diolah.",rows,(headers,vals))

if __name__=="__main__":run(globals())
