# Build: python3 _tools/build.py  (jalankan dari folder proyek). Sumber: _tools/index.src.html + folder img-src (jpg asli)
import re,json,os,subprocess,html,urllib.parse as up,shutil
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));os.chdir(R)
BASE="https://desamulusan.web.id";TODAY="2026-12-18";SRC="_tools/img-src"
# ---- ikon Lucide (inline SVG dari _tools/lucide/*.svg, lisensi ISC)
def _svg(n):
    x=open(f"_tools/lucide/{n}.svg",encoding="utf8").read()
    x=re.search(r'<svg[^>]*>(.*)</svg>',x,re.S).group(1)
    return re.sub(r'\s*/>','/>',re.sub(r'\s+',' ',x)).strip()
def ic(n,c=""):
    return f'<svg class="ic{(" "+c) if c else ""}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">{_svg(n)}</svg>'
def _uri(n,stroke="black",sw="2"):
    v=f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='{stroke}' stroke-width='{sw}' stroke-linecap='round' stroke-linejoin='round'>"+_svg(n).replace('"',"'")+"</svg>"
    return 'url("data:image/svg+xml,'+v.replace("<","%3C").replace(">","%3E").replace("#","%23")+'")'
def sub(x):
    x=re.sub(r'\[\[i:([\w-]+)(?::([\w-]+))?\]\]',lambda m:ic(m.group(1),m.group(2) or ""),x)
    x=re.sub(r'\[\[m:([\w-]+)(?::([\d.]+))?\]\]',lambda m:_uri(m.group(1),"black",m.group(2) or "2"),x)
    x=re.sub(r'\[\[b:([\w-]+)\]\]',lambda m:_uri(m.group(1),"white"),x)
    return x.replace("[[fav]]",_uri("tree-pine","%232f6b45","2")[5:-2].replace("data:image/svg+xml,","data:image/svg+xml,"))
FAV=sub("[[fav]]")
s=sub(open("_tools/index.src.html",encoding="utf8").read())
e=lambda x:html.escape(str(x),quote=True)
# ---- data UMKM via node
a=s.index("var UMKM = [");b=s.index("];",a)+1
U=json.loads(subprocess.run(["node","-e",s[a:b]+";console.log(JSON.stringify(UMKM))"],capture_output=True,text=True).stdout)
# ---- gambar -> webp
os.makedirs("img/og",exist_ok=True);DIM={}
for f in sorted(os.listdir(SRC)):
    if f.endswith(".jpg"):
        im=Image.open(f"{SRC}/{f}").convert("RGB");n=f[:-4]
        if im.width>1400: im=im.resize((1400,round(im.height*1400/im.width)),Image.LANCZOS)
        im.save(f"img/{n}.webp","WEBP",quality=76,method=6);DIM[n]=im.size
        t=im.resize((600,round(im.height*600/im.width)),Image.LANCZOS);t.save(f"img/{n}-s.webp","WEBP",quality=72,method=6);DIM[n+"-s"]=t.size
    elif f.endswith(".svg"): shutil.copy(f"{SRC}/{f}",f"img/{f}")
def og(n):
    im=Image.open(f"{SRC}/{n}.jpg").convert("RGB");w,h=im.size;r=1200/630
    cw,ch=(w,round(w/r)) if w/h<r else (round(h*r),h);x,y=(w-cw)//2,(h-ch)//2
    im.crop((x,y,x+cw,y+ch)).resize((1200,630),Image.LANCZOS).save(f"img/og/{n}.jpg","JPEG",quality=82,optimize=True)
# ---- gallery dari index
FIG=[]
for fg in re.findall(r'<figure class="sl".*?</figure>',s):
    FIG.append((re.search(r'data-zoom="img/([^"]+)\.jpg"',fg).group(1),re.search(r'data-cap="([^"]*)"',fg).group(1),re.search(r'<img[^>]*alt="([^"]*)"',fg).group(1)))
