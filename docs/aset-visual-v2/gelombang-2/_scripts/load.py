import json,glob,os
D="/workspace/aset-visual-v2/gelombang-2/_data"
def load(n):
 d=json.load(open(os.path.join(D,n+".json")))
 if isinstance(d,str): d=json.loads(d)
 return [dict(zip(d["header"],r)) for r in d["rows"]]
