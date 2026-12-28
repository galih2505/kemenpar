import json,sys
for n in sys.argv[1:]:
 print("=====",n)
 d=json.load(open("/workspace/aset-visual-v2/gelombang-2/_data/"+n+".json"))
 if isinstance(d,str):
  print(d[:1000]);continue
 for r in d["rows"]:
  print(" | ".join(f"{k}={v}" for k,v in r.items() if v is not None))
