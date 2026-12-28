#!/usr/bin/env python3
"""Audit teks dan geometri berkas aktif Gelombang 1."""
import os, sys, re, glob, json, subprocess, tempfile, html
import xml.etree.ElementTree as ET
from PIL import Image
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from editorial_utils import OUT_DIR, FORBIDDEN_RE

def main():
 files=[]
 for folder in [OUT_DIR,os.path.join(OUT_DIR,'_scripts')]:
  for p in sorted(glob.glob(os.path.join(folder,'*'))):
   if os.path.isfile(p) and os.path.splitext(p)[1] in ['.svg','.py','.csv','.md']:
    files.append(p)

 # Ambil pola audit internal dari arsip agar definisi pemeriksaan tetap terpisah dari aset publikasi.
 cfgpath=os.path.join(OUT_DIR,'_arsip','pola-audit.json')
 cfg=json.load(open(cfgpath,encoding='utf-8'))
 total=0
 for p in files:
  s=open(p,encoding='utf-8-sig').read()
  for name,pattern in cfg.items():
   hits=re.findall(pattern,s,re.I)
   if hits:
    total+=len(hits)
    print('TEXT',os.path.relpath(p,OUT_DIR),name,hits)
 print('Text audit:',len(files),'files;',total,'matches')

 geometry=0
 for p in sorted(glob.glob(os.path.join(OUT_DIR,'V-*.svg'))):
  if '_alt-' in p:continue
  svg=open(p,encoding='utf-8').read()
  root=ET.fromstring(svg)
  W=float(root.get('width'));H=float(root.get('height'))
  doc='''<!DOCTYPE html><html><head><meta charset="utf-8"><style>*{margin:0;padding:0}</style></head><body>'''+svg+'''<pre id="result"></pre><script>
  const svg=document.querySelector('svg');
  const texts=[...svg.querySelectorAll('text')];
  const boxes=[];
  for(const t of texts){
   const spans=t.querySelectorAll('tspan');
   for(const e of (spans.length?[...spans]:[t])){
    const b=e.getBoundingClientRect();
    boxes.push({text:e.textContent,x:b.x,y:b.y,w:b.width,h:b.height,fill:getComputedStyle(t).fill});
   }
  }
  const issues=[];
  for(let i=0;i<boxes.length;i++){
   const a=boxes[i];
   if(a.x< -1 || a.y< -1 || a.x+a.w>'''+str(W)+'''+1 || a.y+a.h>'''+str(H)+'''+1) issues.push(['outside',a.text]);
   for(let j=i+1;j<boxes.length;j++){
    const b=boxes[j];
    const dx=Math.min(a.x+a.w,b.x+b.w)-Math.max(a.x,b.x);
    const dy=Math.min(a.y+a.h,b.y+b.h)-Math.max(a.y,b.y);
    if(dx>2 && dy>3) issues.push(['overlap',a.text,b.text,Math.round(dx),Math.round(dy)]);
   }
  }
  document.getElementById('result').textContent=JSON.stringify({title:boxes[0],issues});
  </script></body></html>'''
  with tempfile.NamedTemporaryFile('w',suffix='.html',delete=False,encoding='utf-8') as f:
   f.write(doc);tmp=f.name
  try:
   res=subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--disable-dev-shm-usage',f'--window-size={int(W)+10},{int(H)+10}','--dump-dom','file://'+tmp],capture_output=True,text=True,check=True)
  finally:
   os.remove(tmp)
  m=re.search(r'<pre id="result">(.*?)</pre>',res.stdout,re.S)
  data=json.loads(html.unescape(m.group(1)))
  slug=p[:-4]
  sizes=[Image.open(slug+ext).size for ext in ['.png','.jpg']]
  print(os.path.basename(slug),'|',data['title']['text'],data['title']['fill'],'|',sizes,'| issues:',data['issues'])
  geometry+=len(data['issues'])
 print('Geometry issues:',geometry)
 return 1 if total or geometry else 0

if __name__=='__main__':
 sys.exit(main())
