import sys, os, json, csv, re, html
sys.path.insert(0,"/workspace/aset-visual-v2/gelombang-1/_scripts")
import editorial_utils as E

OUT="/workspace/aset-visual-v2/gelombang-2"
SLUG="tabel-segmentasi-wisatawan-kemenpar"
TITLE="Segmentasi Wisatawan Mancanegara dan Nusantara"

docs={r["doc_id"]:r for r in json.load(open(OUT+"/_data/docs.json"))["rows"]}
def bps(doc,pub):
 r=docs[doc]
 return f'Badan Pusat Statistik. {r["judul"]}. Jakarta: BPS; {pub}. Tersedia dari: {r["url"]}'

REF={
"pedoman":"Kementerian Pariwisata, Asisten Deputi Strategi dan Komunikasi Pemasaran Pariwisata. Pedoman Strategi Pemasaran Pariwisata. Jakarta: Kementerian Pariwisata; Desember 2025.",
"skw25":bps("bps-2025-statistik-kunjungan-wisman",2026),
"skw24":bps("bps-2024-statistik-kunjungan-wisman",2025),
"pes24":bps("bps-2024-statistik-pengeluaran-wisman",2025),
"pes25":bps("bps-2025-statistik-pengeluaran-wisman",2026),
"wisnus":bps("bps-2025-statistik-wisnus",2026),
"wisnus24":"Badan Pusat Statistik. Statistik Wisatawan Nusantara 2024. Jakarta: BPS; 2025.",
"bai":"Kementerian Pariwisata, Institute for Development of Economics and Finance (INDEF). Laporan Brand Awareness Index (BAI) Pariwisata Indonesia 2025. Jakarta: Kementerian Pariwisata; 2025.",
"renstra":"Kementerian Pariwisata, Deputi Bidang Pemasaran. Rencana Strategis Deputi Bidang Pemasaran Tahun 2025–2029. Jakarta: Kementerian Pariwisata.",
"pata":"Pacific Asia Travel Association, JTB Tourism Research & Consulting. Tourism in Focus: Japan's Outbound Travel Market. Agustus 2026.",
"bts":"U.S. Department of Transportation, Bureau of Transportation Statistics. T-100 International Segment (All Carriers), 2024–2025.",
"cbi":"Centre for the Promotion of Imports from developing countries (CBI). Which European markets offer the most opportunities for tourism suppliers in developing countries? Kementerian Luar Negeri Belanda.",
"cbinl":"Centre for the Promotion of Imports from developing countries (CBI). The Dutch market potential for tourism; Developing your tourism product for the Dutch market. Kementerian Luar Negeri Belanda.",
"agoda":"Agoda. 2026 Travel Outlook: The Indonesian Traveler in 2026. Agoda; 2025.",
"tm":"Tourism Malaysia. Malaysian Outbound and Domestic Travel Behavior. 2024.",
"fur":"Forschungsgemeinschaft Urlaub und Reisen (FUR). Reiseanalyse 2026 – Selected first results. Kiel: FUR; 2026.",
"ipsos":"Redion, Ipsos. Holiday Barometer 2026.",
"tiket":"tiket.com, Lokadata. Indonesia Tourism Outlook 2026: Short Trips Emerge as the Dominant Pattern, Timing and Price Increasingly Shape Travel Plans. 16 Desember 2025.",
"tiket27":"Kompas.com. Survei tiket.com Ungkap Tren Wisata 2026, Pelancong Indonesia Makin Spontan dan Cermat Atur Anggaran Liburan. 24 Desember 2026.",
"yougov":"Bisnis.com. Survei YouGov: Traveloka dan Tiket.com Dominasi Pemesanan Perjalanan Ramadan 2025. 17 Maret 2025.",
"allianz":"Allianz Partners. Allianz Partners Travel Index 2025 UAE. 2025.",
"ntto":"National Travel and Tourism Office. U.S. Outbound Travelers Characteristics 2024 (Outbound Survey of International Air Travelers). U.S. Department of Commerce.",
}

