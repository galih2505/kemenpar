#!/usr/bin/env python3
from bab3_dasar import *

def v35():
 f=F("V-35_diagram-alur-4-langkah-strategi","Alur Empat Langkah Perumusan Strategi Pemasaran Pariwisata",1600)
 steps=[
 ("Pencocokan Produk dan Pasar","Minat wisatawan dicocokkan dengan daya tarik destinasi dan tingkat kesiapannya."),
 ("Aktivitas menurut Tahap Funnel","Aktivitas disesuaikan dengan tahap Inspirasi, Pertimbangan, Konversi, dan Advokasi."),
 ("Kanal Promosi","Kanal dipilih untuk menyampaikan pesan dan mengarahkan calon wisatawan ke informasi serta pemesanan."),
 ("Kanal Distribusi","Wisatawan memperoleh akses pemesanan melalui kanal langsung dan kanal mitra.")]
 left=56;labw=190;gap=30;x0=left+labw+16
 w=(1544-x0-3*gap)/4
 a=[
 "Lima Minat Utama dan sembilan Minat Potensial dicocokkan dengan destinasi bagi 15 negara fokus.",
 "Contoh: Malaysia dan Singapura pada Konversi dan Advokasi; Tiongkok pada Inspirasi dan Pertimbangan.",
 "Media sosial, mesin pencari, kreator konten, pameran, dan perjalanan pengenalan dalam bahasa pasar sasaran.",
 "Situs resmi dan Badan Pelaksana Otorita; agen perjalanan daring, maskapai, serta agen dan penyelenggara perjalanan."]
 b=[
 "Empat Minat Utama dicocokkan dengan destinasi bagi 38 provinsi asal; kuliner dan edukasi menyertai kegiatan lain.",
 "Contoh: lima provinsi Pasar Utama pada Pertimbangan dan Konversi untuk perjalanan jarak dekat.",
 "Media sosial, kreator lokal, bursa perjalanan, dan kegiatan di daerah bersama pemerintah daerah.",
 "Traveloka, tiket.com, Agoda, Booking.com, Access by KAI, maskapai, serta agen perjalanan lokal."]
 for j,(title,desc) in enumerate(steps):
  x=x0+j*(w+gap)
  f.rect(x,112,w,190,PG)
  f.circle(x+30,143,17,INK,INK,0)
  f.text(x+30,149,str(j+1),17,700,"#FFFFFF","middle")
  f.para(x+58,139,title,w-74,19,700,INK,1.2)
  # description positioned lower
  f.para(x+16,207,desc,w-32,15,400,INK2,1.25)
  if j<3:f.arrowline(x+w+5,207,x+w+gap-5,207,INK2,1.4,8)
 for i,(title,sub,col,pale,items) in enumerate([
 ("Wisatawan Mancanegara","15 negara fokus",BLUE,PB,a),
 ("Wisatawan Nusantara","38 provinsi asal",AMBER,PA,b)]):
  y=326+i*226
  f.rect(left,y,labw,202,pale)
  f.rect(left,y,6,202,col)
  f.cell(left+8,y+45,labw-16,65,title,20,700,INK,"middle",pad=10)
  f.cell(left+8,y+112,labw-16,35,sub,16,400,INK2,"middle",pad=10)
  for j,t in enumerate(items):
   x=x0+j*(w+gap)
   f.rect(x,y,w,202,"#FFFFFF",RULE)
   f.rect(x,y,w,6,col)
   f.cell(x,y+6,w,196,t,17,400,INK,"start",pad=20,lh=1.4)
   if j<3:f.arrowline(x+w+5,y+101,x+w+gap-5,y+101,INK2,1.4,8)
 y=778
 f.rect(56,y,1488,62,PS)
 f.cell(56,y,1488,62,"Hasil: rangkuman strategi pemasaran per negara dan per kelompok Pasar Nusantara",19,700,INK,"middle")
 rows=[]
 for j,(title,desc) in enumerate(steps):
  rows.append(dict(langkah=j+1,nama_langkah=title,uraian=desc,wisatawan_mancanegara=a[j],wisatawan_nusantara=b[j]))
 f.done(y+62,"Funnel = tahapan perjalanan pemasaran wisatawan. Aktivitas dan kanal merupakan opsi yang dapat dipertimbangkan; pemilihannya dapat disesuaikan dengan karakteristik setiap pasar.",
 PED+"; "+REN+", diolah.",rows)