# ---- halaman detail
MAPQ=lambda q:"https://www.google.com/maps/search/?api=1&query="+up.quote(q)
P={
"goa-ngeleng":dict(path="wisata/goa-ngeleng",n="Goa Ngeleng",cat="Wisata alam",crumb=("Wisata","/#wisata"),hero="goa-ngeleng",pre="goa-ngeleng",
 title="Goa Ngeleng Mulusan, Paliyan, Gunungkidul | Desa Wisata Mulusan",
 desc="Goa Ngeleng di Mulusan, Paliyan, Gunungkidul: goa horizontal dengan doline berdinding 40–80 m, kelelawar keluar menjelang sore. Foto dan lokasi.",
 sub="Goa horizontal dengan cekungan runtuhan atap berdinding 40–80 meter di Kalurahan Mulusan.",
 d="Goa horizontal dengan doline (cekungan runtuhan atap) berdinding 40–80 meter. Bisa disusuri, dan menjelang sore kelelawar keluar dari goa. Perlu izin dan pendampingan warga.",
 kn="Tarif, jam, akses, dan titik lokasi perlu dicek ke Pokdarwis. Tinggi dinding berbeda antar sumber (40–80 m; ±90 m di laporan KKN). Sumber: situs resmi kalurahan, Jadesta, artikel 2020–2023.",
 extra=["Goa Ngeleng berada di Kalurahan Mulusan, Kapanewon Paliyan, Kabupaten Gunungkidul. Wisata desa dikelola oleh Kelompok Sadar Wisata (Pokdarwis) Mulusan, jadi izin, pendampingan, dan informasi tarif sebaiknya ditanyakan ke sana.","Desa Wisata Mulusan menerima piagam desa wisata binaan Kemenparekraf pada Januari 2023. Jadesta juga mencatat daya tarik lain di sekitar Mulusan: Gunung Bagus, Telaga Kentheng, dan Situs Watu Gilang."],
 q="Goa Ngeleng Paliyan Gunungkidul",m=None,ig="wisatagoangeleng",wa="",jam=None,a=None,h=None,ld="TouristAttraction"),
"batik-tulus":dict(path="umkm/batik-tulus",n="Batik Tulus",hero="batik-tulus",pre="batik-tulus",
 title="Batik Tulus Mulusan – Batik Cap Colet Gunungkidul | Desa Mulusan",
 desc="Batik Tulus, kelompok IKM batik cap colet ibu-ibu PKK di Padukuhan Watugilang A, Mulusan, Gunungkidul. Motif kembang turi, harga mulai Rp110.000.",
 sub="Batik cap colet buatan ibu-ibu PKK Mulusan dengan ikon motif kembang turi.",
 q="Batik Tulus Watugilang Mulusan Paliyan Gunungkidul",jam=None,ld="LocalBusiness"),
"kayu-ukir-pak-sumarno":dict(path="umkm/kayu-ukir-pak-sumarno",n="Kayu Ukir Pak Sumarno",hero="kayu-ukir-ukiran",pre="kayu-ukir",
 title="Kayu Ukir Pak Sumarno – Ukiran & Joglo Mulusan, Gunungkidul",
 desc="Kayu Ukir Pak Sumarno di Mulusan, Gunungkidul: ukiran custom, limasan, joglo, gebyok, dan aksesoris rumah lawas. Pengukir sejak 2006.",
 sub="Pengukir kayu sejak 2006 yang melayani pesanan custom rumah adat klasik.",
 q="Kayu Ukir Pak Sumarno Mulusan Paliyan Gunungkidul",jam=None,ld="LocalBusiness"),
"bakso-beranak-pak-man":dict(path="umkm/bakso-beranak-pak-man",n="Bakso Beranak Pak Man",hero="bakso-beranak-pak-man",pre="bakso-pak-man",
 title="Bakso Beranak Pak Man Mulusan, Paliyan – Menu, Jam Buka, Lokasi",
 desc="Warung Bakso Beranak Pak Man di Padukuhan Kenteng, Mulusan, Paliyan. Berdiri sejak 1983, buka setiap hari 10.00–22.00. Lihat foto menu dan lokasi.",
 sub="Warung bakso keluarga sejak 1983 dengan bakso beranak dan mi ayam spesial.",
 q="Bakso Beranak Pak Man Mulusan Paliyan",jam="Setiap hari, 10.00–22.00",ld="FoodEstablishment"),
"bakso-bakar-ika":dict(path="umkm/bakso-bakar-ika",n="Bakso Bakar Ika",hero="bakso-bakar-ika-bakaran",pre="bakso-bakar-ika",
 title="Bakso Bakar Ika Mulusan, Paliyan – Menu, Harga, Lokasi",
 desc="Bakso Bakar Ika di Padukuhan Kenteng, Mulusan, Paliyan: tempura, bakso bakar, tahu bakso, sosis. Camilan mulai Rp1.000 per tusuk, buka 10.00–22.00.",
 sub="Lapak jajanan bakar milik Bu Ika, camilan mulai Rp1.000 per tusuk.",
 q="Bakso Bakar Ika Mulusan Paliyan",jam="Setiap hari, 10.00–22.00",ld="FoodEstablishment")}
W=[dict(n="Goa Ngeleng",c="Wisata alam",img="img/goa-ngeleng.jpg",alt="Penjelajah di dalam Goa Ngeleng",d=P["goa-ngeleng"]["d"],k="v",kn=P["goa-ngeleng"]["kn"],g=["#8a7a5e","#c9b68a"],ig="wisatagoangeleng"),
 dict(n="Karawitan Laras Mudo",c="Budaya",img="img/karawitan-gamelan.jpg",alt="Latihan karawitan bersama di balai pertemuan Mulusan",d="Kesenian karawitan yang melibatkan siswa SD dan MTs untuk melestarikan budaya.",k="vl",kn="Nama kelompok dan keterlibatan siswa SD/MTs belum ditemukan di sumber online. Tanyakan ke perangkat kalurahan.",g=["#6b4c8a","#b9a1d1"]),
 dict(n="Persawahan",c="Alam",img="img/bawang-merah-kartu.jpg",alt="Petani menyiram lahan bawang merah di Mulusan",d="Persawahan termasuk potensi lokal desa. Sebagian besar warga bermata pencaharian sebagai petani.",k="s",g=["#3f8a5a","#cfe3a1"],m="https://www.google.com/maps/search/?api=1&query=-8.003083,110.542667")]
W_=("Wisata","/#wisata")
P["persawahan"]=dict(path="wisata/persawahan",n="Persawahan",crumb=W_,thin=1,hero="bawang-merah-penuh",q="Persawahan Mulusan Paliyan Gunungkidul")
P["karawitan-laras-mudo"]=dict(path="wisata/karawitan-laras-mudo",n="Karawitan Laras Mudo",crumb=W_,thin=1,hero="karawitan-gamelan",q="")
P["sawung-joglo"]=dict(path="umkm/sawung-joglo",n="Sawong Joglo",thin=1,pre="joglo",q="")
P["katering"]=dict(path="umkm/katering",n="Katering Mas Andre",thin=1,q="")
P["perikanan"]=dict(path="umkm/perikanan",n="Perikanan",thin=1,q="Perikanan Mulusan Paliyan Gunungkidul")
P["bawang-merah"]=dict(path="umkm/bawang-merah",n="Bawang Merah",thin=1,hero="bawang-merah-penuh",q="Bawang Merah Mulusan Paliyan Gunungkidul")
for k,p in P.items():
    u=next(x for x in U+W if x["n"]==p["n"]);p["u"]=u;u["p"]=p["path"];u["q"]=p.get("q","")
    for f in("d","kn","a","h","m","wa","ig","c"):
        p.setdefault(f if f!="c" else "cat",u.get(f,""))
    p.setdefault("extra",[]);p.setdefault("crumb",("UMKM","/#umkm"));p["slug"]=k
    p["map"]=p.get("m") or (MAPQ(p["q"]) if p.get("q") else "");p["exact"]=bool(p.get("m"));p["nomap"]=not p["map"]
    p.setdefault("title",p["n"]+" – Desa Wisata Mulusan, Paliyan, Gunungkidul");p.setdefault("desc",p["d"][:150]);p.setdefault("sub",re.split(r"(?<=\.)\s+(?=[A-Z])",p["d"])[0])
    p.setdefault("hero",os.path.splitext(os.path.basename(u["img"]))[0]);p.setdefault("pre","__none__");p.setdefault("jam",None);p.setdefault("ld","LocalBusiness")
    p["gal"]=[f for f in FIG if f[0].startswith(p["pre"]) and f[0]!=p["hero"]]
    if k=="bakso-beranak-pak-man": pass
    if p["hero"] in DIM and os.path.exists(f"{SRC}/{p['hero']}.jpg"): og(p["hero"])