# (dimensi, kategori, wisman, wisnus, ketersediaan)
ROWS=[
("Geografis","Kawasan regional",
"ASEAN 40,13%; Asia di luar ASEAN dan Timur Tengah 22,10%; Eropa 17,07%; Oseania 14,10%; Amerika 4,34%; Timur Tengah 1,62% (2024).",
"Jawa: lima provinsi asal utama menyumbang 61,80% perjalanan (2025).\nPerjalanan dalam provinsi asal 70,99%; antarprovinsi 29,01%.",
"Data BPS"),
("Geografis","Negara asal",
"Pasar Utama: Malaysia, Singapura, Australia, Tiongkok, India, Korea Selatan, Amerika Serikat.\nPasar Potensial: Jepang, Inggris, Jerman, Belanda, Prancis, Arab Saudi, Uni Emirat Arab, Rusia.",
"Indonesia: 1.200.332.559 perjalanan dari 38 provinsi (2025).\nTerbanyak: Jawa Barat (18,23%), Jawa Timur (16,99%), Jawa Tengah (11,77%).",
"Data BPS"),
("Geografis","Kota asal",
"Keberangkatan ke luar negeri dari Jepang: Haneda 31,6%, Narita 30,5%, Kansai 19,3% (2025).\nPenerbangan Amerika Serikat ke Singapura antara lain dari San Francisco, Los Angeles, dan New York.",
"BPS merinci asal perjalanan menurut provinsi, bukan kota.\nLima provinsi asal utama: Jawa Barat, Jawa Timur, Jawa Tengah, DKI Jakarta, dan Banten.",
"Parsial; bandara dan kota keberangkatan sebagai proksi"),
("Demografis","Usia",
"2024: Milenial 32,27%; Generasi X 24,96%; Baby Boomer dan sebelumnya 18,86%; Generasi Z 16,92%; pasca-Generasi Z 6,99%.\n2025: Milenial tetap terbesar (32,61%).",
"2025: 25–34 tahun 41,04%; 35–44 tahun 26,68%; di bawah 25 tahun 20,48%; 45–54 tahun 9,58%; 55 tahun ke atas 2,22%.",
"Data BPS"),
("Demografis","Pendapatan",
"Proksi 2024: rata-rata pengeluaran USD 1.391,85 per kunjungan; profesional 42,33% dan manajer 18,95%; menginap di hotel 70,55%.\n2025: USD 1.267,07 per kunjungan; hotel 61,39%.",
"Proksi 2025: rata-rata pengeluaran Rp2.436.360 per perjalanan.\nMenginap di rumah teman/keluarga 39,71%; tanpa penginapan 28,73%; hotel bintang 3–5 13,61%.",
"Proksi BPS: pengeluaran, pekerjaan, dan akomodasi"),
("Demografis","Status keluarga",
"Wisatawan Malaysia ke luar negeri: bersama keluarga 32,5%, teman 31,9%, pasangan 16,9%.\nUni Emirat Arab: 45% responden lebih suka bepergian bersama keluarga.\nArab Saudi: keluarga menjadi prioritas perjalanan.",
"Survei Agoda: perjalanan khas bersama keluarga 69% atau pasangan 19%.\nBPS 2025: 21,10% perjalanan untuk mengunjungi teman/keluarga.",
"Parsial; belum seragam di BPS"),
("Demografis","Jenis kelamin",
"2024: laki-laki 54,83%; perempuan 45,17%.\n2025: laki-laki 54,88%; perempuan 45,12%.\nRusia 2024: perempuan 51,03%; laki-laki 48,97%.",
"2025: laki-laki 64,13%; perempuan 35,87%.",
"Data BPS"),
("Psikografis","Gaya hidup",
"2025: petualangan 33,85%; ekowisata 28,70%; kebugaran 24,75%.\nPrancis: menyelami budaya lokal 44,6%.\nBelanda: 72% responden komunitas perjalanan mencari destinasi yang tidak terlalu ramai.",
"2025: petualangan 11,79%; bahari 9,31%; ekowisata 8,39%; kesehatan dan kebugaran 5,37%.\nKendaraan pribadi digunakan pada 64,09% perjalanan.",
"Proksi kegiatan wisata BPS dan riset pasar parsial"),
("Psikografis","Nilai/prioritas",
"Amerika Serikat: minat pada kebugaran, alam, dan perjalanan mewah.\nJerman: minat besar pada ekowisata.\nArab Saudi: minat pada destinasi ramah Muslim dan destinasi mewah.\nJepang: keamanan dan fleksibilitas perjalanan.",
"Survei Agoda: alasan memilih destinasi sekunder meliputi promosi dan diskon, biaya lebih rendah, serta kegiatan alam dan luar ruang.",
"Parsial; riset pasar per negara"),
("Psikografis","Motivasi perjalanan",
"2024: berlibur 75,20%; keperluan pribadi lainnya 15,58%; bisnis 9,22%.\nKegiatan 2025: perkotaan 59,88%; bahari 52,60%; budaya (situs) 37,39%.\nMinat pendamping: kuliner 58,34% (2025).",
"2025: berlibur/rekreasi 36,46%; mengunjungi teman/keluarga 21,10%; bisnis 17,22%.\nMinat utama: perkotaan 18,33%; pegunungan 16,20%; olahraga dan kesenian 14,76%; pedesaan 14,36%.\nMinat pendamping: kuliner 43,60%. Minat bawaan: edukasi 3,89%.",
"Data BPS"),
("Perilaku","Frekuensi kunjungan",
"Malaysia: 56% responden BAI 2025 pernah ke Indonesia dalam 12 bulan terakhir.\nSingapura: tingkat kunjungan ulang tinggi menurut Renstra Deputi Bidang Pemasaran Kemenpar.",
"Belum tersedia data seragam mengenai perjalanan pertama dan perjalanan ulang; pengumpulan data memerlukan koordinasi dengan pihak lain.",
"Parsial; sebagian negara"),
("Perilaku","Pola pemesanan",
"Jerman 2025: 48,6% perjalanan liburan ≥5 hari berupa paket atau perjalanan modular.\nUni Emirat Arab: agen perjalanan daring 39%; langsung melalui situs maskapai/hotel 35%.\nBelanda: penelusuran perjalanan sering dimulai hingga enam bulan sebelumnya.",
"2025: menggunakan paket wisata 7,79%; tanpa paket wisata 92,21%.\nSurvei Ramadan 2025: Traveloka 45%; tiket.com 39%.\nSurvei 2026: 43% mulai merencanakan perjalanan dalam kurun dua minggu sebelum berangkat.",
"BPS untuk wisnus; riset pasar untuk wisman"),
("Perilaku","Durasi tinggal",
"Rata-rata 11,42 malam (2024) dan 10,36 malam (2025).\n2025: Singapura 3,29 malam; Malaysia 4,31 malam; Uni Emirat Arab 9,69 malam; Rusia 24,43 malam.",
"Rata-rata 3,74 malam (2024).\n2025: rata-rata bulanan berkisar 2,87 malam (Mei) hingga 3,61 malam (April).",
"Data BPS"),
("Perilaku","Sensitivitas harga",
"Proksi pengeluaran per kunjungan 2025: Malaysia USD 594,34; Amerika Serikat USD 1.933,06.\nBelanda: keterjangkauan menjadi faktor utama bagi 71,6%.\nSingapura: responsif terhadap promosi singkat.",
"Proksi 2025: Rp2.436.360 per perjalanan.\nSurvei 2026: 78% mengeluarkan biaya di bawah Rp5 juta per orang; 58% menyebut kenaikan biaya transportasi sebagai hambatan utama.",
"Proksi BPS dan riset pasar"),
("Perilaku","Keterlibatan digital",
"Pernah memakai kecerdasan buatan untuk menyiapkan perjalanan: India 69%; Uni Emirat Arab 60%; Arab Saudi dan Malaysia masing-masing 54%.\nPrancis: 81,0% menelusuri informasi melalui platform daring.\nBAI 2025: 2,49.",
"9 dari 10 wisatawan memakai media sosial sebagai awal perencanaan liburan: TikTok 57%; Instagram 34%.\n69% kemungkinan besar akan memakai kecerdasan buatan untuk merencanakan perjalanan berikutnya.\nBAI 2025: 3,80.",
"BAI 2025 dan riset pasar"),
]

