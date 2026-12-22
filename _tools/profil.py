# Jalankan dari folder proyek: python3 _tools/profil.py
import re,os
t=open("wisata/goa-ngeleng/index.html",encoding="utf8").read()
head=t[:t.index("</head>")]
title="Profil Kalurahan Mulusan, Paliyan, Gunungkidul"
desc="Profil Kalurahan Mulusan: wilayah, batas, padukuhan, penduduk, visi misi, dan bagan susunan pemerintah kalurahan."
head=re.sub(r'<title>.*?</title>',f'<title>{title}</title>',head)
head=re.sub(r'((?:name="description"|property="og:title"|property="og:description") content=")[^"]*',lambda m:m[1]+(title if "title" in m[1] else desc),head)
head=head.replace("/wisata/goa-ngeleng/","/profil/")
head=re.sub(r'<link rel="preload" as="image"[^>]*>|<script type="application/ld\+json">.*?</script>','',head,flags=re.S)
hdr=re.search(r'<header.*?</header>',t,re.S)[0]; ft=re.search(r'<footer.*?</footer>',t,re.S)[0]
tail=t[t.index("</footer>")+9:]
def n(j,o,c=""): return f'<div class="nd {c}"><span>{j}</span><b>{o}</b></div>'
def li(a): return "".join(f"<li>{x}</li>" for x in a)
def dl(a): return "<dl>"+"".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k,v in a)+"</dl>"
kasi="".join(n(*x,"k") for x in [("Jagabaya","Budi Raharjo"),("Ulu-Ulu","Nurul Arifin"),("Kamituwa","Raudhotul Munawaroh")])
kaur="".join(n(*x,"u") for x in [("Kaur Danarta","Wawanto, S.Pd."),("Kaur Tata Laksana","Bang Bintulu Aji, S.Pd."),("Kaur Pangripta","Penjabat (Pj.)")])
duk="".join(n("Dukuh "+a,b,"d") for a,b in [("Muntuk","Gunadi"),("Kenteng","Taufiq Dwi Arifin"),("Karangmiri","Widarto"),("Mulusan","Marno"),("Watugilang A","Budi Fitrianto"),("Watugilang B","Suparman")])
css="""<style>
.pf section{padding:40px 0;border-bottom:1px solid var(--line)}.pf h1{font-size:clamp(28px,5vw,44px);line-height:1.15}.pf h2{margin-bottom:16px}
.pf .top{padding-top:110px}.pf p{max-width:70ch}.pf .cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:32px}
.pf dl div{display:flex;justify-content:space-between;gap:16px;padding:9px 0;border-bottom:1px solid var(--line)}.pf dd{font-weight:700;text-align:right;margin:0}
.pf ol{padding-left:20px}.pf blockquote{margin:0 0 20px;font-size:clamp(19px,2.6vw,25px);line-height:1.45;font-weight:700;color:var(--brand);max-width:40ch}
.org{--l:var(--brand);margin-top:24px;text-align:center}
.nd{background:var(--card);border:1px solid var(--line);border-top:4px solid var(--brand);border-radius:10px;padding:10px 8px;line-height:1.3;min-width:0}
.nd span{display:block;font-size:12.5px;color:var(--muted)}.nd b{font-size:14px}.nd.k{border-top-color:var(--brand2)}.nd.u{border-top-color:#16808a}.nd.d{border-top-color:#d4603f}
.head{display:grid;grid-template-columns:1fr 220px 1fr;align-items:center}.head .bm{justify-self:end;width:200px;margin-right:48px;position:relative}
.head .bm:after{content:"";position:absolute;left:100%;top:50%;width:48px;border-top:2px dashed var(--l)}
.mid{display:grid;grid-template-columns:1fr 1fr;column-gap:40px;position:relative;padding:28px 0}
.mid:before,.bot:before{content:"";position:absolute;left:calc(50% - 1px);top:0;bottom:0;width:2px;background:var(--l)}
.row{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}.row.six{grid-template-columns:repeat(6,1fr)}
.row>.nd{position:relative;margin-top:20px}
.row>.nd:before{content:"";position:absolute;left:50%;bottom:100%;height:20px;border-left:2px solid var(--l);margin-top:-4px}
.row>.nd:after{content:"";position:absolute;bottom:calc(100% + 22px);left:-5px;right:-5px;border-top:2px solid var(--l)}
.row>.nd:first-child:after{left:50%}.row>.nd:last-child:after{right:50%}
.kas{align-self:start;position:relative;margin-top:34px}.kas:after{content:"";position:absolute;left:calc(100% - 17%);right:-20px;top:0;border-top:2px solid var(--l)}
.sek{position:relative}.sek>.nd{width:60%;margin:auto;position:relative}.sek>.nd:before{content:"";position:absolute;right:100%;top:50%;width:calc(33.3% + 20px);border-top:2px solid var(--l)}
.sek>i{display:block;width:2px;height:20px;background:var(--l);margin:auto}.sek .row>.nd{margin-top:18px}
.bot{position:relative;padding-top:24px}.bot:before{bottom:auto;height:24px}
@media(max-width:860px){
.org{text-align:left}.head{display:flex;flex-direction:column-reverse;align-items:stretch}.head .bm{width:auto;margin:12px 0 0}.head .bm:after{left:24px;top:auto;bottom:calc(100% + 4px);width:0;height:12px;border:0;border-left:2px dashed var(--l)}
.mid,.bot{display:block;padding:0 0 0 22px;margin-left:10px;border-left:2px solid var(--l)}.mid:before,.bot:before,.kas:after,.sek>i,.sek>.nd:before{display:none}
.kas{margin:0}.row,.row.six{display:block}.sek>.nd{width:auto;margin-top:12px}.sek .row{margin-left:24px}
.row>.nd,.sek .row>.nd,.sek>.nd{margin-top:12px}.row>.nd:before,.sek>.nd:before{display:block;content:"";position:absolute;left:auto;right:100%;top:50%;bottom:auto;width:22px;height:0;margin:0;border:0;border-top:2px solid var(--l)}
.sek .row>.nd:before{width:46px}.row>.nd:after{display:none}.bot{padding-top:1px}}
</style>"""
body=f"""<main class="pf">
<section class="top"><div class="wrap"><h1>Profil Kalurahan Mulusan</h1><p>Kalurahan di Kapanewon Paliyan, Kabupaten Gunungkidul, Daerah Istimewa Yogyakarta. Wilayahnya berada di ketinggian 100–150 meter di atas permukaan laut, terbagi dalam 6 padukuhan, dan sebagian besar warganya bertani.</p></div></section>
<section><div class="wrap cols"><div><h2>Wilayah</h2>{dl([("Luas","668,7 ha"),("Curah hujan rata-rata","800 mm/tahun"),("Utara","Kalurahan Pampang"),("Timur","Kalurahan Giring"),("Selatan","Kalurahan Monggol"),("Barat","Kalurahan Karangasem"),("Ke pusat Kapanewon","4 km"),("Ke ibu kota Kabupaten","10 km"),("Ke ibu kota Provinsi","50 km")])}</div>
<div><h2>Luas padukuhan</h2>{dl([(a,b+" ha") for a,b in [("Muntuk","98,7"),("Kenteng","116,2"),("Karangmiri","119,2"),("Mulusan","116,2"),("Watugilang A","116,2"),("Watugilang B","102,2")]])}</div></div></section>
<section><div class="wrap cols"><div><h2>Penduduk</h2><p>Per 30 Juni 2026.</p>{dl([("Jumlah jiwa","5.535"),("Laki-laki","2.798"),("Perempuan","2.737")])}</div>
<div><h2>Mata pencaharian</h2><p>Kelompok terbesar, semester I 2026.</p>{dl([("Petani","1.540"),("Wiraswasta/pedagang","1.199"),("Karyawan swasta","150"),("Pegawai negeri sipil","74"),("Pensiunan","57")])}</div></div></section>
<section><div class="wrap"><h2>Visi dan misi</h2><blockquote>Menjadi pemerintah yang baik, bersih, cerdas, dan responsif untuk mewujudkan masyarakat mandiri dan lebih maju.</blockquote><ol>{li(["Menetapkan transformasi birokrasi dan pemberdayaan SDM","Meningkatkan kemampuan pengelolaan keuangan dan aset kalurahan","Meningkatkan kualitas infrastruktur","Meningkatkan pengembangan pertanian dalam arti luas","Meningkatkan pemanfaatan dan pengelolaan sumber daya alam","Meningkatkan fasilitas pengembangan UMKM, dunia usaha, dan koperasi","Meningkatkan mutu pendidikan dan pelayanan kesehatan","Meningkatkan kualitas dan daya saing produk barang dan jasa","Meningkatkan komunikasi dengan masyarakat secara terbuka"])}</ol></div></section>
<section id="bagan"><div class="wrap"><h2>Susunan pemerintah kalurahan</h2><p>Data per Juni 2026. Garis putus-putus menunjukkan hubungan kemitraan dengan Bamuskal.</p>
<div class="org"><div class="head">{n("Ketua Bamuskal","Drs. Sucipto","bm")}{n("Lurah","Supodo")}</div>
<div class="mid"><div class="row kas">{kasi}</div><div class="sek">{n("Carik","Andy Prabowo","u")}<i></i><div class="row">{kaur}</div></div></div>
<div class="bot"><div class="row six">{duk}</div></div></div></div></section>
<section><div class="wrap cols"><div><h2>Badan Permusyawaratan Kalurahan</h2>{dl([("Ketua","Drs. Sucipto"),("Wakil Ketua","Rudiyanto"),("Sekretaris","Purwanto"),("Bidang Pemerintahan","Paryono"),("Bidang Pembangunan","Choirul Ma’sum")])}</div><div><h2>Anggota dan staf</h2><p><b>Anggota Bamuskal:</b> Suprapti; Miftakhul Jannah, S.Pd.I.; Tri Nurhayati; Ahmad Sapingi, S.Pd.I.</p><p><b>Staf pemerintahan:</b> Marsono, Darmanto, Sofyan Ashari, Ridwan Susanto.</p></div></div></section>
<section><div class="wrap"><p>Sumber: Laporan Penyelenggaraan Pemerintahan Kalurahan Akhir Masa Jabatan Lurah Mulusan 2018–2026.</p></div></section>
</main>"""
os.makedirs("profil",exist_ok=True)
open("profil/index.html","w",encoding="utf8").write(head+css+"</head>\n<body>\n"+hdr+body+ft+tail)
