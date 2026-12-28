import json,sys,re
d=json.load(open("/workspace/aset-visual-v2/gelombang-2/_data/"+sys.argv[1]+".json"))["rows"]
pat=sys.argv[2] if len(sys.argv)>2 else "."
lim=int(sys.argv[3]) if len(sys.argv)>3 else 700
for r in d:
 s=" ".join(str(v) for v in r.values())
 if re.search(pat,s,re.I):
  print(f'[{r.get("i")}] {r.get("n")} | {r.get("t")} | {r.get("y")} | {r.get("st")}\n  {str(r.get("v"))[:lim]}\n  SRC: {str(r.get("s"))[:220]}')
