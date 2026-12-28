import sys,json,collections
sys.path.insert(0,"/workspace/aset-visual-v2/gelombang-2/_scripts")
from combined import *
tot={"2024":13886678,"2025":15386646}
for y in tot:
 s=sum(vis[(y,c)] for c in C)
 print(y,"15 countries",int(s),round(s/tot[y]*100,2))
 reg={"ASEAN":["MY","SG"],"Asia lain":["CN","IN","JP","KR"],"Oseania":["AU"],"Eropa":["GB","DE","NL","FR","RU"],"Amerika":["US"],"Timur Tengah":["SA","AE"]}
 for k,cs in reg.items():
  a=sum(vis[(y,c)] for c in cs);print(" ",k,int(a),round(a/tot[y]*100,2))
 for c in ["MY","AU","SG","CN"]:
  print(" ",C[c],round(vis[(y,c)]/tot[y]*100,2))
print("growth",round((tot["2025"]/tot["2024"]-1)*100,2))
spend={(r["d"],r["c"] or "TOT"):r["v"] for r in rows("spend_annual") if r["t"]=="Lampiran 14"}
for c in list(C)+["TOT"]:
 out=[c]
 for y in ["2024","2025"]:
  l=los.get((y,y,c))
  if c=="TOT": l=los[(y,y,"Kebangsaan: Rata-Rata/Average/Indonesia")]
  if c=="AE": l=10.27 if y=="2024" else 9.69
  s=spend[(y,c)]
  out.append(f"{y}: USD {s} / {l} = {s/l:.2f}")
 print(" | ".join(out))
for n in ["demografi","demografi2"]:
 d=collections.defaultdict(dict)
 for r in rows(n):
  if r["jenis_baris"]=="negara":
   for part in r["v"].split("; "):
    k,v=part.rsplit("=",1)
    d[(r["tahun"],r["dimensi"])].setdefault(k,{})[r["negara_id"]]=float(v)
 for key,cats in sorted(d.items()):
  if key[1]=="padanan_makro_umur": continue
  print("==",key)
  if key[1] in ["generasi","pekerjaan","akomodasi","maksud_kunjungan"]:
   top=collections.defaultdict(list)
   for c in C:
    k=max(cats,key=lambda k:cats[k].get(c,-1))
    top[k].append(c)
   print(" top:",dict(top))
  for k,vals in cats.items():
   if key[1] in ["generasi","akomodasi","pekerjaan"] and k not in ["Milenial","Gen X","Hotel","Rumah keluarga/teman","Profesional","Akomodasi komersial lainnya"]: continue
   if key[1]=="jenis_kelamin" and k!="Laki-laki":continue
   if key[1]=="maksud_kunjungan" and k=="Personal lainnya":continue
   lo=min(vals,key=vals.get);hi=max(vals,key=vals.get)
   print(f" {k}: min {lo} {vals[lo]}; max {hi} {vals[hi]}")
