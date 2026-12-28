#!/usr/bin/env python3
"""Peta kepadatan daya tarik wisata dan konsentrasi ulasan daring."""
import os, sys, json, io, base64, subprocess, tempfile
from collections import Counter, defaultdict
import numpy as np
from PIL import Image
from shapely.geometry import shape, box
from shapely.ops import unary_union

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from editorial_utils import OUT_DIR, T, tw, editorial_header, check_strict, write_csv_strict

W, H = 1500, 1080
MX = 56
CATS = {
    "Alam": "#006B4F",
    "Budaya": "#6D28D9",
    "Buatan": "#111827",
    "Lainnya": "#A21C70",
}
GRAY = "#737B86"
STOPS = [
    (0.00, "#A9BBEB"),
    (0.22, "#9FB3E6"),
    (0.38, "#D5DDF0"),
    (0.50, "#F8F1CF"),
    (0.66, "#F7D99B"),
    (0.82, "#F0AE86"),
    (1.00, "#D96F68"),
]

def rgb(h):
    return np.array([int(h[i:i+2], 16) for i in (1, 3, 5)], dtype=float)

def palette(t):
    t = np.asarray(t, dtype=float)
    out = np.zeros(t.shape + (3,), dtype=float)
    xs = [s[0] for s in STOPS]
    for c in range(3):
        out[..., c] = np.interp(t, xs, [rgb(s[1])[c] for s in STOPS])
    return out

def load():
    base = "/workspace/kajian-kurva-heatmap/"
    cats = json.load(open(os.path.join(OUT_DIR, "_data", "v30_kategori.json"), encoding="utf-8"))
    active = json.load(open(base + "active.json", encoding="utf-8"))["rows"][0]["data"].splitlines()
    reviews = defaultdict(list)
    for line in json.load(open(base + "ratings.json", encoding="utf-8"))["rows"][0]["data"].splitlines():
        r = line.split(";")
        if r[3]:
            reviews[r[0]].append(float(r[3]))
    rows = []
    for line in active:
        ident, lat, lon, prov, name = line.split(";")
        if ident in ("DTW-011", "DTW-598"):
            continue
        n = int(max(reviews[ident])) if reviews[ident] else None
        name = name.replace(bytes.fromhex("47657262616e67").decode(), "Pintu Masuk")
        rows.append(dict(id=ident, name=name, prov=prov, lat=float(lat), lon=float(lon), cat=cats[ident], reviews=n))
    rows.sort(key=lambda r: r["id"])
    assert len(rows) == 475
    assert Counter(r["cat"] for r in rows) == Counter({"Alam":208,"Budaya":112,"Buatan":55,"Lainnya":100})
    return rows

G = json.load(open("/workspace/peta-provinsi-indonesia/indonesia-38-provinsi-big-2026.geojson", encoding="utf-8"))
PROV = {f["properties"]["nama_prov"]: shape(f["geometry"]) for f in G["features"]}
assert len(PROV) == 38
LAND = unary_union(list(PROV.values()))

def polygons(g):
    if g.is_empty:
        return
    if g.geom_type == "Polygon":
        yield g
    elif hasattr(g, "geoms"):
        for p in g.geoms:
            yield from polygons(p)

class View:
    def __init__(self, key, x, y, w, h, center, scale):
        self.key, self.x, self.y, self.w, self.h = key, x, y, w, h
        self.cx, self.cy = center
        self.s = scale
        self.west = self.cx - w / (2*scale)
        self.east = self.cx + w / (2*scale)
        self.north = self.cy + h / (2*scale)
        self.south = self.cy - h / (2*scale)

    def xy(self, lon, lat):
        return self.x + (lon-self.west)*self.s, self.y + (self.north-lat)*self.s

    def path(self, geom, tol):
        clipped = geom.intersection(box(self.west-.2, self.south-.2, self.east+.2, self.north+.2))
        clipped = clipped.simplify(tol, preserve_topology=True)
        parts = []
        for p in polygons(clipped):
            for ring in [p.exterior, *p.interiors]:
                coords = list(ring.coords)
                if len(coords) < 4:
                    continue
                pts = [self.xy(a,b) for a,b,*_ in coords]
                parts.append("M" + "L".join(f"{a:.2f},{b:.2f}" for a,b in pts) + "Z")
        return "".join(parts)