def v36():
 f=F("V-36_matriks-minat-destinasi-wisman","Matriks Kesesuaian Minat dan Destinasi Wisatawan Mancanegara",1600)
 d=js("ref-minat-dest")
 cols=[];mat={}
 for r in d:
  if r.get("status_verifikasi")!="terkunci_galih":continue
  c=r["minat_label_gambar"]
  if c not in cols:cols.append(c)
  mat.setdefault(norm(r["nama_destinasi_resmi"]),{})[c]=r["kekuatan"]
 labels={"Budaya (situs)":"Budaya (situs)","Wisata Perkotaan":"Perkotaan","Wisata Religi":"Religi"}
 f.legend([("U  Daya tarik Utama",BLUE),("P  Daya tarik Pendukung",PA),("—  Tidak tercatat sebagai daya tarik",PG)])
 L=390;cw=(1544-L)/len(cols);T=146;hh=76
 f.rect(56,T,L-56,hh,PG)
 f.cell(56,T,L-56,hh,"Destinasi",16,700)
 for j,c in enumerate(cols):
  x=L+j*cw
  f.rect(x,T,cw-2,hh,PG)
  f.cell(x,T,cw-2,hh,labels.get(c,"Kuliner" if c.startswith("Kuliner") else c),14.5,700,INK,"middle",pad=5)
 y=T+hh;rows=[]
 groups=[(lev,[r["nama_destinasi"] for r in PRI if r["status_klasifikasi"]==lev],LC[lev][1]) for lev in LV]
 groups.append(("Destinasi lain di luar 13 destinasi prioritas",["Puncak–Bogor–Bandung","Sumatera Barat"],PR))
 for title,names,pale in groups:
  f.rect(56,y,1488,32,pale);f.text(68,y+22,title,15,700);y+=32
  for name in names:
   f.text(68,y+29,name,16,500)
   for j,c in enumerate(cols):
    v=mat[name][c];x=L+j*cw
    col={"Utama":BLUE,"Pendukung":PA,"Tidak ada":"#F1F5F9"}[v]
    f.rect(x,y+2,cw-2,40,col)
    f.text(x+(cw-2)/2,y+28,{"Utama":"U","Pendukung":"P","Tidak ada":"—"}[v],15,600 if v=="Utama" else 400,INK if v!="Tidak ada" else "#64748B","middle")
    rows.append(dict(destinasi=name,kelompok_destinasi=title,minat=labels.get(c,"Kuliner" if c.startswith("Kuliner") else c),kesesuaian=v,skor={"Utama":1,"Pendukung":0.5,"Tidak ada":0}[v]))
   y+=44
 f.done(y,"Penilaian menunjukkan kekuatan daya tarik destinasi bagi setiap minat wisatawan mancanegara. Kuliner (58,34%) merupakan salah satu Minat Utama sekaligus minat pendamping. MICE = pertemuan, perjalanan insentif, konferensi, dan pameran.",
 REN+"; BPS, Statistik Pengeluaran Wisatawan Mancanegara 2025; ulasan Tripadvisor; data pengelola kawasan; IMTI, diolah.",rows)

def clean(s):
 s=re.sub(r"\s*\[(?:A[1-4]|Darat|A1/Darat)\]","",s)
 s=s.replace("**","").replace("*","")
 return s.strip()