og("goa-ngeleng-mulut")
# ---- CSS
css=re.findall(r'<style>(.*?)</style>',s,re.S)[1]
EXTRA=""".det{align-self:flex-start;margin-top:6px;font-size:14px;font-weight:600;color:var(--brand);text-decoration:underline;text-underline-offset:3px}
.phero{background:linear-gradient(135deg,var(--hero1),var(--hero2));color:#fff;padding:34px 0 40px}
.phero h1{font-size:clamp(1.9rem,5.5vw,3rem);line-height:1.12;margin:10px 0 8px}.phero .sub{max-width:640px;opacity:.92}
.phero nav.crumb{display:block;height:auto;font-size:13.5px;opacity:.9}
aside .btn.o{background:transparent;color:var(--brand);border:2px solid var(--brand)}.crumb a{text-decoration:underline;text-underline-offset:3px}.crumb span[aria-hidden]{margin:0 6px}
.phero .tag{background:rgba(255,255,255,.18);color:#fff}
.art{padding:40px 0 56px}.artg{display:grid;grid-template-columns:minmax(0,1fr) 320px;gap:32px;align-items:start}
.artg article>*+*{margin-top:16px}.artg h2{margin:34px 0 4px;font-size:clamp(1.3rem,3.5vw,1.6rem)}.artg p{max-width:68ch}
.fimg{border-radius:16px;overflow:hidden;border:1px solid var(--line);background:var(--card);cursor:zoom-in}.fimg img{display:block;width:100%;height:auto}
.gal{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:10px}.gal figure{margin:0;border-radius:12px;overflow:hidden;border:1px solid var(--line);aspect-ratio:4/3;cursor:zoom-in}.gal img{width:100%;height:100%;object-fit:cover;display:block}
.vbox{border:1px solid var(--line);border-left:4px solid var(--brand2);border-radius:12px;background:var(--card);padding:14px 16px}.vbox p{font-size:14px;color:var(--muted);margin-top:6px}
aside.side{position:sticky;top:76px;display:grid;gap:14px}aside dl{display:grid;grid-template-columns:auto 1fr;gap:8px 14px;font-size:14.5px;margin-top:10px}aside dt{color:var(--muted)}aside dd{margin:0;font-weight:600}
aside .btn{display:block;text-align:center;margin-top:10px}
.mapw{position:relative;aspect-ratio:16/10;border-radius:16px;overflow:hidden;border:1px solid var(--line);background:linear-gradient(135deg,var(--hero1),var(--hero2));display:grid;place-items:center}.mapw iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.mapw button{font:inherit;font-weight:700;border:0;border-radius:10px;padding:12px 20px;background:var(--brand2);color:#2a1d00;cursor:pointer}
.rel{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px}.rel a.box{display:grid;gap:4px}.rel b{color:var(--brand)}.rel span{font-size:13.5px;color:var(--muted)}
.fl{margin-top:8px;font-size:14px}.fl a{text-decoration:underline;text-underline-offset:3px;margin:0 6px;white-space:nowrap}
@media (max-width:860px){.artg{grid-template-columns:1fr}aside.side{position:static}}
/* ===== ikon Lucide ===== */
.ic{width:1.15em;height:1.15em;flex:none;display:inline-block;vertical-align:-.2em}
.logo{display:inline-flex;align-items:center;gap:8px}.logo .ic{width:24px;height:24px;color:var(--brand);vertical-align:0}.logo .lgi{width:32px;height:32px;flex:none;display:block}
#theme{display:inline-grid;place-items:center}#theme .ic,#menu .ic{display:block;width:20px;height:20px;vertical-align:0}#menu .ic{margin:0 auto}
#theme .i-sun{display:none}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]) #theme .i-moon{display:none}:root:not([data-theme="light"]) #theme .i-sun{display:block}}
:root[data-theme="dark"] #theme .i-moon{display:none}:root[data-theme="dark"] #theme .i-sun{display:block}
#menu .i-close{display:none}#menu[aria-expanded="true"] .i-open{display:none}#menu[aria-expanded="true"] .i-close{display:block}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:9px}.btn .ic{width:18px;height:18px;vertical-align:0}
.sf{flex:1;min-width:200px;position:relative;display:block}.sf .ic{position:absolute;left:14px;top:50%;margin-top:-9px;width:18px;height:18px;color:var(--muted);pointer-events:none;vertical-align:0}.sf input{width:100%;min-width:0;padding-left:42px}
@media (max-width:720px){.sf{flex-basis:100%;min-width:0}.sf input{min-height:46px}}
.kk-ico .ic{display:block;width:18px;height:18px;vertical-align:0}
.crumb .ic{width:14px;height:14px;vertical-align:-2px}
.snav{padding:0;font-size:inherit}.snav .ic{display:block;width:22px;height:22px;vertical-align:0}
.shint .ic{width:14px;height:14px;vertical-align:-2px}
#top{display:grid;place-items:center;padding:0}#top .ic{display:block;width:20px;height:20px;vertical-align:0}
#lb button{display:inline-flex;align-items:center;justify-content:center;gap:6px}#lb button .ic{width:18px;height:18px;vertical-align:0}
.mapw button{display:inline-flex;align-items:center;gap:8px}.mapw button .ic{width:18px;height:18px;vertical-align:0}
.leaves i .ic{display:block;width:1em;height:1em;vertical-align:0;stroke-width:1.7}
.leaves i:nth-child(3n+1){color:#bfe3a8}.leaves i:nth-child(3n+2){color:#8fd0a0}.leaves i:nth-child(3n){color:#e8b857}
/* ===== liquid glass (tetap hijau) ===== */
:root{--gl-hi:rgba(255,255,255,.55);--gl-lo:rgba(255,255,255,.12);--gl-edge:rgba(255,255,255,.78);--gl-base:color-mix(in srgb,var(--card) 34%,transparent);--gl-g1:rgba(47,107,69,.95);--gl-g2:rgba(63,138,90,.84);--gl-btn:#fff;--gl-sec:rgba(255,255,255,.34);--gl-tint:34%;--ch-ink:#1b4a2e;--ch-v:#6b4600;--ch-l:#8a1d16;--ch-i:#27367a}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--gl-hi:rgba(255,255,255,.22);--gl-lo:rgba(255,255,255,.04);--gl-edge:rgba(255,255,255,.36);--gl-base:color-mix(in srgb,var(--card) 30%,transparent);--gl-g1:rgba(108,192,138,.94);--gl-g2:rgba(76,158,106,.82);--gl-btn:#07170e;--gl-sec:rgba(255,255,255,.2);--gl-tint:26%;--ch-ink:#c6f2d5;--ch-v:#ffe2a0;--ch-l:#ffc2bd;--ch-i:#d0d8ff}}
:root[data-theme="dark"]{--gl-hi:rgba(255,255,255,.22);--gl-lo:rgba(255,255,255,.04);--gl-edge:rgba(255,255,255,.36);--gl-base:color-mix(in srgb,var(--card) 30%,transparent);--gl-g1:rgba(108,192,138,.94);--gl-g2:rgba(76,158,106,.82);--gl-btn:#07170e;--gl-sec:rgba(255,255,255,.2);--gl-tint:26%;--ch-ink:#c6f2d5;--ch-v:#ffe2a0;--ch-l:#ffc2bd;--ch-i:#d0d8ff}
.grid:has(>.pc){grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:22px}
.pc{position:relative;isolation:isolate;display:flex;flex-direction:column;border-radius:28px;overflow:hidden;color:var(--ink);background:radial-gradient(90% 44% at 6% 100%,color-mix(in srgb,var(--brand) 20%,transparent),transparent 72%),radial-gradient(70% 36% at 100% 90%,color-mix(in srgb,var(--brand2) 7%,transparent),transparent 72%),var(--card);border:1px solid var(--line);box-shadow:0 14px 34px -22px rgba(15,43,28,.4);transition:transform .6s cubic-bezier(.2,.7,.2,1),box-shadow .6s cubic-bezier(.2,.7,.2,1)}
.pc[hidden]{display:none}
.pm{position:relative;height:240px;overflow:hidden;margin-bottom:-1px;background:linear-gradient(160deg,var(--g1),var(--g2))}
.pi{display:block;width:100%;height:100%;object-fit:cover;transition:transform 1.1s cubic-bezier(.2,.7,.2,1)}
.pc::before{content:"";position:absolute;left:0;right:0;top:112px;height:134px;z-index:1;pointer-events:none;background:linear-gradient(to bottom,transparent,color-mix(in srgb,var(--card) 62%,transparent) 55%,var(--card) 90%)}
.pt{position:absolute;left:18px;right:18px;bottom:34px;z-index:2;display:flex;flex-wrap:wrap;align-content:flex-end;gap:6px}
.pc .pt .pg,.pc .pt .mk{--tn:var(--brand);--ink:var(--ch-ink);display:inline-flex;align-items:center;font-size:12px;line-height:1.3;font-weight:700;padding:5px 12px;border-radius:99px;color:var(--ink);animation:none;
background:linear-gradient(135deg,var(--gl-hi),var(--gl-lo) 72%),linear-gradient(color-mix(in srgb,var(--tn) 17%,transparent),color-mix(in srgb,var(--tn) 17%,transparent)),var(--gl-base);
border:1px solid var(--gl-edge);-webkit-backdrop-filter:blur(14px) saturate(190%);backdrop-filter:blur(14px) saturate(190%);
box-shadow:inset 0 1px 0 rgba(255,255,255,.7),inset 0 -1px 3px rgba(255,255,255,.16),0 6px 16px -8px color-mix(in srgb,var(--tn) 60%,transparent)}
.pc .pt .mk.v{--tn:#e0a43a;--ink:var(--ch-v)}.pc .pt .mk.l{--tn:#e5534b;--ink:var(--ch-l)}.pc .pt .mk.i{--tn:#6f7fd6;--ink:var(--ch-i)}.pc .pt .mk.s{--tn:var(--brand);--ink:var(--ch-ink)}
.po{position:relative;z-index:2;flex:1;display:flex;flex-direction:column;gap:10px;padding:6px 20px 20px;margin-top:-14px}
.pc h3{font-size:1.3rem;line-height:1.2;color:var(--ink)}
.pd{flex:1;font-size:14px;line-height:1.55;color:var(--muted);display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;overflow:hidden;min-height:4.65em}
.pb{display:flex;gap:8px;position:relative;z-index:4}
.sb,aside .btn.o{display:flex;align-items:center;justify-content:center;gap:7px;color:var(--ch-ink);
background:linear-gradient(180deg,var(--gl-sec),transparent 62%),linear-gradient(color-mix(in srgb,var(--brand) var(--gl-tint),transparent),color-mix(in srgb,var(--brand) var(--gl-tint),transparent)),var(--gl-base);
border:1px solid color-mix(in srgb,var(--brand) 38%,var(--gl-edge));-webkit-backdrop-filter:blur(16px) saturate(190%);backdrop-filter:blur(16px) saturate(190%);
box-shadow:inset 0 1px 0 var(--gl-edge),inset 0 -10px 16px -10px color-mix(in srgb,var(--brand) 40%,transparent),0 8px 18px -10px color-mix(in srgb,var(--brand) 62%,transparent);transition:transform .3s,filter .3s,box-shadow .3s}
.sb{flex:1 1 0;min-width:0;height:40px;border-radius:99px;font-size:13.5px;font-weight:700;white-space:nowrap}
.sb .ic{width:16px;height:16px;vertical-align:0}
.sb:hover,aside .btn.o:hover{filter:brightness(1.06) saturate(1.15);transform:translateY(-1px)}
.pgo{display:block;height:48px;border-radius:99px}
.pgo .gl,aside .btn.p{display:flex;align-items:center;justify-content:center;gap:9px;font-weight:700;font-size:15px;color:var(--gl-btn);
background:linear-gradient(180deg,rgba(255,255,255,.36),rgba(255,255,255,0) 54%),linear-gradient(135deg,var(--gl-g1),var(--gl-g2));
border:1px solid rgba(255,255,255,.42);-webkit-backdrop-filter:blur(14px) saturate(180%);backdrop-filter:blur(14px) saturate(180%);
box-shadow:inset 0 1px 0 rgba(255,255,255,.65),inset 0 -12px 18px -12px rgba(0,0,0,.3),0 12px 24px -12px color-mix(in srgb,var(--brand) 85%,transparent);transition:filter .3s,transform .3s}
.pgo .gl{height:100%;border-radius:inherit}
.pgo .ic{width:18px;height:18px;vertical-align:0;transition:transform .3s}
.pgo::after{content:"";position:absolute;inset:0;z-index:3;border-radius:28px}
.pgo:focus-visible{outline:none}.pgo:focus-visible::after{outline:3px solid var(--brand2);outline-offset:-4px}
.pc:hover .pgo .gl{filter:brightness(1.12) saturate(1.1)}.pc:hover .pgo .ic{transform:translateX(3px)}
aside .btn{border-radius:14px;padding:12px 18px}aside .btn.p{width:100%}aside .btn.p:hover{filter:brightness(1.1) saturate(1.1);transform:translateY(-1px)}
aside .box{background:radial-gradient(90% 40% at 0 100%,color-mix(in srgb,var(--brand) 16%,transparent),transparent 72%),var(--card)}
@media (hover:hover) and (pointer:fine){.pc:hover{transform:translateY(-6px);box-shadow:0 28px 50px -24px rgba(15,43,28,.5)}.pc:hover .pi{transform:scale(1.05)}}
"""
EXTRA=sub(EXTRA)
css+="\n"+EXTRA
open("style.css","w",encoding="utf8").write(css)
# ---- potongan bersama
NAV='''<a class="skip" href="#isi">Lewati ke konten</a>
<header><div class="wrap"><nav aria-label="Navigasi utama"><a class="logo" href="/"><img src="/img/logo-mulusan.webp" alt="" width="32" height="32" class="lgi"><span class="lt"><span class="hm">Desa </span>Mulusan</span></a><div style="display:flex;align-items:center;min-width:0"><ul id="mainnav"><li><a href="/">Beranda</a></li><li><a href="/#profil">Profil</a></li><li><a href="/#wisata">Wisata</a></li><li><a href="/#umkm">UMKM</a></li><li><a href="/#galeri">Galeri</a></li><li><a href="/#faq">Tanya Jawab</a></li><li class="m-only"><a href="/#kontak">Lokasi</a></li></ul><button id="theme" aria-label="Ganti tema terang/gelap" aria-pressed="false" title="Ganti tema">[[i:moon:i-moon]][[i:sun:i-sun]]</button><button id="menu" aria-label="Buka menu" aria-expanded="false" aria-controls="mainnav">[[i:menu:i-open]][[i:x:i-close]]</button><a class="navcta" href="/#kontak">Lokasi<span>[[i:arrow-right]]</span></a></div></nav></div></header><script>(function(){var h=document.querySelector("header");function f(){h.classList.toggle("solid",scrollY>(h.classList.contains("solid")?8:32)||!document.querySelector(".hero,.phero"))}addEventListener("scroll",f,{passive:true});document.addEventListener("DOMContentLoaded",f);f()})()</script>'''
NAV=sub(NAV)
FL="".join(f'<a href="/{p["path"]}/">{e(p["n"])}</a>' for p in P.values() if not p.get("thin"))
FOOT=f'<footer><div class="wrap">© 2026 Desa Wisata Mulusan · Disusun berdasarkan pengalaman mahasiswa KKNT Kelompok 19, Universitas Duta Bangsa Surakarta, 2026<div class="fl" aria-label="Halaman">{FL}</div><br><a href="/">Beranda</a></div></footer>'
LB=re.search(r'<dialog id="lb".*?</dialog>',s,re.S).group(0)
THEME=re.search(r'<script>try\{var t=localStorage.*?</script>',s).group(0)
FONT='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@600;800&family=Plus+Jakarta+Sans:wght@400;500;700&family=Montserrat:wght@500;800&display=swap" media="print" onload="this.media=\'all\'"><noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@600;800&family=Plus+Jakarta+Sans:wght@400;500;700&family=Montserrat:wght@500;800&display=swap"></noscript>'
JS='''<script>
var root=document.documentElement,tb=document.getElementById("theme");
function setTheme(t){root.setAttribute("data-theme",t);tb.setAttribute("aria-pressed",t==="dark");try{localStorage.setItem("theme",t)}catch(e){}}
try{var sv=localStorage.getItem("theme");if(sv)setTheme(sv)}catch(e){}
tb.addEventListener("click",function(){setTheme(getComputedStyle(root).colorScheme==="dark"?"light":"dark")});
var mb=document.getElementById("menu"),mn=document.getElementById("mainnav");
function setMenu(o){mn.classList.toggle("open",o);mb.setAttribute("aria-expanded",o);mb.setAttribute("aria-label",o?"Tutup menu":"Buka menu")}
mb.addEventListener("click",function(){setMenu(!mn.classList.contains("open"))});
mn.addEventListener("click",function(e){if(e.target.closest("a"))setMenu(false)});
document.addEventListener("keydown",function(e){if(e.key==="Escape"&&mn.classList.contains("open")){setMenu(false);mb.focus()}});
var lb=document.getElementById("lb"),li=lb&&lb.querySelector("img"),g=[],ix=0;
function show(i){ix=(i+g.length)%g.length;var el=g[ix],c=el.getAttribute("data-cap")||"";li.src=el.getAttribute("data-zoom");li.alt=c;document.getElementById("lbt").textContent=c;document.getElementById("lbc").textContent=g.length>1?"  "+(ix+1)+"/"+g.length:""}
document.addEventListener("click",function(e){var z=e.target.closest("[data-zoom]");if(z&&lb&&lb.showModal){g=[].slice.call(document.querySelectorAll("[data-zoom]"));show(g.indexOf(z));var m=g.length>1;document.getElementById("lbp").style.display=document.getElementById("lbn").style.display=m?"":"none";lb.showModal()}if(e.target===lb)lb.close()});
document.addEventListener("keydown",function(e){if(lb&&lb.open){if(e.key==="ArrowRight")show(ix+1);if(e.key==="ArrowLeft")show(ix-1);return}if((e.key==="Enter"||e.key===" ")&&e.target.matches&&e.target.matches("[data-zoom]")){e.preventDefault();e.target.click()}});
[["lbp",-1],["lbn",1]].forEach(function(x){document.getElementById(x[0]).addEventListener("click",function(){show(ix+x[1])})});
document.getElementById("lbx").addEventListener("click",function(){lb.close()});
var mf=document.getElementById("mapgo");if(mf)mf.addEventListener("click",function(){var f=document.createElement("iframe");f.src=mf.getAttribute("data-src");f.title=mf.getAttribute("data-t");f.loading="lazy";f.referrerPolicy="no-referrer-when-downgrade";mf.parentNode.replaceChildren(f)});
var sh=document.getElementById("share");if(sh)sh.addEventListener("click",function(){var d={title:document.title,url:location.href};if(navigator.share){navigator.share(d).catch(function(){})}else if(navigator.clipboard){navigator.clipboard.writeText(d.url).then(function(){var o=sh.innerHTML;sh.innerHTML='[[i:check]]<span>Tautan disalin</span>';setTimeout(function(){sh.innerHTML=o},2000)})}else{prompt("Salin tautan:",d.url)}});
</script>'''
JS=sub(JS)
def mk(u):
    k=(u.get("k") or "")+("i" if str(u.get("img","")).endswith(".svg") else "")
    return ('<span class="mk v">Perlu verifikasi</span>' if "v" in k else "")+('<span class="mk l">Lokasi sulit dicari</span>' if "l" in k else "")+('<span class="mk i">Ilustrasi sementara</span>' if "i" in k else "")+('<span class="mk s">Informasi seadanya</span>' if "s" in k else "")