NOTES=[
"Catatan: Persentase wisman tanpa nama negara merupakan angka nasional seluruh wisman. Data 2024 menjadi dasar, sedangkan data 2025 menjadi penguat; kunjungan 2024 memakai angka revisi. Lama tinggal wisman 2025 berasal dari SKW 2025 Tabel L12, kecuali Uni Emirat Arab dari PES 2025 Lampiran 27. Kegiatan wisata merupakan jawaban pilihan ganda. Riset pasar per negara umumnya menggambarkan perjalanan ke luar negeri secara umum.",
"BPS = Badan Pusat Statistik; SKW = Statistik Kunjungan Wisatawan Mancanegara; PES = Survei Pengeluaran Wisatawan Mancanegara (Passenger Exit Survey); wisman = wisatawan mancanegara; wisnus = wisatawan nusantara; ASEAN = Perhimpunan Bangsa-Bangsa Asia Tenggara; USD = dolar Amerika Serikat; Kemenpar = Kementerian Pariwisata; Renstra = Rencana Strategis; BAI = Indeks Kesadaran Merek (Brand Awareness Index).",
"Sumber: BPS Statistik Kunjungan Wisatawan Mancanegara 2024–2025, Statistik Pengeluaran Wisatawan Mancanegara 2024–2025, Statistik Wisatawan Nusantara 2024–2025; Kemenpar Pedoman Strategi Pemasaran Pariwisata dan Renstra Deputi Bidang Pemasaran 2025–2029; BAI 2025; riset pasar publik (Pacific Asia Travel Association, Bureau of Transportation Statistics Amerika Serikat, Kementerian Luar Negeri Belanda, Forschungsgemeinschaft Urlaub und Reisen, Redion–Ipsos, Tourism Malaysia, Allianz Partners, Agoda, tiket.com, YouGov), diolah.",
]
HEADERS=["Segmentasi","Kategori Umum","Wisatawan Mancanegara (15 Negara Fokus)","Pasar Nusantara","Ketersediaan Data"]