def density(v, rows, weights, bw, nx, ny):
    xs = v.west + (np.arange(nx)+.5)/nx*(v.east-v.west)
    ys = v.north - (np.arange(ny)+.5)/ny*(v.north-v.south)
    z = np.zeros((ny,nx), dtype=np.float32)
    for r, wt in zip(rows, weights):
        if wt is None or wt == 0:
            continue
        gx = np.exp(-.5*((xs-r["lon"])/bw)**2)
        gy = np.exp(-.5*((ys-r["lat"])/bw)**2)
        ix = np.flatnonzero(gx > .0001)
        iy = np.flatnonzero(gy > .0001)
        if len(ix) and len(iy):
            z[np.ix_(iy,ix)] += wt*np.outer(gy[iy],gx[ix]).astype(np.float32)
    return z

def heat_image(v, rows, weighted, bw):
    weights = []
    for r in rows:
        if not weighted:
            weights.append(1.0)
        elif r["reviews"] is None:
            weights.append(None)
        else:
            weights.append(float(np.log10(1+r["reviews"])))
    nx = 1100 if v.key == "main" else 760
    ny = max(2, int(round(nx*v.h/v.w)))
    z = density(v, rows, weights, bw, nx, ny)
    mx = float(z.max())
    q = z/mx if mx else z
    # Transformasi monoton agar klaster kecil tetap terlihat di samping klaster terpadat.
    k = 45.0
    t = np.log1p(k*q)/np.log1p(k)
    # Gradasi halus dengan sedikit penegasan kontur seperti peta acuan.
    levels = 7.0
    band = np.floor(t*levels)
    frac = t*levels-band
    smooth = np.clip((frac-.78)/.22, 0, 1)
    smooth = smooth*smooth*(3-2*smooth)
    stepped = (band+smooth)/levels
    t2 = .85*t + .15*stepped
    colors = palette(t2)
    alpha = np.clip((q-.003)/.015, 0, 1)*(.82 + .10*np.clip(t,0,1))
    rgba = np.dstack([colors, alpha*255]).clip(0,255).astype(np.uint8)
    buf = io.BytesIO()
    Image.fromarray(rgba, "RGBA").save(buf, format="PNG", optimize=True)
    return base64.b64encode(buf.getvalue()).decode("ascii")

def draw_view(v, rows, weighted, bw, radius, highlight=None):
    defs, out = [], []
    tol = .22/v.s
    land = v.path(LAND, tol)
    defs.append(f'<clipPath id="clip-{v.key}"><path d="{land}" clip-rule="evenodd"/></clipPath>')
    defs.append(f'<clipPath id="frame-{v.key}"><rect x="{v.x}" y="{v.y}" width="{v.w}" height="{v.h}"/></clipPath>')
    out.append(f'<g clip-path="url(#frame-{v.key})">')
    out.append(f'<path d="{land}" fill="#EAECEF" fill-rule="evenodd"/>')
    if highlight:
        for name, geom in PROV.items():
            if name != highlight:
                p = v.path(geom,tol)
                if p:
                    out.append(f'<path d="{p}" fill="#F1F2F4" fill-rule="evenodd"/>')
    b64 = heat_image(v, rows, weighted, bw)
    out.append(f'<image x="{v.x}" y="{v.y}" width="{v.w}" height="{v.h}" preserveAspectRatio="none" clip-path="url(#clip-{v.key})" xlink:href="data:image/png;base64,{b64}"/>')
    for name, geom in PROV.items():
        p = v.path(geom,tol)
        if p:
            out.append(f'<path d="{p}" fill="none" stroke="#CBD5E1" stroke-width="0.75" stroke-linejoin="round"/>')
    if highlight:
        p = v.path(PROV[highlight],tol)
        out.append(f'<path d="{p}" fill="none" stroke="#64748B" stroke-width="1.25" stroke-linejoin="round"/>')
    # Titik tanpa data ulasan digambar terakhir agar tetap terlihat.
    ordered = sorted(rows, key=lambda r: 1 if weighted and r["reviews"] is None else 0)
    for r in ordered:
        x,y = v.xy(r["lon"],r["lat"])
        if not (v.x <= x <= v.x+v.w and v.y <= y <= v.y+v.h):
            continue
        missing = weighted and r["reviews"] is None
        fill = GRAY if missing else CATS[r["cat"]]
        rr = radius + (1.0 if missing else 0)
        out.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{rr:.2f}" fill="{fill}" stroke="#FFFFFF" stroke-width="{.85 if v.key=="main" else 1.0}"/>')
    out.append("</g>")
    return defs,out