def sents(t): return re.split(r'(?<=\.)\s+(?=[A-Z])',t)
def wal(p): return "https://wa.me/"+p["wa"]+"?text="+up.quote(f"Halo, saya tertarik dengan {p['n']} dari katalog UMKM Desa Mulusan.",safe="-_.!~*'()")
def page(p):
    url=f"{BASE}/{p['path']}/";sv=p["hero"] not in DIM;img=f"/img/{p['hero']}"+(".svg" if sv else ".webp");w,h=DIM.get(p["hero"],(1200,675));oi=f"{BASE}/img/og/{'goa-ngeleng-mulut' if sv else p['hero']}.jpg"
    ss=sents(p["d"]);k=max(1,round(len(ss)/2)) if len(ss)>2 else len(ss)
    paras=[" ".join(ss[:k])]+([" ".join(ss[k:])] if ss[k:] else [])+p["extra"]
    mkc=mk(p["u"]);ver=(f'<div class="vbox"><div class="mks">{mkc}</div>'+(f'<p>{e(p["kn"])}</p>' if p["kn"] else "")+'</div>') if (mkc or p["kn"]) else ""
    gal="".join(f'<figure data-zoom="/img/{n}.webp" data-cap="{e(c)}" role="button" tabindex="0"><img src="/img/{n}-s.webp" alt="{e(al)}" width="{DIM[n+"-s"][0]}" height="{DIM[n+"-s"][1]}" loading="lazy" decoding="async"></figure>' for n,c,al in p["gal"])
    if p["slug"]=="bakso-beranak-pak-man" or p["slug"]=="kayu-ukir-pak-sumarno": pass
    btn="" if p["nomap"] else f'<a class="btn p" target="_blank" rel="noopener" href="{e(p["map"])}">{ic("map-pin")}<span>{"Buka di Google Maps" if p["exact"] else "Cari di Google Maps"}</span></a>'
    if p["wa"]: btn+=f'<a class="btn o" target="_blank" rel="noopener" href="{e(wal(p))}">{ic("message-circle")}<span>WhatsApp</span></a>'
    if p["ig"]: btn+=f'<a class="btn o" target="_blank" rel="noopener" href="https://www.instagram.com/{e(p["ig"])}/">{ic("camera")}<span>Instagram</span></a>'
    facts=[("Kategori",p["cat"]),("Lokasi",p["a"] or "Kalurahan Mulusan, Paliyan, Gunungkidul")]+([("Jam buka",p["jam"])] if p["jam"] else [])+([("Harga",p["h"])] if p["h"] else [])
    dl="".join(f"<dt>{e(a)}</dt><dd>{e(b)}</dd>" for a,b in facts)
    rel="".join(f'<a class="box" href="/{q["path"]}/"><b>{e(q["n"])}</b><span>{e(q["cat"])}</span></a>' for q in P.values() if q is not p and not q.get("thin"))
    dest={"@context":"https://schema.org","@type":p["ld"],"name":p["n"],"description":p["desc"],"url":url,"image":oi,"hasMap":p["map"],
      "address":{"@type":"PostalAddress","streetAddress":("Mulusan, "+p["a"]) if p["a"] else "Mulusan","addressLocality":"Paliyan","addressRegion":"DI Yogyakarta","addressCountry":"ID"}}
    if p["jam"]: dest["openingHours"]="Mo-Su 10:00-22:00"
    if p["wa"]: dest["telephone"]="+"+p["wa"]
    if p["ig"]: dest["sameAs"]=["https://www.instagram.com/"+p["ig"]+"/"]
    bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Beranda","item":BASE+"/"},{"@type":"ListItem","position":2,"name":p["crumb"][0],"item":BASE+p["crumb"][1]},{"@type":"ListItem","position":3,"name":p["n"],"item":url}]}
    lds="".join(f'<script type="application/ld+json">{json.dumps(o,ensure_ascii=False,separators=(",",":"))}</script>' for o in((bc,) if p.get("thin") else (dest,bc)))
    mapbox="" if p["nomap"] else f'<div class="mapw"><button type="button" id="mapgo" data-src="{e("https://www.google.com/maps?q="+up.quote(p["q"])+"&output=embed")}" data-t="Peta {e(p["n"])}">{ic("map")}<span>Tampilkan peta</span></button></div>'
    emb="https://www.google.com/maps?q="+up.quote(p["q"])+"&output=embed"
    return f'''<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(p["title"])}</title>
<meta name="description" content="{e(p["desc"])}">
<link rel="canonical" href="{url}">
{'<meta name="robots" content="noindex,follow">' if p.get("thin") else ""}
<meta name="theme-color" content="#17234a"><meta name="color-scheme" content="light dark">
<meta property="og:locale" content="id_ID"><meta property="og:type" content="article"><meta property="og:site_name" content="Kalurahan Mulusan">
<meta property="og:title" content="{e(p["title"])}"><meta property="og:description" content="{e(p["desc"])}"><meta property="og:url" content="{url}"><meta property="og:image" content="{oi}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{oi}">
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" type="image/png" href="/favicon-48x48.png" sizes="48x48"><link rel="icon" type="image/png" href="/favicon-192x192.png" sizes="192x192"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
{THEME}
{lds}
<link rel="preload" as="image" href="{img}" fetchpriority="high">
{FONT}
<link rel="stylesheet" href="/style.css?v=46">
</head>
<body>
{NAV}
<main id="isi">
<div class="phero"><div class="wrap"><nav class="crumb" aria-label="Breadcrumb"><a href="/">Beranda</a><span aria-hidden="true">{ic("chevron-right")}</span><a href="{p["crumb"][1]}">{p["crumb"][0]}</a><span aria-hidden="true">{ic("chevron-right")}</span><span aria-current="page">{e(p["n"])}</span></nav>
<span class="tag">{e(p["cat"])}</span><h1>{e(p["n"])}</h1><p class="sub">{e(p["sub"])}</p></div></div>
<section class="art"><div class="wrap artg">
<article>
<div class="fimg" data-zoom="{img}" data-cap="{e(p["n"])}" role="button" tabindex="0"><img src="{img}" alt="{e(next((f[2] for f in FIG if f[0]==p["hero"]),p["u"].get("alt","") if p["u"] else p["n"]) or p["n"])}" width="{w}" height="{h}" fetchpriority="high" decoding="async"></div>
<h2>Tentang {e(p["n"])}</h2>
{"".join(f"<p>{e(t)}</p>" for t in paras)}
{ver}
{"<h2>Foto</h2><div class='gal'>"+gal+"</div>" if gal else ""}
<h2>Lokasi</h2>
{mapbox}
<p>{e(p["a"]+", Kalurahan Mulusan, Kapanewon Paliyan, Kabupaten Gunungkidul." if p["a"] else "Kalurahan Mulusan, Kapanewon Paliyan, Kabupaten Gunungkidul, DI Yogyakarta.")}{" Lokasi pasti belum diketahui." if p["nomap"] else ("" if p["exact"] else " Titik pasti belum dikonfirmasi, tombol Maps membuka hasil pencarian.")}</p>
</article>
<aside class="side"><div class="box"><h3>Ringkasan</h3><dl>{dl}</dl>{btn}<button class="btn o share" id="share" type="button" style="margin-top:10px;width:100%">{ic("share-2")}<span>Bagikan halaman</span></button></div></aside>
</div></section>
<section style="background:color-mix(in srgb,var(--brand) 6%,transparent);padding:44px 0"><div class="wrap"><h2>Jelajahi lainnya</h2><div class="rel" style="margin-top:14px">{rel}</div></div></section>
</main>
{FOOT}
{LB}
{JS}
</body>
</html>'''
for p in P.values():
    os.makedirs(p["path"],exist_ok=True);open(p["path"]+"/index.html","w",encoding="utf8").write(page(p))