def build():
 W=1800; M=56
 widths=[150,170,570,534,264]
 assert sum(widths)==W-2*M
 xs=[M]
 for w in widths: xs.append(xs[-1]+w)
 colors={"Geografis":"#D6E8F8","Demografis":"#D5F2E8","Psikografis":"#FDECC8","Perilaku":"#F9DFE9"}
 bg=[]; fg=[]
 fg.append(E.T(M,66,TITLE,32,"700","#000000"))
 y=92
 bg.append(f'<line x1="{M}" y1="{y}" x2="{W-M}" y2="{y}" stroke="{E.INK}" stroke-width="1.8"/>')
 bg.append(f'<rect x="{M}" y="{y+1}" width="{W-2*M}" height="49" fill="#EEF2F6"/>')
 for i,h in enumerate(HEADERS):
  fg.append(E.T(xs[i]+14,y+31,h,16,"700","#000000"))
 y+=50
 bg.append(f'<line x1="{M}" y1="{y}" x2="{W-M}" y2="{y}" stroke="{E.INK}" stroke-width="1.2"/>')
 fs=15.5; lh=22
 groups=[]
 for r in ROWS:
  cells=[]
  for i in range(1,5):
   cells.append(E.wrap_px(r[i],widths[i]-28,fs if i<4 else 14.5,600 if i==1 else 400))
  heights=[len(c)*(lh if j<3 else 20) for j,c in enumerate(cells)]
  h=max(heights)+25
  if not groups or groups[-1][0]!=r[0]: groups.append([r[0],y,y+h])
  else: groups[-1][2]=y+h
  for j,c in enumerate(cells):
   i=j+1
   size=fs if i<4 else 14.5
   step=lh if i<4 else 20
   top=y+(h-len(c)*step)/2
   for k,line in enumerate(c):
    fg.append(E.T(xs[i]+14,top+size+k*step-1,line,size,"600" if i==1 else "400",E.INK if i<4 else E.INK2))
  y+=h
  bg.append(f'<line x1="{M}" y1="{y}" x2="{W-M}" y2="{y}" stroke="{E.RULE}" stroke-width="1"/>')
 for dim,a,b in groups:
  bg.append(f'<rect x="{M}" y="{a+1}" width="{widths[0]}" height="{b-a-1}" fill="{colors[dim]}"/>')
  label="Perilaku (Behavioral)" if dim=="Perilaku" else dim
  lines=E.wrap_px(label,widths[0]-28,17,700)
  top=(a+b)/2-len(lines)*23/2
  for k,line in enumerate(lines):
   fg.append(E.T(M+14,top+17+k*23,line,17,"700","#000000"))
  bg.append(f'<line x1="{M}" y1="{b}" x2="{W-M}" y2="{b}" stroke="{E.S_SLATE}" stroke-width="1.1"/>')
 bg.append(f'<line x1="{M}" y1="{y}" x2="{W-M}" y2="{y}" stroke="{E.INK}" stroke-width="1.8"/>')
 y+=30
 for n in NOTES:
  for line in E.wrap_px(n,W-2*M,13.5,400):
   fg.append(E.T(M,y,line,13.5,"400",E.INK2))
   y+=19
  y+=6
 H=int(y+32)
 svg=f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="#FFFFFF"/>'+"".join(bg+fg)+"</svg>"
 return svg,W,H

if __name__=="__main__":
 svg,W,H=build()
 E.OUT_DIR=OUT
 E.save_and_render(SLUG,svg,W,H,scale=2)
 with open(f"{OUT}/{SLUG}.csv","w",encoding="utf-8-sig",newline="") as f:
  w=csv.writer(f);w.writerow(HEADERS)
  for r in ROWS:w.writerow([r[0] if r[0]!="Perilaku" else "Perilaku (Behavioral)",*r[1:]])
 md=["# "+TITLE,"","| "+" | ".join(HEADERS)+" |","|"+"---|"*len(HEADERS)]
 for r in ROWS:
  rr=[r[0] if r[0]!="Perilaku" else "Perilaku (Behavioral)",*r[1:]]
  md.append("| "+" | ".join(x.replace("\n","<br>") for x in rr)+" |")
 md += [""]+[n+"\n" for n in NOTES]
 open(f"{OUT}/{SLUG}.md","w",encoding="utf-8").write("\n".join(md))