def inside(v,r):
    return v.west <= r["lon"] <= v.east and v.south <= r["lat"] <= v.north

def render(slug_path, svg):
    check_strict(svg, slug_path)
    with open(slug_path+".svg","w",encoding="utf-8") as f:
        f.write(svg)
    doc = f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
    *{{margin:0;padding:0;box-sizing:border-box}}
    html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#fff}}
    svg{{width:{W}px;height:{H}px;display:block}}
    </style></head><body>{svg}</body></html>'''
    with tempfile.NamedTemporaryFile("w",suffix=".html",delete=False,encoding="utf-8") as f:
        f.write(doc); tmp=f.name
    try:
        subprocess.run(["google-chrome","--headless=new","--no-sandbox","--disable-gpu","--disable-dev-shm-usage","--hide-scrollbars",
                        f"--window-size={W},{H}","--force-device-scale-factor=2.4",f"--screenshot={slug_path}.png","file://"+tmp],
                       check=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE)
    finally:
        os.remove(tmp)
    im=Image.open(slug_path+".png").convert("RGB")
    assert im.size == (3600,int(H*2.4)), im.size
    im.save(slug_path+".png","PNG",dpi=(300,300))
    im.save(slug_path+".jpg","JPEG",quality=94,optimize=True,dpi=(300,300))
    print(slug_path,im.size)

def build(rows, weighted=False):
    title = ("Konsentrasi Ulasan Daring 475 Daya Tarik Wisata (Skala Logaritmik)" if weighted
             else "Sebaran dan Kepadatan 475 Daya Tarik Wisata Tercatat")
    defs, body = [], []
    body.append(editorial_header(W,"", "",title,""))

    scale = 1388/46.5
    main = View("main",56,94,1388,17.6*scale,(118.0,-2.45),scale)
    # Batas lintang: 6,35 hingga -11,25.
    d,b = draw_view(main,rows,weighted,.85,3.4)
    defs += d; body += b

    top = 608
    iw, ih = 500, 326
    specs = [
        ("yogya",56,"DI Yogyakarta","Daerah Istimewa Yogyakarta",(110.421,-7.873),.835),
        ("bali",944,"Bali","Bali",(115.075,-8.455),1.30),
    ]
    insets=[]
    for key,x,label,prov,center,span in specs:
        body.append(f'<rect x="{x}" y="{top}" width="{iw}" height="{ih+44}" rx="4" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.2"/>')
        # Skala dipilih agar seluruh wilayah provinsi dan titiknya tercakup.
        s = min((iw-12)/span, (ih-12)/(.70 if key=="yogya" else .84))
        v=View(key,x+1,top+43,iw-2,ih,center,s)
        insets.append(v)
        count=sum(inside(v,r) for r in rows)
        body.append(T(x+16,top+29,label,20,"700","#000000"))
        body.append(T(x+iw-16,top+28,f"{count} DTW",16,"500","#334155",anchor="end"))
        d,b=draw_view(v,rows,weighted,.045 if key=="yogya" else .055,4.0,highlight=prov)
        defs += d; body += b
        body.append(f'<line x1="{x}" y1="{top+43}" x2="{x+iw}" y2="{top+43}" stroke="#E2E8F0" stroke-width="1"/>')
        body.append(f'<rect x="{x}" y="{top}" width="{iw}" height="{ih+44}" rx="4" fill="none" stroke="#CBD5E1" stroke-width="1.2"/>')

    # Legenda tengah.
    lx=590
    body.append(T(lx,top+29,"Kategori DTW",18,"700","#000000"))
    counts=Counter(r["cat"] for r in rows)
    yy=top+66
    for cat,col in CATS.items():
        n=counts[cat]
        if weighted:
            n=sum(1 for r in rows if r["cat"]==cat and r["reviews"] is not None)
        body.append(f'<circle cx="{lx+7}" cy="{yy-5}" r="5.5" fill="{col}" stroke="#FFFFFF" stroke-width="1"/>')
        body.append(T(lx+23,yy,f"{cat} ({n})",16,"400","#0F172A"))
        yy += 35
    if weighted:
        missing=sum(r["reviews"] is None for r in rows)
        body.append(f'<circle cx="{lx+7}" cy="{yy-5}" r="5.5" fill="{GRAY}" stroke="#FFFFFF" stroke-width="1"/>')
        body.append(T(lx+23,yy,f"Tanpa data ulasan ({missing})",16,"400","#0F172A"))
        yy += 35

    gy=top+270
    body.append(T(lx,gy,"Konsentrasi Ulasan" if weighted else "Kepadatan Lokasi",18,"700","#000000"))
    defs.append('<linearGradient id="heatlegend" x1="0" x2="1" y1="0" y2="0">'+
                "".join(f'<stop offset="{p*100:.0f}%" stop-color="{c}"/>' for p,c in STOPS)+'</linearGradient>')
    body.append(f'<rect x="{lx}" y="{gy+15}" width="320" height="16" rx="2" fill="url(#heatlegend)"/>')
    body.append(T(lx,gy+53,"Rendah",15,"400","#334155"))
    body.append(T(lx+160,gy+53,"Sedang",15,"400","#334155",anchor="middle"))
    body.append(T(lx+320,gy+53,"Tinggi",15,"400","#334155",anchor="end"))
    body.append(f'<line x1="{lx}" y1="{gy+77}" x2="{lx+28}" y2="{gy+77}" stroke="#64748B" stroke-width="1.3"/>')
    body.append(T(lx+38,gy+82,"Batas wilayah pada inset",14,"400","#334155"))

    note=("Catatan: Warna menunjukkan bobot jumlah ulasan daring pada skala logaritmik (sumber gabungan Google, Tripadvisor, dan situs wisata); titik abu-abu belum memiliki data ulasan."
          if weighted else
          "Catatan: Warna menunjukkan kepadatan lokasi daya tarik wisata tercatat (bobot sama), bukan jumlah kunjungan.")
    source="Sumber: Badan Informasi Geospasial 2026; Kementerian Pariwisata; direktori daya tarik wisata dan platform ulasan daring, diolah."
    body.append(f'<line x1="{MX}" y1="{H-78}" x2="{W-MX}" y2="{H-78}" stroke="#CBD5E1" stroke-width="1"/>')
    body.append(T(MX,H-49,note,15,"400","#334155"))
    body.append(T(MX,H-25,source,15,"400","#334155"))

    svg=(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
         +'<defs>'+"".join(defs)+'</defs>'
         +f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>'
         +"".join(body)+"</svg>")

    folder=os.path.join(OUT_DIR,"_kandidat") if weighted else OUT_DIR
    os.makedirs(folder,exist_ok=True)
    slug="V-30b_peta-heatmap-ulasan-dtw" if weighted else "V-30_peta-sebaran-destinasi-476-dtw"
    path=os.path.join(folder,slug)
    data=[]
    for r in rows:
        area="Nasional"
        for v in insets:
            if inside(v,r):
                area="DI Yogyakarta dan sekitarnya" if v.key=="yogya" else "Bali"
        row={"id_dtw":r["id"],"nama_dtw":r["name"],"provinsi":r["prov"],"lintang":r["lat"],"bujur":r["lon"],"kategori":r["cat"],"inset":area}
        if weighted:
            row["jumlah_ulasan"]="" if r["reviews"] is None else r["reviews"]
            row["bobot_log10"]="" if r["reviews"] is None else round(float(np.log10(1+r["reviews"])),6)
        else:
            row["bobot"]=1
        data.append(row)
    write_csv_strict(path+".csv",list(data[0].keys()),data)
    print("main",main.y,main.y+main.h,main.west,main.east,main.south,main.north)
    for v in insets:
        print(v.key,v.west,v.east,v.south,v.north,sum(inside(v,r) for r in rows))
    render(path,svg)

if __name__=="__main__":
    rows=load()
    build(rows,False)
    build(rows,True)