# ---- 404
os.makedirs("_t",exist_ok=True)
open("404.html","w",encoding="utf8").write(page(dict(P["goa-ngeleng"],path="404")).split("<main")[0].replace("Goa Ngeleng Mulusan, Paliyan, Gunungkidul | Desa Wisata Mulusan","Halaman tidak ditemukan | Desa Wisata Mulusan")+'<main id="isi"><section class="art"><div class="wrap"><h1>Halaman tidak ditemukan</h1><p style="margin:12px 0 20px">Alamat yang Anda buka tidak ada atau sudah dipindahkan.</p><a class="btn p" href="/">'+ic("house")+'<span>Kembali ke beranda</span></a></div></section></main>'+FOOT+"</body></html>")
shutil.rmtree("_t")
# ---- beranda
import unicodedata
def norm(x): return "".join(c for c in unicodedata.normalize("NFD",x.lower()) if not unicodedata.combining(c))
def card(u,filt=False):
    k=u.get("k") or "";m=u.get("m") or (MAPQ(u["q"]) if u.get("q") and "l" not in k else "");B=lambda h,x,n:f'<a class="sb" target="_blank" rel="noopener" href="{e(h)}">{ic(n)}<span>{x}</span></a>'
    sec=(B(m,"Lokasi","map-pin") if m else "")+(B(wal(dict(n=u["n"],wa=u["wa"])),"WhatsApp","message-circle") if u.get("wa") else "")+(B("https://www.instagram.com/"+u["ig"]+"/","Instagram","camera") if u.get("ig") else "")
    at=f' data-c="{e(u["c"])}" data-s="{e(norm(u["n"]+" "+u["d"]+" "+u["c"]))}"' if filt else ""
    return (f'<article class="pc"{at} style="--g1:{u["g"][0]};--g2:{u["g"][1]}"><div class="pm"><img class="pi" src="{e(u["img"])}" alt="{e(u.get("alt") or u["n"])}" loading="lazy" decoding="async" onerror="imgFail(this)"><div class="pt"><span class="pg">{e(u["c"])}</span>{mk(u)}</div></div><div class="po"><h3>{e(u["n"])}</h3><p class="pd">{e(u["d"])}</p>'
      +(f'<div class="pb">{sec}</div>' if sec else "")+f'<a class="pgo" href="/{u["p"]}/" aria-label="Lihat detail {e(u["n"])}"><span class="gl"><span>Lihat detail</span>{ic("arrow-right")}</span></a></div></article>')
