import sys,re
sys.path.insert(0,"/workspace/aset-visual-v2/gelombang-2/_scripts")
from gen_segmentasi import *
p=OUT+"/_scripts/analisis_template.md"
t=open(p,encoding="utf-8").read()
t=t.replace("Pada 2025, kegiatan wisman yang paling banyak dilakukan selain kuliner adalah wisata perkotaan (59,88%), bahari (52,60%), dan budaya di situs bersejarah (37,39%)","Pada 2025, kegiatan wisman yang paling banyak dilakukan adalah wisata perkotaan (59,88%), kuliner (58,34%), bahari (52,60%), dan budaya di situs bersejarah (37,39%)")
order=[]
def rep(m):
 nums=[]
 for k in m.group(1).split(","):
  if k not in order: order.append(k)
  nums.append(order.index(k)+1)
 return "["+",".join(map(str,sorted(nums)))+"]"
t=re.sub(r"\{\{([^}]+)\}\}",rep,t)
t+="\n## 4. Daftar Rujukan\n\n"
for i,k in enumerate(order,1):
 t+=f"{i}. {REF[k]}\n"
open(OUT+"/PENJELASAN_ANALISIS_TABEL_SEGMENTASI.md","w",encoding="utf-8").write(t)
print("references",len(order),"unused",set(REF)-set(order))
