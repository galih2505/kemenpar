import json,sys,re,collections
sys.path.insert(0,"/workspace/aset-visual-v2/gelombang-2/_scripts")
from load import *
def rows(n): return json.load(open(D+"/"+n+".json"))["rows"]
C={'MY':'Malaysia','SG':'Singapura','AU':'Australia','CN':'Tiongkok','IN':'India','JP':'Jepang','KR':'Korea Selatan','GB':'Inggris','DE':'Jerman','NL':'Belanda','FR':'Prancis','US':'Amerika Serikat','SA':'Arab Saudi','AE':'Uni Emirat Arab','RU':'Rusia'}
vis={}
for r in rows("wisman_visits"):
 if r["t"]=="Lampiran 5":
  for part in r["v"].split(" | "):
   a,b=part.rsplit("=",1)
   fs=a.split(":")
   if len(fs)>=2 and fs[-1]=="kunjungan":
    key=fs[0] or fs[2]
    vis[(r["p"],key)]=float(b) if b!="null" else None
sp={}
for r in rows("pes_spend"):
 for part in r["v"].split(" | "):
  if "Setahun" in part:
   a,b=part.rsplit("=",1)
   key=a.split(":")[0] or a
   sp[(r["d"],key)]=float(b) if b!="null" else None
los={}
for r in rows("wisman_los"):
 if r["t"]=="Lampiran 12":
  key=r["c"] or str(r["k"])+"/"+str(r["w"])
  los[(r["d"],r["p"],key)]=r["v"]
if __name__=="__main__":
 print("code | visits24 | visits25 | spend24 | spend25 | los24 | los25")
 for c in C:
  print(c,C[c],vis.get(("2024",c)),vis.get(("2025",c)),sp.get(("2024",c)),sp.get(("2025",c)),los.get(("2024","2024",c)),los.get(("2025","2024",c)),los.get(("2025","2025",c)))
 print("other visits")
 for k,v in vis.items():
  if k[1] not in C: print(k,v)
 print("other spend")
 for k,v in sp.items():
  if k[1] not in C: print(k,v)
 print("other los")
 for k,v in los.items():
  if k[2] not in C: print(k,v)