def v37():
 f=F("V-37_matriks-minat-destinasi-wisnus","Matriks Kesesuaian Minat dan Destinasi Wisatawan Nusantara",1600)
 txt=js("an30")[0]["hasil_analisis_insight"]
 sec=txt.split("Matriks pencocokan minat wisnus dengan destinasi**",1)[1].split("Sumber:",1)[0]
 data=[]
 for line in sec.splitlines():
  if not line.startswith("|"):continue
  p=[c.strip() for c in line.strip().strip("|").split("|")]
  if len(p)!=5 or p[0]=="Minat wisnus" or p[0].startswith("---"):continue
  m=re.match(r"(.+?) \((\d+,\d+)%\)",p[0])
  data.append([m.group(1),m.group(2),p[1],clean(p[2]),clean(p[3])])
 assert len(data)==11,len(data)
 for r in data:
  if r[0]=="Pegunungan":
   r[3]="Bromo–Tengger–Semeru; kawasan pegunungan di Jawa Barat dan Jawa Tengah, termasuk Dieng"
  elif r[0]=="Olahraga dan kesenian":
   r[3]="Borobudur–Yogyakarta–Prambanan (seni pertunjukan dan budaya); Bali (seni pertunjukan, selancar, lari); Greater Jakarta (lari, konser, seni, stadion, golf)"
   r[4]="Kepulauan Riau, Lombok–Gili Tramena, Labuan Bajo, Danau Toba, Bromo–Tengger–Semeru, Raja Ampat, Wakatobi, Puncak–Bogor–Bandung, Sumatera Barat"
  elif r[0]=="Edukasi":
   r[3]="Greater Jakarta, Borobudur–Yogyakarta–Prambanan, Puncak–Bogor–Bandung"
 headers=["Minat Wisatawan Nusantara","Persentase","Daya Tarik Utama","Daya Tarik Pendukung"]
 widths=[245,120,535,588]
 order=[r for r in data if r[2]=="Minat Utama"]+[r for r in data if r[0] in ("Kuliner","Edukasi")]+[r for r in data if r[2]=="Minat Potensial"]
 vals=[[r[0],r[1]+"%",r[3],r[4]] for r in order]
 groups={0:("Empat Minat Utama",PG),4:("Minat Pendamping dan Minat Bawaan",PG),6:("Minat Potensial",PG)}
 vals[4][0]="Kuliner (pendamping)";vals[5][0]="Edukasi (bawaan)"
 def fill(i,j):
  if j==2:return "#F0F6FC"
  if j==3:return "#FFF9EC"
 y=table(f,112,widths,headers,vals,15.5,["start","middle","start","start"],fill,groups,minh=48,headh=50)
 rows=[dict(minat=r[0],persentase_2025=float(r[1].replace(",",".")),posisi="Minat pendamping" if r[0]=="Kuliner" else "Minat bawaan" if r[0]=="Edukasi" else r[2],daya_tarik_utama=r[3],daya_tarik_pendukung=r[4]) for r in order]
 f.done(y,"Puncak–Bogor–Bandung dan Sumatera Barat merupakan kawasan di luar 13 destinasi prioritas. Pada baris Edukasi, kedua kolom memuat contoh destinasi tempat unsur edukasi melekat. MICE = pertemuan, perjalanan insentif, konferensi, dan pameran.",
 "BPS, Statistik Wisatawan Nusantara 2025; "+REN+"; Kementerian Perhubungan, Statistik Angkutan Udara 2025, diolah.",rows,(headers,vals))