def rep(old,new,cnt=1):
    global s
    assert old in s,old[:60];s=s.replace(old,new,cnt)
rep('<div class="grid" id="list"></div>','<div class="grid" id="list">'+"".join(card(u,True) for u in U)+"</div>")
rep('<noscript><p class="lead">Aktifkan JavaScript untuk melihat katalog UMKM.</p></noscript>\n','')
rep('<p id="count" aria-live="polite"></p>',f'<p id="count" aria-live="polite">{len(U)} dari {len(U)} usaha ditampilkan</p>')
NR='''function render(){var t=norm(term.trim()),n=0;[].forEach.call(list.children,function(a){var ok=(cat==="Semua"||a.dataset.c===cat)&&a.dataset.s.indexOf(t)>-1;a.hidden=!ok;if(ok)n++});empty.style.display=n?"none":"block";document.getElementById("count").textContent=n+" dari "+UMKM.length+" usaha ditampilkan"}
function renderChips'''
s,nn=re.subn(r'function render\(\)\{.*?\n\}\nfunction renderChips',lambda m:NR,s,1,flags=re.S);assert nn==1
ls=s.split("\n");ix=[i for i,l in enumerate(ls) if l.lstrip().startswith('<div class="card rv"><div class="ph"')];assert len(ix)==3
ls[ix[0]]="".join(card(u) for u in W);ls[ix[1]]=ls[ix[2]]=None;s="\n".join(l for l in ls if l is not None)
HT="Kalurahan Mulusan, Paliyan, Gunungkidul - Jelajahi UMKM Lokal dan Potensi Desa"
HD="Kalurahan Mulusan di Paliyan, Gunungkidul, DIY: profil kalurahan, wisata Goa Ngeleng, persawahan, dan katalog UMKM warga (batik, kayu ukir, bakso)."
OGD="Kenali Kalurahan Mulusan, Paliyan, Gunungkidul: Goa Ngeleng, persawahan, dan katalog UMKM warga."
rep("<title>Kalurahan Mulusan, Paliyan, Gunungkidul - Jelajahi UMKM Lokal dan Potensi Desa</title>",f"<title>{HT}</title>")
rep('<meta name="twitter:card" content="summary">','<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="'+BASE+'/img/og/goa-ngeleng-mulut.jpg"><meta property="og:image" content="'+BASE+'/img/og/goa-ngeleng-mulut.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:url" content="'+BASE+'/"><meta property="og:site_name" content="Kalurahan Mulusan"><link rel="canonical" href="'+BASE+'/"><meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1">')
rep('content="'+"Kalurahan Mulusan, Paliyan, Gunungkidul - Jelajahi UMKM Lokal dan Potensi Desa"+'">',f'content="{HT}">')
s=re.sub(r'(<meta property="og:description" content=")[^"]*"',r'\1'+OGD+'"',s,1)
s=re.sub(r'(<meta name="description" content=")[^"]*"',r'\1'+HD+'"',s,1)
home_ld={"@context":"https://schema.org","@graph":[{"@type":"WebSite","@id":BASE+"/#web","url":BASE+"/","name":"Kalurahan Mulusan","alternateName":["Mulusan","Desa Mulusan","Desa Wisata Mulusan"],"inLanguage":"id"},{"@type":"TouristDestination","@id":BASE+"/#desa","name":"Kalurahan Mulusan","alternateName":["Mulusan","Desa Mulusan","Desa Wisata Mulusan"],"url":BASE+"/","image":BASE+"/img/og/goa-ngeleng-mulut.jpg","description":"Desa wisata di Kapanewon Paliyan, Kabupaten Gunungkidul, DI Yogyakarta: Goa Ngeleng, persawahan, dan UMKM warga.","address":{"@type":"PostalAddress","addressLocality":"Paliyan","addressRegion":"DI Yogyakarta","addressCountry":"ID"},"includesAttraction":[{"@type":"TouristAttraction","name":"Goa Ngeleng","url":BASE+"/wisata/goa-ngeleng/"}]}]}
s=re.sub(r'<script type="application/ld\+json">.*?</script>','<script type="application/ld+json">'+json.dumps(home_ld,ensure_ascii=False,separators=(",",":"))+"</script>",s,1,flags=re.S)
s=re.sub(r'<link rel="preconnect" href="https://fonts.googleapis.com">.*?display=swap">',lambda m:FONT,s,1,flags=re.S)
rep("</style>\n<script>try{var t","</style>\n<script>try{var t") if False else None
i=s.index("</style>",s.index("<style>\n:root{"));s=s[:i]+EXTRA+s[i:]
# kartu Goa Ngeleng
s=re.sub(r'<footer><div class="wrap">(.*?)<br><a href="#beranda">',lambda m:'<footer><div class="wrap">'+m.group(1)+f'<div class="fl" aria-label="Halaman">{FL}</div><br><a href="#beranda">',s,1)
s=re.sub(r'(img/[\w-]+)\.jpg',r'\1.webp',s)
open("index.html","w",encoding="utf8").write(s.replace("\n","\r\n") if False else s)
# ---- sitemap/robots/vercel
urls=[("",1.0)]+[(p["path"]+"/",0.8) for p in P.values() if not p.get("thin")]+[("profil/",0.9)]
open("sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"<url><loc>{BASE}/{u}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>\n" for u,pr in urls)+"</urlset>\n")
open("robots.txt","w").write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
json.dump({"cleanUrls":True,"trailingSlash":True,"headers":[{"source":"/img/(.*)","headers":[{"key":"Cache-Control","value":"public, max-age=2592000"}]},{"source":"/style.css","headers":[{"key":"Cache-Control","value":"public, max-age=86400"}]},{"source":"/(.*)","headers":[{"key":"X-Content-Type-Options","value":"nosniff"},{"key":"Referrer-Policy","value":"strict-origin-when-cross-origin"}]}]},open("vercel.json","w"),indent=1)
open(".vercelignore","w").write("_tools\n")
print("OK",len(U),"kartu;",len(P),"halaman")
