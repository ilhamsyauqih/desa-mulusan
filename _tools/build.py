# Build: python3 _tools/build.py  (jalankan dari folder proyek). Sumber: _tools/index.src.html + folder img-src (jpg asli)
import re,json,os,subprocess,html,urllib.parse as up,shutil
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));os.chdir(R)
BASE="https://desamulusan.web.id";TODAY="2026-12-16";SRC="_tools/img-src"
s=open("_tools/index.src.html",encoding="utf8").read()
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
for k,p in P.items():
    u=next((x for x in U if x["n"]==p["n"]),{}) ;p["u"]=u
    for f in("d","kn","a","h","m","wa","ig","c"):
        p.setdefault(f if f!="c" else "cat",u.get(f,""))
    p.setdefault("extra",[]);p.setdefault("crumb",("UMKM","/#umkm"));p["slug"]=k
    p["map"]=p.get("m") or MAPQ(p["q"]);p["exact"]=bool(p.get("m"))
    p["gal"]=[f for f in FIG if f[0].startswith(p["pre"]) and f[0]!=p["hero"]]
    if k=="bakso-beranak-pak-man": pass
    og(p["hero"])
    for x in U:
        if x["n"]==p["n"]: x["p"]=p["path"]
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
@media (max-width:860px){.artg{grid-template-columns:1fr}aside.side{position:static}}"""
css+="\n"+EXTRA
open("style.css","w",encoding="utf8").write(css)
# ---- potongan bersama
NAV='''<a class="skip" href="#isi">Lewati ke konten</a>
<header><div class="wrap"><nav aria-label="Navigasi utama"><a class="logo" href="/">🌲 <span class="hm">Desa </span>Mulusan</a><div style="display:flex;align-items:center;min-width:0"><ul id="mainnav"><li><a href="/#profil">Profil</a></li><li><a href="/#wisata">Wisata</a></li><li><a href="/#umkm">UMKM</a></li><li><a href="/#galeri">Galeri</a></li><li><a href="/#faq">Tanya Jawab</a></li></ul><button id="theme" aria-label="Ganti tema terang/gelap" aria-pressed="false" title="Ganti tema">🌙</button><button id="menu" aria-label="Buka menu" aria-expanded="false" aria-controls="mainnav">☰</button></div></nav></div></header>'''
FL="".join(f'<a href="/{p["path"]}/">{e(p["n"])}</a>' for p in P.values())
FOOT=f'<footer><div class="wrap">© 2026 Desa Wisata Mulusan · Disusun berdasarkan pengalaman mahasiswa KKNT Kelompok 19, Universitas Duta Bangsa Surakarta, 2026<div class="fl" aria-label="Halaman">{FL}</div><br><a href="/">Beranda</a></div></footer>'
LB=re.search(r'<dialog id="lb".*?</dialog>',s,re.S).group(0)
THEME=re.search(r'<script>try\{var t=localStorage.*?</script>',s).group(0)
FONT='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@600;800&family=Plus+Jakarta+Sans:wght@400;500;700&display=swap" media="print" onload="this.media=\'all\'"><noscript><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:wght@600;800&family=Plus+Jakarta+Sans:wght@400;500;700&display=swap"></noscript>'
JS='''<script>
var root=document.documentElement,tb=document.getElementById("theme");
function setTheme(t){root.setAttribute("data-theme",t);tb.setAttribute("aria-pressed",t==="dark");tb.textContent=t==="dark"?"☀️":"🌙";try{localStorage.setItem("theme",t)}catch(e){}}
try{var sv=localStorage.getItem("theme");if(sv)setTheme(sv)}catch(e){}
tb.addEventListener("click",function(){setTheme(getComputedStyle(root).colorScheme==="dark"?"light":"dark")});
var mb=document.getElementById("menu"),mn=document.getElementById("mainnav");
function setMenu(o){mn.classList.toggle("open",o);mb.setAttribute("aria-expanded",o);mb.textContent=o?"✕":"☰";mb.setAttribute("aria-label",o?"Tutup menu":"Buka menu")}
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
var sh=document.getElementById("share");if(sh)sh.addEventListener("click",function(){var d={title:document.title,url:location.href};if(navigator.share){navigator.share(d).catch(function(){})}else if(navigator.clipboard){navigator.clipboard.writeText(d.url).then(function(){sh.textContent="Tautan disalin ✓";setTimeout(function(){sh.textContent="Bagikan halaman"},2000)})}else{prompt("Salin tautan:",d.url)}});
</script>'''
def sents(t): return re.split(r'(?<=\.)\s+(?=[A-Z])',t)
def wal(p): return "https://wa.me/"+p["wa"]+"?text="+up.quote(f"Halo, saya tertarik dengan {p['n']} dari katalog UMKM Desa Mulusan.",safe="-_.!~*'()")
def page(p):
    url=f"{BASE}/{p['path']}/";img=f"/img/{p['hero']}.webp";w,h=DIM[p["hero"]];oi=f"{BASE}/img/og/{p['hero']}.jpg"
    ss=sents(p["d"]);k=max(1,round(len(ss)/2)) if len(ss)>2 else len(ss)
    paras=[" ".join(ss[:k])]+([" ".join(ss[k:])] if ss[k:] else [])+p["extra"]
    kk=p["u"].get("k","") if p["u"] else "v"
    marks=('<span class="mk v">Perlu verifikasi</span>' if "v" in kk or p["slug"]=="goa-ngeleng" else "")
    ver=f'<div class="vbox"><div class="mks">{marks}</div><p>{e(p["kn"])}</p></div>' if p["kn"] else ""
    gal="".join(f'<figure data-zoom="/img/{n}.webp" data-cap="{e(c)}" role="button" tabindex="0"><img src="/img/{n}-s.webp" alt="{e(al)}" width="{DIM[n+"-s"][0]}" height="{DIM[n+"-s"][1]}" loading="lazy" decoding="async"></figure>' for n,c,al in p["gal"])
    if p["slug"]=="bakso-beranak-pak-man" or p["slug"]=="kayu-ukir-pak-sumarno": pass
    btn=f'<a class="btn p" target="_blank" rel="noopener" href="{e(p["map"])}">📍 {"Buka di Google Maps" if p["exact"] else "Cari di Google Maps"}</a>'
    if p["wa"]: btn+=f'<a class="btn o" target="_blank" rel="noopener" href="{e(wal(p))}">WhatsApp</a>'
    if p["ig"]: btn+=f'<a class="btn o" target="_blank" rel="noopener" href="https://www.instagram.com/{e(p["ig"])}/">Instagram</a>'
    facts=[("Kategori",p["cat"]),("Lokasi",p["a"] or "Kalurahan Mulusan, Paliyan, Gunungkidul")]+([("Jam buka",p["jam"])] if p["jam"] else [])+([("Harga",p["h"])] if p["h"] else [])
    dl="".join(f"<dt>{e(a)}</dt><dd>{e(b)}</dd>" for a,b in facts)
    rel="".join(f'<a class="box" href="/{q["path"]}/"><b>{e(q["n"])}</b><span>{e(q["cat"])}</span></a>' for q in P.values() if q is not p)
    dest={"@context":"https://schema.org","@type":p["ld"],"name":p["n"],"description":p["desc"],"url":url,"image":oi,"hasMap":p["map"],
      "address":{"@type":"PostalAddress","streetAddress":("Mulusan, "+p["a"]) if p["a"] else "Mulusan","addressLocality":"Paliyan","addressRegion":"DI Yogyakarta","addressCountry":"ID"}}
    if p["jam"]: dest["openingHours"]="Mo-Su 10:00-22:00"
    if p["wa"]: dest["telephone"]="+"+p["wa"]
    if p["ig"]: dest["sameAs"]=["https://www.instagram.com/"+p["ig"]+"/"]
    bc={"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Beranda","item":BASE+"/"},{"@type":"ListItem","position":2,"name":p["crumb"][0],"item":BASE+p["crumb"][1]},{"@type":"ListItem","position":3,"name":p["n"],"item":url}]}
    lds="".join(f'<script type="application/ld+json">{json.dumps(o,ensure_ascii=False,separators=(",",":"))}</script>' for o in(dest,bc))
    emb="https://www.google.com/maps?q="+up.quote(p["q"])+"&output=embed"
    return f'''<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(p["title"])}</title>
<meta name="description" content="{e(p["desc"])}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#17234a"><meta name="color-scheme" content="light dark">
<meta property="og:locale" content="id_ID"><meta property="og:type" content="article"><meta property="og:site_name" content="Desa Wisata Mulusan">
<meta property="og:title" content="{e(p["title"])}"><meta property="og:description" content="{e(p["desc"])}"><meta property="og:url" content="{url}"><meta property="og:image" content="{oi}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{oi}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'%3E%3Ctext y='.9em' font-size='90'%3E🌲%3C/text%3E%3C/svg%3E">
{THEME}
{lds}
<link rel="preload" as="image" href="{img}" fetchpriority="high">
{FONT}
<link rel="stylesheet" href="/style.css?v=36">
</head>
<body>
{NAV}
<main id="isi">
<div class="phero"><div class="wrap"><nav class="crumb" aria-label="Breadcrumb"><a href="/">Beranda</a><span aria-hidden="true">›</span><a href="{p["crumb"][1]}">{p["crumb"][0]}</a><span aria-hidden="true">›</span><span aria-current="page">{e(p["n"])}</span></nav>
<span class="tag">{e(p["cat"])}</span><h1>{e(p["n"])}</h1><p class="sub">{e(p["sub"])}</p></div></div>
<section class="art"><div class="wrap artg">
<article>
<div class="fimg" data-zoom="{img}" data-cap="{e(p["n"])}" role="button" tabindex="0"><img src="{img}" alt="{e(next((f[2] for f in FIG if f[0]==p["hero"]),p["u"].get("alt","") if p["u"] else p["n"]) or p["n"])}" width="{w}" height="{h}" fetchpriority="high" decoding="async"></div>
<h2>Tentang {e(p["n"])}</h2>
{"".join(f"<p>{e(t)}</p>" for t in paras)}
{ver}
{"<h2>Foto</h2><div class='gal'>"+gal+"</div>" if gal else ""}
<h2>Lokasi</h2>
<div class="mapw"><button type="button" id="mapgo" data-src="{e(emb)}" data-t="Peta {e(p["n"])}">Tampilkan peta</button></div>
<p>{e(p["a"]+", Kalurahan Mulusan, Kapanewon Paliyan, Kabupaten Gunungkidul." if p["a"] else "Kalurahan Mulusan, Kapanewon Paliyan, Kabupaten Gunungkidul, DI Yogyakarta.")}{"" if p["exact"] else " Titik pasti belum dikonfirmasi, tombol Maps membuka hasil pencarian."}</p>
</article>
<aside class="side"><div class="box"><h3>Ringkasan</h3><dl>{dl}</dl>{btn}<button class="btn o share" id="share" type="button" style="margin-top:10px;width:100%">Bagikan halaman</button></div></aside>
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
open("404.html","w",encoding="utf8").write(page(dict(P["goa-ngeleng"],path="404")).split("<main")[0].replace("Goa Ngeleng Mulusan, Paliyan, Gunungkidul | Desa Wisata Mulusan","Halaman tidak ditemukan | Desa Wisata Mulusan")+'<main id="isi"><section class="art"><div class="wrap"><h1>Halaman tidak ditemukan</h1><p style="margin:12px 0 20px">Alamat yang Anda buka tidak ada atau sudah dipindahkan.</p><a class="btn p" href="/">Kembali ke beranda</a></div></section></main>'+FOOT+"</body></html>")
shutil.rmtree("_t")
# ---- beranda
def card(u):
    ph=bool(re.search(r"\.jpe?g$",u.get("img","")));wa=u.get("wa") or ""
    zoom=f' role="button" tabindex="0" data-zoom="{e(u.get("full") or u["img"])}" data-cap="{e(u["n"])}"' if ph else ""
    m=u.get("m");loc=f'<a class="loc" target="_blank" rel="noopener" href="{e(m if re.match("https?:",m) else MAPQ(m))}">📍 Lokasi</a>' if m else ""
    kk=(u.get("k") or "")+("i" if u.get("img") and not ph else "")
    mk=""
    if kk: mk='<div class="mks">'+('<span class="mk v">Perlu verifikasi</span>' if "v" in kk else "")+('<span class="mk l">Lokasi sulit dicari</span>' if "l" in kk else "")+('<span class="mk i">Ilustrasi sementara</span>' if "i" in kk else "")+"</div>"+(f'<p class="mkn">{e(u["kn"])}</p>' if u.get("kn") else "")
    wl=f'<a class="wa" target="_blank" rel="noopener" href="{e(wal(dict(n=u["n"],wa=wa)))}">WhatsApp</a>' if wa else ""
    ig=f'<a class="ig" target="_blank" rel="noopener" href="https://www.instagram.com/{e(u["ig"])}/">Instagram</a>' if u.get("ig") else ""
    det=f'<a class="det" href="/{u["p"]}/">Selengkapnya</a>' if u.get("p") else ""
    L=wl+ig+loc+det
    return (f'<article class="card rv in"><div class="ph"{zoom} style="background:linear-gradient(135deg,{u["g"][0]},{u["g"][1]})">{u["e"]}'+(f'<img src="{e(u["img"])}" alt="{e(u.get("alt") or u["n"])}" loading="lazy" onerror="imgFail(this)">' if u.get("img") else "")+'</div>'
      f'<div class="bd"><span class="tag">{e(u["c"])}</span><h3>{e(u["n"])}</h3><p class="dsc">{e(u["d"])}</p><button class="more" type="button" hidden aria-expanded="false">Baca selengkapnya</button>{mk}'
      +(f'<span class="meta">Harga: {e(u["h"])}</span>' if u.get("h") else "")+(f'<span class="meta">Lokasi: {e(u["a"])}</span>' if u.get("a") else "")+(f'<div class="links">{L}</div>' if L else "")+"</div></article>")
def rep(old,new,cnt=1):
    global s
    assert old in s,old[:60];s=s.replace(old,new,cnt)
for u in U:
    if u.get("p"): rep('{n:"'+u["n"]+'",','{p:"'+u["p"]+'", n:"'+u["n"]+'",')
rep("var kk = (u.k||\"\")","var det = u.p ? '<a class=\"det\" href=\"/'+u.p+'/\">Selengkapnya</a>' : '';\n    var kk = (u.k||\"\")")
rep("((wa||ig||loc)?'<div class=\"links\">'+wa+ig+loc+'</div>':'')","((wa||ig||loc||det)?'<div class=\"links\">'+wa+ig+loc+det+'</div>':'')")
rep("/\\.jpe?g$/i","/\\.(jpe?g|webp)$/i")
rep('<div class="grid" id="list"></div>','<div class="grid" id="list">'+"".join(card(u) for u in U)+"</div>")
rep('<noscript><p class="lead">Aktifkan JavaScript untuk melihat katalog UMKM.</p></noscript>\n','')
rep('<p id="count" aria-live="polite"></p>',f'<p id="count" aria-live="polite">{len(U)} dari {len(U)} usaha ditampilkan</p>')
HT="Desa Mulusan, Paliyan, Gunungkidul – Desa Wisata, Goa Ngeleng &amp; UMKM"
HD="Desa Wisata Mulusan, Paliyan, Gunungkidul: profil desa, Goa Ngeleng, persawahan, dan katalog UMKM warga (Batik Tulus, kayu ukir, bakso). Disusun oleh mahasiswa KKNT UDB Surakarta 2026."
rep("<title>Desa Wisata Mulusan – Paliyan, Gunungkidul</title>",f"<title>{HT}</title>")
rep('<meta name="twitter:card" content="summary">','<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="'+BASE+'/img/og/goa-ngeleng-mulut.jpg"><meta property="og:image" content="'+BASE+'/img/og/goa-ngeleng-mulut.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:url" content="'+BASE+'/"><meta property="og:site_name" content="Desa Wisata Mulusan"><link rel="canonical" href="'+BASE+'/">')
rep('content="Desa Wisata Mulusan – Paliyan, Gunungkidul">',f'content="{HT}">')
s=re.sub(r'(<meta property="og:description" content=")[^"]*"',r'\1'+HD[:140].rsplit(" ",1)[0]+'"',s,1)
s=re.sub(r'(<meta name="description" content=")[^"]*"',r'\1'+HD+'"',s,1)
home_ld={"@context":"https://schema.org","@graph":[{"@type":"WebSite","@id":BASE+"/#web","url":BASE+"/","name":"Desa Wisata Mulusan","inLanguage":"id"},{"@type":"TouristDestination","@id":BASE+"/#desa","name":"Desa Wisata Mulusan","url":BASE+"/","image":BASE+"/img/og/goa-ngeleng-mulut.jpg","description":"Desa wisata di Kapanewon Paliyan, Kabupaten Gunungkidul, DI Yogyakarta: Goa Ngeleng, persawahan, dan UMKM warga.","address":{"@type":"PostalAddress","addressLocality":"Paliyan","addressRegion":"DI Yogyakarta","addressCountry":"ID"},"includesAttraction":[{"@type":"TouristAttraction","name":"Goa Ngeleng","url":BASE+"/wisata/goa-ngeleng/"}]}]}
s=re.sub(r'<script type="application/ld\+json">.*?</script>','<script type="application/ld+json">'+json.dumps(home_ld,ensure_ascii=False,separators=(",",":"))+"</script>",s,1,flags=re.S)
s=re.sub(r'<link rel="preconnect" href="https://fonts.googleapis.com">.*?display=swap">',lambda m:FONT,s,1,flags=re.S)
rep("</style>\n<script>try{var t","</style>\n<script>try{var t") if False else None
i=s.index("</style>",s.index("<style>",s.index("</noscript>")));s=s[:i]+EXTRA+s[i:]
# kartu Goa Ngeleng
rep('<p class="mkn">Tarif, jam, akses, dan titik lokasi perlu dicek ke Pokdarwis.','<div class="links"><a class="loc" target="_blank" rel="noopener" href="'+MAPQ(P["goa-ngeleng"]["q"])+'">📍 Lokasi</a><a class="det" href="/wisata/goa-ngeleng/">Selengkapnya</a></div><p class="mkn">Tarif, jam, akses, dan titik lokasi perlu dicek ke Pokdarwis.')
s=re.sub(r'<footer><div class="wrap">(.*?)<br><a href="#beranda">',lambda m:'<footer><div class="wrap">'+m.group(1)+f'<div class="fl" aria-label="Halaman">{FL}</div><br><a href="#beranda">',s,1)
s=re.sub(r'(img/[\w-]+)\.jpg',r'\1.webp',s)
open("index.html","w",encoding="utf8").write(s.replace("\n","\r\n") if False else s)
# ---- sitemap/robots/vercel
urls=[("",1.0)]+[(p["path"]+"/",0.8) for p in P.values()]
open("sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+"".join(f"<url><loc>{BASE}/{u}</loc><lastmod>{TODAY}</lastmod><priority>{pr}</priority></url>\n" for u,pr in urls)+"</urlset>\n")
open("robots.txt","w").write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
json.dump({"cleanUrls":True,"trailingSlash":True,"headers":[{"source":"/img/(.*)","headers":[{"key":"Cache-Control","value":"public, max-age=2592000"}]},{"source":"/style.css","headers":[{"key":"Cache-Control","value":"public, max-age=86400"}]},{"source":"/(.*)","headers":[{"key":"X-Content-Type-Options","value":"nosniff"},{"key":"Referrer-Policy","value":"strict-origin-when-cross-origin"}]}]},open("vercel.json","w"),indent=1)
open(".vercelignore","w").write("_tools\n")
print("OK",len(U),"kartu;",len(P),"halaman")