def v38():
 f=F("V-38_matriks-minat-pasar","Matriks Minat Utama menurut Negara dan Kelompok Pasar Nusantara, 2025",1600)
 C={'MY':'Malaysia','SG':'Singapura','AU':'Australia','CN':'Tiongkok','IN':'India','JP':'Jepang','KR':'Korea Selatan','GB':'Inggris','DE':'Jerman','NL':'Belanda','FR':'Prancis','US':'Amerika Serikat','SA':'Arab Saudi','AE':'Uni Emirat Arab','RU':'Rusia'}
 rev={v:k for k,v in C.items()}
 live={(r["negara_id"],r["kategori_baku"]):r.get("persen") for r in js("pes2025")}
 cats=["Perkotaan","Kuliner","Bahari","Budaya berwujud (situs)","Petualangan","Ekowisata/lingkungan","Kebugaran/wellness"]
 labs=["Perkotaan","Kuliner (pendamping)","Bahari","Budaya (situs)","Petualangan","Ekowisata","Kebugaran"]
 def shade(v,cuts):
  if v is None:return "#F1F5F9"
  for cut,col in zip(cuts,["#F1F5F9",PB,"#BBD7F0",BLUE]):
   if v<cut:return col
  return BLUE
 f.text(56,119,"Wisatawan Mancanegara",21,700)
 f.legend([("< 30%", "#F1F5F9"),("30%–< 45%",PB),("45%–< 60%","#BBD7F0"),("≥ 60%",BLUE)],x=650,y=119,size=15)
 L=390;cw=(1544-L)/7
 y=140
 f.rect(56,y,1544-56,54,PG)
 f.cell(56,y,L-56,54,"Negara",16,700)
 for j,l in enumerate(labs):f.cell(L+j*cw,y,cw,54,l,15,700,INK,"middle",pad=5)
 y+=54;rows=[]
 for main in [True,False]:
  f.rect(56,y,1488,32,PB if main else PA)
  f.text(68,y+22,"Pasar Utama (7 negara)" if main else "Pasar Potensial (8 negara)",15,700);y+=32
  for c in ORDER:
   if (c in MAIN)!=main:continue
   f.text(68,y+25,c+(" (liburan murni)" if c=="Rusia" else ""),16,500)
   vals=[live[(rev[c],next((kk for cc,kk in live if cc==rev[c] and kk.startswith("Gastro")),k) if k=="Kuliner" else k)] for k in cats]
   top=max(v for k,v in zip(cats,vals) if k!=cats[1])
   for j,(k,v) in enumerate(zip(cats,vals)):
    x=L+j*cw
    f.rect(x+1,y+1,cw-2,34,shade(v,[30,45,60]))
    mark=j!=1 and v==top
    f.text(x+cw/2,y+24,n(v,2)+(" •" if mark else ""),15,700 if mark else 400,INK,"middle")
    rows.append(dict(pasar=c,segmen="Wisatawan mancanegara",kelompok="Pasar Utama" if main else "Pasar Potensial",minat=labs[j],persentase_2025=v,keterangan="Minat pendamping" if j==1 else "Minat tertinggi di luar kuliner pada kolom yang ditampilkan" if mark else ""))
   y+=36
 y+=38
 f.text(56,y+20,"Wisatawan Nusantara",21,700)
 f.text(1544,y+20,"Skala warna berbeda dari panel wisatawan mancanegara",15,400,INK2,"end")
 y+=38
 wc=["Wisata Perkotaan","Wisata Pegunungan","Wisata Olahraga dan Kesenian","Wisata Pedesaan","Wisata Kuliner","Wisata Edukasi"]
 wl=["Perkotaan","Pegunungan","Olahraga dan Kesenian","Pedesaan","Kuliner (pendamping)","Edukasi (bawaan)"]
 cw2=(1544-L)/6
 f.rect(56,y,1488,54,PG);f.cell(56,y,L-56,54,"Kelompok Provinsi Asal",16,700)
 for j,l in enumerate(wl):f.cell(L+j*cw2,y,cw2,54,l,15,700,INK,"middle",pad=5)
 y+=54
 wr=js("wisnus-minat")
 groups=[("5 Pasar Utama Jawa",PROV[:5]),("10 Pasar Potensial Penopang",PROV[5:15]),("23 Pasar Potensial Berkembang",PROV[15:]),("Indonesia",None)]
 for name,pp in groups:
  f.text(68,y+29,name,16,600 if pp is None else 500)
  vals=[]
  for k in wc:
   if pp is None:
    v=float(next(r["nilai_persen"] for r in wr if r["provinsi"]=="Indonesia" and r["kategori"]==k))
   else:
    ps={r["provinsi_asal"] for r in pp}
    rr=[r for r in wr if r["provinsi"] in ps and r["kategori"]==k and r["nilai_persen"]!=""]
    v=sum(float(r["nilai_persen"])*float(r["jumlah_perjalanan_provinsi"]) for r in rr)/sum(float(r["jumlah_perjalanan_provinsi"]) for r in rr)
   vals.append(v)
  top=max(vals[:4])
  for j,v in enumerate(vals):
   x=L+j*cw2
   col=PS if j==4 else PR if j==5 else ("#BBD7F0" if v==top else PB if v>=14 else "#F1F5F9")
   f.rect(x+1,y+1,cw2-2,42,col)
   mark=j<4 and v==top
   f.text(x+cw2/2,y+28,n(v,2)+(" •" if mark else ""),15,700 if mark else 400,INK,"middle")
   rows.append(dict(pasar=name,segmen="Wisatawan nusantara",kelompok=name,minat=wl[j],persentase_2025=round(v,2),keterangan="Minat pendamping" if j==4 else "Minat bawaan" if j==5 else "Minat utama tertinggi" if mark else ""))
  y+=44
 y+=30
 f.legend([("Minat utama tertinggi", "#BBD7F0"),("14% atau lebih, bukan tertinggi","#DCEBFA"),("< 14%","#F1F5F9"),("Kuliner pendamping",PS),("Edukasi bawaan",PR)],x=390,y=y,size=14)
 f.done(y+8,"Angka dalam persen; • menandai minat tertinggi pada kolom yang ditampilkan, di luar kuliner dan edukasi. Angka kelompok Pasar Nusantara merupakan rata-rata tertimbang jumlah perjalanan provinsi; provinsi tanpa data pada suatu kegiatan tidak masuk perhitungan kegiatan tersebut. Responden dapat memilih lebih dari satu kegiatan.",
 "BPS, Statistik Pengeluaran Wisatawan Mancanegara 2025, Lampiran 7; BPS, Statistik Wisatawan Nusantara 2025, diolah.",rows)

if __name__=="__main__":run(globals())
