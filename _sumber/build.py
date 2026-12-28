import os, html
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
os.makedirs(OUT + "/assets", exist_ok=True)
import hashlib
def _ver(n):
    try: return hashlib.md5(open(os.path.join(OUT, "assets", n), "rb").read()).hexdigest()[:8]
    except OSError: return "1"
VER_CSS, VER_JS = _ver("style.css"), _ver("app.js")
E = html.escape

# Form booking online rombongan sekolah, komunitas & ulang tahun (workflow n8n "ED · Form Booking Rombongan & Ulang Tahun").
# Kalau subdomain booking.pilarmas.online sudah dipasang di Caddy, cukup ganti alamat ini lalu build ulang.
BOOKING = "https://n8n.pilarmas.online/webhook/form/booking"
DAFTAR_HDJ = "https://n8n.pilarmas.online/webhook/form/hdjunior"  # formulir pendaftaran Kelas BIMBA HD Junior (n8n → sistem HD Junior)
BOOK_SEKOLAH, BOOK_KOMUNITAS, BOOK_ULTAH = BOOKING + "?jenis=sekolah", BOOKING + "?jenis=komunitas", BOOKING + "?jenis=ultah"

# Website & formulir milik tiap divisi. Setiap formulir tetap mengirim ke sistem divisinya sendiri;
# pilarmas.online hanya menautkan ke alamat-alamat ini.
DAFTAR_LES = "https://daftarlesrenang.pilarmas.online/"
DAFTAR_HDS = "https://daftarsiswahd.pilarmas.online/"
DAFTAR_GHS = "https://daftarsiswaghs.pilarmas.online/"
WEB_HYDRO, MITRA_HYDRO = "https://hydropilarmas.com/", "https://hydropilarmas.com/mitra/"
WEB_HDS = "https://hdstar.pilarmas.online/LP/"
WEB_HDJ = "https://hdjunior.online/FormDaftar/"
WEB_GHS = "https://kerjakeluarnegeri.com/"
EXT = 'target="_blank" rel="noopener"'

# Game "Jelajah Kawasan Pilar Mas". Website hanya memasang iklan dan tautan; game tetap berjalan di alamat ini.
GAME = "https://vansmzim-commits.github.io/jelajah-kawasan-pilar-mas/"

# Kode pelacakan Konektor (dipasang di halaman Edu Wisata).
KONEKTOR = """<!-- Konektor Tracking Code -->
<script>
!function(w,d,t,u,k,a,m){w['KonektorObject']=k;w[k]=w[k]||function(){
(w[k].q=w[k].q||[]).push(arguments)},w[k].l=1*new Date();a=d.createElement(t),
m=d.getElementsByTagName(t)[0];a.async=1;a.src=u;m.parentNode.insertBefore(a,m)
}(window,document,'script','https://cdn.konektor.id/tracker.min.js','konektor');

konektor('init', 'WS-TPU9LW');
konektor('track', 'PageView');
</script>
<!-- End Konektor Tracking Code -->
"""

I = {
 "wa": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 11.5a8.5 8.5 0 0 1-12.6 7.4L3 20l1.2-4.2A8.5 8.5 0 1 1 20 11.5z"/><path d="M9 9.5c0 3 2.5 5.5 5.5 5.5"/></svg>',
 "chev": '<svg class="chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>',
 "menu": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h10"/></svg>',
 "close": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>',
 "plus": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M12 5v14M5 12h14"/></svg>',
 "check": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="10" fill="currentColor" opacity=".15" stroke="none"/><path d="m7.5 12.5 3 3 6-6.5"/></svg>',
}

LOGO = '<svg viewBox="0 0 48 48" aria-hidden="true"><rect width="48" height="48" rx="14" fill="#15284A"/><path d="M8 30c4-3 8-3 12 0s8 3 12 0 6-2 8-1" stroke="#1E9DB0" stroke-width="3.2" fill="none" stroke-linecap="round"/><path d="M8 37c4-3 8-3 12 0s8 3 12 0 6-2 8-1" stroke="#B68A4A" stroke-width="3.2" fill="none" stroke-linecap="round"/><path d="M17 25V11h8a5 5 0 0 1 0 10h-8" stroke="#fff" stroke-width="3.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></svg>'

DIVS = [
 ("Edu Wisata Kolam Renang", "edu-wisata.html", "#1E9DB0", "Kolam renang keluarga, les renang, dan tempat acara.", [
   ("Tiket & langganan", "edu-wisata.html#tiket"), ("Fasilitas", "fasilitas.html"), ("Les renang", "edu-wisata.html#les"), ("Paket ulang tahun", "ulang-tahun.html"),
   ("Arisan & keluarga", "edu-wisata.html#arisan"), ("Komunitas & perusahaan", "edu-wisata.html#komunitas"),
   ("Sekolah & edukasi", "edu-wisata.html#sekolah"), ("Program musiman", "edu-wisata.html#musiman")]),
 ("HD Star Course", "hd-star.html", "#B68A4A", "Les bahasa Inggris & Kelas BIMBA HD Junior.", [
   ("Kelas sesuai usia", "hd-star.html#kelas"), ("HD Junior (BIMBA 4–6 th)", "hd-star.html#junior"), ("Program khusus", "hd-star.html#khusus"), ("Untuk sekolah", "hd-star.html#sekolah"), ("Cara daftar", "hd-star.html#daftar"), ("Website HD Star ↗", WEB_HDS), ("Website HD Junior ↗", WEB_HDJ)]),
 ("Globe.Net", "globe-net.html", "#3B6FB6", "Internet rumah dan usaha di Sukabumi.", [
   ("Internet rumah", "globe-net.html#rumah"), ("Usaha & kantor", "globe-net.html#usaha"), ("Cara pasang", "globe-net.html#pasang")]),
 ("Hydro Pilarmas", "hydro.html", "#2FA58A", "Air minum galon, diantar ke tempat Anda.", [
   ("Pesan antar", "hydro.html#layanan"), ("Langganan mingguan", "hydro.html#layanan"), ("Harga agen & warung", "hydro.html#layanan"), ("Jadi mitra Hydro ↗", MITRA_HYDRO), ("Website Hydro ↗", WEB_HYDRO)]),
 ("Global Hospitality", "global-hospitality.html", "#7A5C9E", "Pelatihan perhotelan dan penempatan kerja.", [
   ("Program pelatihan", "global-hospitality.html#program"), ("Alur pendaftaran", "global-hospitality.html#alur"), ("Syarat peserta", "global-hospitality.html#syarat"), ("Daftar online ↗", DAFTAR_GHS), ("Website GHS ↗", WEB_GHS)]),
]

FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">'


def tetes(cls="", pose="wave", label=None):
    """Si Tetes: maskot tetes air Pilarmas (karakter orisinal sementara)."""
    aria = f'role="img" aria-label="{E(label)}"' if label else 'aria-hidden="true"'
    hat = '<path d="M46 14 60-18 74 14Z" fill="#F0883E"/><path d="M50 6 70 6M54-2 66-2" stroke="#FFD45A" stroke-width="4"/><circle cx="60" cy="-20" r="6" fill="#FFD45A"/>' if pose == "party" else ""
    ring = '<g><ellipse cx="60" cy="124" rx="50" ry="15" fill="none" stroke="#fff" stroke-width="11"/><ellipse cx="60" cy="124" rx="50" ry="15" fill="none" stroke="#E3584A" stroke-width="11" stroke-dasharray="18 18"/></g>' if pose == "ring" else ""
    arm_r = '<g class="arm-wave"><path d="M96 96 112 74" stroke="#2B9FE0" stroke-width="8" stroke-linecap="round"/><circle cx="113" cy="71" r="7" fill="#7FD3F7" stroke="#1673AE" stroke-width="2.5"/></g>' if pose in ("wave", "ring") else '<path d="M96 98 110 108" stroke="#2B9FE0" stroke-width="8" stroke-linecap="round"/><circle cx="112" cy="110" r="7" fill="#7FD3F7" stroke="#1673AE" stroke-width="2.5"/>'
    return f'''<svg class="tetes {cls}" viewBox="0 -26 124 172" {aria}>
<defs><linearGradient id="tg{cls.replace(' ','')}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#A6E4FB"/><stop offset="1" stop-color="#2B9FE0"/></linearGradient></defs>
<ellipse cx="60" cy="134" rx="34" ry="6" fill="#1673AE" opacity=".16"/>
<path d="M24 98 10 108" stroke="#2B9FE0" stroke-width="8" stroke-linecap="round"/><circle cx="9" cy="110" r="7" fill="#7FD3F7" stroke="#1673AE" stroke-width="2.5"/>
<path d="M60 10C60 10 20 58 20 90a40 40 0 0 0 80 0C100 58 60 10 60 10Z" fill="url(#tg{cls.replace(' ','')})" stroke="#1673AE" stroke-width="3"/>
<ellipse cx="40" cy="70" rx="7" ry="14" fill="#fff" opacity=".55" transform="rotate(25 40 70)"/>
<path d="M28 60Q60 48 92 60" stroke="#F0883E" stroke-width="4" fill="none"/>
<circle cx="49" cy="59" r="9" fill="#FFE9A8" stroke="#F0883E" stroke-width="3.5"/><circle cx="71" cy="59" r="9" fill="#FFE9A8" stroke="#F0883E" stroke-width="3.5"/>
<g class="blink"><ellipse cx="48" cy="86" rx="7.5" ry="9.5" fill="#fff"/><ellipse cx="72" cy="86" rx="7.5" ry="9.5" fill="#fff"/><circle cx="49" cy="88" r="4.6" fill="#15284A"/><circle cx="73" cy="88" r="4.6" fill="#15284A"/><circle cx="50.6" cy="86.2" r="1.6" fill="#fff"/><circle cx="74.6" cy="86.2" r="1.6" fill="#fff"/></g>
<ellipse cx="37" cy="101" rx="6" ry="3.6" fill="#FF8F80" opacity=".65"/><ellipse cx="83" cy="101" rx="6" ry="3.6" fill="#FF8F80" opacity=".65"/>
<path d="M50 101Q60 113 70 101Z" fill="#15284A"/><path d="M54 106Q60 111 66 106" fill="#FF8F80"/>
{arm_r}{hat}{ring}
</svg>'''

CHARS = {"bae": "Bae", "bungjin": "Bung Jin", "halaf": "Halaf", "kuya": "Kuya", "monpil": "Monpil & Ubbie", "tanbo": "Tanbo"}
ANIM = {"bae": (254, 300), "kuya": (180, 300), "tanbo": (250, 260), "monpil": (295, 300), "bungjin": (210, 300), "halaf": (232, 300)}  # karakter animasi (WebP bergerak)
CSZ = {"bae": (411, 520), "bungjin": (347, 520), "halaf": (390, 520), "kuya": (301, 520), "monpil": (508, 520), "tanbo": (358, 520)}
def char(key, cls="", alt=True, id_=None):
    w, h = CSZ[key]
    a = f'alt="{E(CHARS[key])}, karakter Pilarmas"' if alt else 'alt=""'
    i = f' id="{id_}"' if id_ else ""
    if key in ANIM:
        aw, ah = ANIM[key]
        return f'<img class="char {cls}"{i} src="assets/anim-{key}.webp" data-still="assets/char-{key}.webp" {a} width="{aw}" height="{ah}" loading="lazy">'
    return f'<img class="char {cls}"{i} src="assets/char-{key}.webp" {a} width="{w}" height="{h}" loading="lazy">'

def head(title, desc, extra=""):
    return f'''<!DOCTYPE html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
{FONTS}
<link rel="icon" href="assets/favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="assets/favicon-32.png"><link rel="apple-touch-icon" href="assets/apple-touch-icon.png"><meta name="theme-color" content="#1673AE"><link rel="stylesheet" href="assets/style.css?v={VER_CSS}">
{extra}</head>
<body>
<a class="skip" href="#isi">Langsung ke isi</a>'''

PAGE_WA = {"hd-star.html": ("hdstar", "HD Star", "Halo admin HD Star, saya mau tanya kelas bahasa Inggris."),
           "globe-net.html": ("globenet", "Globe.Net", "Halo admin Globe.Net, saya mau tanya paket internet."),
           "hydro.html": ("hydro", "Hydro", "Halo admin Hydro Pilarmas, saya mau pesan air galon."),
           "global-hospitality.html": ("gh", "Global Hospitality", "Halo admin Global Hospitality, saya mau konsultasi program."),
           "ulang-tahun.html": ("acara", "acara", "Halo admin Pilarmas, saya mau tanya paket ulang tahun.")}

def topbar(active):
    wk, wn, wm = PAGE_WA.get(active, ("kolam", "Pilarmas", "Halo admin Pilarmas, saya mau tanya."))
    wlabel = "Chat admin" if wk == "kolam" else f"Chat admin {wn}"
    cols = "".join(f'''<div class="col" style="--i:{i}"><h3><a href="{href}"><span class="dot" style="background:{c}"></span>{E(n)}</a></h3><p>{E(d)}</p><ul>{"".join(f'<li><a href="{h}"{" " + EXT if h.startswith("http") else ""}>{E(t)}</a></li>' for t, h in progs)}</ul></div>''' for i, (n, href, c, d, progs) in enumerate(DIVS))
    drawer_items = "".join(f'''<details style="--i:{i+2}"><summary>{E(n)}{I["plus"]}</summary><ul><li><a href="{href}">Semua program {E(n.split(" ")[0] if n.startswith("Edu") else n)}</a></li>{"".join(f'<li><a href="{h}"{" " + EXT if h.startswith("http") else ""}>{E(t)}</a></li>' for t, h in progs)}</ul></details>''' for i, (n, href, c, d, progs) in enumerate(DIVS))
    def nl(label, href):
        cur = ' aria-current="page"' if active == href else ""
        return f'<a href="{href}"{cur}>{E(label)}</a>'
    return f'''<header class="top">
  <div class="wrap">
    <a class="logo" href="index.html" aria-label="Pilarmas Kolam Renang Keluarga, ke beranda"><img src="assets/logo-pilarmas-sm.png" alt="" width="130" height="67"></a>
    <nav class="nav" aria-label="Menu utama">
      {nl("Beranda", "index.html")}
      <button id="progBtn" aria-expanded="false" aria-controls="mega">Program {I["chev"]}</button>
      {nl("Fasilitas", "fasilitas.html")}
      {nl("Ulang tahun", "ulang-tahun.html")}
      {nl("Les renang", "edu-wisata.html#les")}
      <a href="#kontak">Kontak</a>
    </nav>
    <a class="btn wa" data-wa="{wk}" data-msg="{E(wm)}" href="#kontak">{I["wa"]}{E(wlabel if wk == "kolam" else "Chat admin")}</a>
    <button class="burger" id="burger" aria-expanded="false" aria-controls="drawer" aria-label="Buka menu">{I["menu"]}</button>
  </div>
  <div class="mega" id="mega"><div class="wrap">{cols}</div></div>
</header>
<div class="drawer" id="drawer" role="dialog" aria-modal="true" aria-label="Menu">
  <div class="row"><a class="logo drawer-logo" href="index.html" aria-label="Pilarmas, ke beranda"><img src="assets/logo-pilarmas-sm.png" alt="" width="130" height="67"></a><button class="close" id="drawerClose" aria-label="Tutup menu">{I["close"]}</button></div>
  <a class="item" href="index.html" style="--i:0">Beranda</a>
  <a class="item" href="fasilitas.html" style="--i:1">Fasilitas</a>
  {drawer_items}
  <a class="item" href="ulang-tahun.html" style="--i:7">Paket ulang tahun</a>
  <a class="item" href="{GAME}" target="_blank" rel="noopener" style="--i:8">Game Pilar Mas</a>
  <a class="btn brass" data-wa="{wk}" data-msg="{E(wm)}" href="#kontak">{I["wa"]}{E(wlabel if wk != "kolam" else "Chat admin Pilarmas")}</a>
</div>'''

WEB_DIV = [("Daftar les renang", DAFTAR_LES), ("Booking rombongan & ulang tahun", BOOKING), ("Website HD Star", WEB_HDS), ("Daftar HD Star", DAFTAR_HDS),
           ("Website HD Junior", WEB_HDJ), ("Daftar HD Junior", DAFTAR_HDJ), ("Website Hydro", WEB_HYDRO), ("Daftar mitra Hydro", MITRA_HYDRO),
           ("Website Global Hospitality", WEB_GHS), ("Daftar Global Hospitality", DAFTAR_GHS)]

def foot():
    btns = [("kolam", "Kolam renang & tiket"), ("les", "Les renang"), ("acara", "Ulang tahun & acara"), ("hdstar", "HD Star Course"), ("hdjunior", "HD Junior (BIMBA)"), ("globenet", "Globe.Net"), ("hydro", "Hydro Pilarmas"), ("gh", "Global Hospitality")]
    return f'''<footer class="foot" id="kontak">
  {char("bae", "foot-char")}
  <div class="rope"></div>
  <div class="wrap">
    <div><h2>Tanya langsung ke admin</h2><p>Pilih kebutuhan Anda. Tombol membuka WhatsApp admin divisi yang tepat.</p></div>
    <div class="wa-grid">{"".join(f'<a data-wa="{k}" href="#kontak">{I["wa"]}{E(t)}</a>' for k, t in btns)}</div>
    <nav aria-label="Semua halaman"><a href="index.html">Beranda</a><a href="fasilitas.html">Fasilitas</a>{"".join(f'<a href="{h}">{E(n)}</a>' for n, h, *_ in DIVS)}<a href="ulang-tahun.html">Paket ulang tahun</a><a href="{GAME}" target="_blank" rel="noopener">Game Pilar Mas</a></nav>
    <nav aria-label="Website dan formulir divisi"><b style="width:100%;color:#fff">Website &amp; formulir pendaftaran divisi</b>{"".join(f'<a href="{h}" {EXT}>{E(t)}</a>' for t, h in WEB_DIV)}</nav>
    <small>Kolam Renang Pilar Mas, Baros, Kota Sukabumi, Jawa Barat 43161. Senin–Kamis 08.00–16.30, Sabtu–Minggu 08.00–16.30, Jumat libur. <a href="https://www.google.com/maps/search/?api=1&query=Kolam+Renang+Pilar+Mas&query_place_id=ChIJv0X-8mlHaC4R28F2sM2gNaU" style="color:#FFE29A">Buka di Google Maps</a>. Harga paket di situs ini masih draf dan dapat berubah.</small>
  </div>
</footer>
{LIGHTBOX}
{MUSIC_BTN}
<script src="assets/app.js?v={VER_JS}"></script>
<script src="https://bayar.pilarmas.online/bayar/tombol-bayar.js" defer></script>
</body>
</html>'''

def pagehero(crumb, title, lead, cta=None, navy=False, mascot=False):
    c = f'<div class="cta">{cta}</div>' if cta else ""
    m = f'<img class="ph-mascot{" is-char" if ("char-" in mascot or "anim-" in mascot) else ""}{" is-brand" if mascot in ("logo-hydro.webp", "logo-gh.webp", "logo-hdstar.webp", "logo-globenet.webp") else ""}" src="assets/{mascot}"{(' data-still="assets/' + mascot.replace("anim-monpil-jump", "char-monpil") + '"') if "anim-" in mascot else ""} alt="">' if mascot else ""
    return f'''<section class="pagehero{' navy' if navy else ''}{' has-mascot' if mascot else ''}" id="isi">
  {m}<div class="wrap">
    <p class="crumb"><a href="index.html">Beranda</a> / {E(crumb)}</p>
    <h1>{E(title)}</h1>
    <p class="lead">{E(lead)}</p>
    {c}
  </div>
  <svg class="wave" viewBox="0 0 1440 40" preserveAspectRatio="none" aria-hidden="true"><path fill="currentColor" d="M0 22c120-18 240-18 360 0s240 18 360 0 240-18 360 0 240 18 360 0v18H0z"/></svg>
</section>'''

def subnav(items):
    return f'<nav class="subnav" aria-label="Bagian halaman"><div class="wrap"><span class="pill" aria-hidden="true"></span>{"".join(f"<a href=\"#{a}\">{E(l)}</a>" for l, a in items)}</div></nav>'

def harga(p):
    """Harga biasa, atau (harga_coret, harga_baru) untuk harga coret."""
    if isinstance(p, tuple): return f'<s>{E(p[0])}</s> {E(p[1])}'
    return E(p)

def card(title, desc, price=None, note=None, tag=None, go=None, href=None, wa=None, msg=None, big=False, bullets=None, img=None, alt=""):
    out = f'<article class="card{" big" if big else ""}{" has-ph" if img else ""}{" tanya" if price == "Tanya admin" else ""}">'
    if img: out += f'<img class="ph" src="assets/foto-{img}.webp" alt="{E(alt)}" loading="lazy" width="1200" height="900">'
    if tag: out += f'<span class="tag">{E(tag)}</span>'
    out += f'<h3>{E(title)}</h3><p>{E(desc)}</p>'
    if bullets: out += "<ul>" + "".join(f"<li>{E(b)}</li>" for b in bullets) + "</ul>"
    if price: out += f'<p class="price">{harga(price)}</p>'
    if note: out += f'<p class="note">{E(note)}</p>'
    if go:
        if wa: out += f'<a class="go" data-wa="{wa}" data-msg="{E(msg or ("Halo, saya mau tanya " + title))}" href="#kontak">{E(go)}</a>'
        else: out += f'<a class="go" href="{href}">{E(go)}</a>'
    return out + "</article>"

def section(sid, title, lead, cards, extra="", alt=False, ch=None):
    bg = ' style="background:var(--water-3)"' if alt else ""
    l = f'<p class="lead">{E(lead)}</p>' if lead else ""
    cc = char(ch, "sec-char") if ch else ""
    return f'<section class="band" id="{sid}"{bg}><div class="wrap"><div class="sec-head">{cc}<h2>{E(title)}</h2>{l}</div><div class="cards">{"".join(cards)}</div>{extra}</div></section>'

def perks(items):
    return '<div class="perks">' + "".join(f'<span>{I["check"]}{E(t)}</span>' for t in items) + "</div>"

def steps(sid, title, items, alt=False):
    bg = ' style="background:var(--water-3)"' if alt else ""
    return f'<section class="band" id="{sid}"{bg}><div class="wrap"><div class="sec-head"><h2>{E(title)}</h2></div><ol class="steps">{"".join(f"<li><h3>{E(t)}</h3><p>{E(d)}</p></li>" for t, d in items)}</ol></div></section>'

def faq(title, qas, sid="faq"):
    return f'<section class="band" id="{sid}"><div class="wrap"><div class="sec-head"><h2>{E(title)}</h2></div><div class="faq">{"".join(f"<details><summary>{E(q)}{I['plus']}</summary><p class=\"ans\">{E(a)}</p></details>" for q, a in qas)}</div></div></section>'

def promo(title, text, label, href=None, wa=None):
    btn = f'<a class="btn" style="background:var(--deep);color:#fff" href="{href}">{E(label)}</a>' if href else f'<a class="btn" style="background:var(--deep);color:#fff" data-wa="{wa}" href="#kontak">{I["wa"]}{E(label)}</a>'
    return f'<section class="promo"><div class="wrap"><div><h2>{E(title)}</h2><p>{E(text)}</p></div>{btn}</div></section>'

def write(name, body):
    open(os.path.join(OUT, name), "w").write(body)

SCENE = '''<svg class="scene" viewBox="0 0 640 440" role="img" aria-label="Ilustrasi kolam renang Pilarmas dengan pegunungan Sukabumi di belakangnya">
<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#CDEEF3"/><stop offset="1" stop-color="#F4FBFC"/></linearGradient>
<linearGradient id="pool" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4FC3D1"/><stop offset="1" stop-color="#157F91"/></linearGradient>
<pattern id="tile" width="22" height="22" patternUnits="userSpaceOnUse"><path d="M22 0H0V22" fill="none" stroke="#fff" stroke-opacity=".22" stroke-width="1.2"/></pattern>
<pattern id="rope" width="18" height="14" patternUnits="userSpaceOnUse"><ellipse cx="9" cy="7" rx="8" ry="5.5" fill="#B68A4A"/><ellipse cx="7" cy="5.5" rx="3" ry="1.6" fill="#fff" opacity=".45"/></pattern>
<clipPath id="poolClip"><path d="M0 330H640V440H0Z"/></clipPath>
</defs>
<rect width="640" height="440" rx="28" fill="url(#sky)"/>
<circle cx="508" cy="92" r="44" fill="#F5C452"/><circle cx="508" cy="92" r="64" fill="#F5C452" opacity=".18"/>
<path d="M0 262 140 160l88 50 104-112 104 96 86-52 118 92v76H0Z" fill="#9CC0D3"/>
<path d="M0 292 108 232l90 34 106-96 58 36 62-46 102 86 114 22v52H0Z" fill="#2F5878"/>
<path d="M300 170l14 10 12-6" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round" opacity=".7"/>
<path d="M0 308q40-26 80 0t80 0 80 0 80 0 80 0 80 0 80 0 80 0v26H0Z" fill="#3C8C6E"/>
<rect y="318" width="640" height="18" fill="#E7DAC2"/><rect y="334" width="640" height="4" fill="#CDBD9F"/>
<g clip-path="url(#poolClip)">
<rect y="338" width="640" height="102" fill="url(#pool)"/><rect y="338" width="640" height="102" fill="url(#tile)"/>
<g class="ripple" stroke="#fff" stroke-opacity=".55" stroke-width="3" fill="none" stroke-linecap="round">
<path d="M0 356q30-8 60 0t60 0 60 0 60 0 60 0 60 0 60 0 60 0 60 0 60 0 60 0 60 0 60 0"/>
<path d="M-40 412q30-8 60 0t60 0 60 0 60 0 60 0 60 0 60 0 60 0 60 0 60 0 60 0 60 0 60 0" stroke-opacity=".35"/>
</g>
<rect y="378" width="640" height="14" fill="url(#rope)"/><rect y="384" width="640" height="2" fill="#15284A" opacity=".5"/>
<g class="float"><circle cx="430" cy="412" r="25" fill="none" stroke="#fff" stroke-width="15"/><circle cx="430" cy="412" r="25" fill="none" stroke="#E3584A" stroke-width="15" stroke-dasharray="19.6 19.6"/><ellipse cx="430" cy="430" rx="34" ry="5" fill="#0F5F6D" opacity=".35"/></g>
</g>
<rect x="56" y="300" width="14" height="38" rx="3" fill="#C7D3DC"/><rect x="82" y="300" width="14" height="38" rx="3" fill="#C7D3DC"/><path d="M63 300v-14a13 13 0 0 1 26 0v14" stroke="#C7D3DC" stroke-width="6" fill="none"/>
</svg>'''


# ---------- Galeri kegiatan & media sosial per divisi ----------
SOCIAL = {
 "kolam": [("instagram", "Instagram", "@kolam_pilarmas", "https://www.instagram.com/kolam_pilarmas/"),
           ("facebook", "Facebook", "Wisata Kolam Renang Pilar Mas", "https://www.facebook.com/KolamPilarMas/")],
 "hdstar": [], "globenet": [], "hydro": [], "gh": [],
}
SICON = {
 "instagram": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.3" cy="6.7" r="1" fill="currentColor" stroke="none"/></svg>',
 "facebook": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M14 8h3V4h-3a4 4 0 0 0-4 4v3H7v4h3v6h4v-6h3l1-4h-4V8.5a.5.5 0 0 1 .5-.5z"/></svg>',
 "tiktok": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 3v11.5a3.5 3.5 0 1 1-3.5-3.5"/><path d="M14 3c.5 2.8 2.4 4.5 5 4.7"/></svg>',
 "youtube": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><rect x="2.5" y="5.5" width="19" height="13" rx="4"/><path d="M10 9.5v5l4.5-2.5z" fill="currentColor"/></svg>',
}

def social_row(key, label="Ikuti kegiatan terbaru kami"):
    acc = SOCIAL.get(key) or []
    if not acc:
        return ""
    btn = "".join('<a class="soc soc-%s" href="%s" target="_blank" rel="noopener">%s<span><b>%s</b><small>%s</small></span></a>' % (k, E(u), SICON[k], E(n), E(h)) for k, n, h, u in acc)
    return '<div class="socials"><p>%s</p><div class="soc-list">%s</div></div>' % (E(label), btn)

def kegiatan(sid, title, lead, items, key, alt=False, extra=""):
    figs = ""
    for img, cap, when, alt_, c in items:
        w = "<span>%s</span>" % E(when) if when else ""
        figs += ('<figure class="k-%s"><button type="button" data-lb="assets/%s.webp" data-cap="%s" aria-label="Perbesar foto: %s">'
                 '<img src="assets/%s.webp" alt="%s" loading="lazy"></button><figcaption><b>%s</b>%s</figcaption></figure>') % (c, img, E(cap), E(cap), img, E(alt_), E(cap), w)
    bg = ' style="background:var(--water-3)"' if alt else ""
    return ('<section class="band kegiatan" id="%s"%s><div class="wrap">'
            '<div class="sec-head"><h2>%s</h2><p class="lead">%s</p></div>'
            '<div class="k-grid">%s%s</div>%s</div></section>') % (sid, bg, E(title), E(lead), figs, extra, social_row(key))

MUSIC_BTN = '<button class="music" id="musik" type="button" aria-pressed="false" aria-label="Putar musik latar" hidden><span class="eq" aria-hidden="true"><i></i><i></i><i></i></span><svg class="note" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 18V5l11-2v13" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><circle cx="6" cy="18" r="3" fill="currentColor"/><circle cx="17" cy="16" r="3" fill="currentColor"/></svg><span class="mlbl">Putar musik</span></button>'
LIGHTBOX = '<dialog class="lb" id="lb" aria-label="Foto kegiatan"><button class="lb-x" type="button" aria-label="Tutup foto">&times;</button><img alt=""><p></p></dialog>'


# ======================= BERANDA =======================
TILES = [
 ("Les renang anak", "Kelas grup mulai usia 6 tahun, setiap Minggu pukul 13.30.", ("Rp 250.000", "Rp 200.000/bulan"), "Edu Wisata", "edu-wisata.html#les", "anak"),
 ("Paket ulang tahun", "Pesta di kolam untuk 20 anak, sudah termasuk dekor, snack, dan MC.", "Mulai Rp 40.000/anak", "Edu Wisata", "ulang-tahun.html", "anak keluarga"),
 ("Tiket renang harian", "Kolam dewasa dan kolam anak, buka Sabtu sampai Kamis.", "Rp 20.000, dewasa dan anak", "Edu Wisata", "edu-wisata.html#tiket", "keluarga anak"),
 ("Saung & Pendopo Laguna", "Tempat teduh untuk keluarga, arisan, dan komunitas.", "Tanya admin", "Edu Wisata", "fasilitas.html#saung", "keluarga komunitas"),
 ("Arisan santai", "Gazebo 3 jam di hari kerja, mama ngobrol, anak berenang.", "Tanya admin", "Edu Wisata", "edu-wisata.html#arisan", "keluarga komunitas"),
 ("Kumpul keluarga besar", "Area semi-privat, prasmanan, dan renang untuk semua.", "Tanya admin", "Edu Wisata", "edu-wisata.html#arisan", "keluarga"),
 ("Family gathering kantor", "Lomba air, doorprize, dan prasmanan untuk karyawan dan keluarganya.", "Tanya admin", "Edu Wisata", "edu-wisata.html#komunitas", "komunitas"),
 ("Kunjungan sekolah", "TK, PAUD, bimbel, SD: berenang, kebun anggur, dan manasik.", "Rp 10.000/siswa, Senin–Kamis", "Edu Wisata", "edu-wisata.html#sekolah", "sekolah anak"),
 ("Kelas private renang", "Satu pelatih untuk satu anak, jadwal diatur bersama admin.", "Tanya admin", "Edu Wisata", "edu-wisata.html#les", "anak dewasa"),
 ("Les renang dewasa", "Dewasa juga boleh ikut kelas renang setiap Minggu pukul 13.30.", ("Rp 250.000", "Rp 200.000/bulan"), "Edu Wisata", "edu-wisata.html#les", "dewasa"),
 ("Les bahasa Inggris", "Kelas Kids, Juniors, dan Teens dengan banyak praktik bicara.", "Tanya biaya", "HD Star", "hd-star.html#kelas", "anak"),
 ("Splash & Speak Camp", "Camp libur sekolah: renang pagi dan bahasa Inggris.", "Mulai Rp 350.000/anak", "HD Star + Edu Wisata", "edu-wisata.html#musiman", "anak sekolah"),
 ("Internet rumah", "Pilih kecepatan sesuai jumlah perangkat di rumah.", "Tanya paket", "Globe.Net", "globe-net.html#rumah", "rumah"),
 ("Internet usaha", "Untuk warung, UMKM, kantor, dan sekolah.", "Tanya paket", "Globe.Net", "globe-net.html#usaha", "rumah komunitas sekolah"),
 ("Galon antar & langganan", "Air minum diantar, bisa jadwal tetap setiap minggu.", "Tanya harga", "Hydro", "hydro.html#layanan", "rumah"),
 ("Pelatihan perhotelan", "Siapkan karier di hotel, dalam dan luar negeri.", "Tanya program", "Global Hospitality", "global-hospitality.html#program", "dewasa karier"),
]

# Gambar tiap kartu program: foto asli, atau gambar karakter (foto-il-*) bila belum ada foto asli
TILE_VIS = ["f:les-kelas", "f:il-ultah-reguler", "f:kolam-ramai", "f:taman-pinus", "f:makan-saung", "f:keluarga-makan", "f:lomba-air", "f:edu-trip", "f:pelatih", "f:les-dewasa", "f:spelling-bee", "f:il-camp", "f:il-net-keluarga", "f:il-warung", "f:galon", "f:gh-kamar"]
TILE_TAG = {0: "Paling dicari", 1: "Favorit keluarga", 11: "Libur sekolah"}
TILE_COLOR = {"Edu Wisata": "#1E9DB0", "HD Star": "#B68A4A", "HD Star + Edu Wisata": "#B68A4A", "Globe.Net": "#3B6FB6", "Hydro": "#2FA58A", "Global Hospitality": "#7A5C9E"}
ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
def tile(i, t, desc, p, d, h, f):
    kind, key = TILE_VIS[i].split(":")
    if kind == "f":
        pic = f'<img src="assets/foto-{key}.webp" alt="" loading="lazy">'
    elif kind == "c":
        pic = f'<img class="tchar" src="assets/char-{key}.webp" alt="" loading="lazy">'
    else:
        pic = f'<img class="tlogo" src="assets/logo-{key}.webp" alt="" loading="lazy">'
    tag = f'<span class="ttag">{E(TILE_TAG[i])}</span>' if i in TILE_TAG else ""
    return (f'<a class="tile t-{kind}" data-for="{f}" href="{h}" style="--c:{TILE_COLOR.get(d, "#1E9DB0")}">'
            f'<span class="tpic">{pic}{tag}<span class="div">{E(d)}</span></span>'
            f'<span class="tbody"><h3>{E(t)}</h3><p>{E(desc)}</p>'
            f'<span class="tfoot"><span class="price">{harga(p)}</span><span class="more">Lihat {ARROW}</span></span></span></a>')
PILIH = [("Berenang bersama keluarga", "Tiket Rp 20.000", "edu-wisata.html#tiket", "foto-kolam-ramai"),
         ("Les renang", "Rp 200.000 per bulan", "edu-wisata.html#les", "foto-pelatih"),
         ("Pesta ulang tahun", "Mulai Rp 40.000 per anak", "ulang-tahun.html", "foto-il-ultah-premium"),
         ("Rombongan sekolah", "Rp 10.000 per siswa, Senin–Kamis", "edu-wisata.html#sekolah", "foto-edu-trip")]
CHIPS = [("semua", "Semua"), ("anak", "Untuk anak"), ("keluarga", "Keluarga"), ("sekolah", "Sekolah"), ("komunitas", "Komunitas & kantor"), ("dewasa", "Dewasa"), ("rumah", "Rumah & usaha"), ("karier", "Karier")]

b = head("Pilarmas Sukabumi", "Kolam renang, les renang, paket ulang tahun, les bahasa Inggris, internet, dan air minum dari Pilarmas Sukabumi.") .replace("<body>", '<body class="home">') + topbar("index.html")
b += f'''<main id="isi">
<section class="hero2">
  <img class="h2-foto" src="assets/foto-kolam-gunung.webp" alt="Kolam utama Pilarmas dengan pegunungan Sukabumi di belakangnya" width="960" height="720" fetchpriority="high">
  <div class="h2-air"><svg viewBox="0 0 1440 60" preserveAspectRatio="none" aria-hidden="true"><path fill="currentColor" d="M0 30c160-34 300-30 470-6s300 26 480 0 330-24 490 4v32H0z"/></svg>
  <div class="wrap">
    <h1>Berenang sambil memandang gunung di Sukabumi</h1>
    <p class="lead">Kolam dewasa, kolam anak dengan perosotan, saung, dan kafe dalam satu kawasan di Baros.</p>
    <div class="cta"><a class="btn h2-utama" href="edu-wisata.html#tiket">Lihat tiket masuk</a><a class="btn h2-wa" data-wa="kolam" data-msg="Halo admin Pilarmas, saya mau tanya soal berenang." href="#kontak">{I["wa"]}Tanya admin</a></div>
    <dl class="karcis"><div><dt>Tiket masuk</dt><dd>Rp 20.000</dd></div><div><dt id="bukaHari">Sabtu sampai Kamis</dt><dd id="bukaJam">08.00–16.30</dd></div><div><dt>Nilai di Google</dt><dd>4,5 dari 5</dd></div></dl>
  </div></div>
</section>
<section class="band pilih"><div class="wrap">
  <h2>Mau ke Pilarmas untuk apa?</h2>
  <div class="pilih-grid">{"".join(f'<a href="{h}"><img src="assets/{im}.webp" alt="" loading="lazy" width="1200" height="900"><span><b>{E(t)}</b>{E(d)}</span></a>' for t, d, h, im in PILIH)}</div>
</div></section>
<section class="game-ad" id="game"><div class="ga-in">
  <img src="assets/game-poster.webp" alt="Poster game Pilar Mas: lima petualang cilik berlari bersama Dodo si dinosaurus, anak kucing, dan anak anjing, dengan Raja Naga Bara di belakang mereka" width="1080" height="1188" loading="lazy">
  <div class="ga-teks"><h2>Ayo bertualang di Pilar Mas!</h2><p>Jelajahi kawasan Pilar Mas dalam game 3D, selesaikan misinya, lalu hadapi Raja Naga Bara. Gratis, langsung main di browser.</p>
  <a class="btn ga-main" href="{GAME}" target="_blank" rel="noopener">Main sekarang</a>
  <p class="game-note">Putar HP mendatar dan pakai WiFi. Dampingi anak saat bermain online.</p></div>
</div></section>
<section class="band finder" id="cari"><div class="wrap">
  <h2>Cari program yang pas</h2>
  <div class="chips" role="group" aria-label="Saring program">{"".join(f'<button class="chip" data-f="{k}" aria-pressed="false">{E(t)}</button>' for k, t in CHIPS)}</div>
  <p class="count" id="count" aria-live="polite"></p>
  <div class="grid">{"".join(tile(i, *x) for i, x in enumerate(TILES))}</div>
  <button class="btn ghost semua-btn" id="semuaBtn" type="button" hidden>Tampilkan semua program</button>
</div></section>
<section class="band" style="background:var(--water-3)"><div class="wrap">
  <div class="sec-head"><h2>Lima divisi, satu keluarga Pilarmas</h2><p class="lead">Setiap divisi punya halaman sendiri berisi semua programnya.</p></div>
  <div class="divs">'''
for i, (n, href, c, d, progs) in enumerate(DIVS):
    feat = " feature" if i == 0 else ""
    badge = ["Rekreasi, olahraga, dan acara", "Pendidikan", "Internet", "Air minum", "Karier"][i]
    lg = {0: "logo-pilarmas.webp", 1: "logo-hdstar.webp", 2: "logo-globenet.webp", 3: "logo-hydro.webp", 4: "logo-gh.webp"}.get(i)
    lgh = f'<img class="div-logo" src="assets/{lg}" alt="Logo {E(n)}" loading="lazy">' if lg else ""
    b += f'''<article class="div-row{feat}"><div class="head">{lgh}<span class="badge" style="justify-self:start">{badge}</span><h3 style="font-size:28px">{E(n)}</h3><p>{E(d)}</p><a class="btn {'brass' if i == 0 else 'wa'}" style="justify-self:start" href="{href}">Buka halaman {E(n.split(' Kolam')[0])}</a></div><ul>{"".join(f'<li><a href="{h}">{E(t)}</a></li>' for t, h in progs)}</ul></article>'''
b += '''</div></div></section>'''
b += f'''<section class="band" id="suasana" style="background:var(--water-3)"><div class="wrap">
  <div class="sec-head"><h2>Suasana di Pilarmas</h2></div>
  <div class="gallery">
    <figure class="g-big"><img src="assets/foto-taman-bermain.webp" alt="Taman dengan tulisan LOVE dan meja batang pohon" loading="lazy"><figcaption>Taman bermain</figcaption></figure>
    <figure><img src="assets/foto-cafeteria-malam.webp" alt="Pilarmas Cafeteria dengan lampu hias di pohon" loading="lazy"><figcaption>Pilarmas Cafeteria</figcaption></figure>
    <figure><img src="assets/foto-taman-pinus.webp" alt="Saung di bawah pohon pinus" loading="lazy"><figcaption>Saung pinus</figcaption></figure>
    <figure><img src="assets/foto-gor.webp" alt="Lapangan badminton dalam ruangan" loading="lazy"><figcaption>GOR badminton</figcaption></figure>
    <figure><img src="assets/foto-manasik.webp" alt="Acara manasik rombongan sekolah" loading="lazy"><figcaption>Manasik sekolah</figcaption></figure>
  </div>
  <div class="cta" style="margin-top:20px"><a class="btn brass" href="fasilitas.html">Lihat semua fasilitas</a></div>
</div></section>'''
b += f'''<section class="band pals-band" id="teman"><div class="wrap">
  <div class="sec-head"><h2>Kenalan dengan teman-teman Pilarmas</h2><p class="lead">Mereka yang menyambut Anda di kolam. Ketuk salah satu untuk menyapa.</p></div>
  <div class="pals">{"".join(f'<button class="pal" data-hi="{E(v)}"><img class="char" src="assets/char-{k}.webp" alt="" width="{CSZ[k][0]}" height="{CSZ[k][1]}" loading="lazy"><span>{E(v)}</span></button>' for k, v in CHARS.items())}</div>
</div></section>'''
b += f'''<section class="band" id="lokasi"><div class="wrap visit">
  <div><h2>Mampir ke Pilarmas</h2><p class="lead">Udara Sukabumi yang sejuk, kolam yang bersih, dan tempat duduk teduh untuk orang tua.</p>
  <dl><dt>Lokasi</dt><dd>Baros, Kota Sukabumi, Jawa Barat 43161</dd><dt>Senin–Kamis</dt><dd>08.00–16.30</dd><dt>Sabtu–Minggu</dt><dd>08.00–16.30</dd><dt>Jumat</dt><dd>Libur</dd><dt>Tiket</dt><dd>Rp 20.000, dewasa dan anak</dd><dt>Ulasan</dt><dd>4,5 dari 5 di Google, 373 ulasan</dd></dl>
  <div class="cta"><a class="btn wa" href="https://www.google.com/maps/search/?api=1&query=Kolam+Renang+Pilar+Mas&query_place_id=ChIJv0X-8mlHaC4R28F2sM2gNaU">Buka di Google Maps</a><a class="btn ghost" data-wa="kolam" data-msg="Halo Pilarmas, hari ini buka jam berapa?" href="#kontak">Tanya jam buka</a></div></div>
  <figure class="map"><img src="assets/peta-pilarmas.webp" alt="Peta ilustrasi kawasan Pilarmas: kolam renang, gazebo, gedung, dan sawah di sekitarnya" width="669" height="909" loading="lazy"><figcaption>Peta ilustrasi kawasan Pilarmas</figcaption></figure>
</div></section>
</main>'''
b += foot()
write("index.html", b)

# ======================= EDU WISATA =======================
b = head("Edu Wisata Kolam Renang", "Tiket, les renang, paket ulang tahun, arisan, gathering, dan program sekolah di Edu Wisata Kolam Renang Pilarmas, Sukabumi.", extra=KONEKTOR) + topbar("edu-wisata.html")
b += pagehero("Edu Wisata Kolam Renang", "Edu Wisata Kolam Renang Pilarmas", "Datang untuk berenang bersama keluarga, ikut les renang, atau pesan tempat untuk ulang tahun, arisan, gathering, dan kunjungan sekolah.", f'<a class="btn brass" data-wa="kolam" href="#kontak">{I["wa"]}Tanya admin kolam</a><a class="btn ghost" href="#booking">Booking rombongan</a>', mascot="logo-pilarmas.webp")
b += subnav([("Tiket", "tiket"), ("Fasilitas", "fasilitas"), ("Les renang", "les"), ("Ulang tahun", "ultah"), ("Arisan & keluarga", "arisan"), ("Komunitas & kantor", "komunitas"), ("Sekolah", "sekolah"), ("Musiman", "musiman"), ("Galeri", "kegiatan"), ("Tanya jawab", "faq")])
b += section("tiket", "Tiket", "Satu tiket sudah termasuk trampolin dan karaoke di kafe. Anak di bawah 2 tahun gratis.", [
  card("Tiket harian", "Akses kolam dewasa dan kolam anak. Buka Senin–Kamis 08.00–16.30, Sabtu–Minggu 08.00–16.30. Jumat libur.", "Rp 20.000, dewasa dan anak", go="Tanya admin kolam", wa="kolam", img="kolam-ramai", alt="Keluarga dan anak-anak berenang di kolam Pilarmas"),
  card("Sewa kolam privat", "Kolam ditutup untuk umum selama 2 sampai 3 jam, khusus keluarga atau rombongan Anda, di luar jam ramai.", "Tanya admin", go="Cek tanggal", wa="acara", img="kolam-gunung", alt="Kolam utama Pilarmas yang kosong dengan latar pegunungan"),
])
b += f'''<section class="band" id="fasilitas"><div class="wrap"><div class="sec-head"><h2>Fasilitas di Pilarmas</h2><p class="lead">Semua ada di satu kawasan, jadi keluarga bisa seharian di sini.</p></div>
<div class="gallery">
<figure class="g-big"><img src="assets/foto-kolam-perosotan.webp" alt="Kolam anak dengan perosotan" loading="lazy"><figcaption>Kolam anak dengan perosotan dan air mancur</figcaption></figure>
<figure><img src="assets/foto-kolam-utama.webp" alt="Kolam utama" loading="lazy"><figcaption>Kolam utama dan meja teduh</figcaption></figure>
<figure><img src="assets/foto-saung.webp" alt="Deretan saung" loading="lazy"><figcaption>Saung untuk keluarga dan rombongan</figcaption></figure>
<figure><img src="assets/foto-saung-bambu.webp" alt="Saung bambu" loading="lazy"><figcaption>Saung bambu untuk acara</figcaption></figure>
<figure><img src="assets/foto-edu-trip.webp" alt="Kebun anggur edukasi" loading="lazy"><figcaption>Kebun anggur edukasi</figcaption></figure>
</div>
<ul class="facts" style="margin-top:18px"><li>Raja Coffee Pilar Mas</li><li>GOR badminton</li><li>Area manasik</li><li>Parkir mobil dan motor</li></ul>
<div class="cta" style="margin-top:20px"><a class="btn brass" href="fasilitas.html">Lihat semua fasilitas</a></div>
</div></section>'''
LES_INFO = "Pendaftaran Rp 100.000 sekali. 4 pertemuan sebulan"
b += f'''<section class="band" id="les" style="background:var(--water-3)"><div class="wrap"><div class="sec-head">{char("kuya", "sec-char")}<h2>Les renang</h2><p class="lead">Kelas setiap Minggu pukul 13.30 selama 90 menit, satu pelatih untuk 4 sampai 5 anak. Pelatih bersertifikat PRSI.</p></div><div class="cards">'''
b += "".join([
  card("Les renang anak", "Mulai usia 6 tahun, 4 sampai 5 anak per pelatih, setiap Minggu pukul 13.30 selama 90 menit. Anak yang masih takut air tetap diperhatikan pelatih.", ("Rp 250.000", "Rp 200.000/bulan"), LES_INFO, tag="Paling diminati", go="Daftar online", href="https://daftarlesrenang.pilarmas.online/", big=True, img="les-kelas", alt="Peserta les berenang di kolam dengan pelatih di tepi"),
  card("Les renang dewasa", "Dewasa yang ingin belajar berenang juga boleh ikut kelas setiap Minggu pukul 13.30.", ("Rp 250.000", "Rp 200.000/bulan"), LES_INFO, tag="Dewasa", go="Daftar online", href="https://daftarlesrenang.pilarmas.online/", img="les-dewasa", alt="Peserta dewasa berlatih di kolam Pilarmas"),
  card("Kelas private", "Satu pelatih untuk satu anak. Biaya dan jadwal diatur bersama admin.", "Tanya admin", tag="Private", go="Tanya admin les", wa="les", msg="Halo admin Pilarmas, saya mau tanya kelas private les renang.", img="pelatih", alt="Pelatih renang Pilarmas memberi aba-aba di kolam"),
  card("Jadi member", "Peserta les menjadi member: tidak bayar tiket masuk saat les dan bisa berenang selama masa member. Satu anak boleh didampingi satu orang dewasa tanpa tiket.", tag="Untuk peserta", img="les-tepi", alt="Pelatih mengawasi peserta di kolam Pilarmas"),
  card("Anak di bawah 6 tahun", "Belum bisa ikut les. Si kecil tetap bisa bermain di 4 kolam anak dengan pendampingan orang tua.", "Tiket Rp 20.000", tag="Si kecil", go="Lihat tiket", href="#tiket", img="kolam-bermain", alt="Kolam anak Pilarmas dengan perosotan dan ban renang"),
])
b += "</div>" + perks(["Pelatih bersertifikat PRSI", "Peserta jadi member", "1 pendamping dewasa gratis tiket", "Bayar pendaftaran di loket"]) + "</div></section>"
b += promo("Daftar les renang secara online", "Isi formulir pendaftaran, lalu admin menghubungi Anda untuk konfirmasi jadwal kelas.", "Buka formulir les renang", href="https://daftarlesrenang.pilarmas.online/")
b += section("ultah", "Paket ulang tahun anak", "Untuk 20 anak, sudah termasuk tiket renang, dekor, snack, MC, dan games air.", [
  card("Hemat", "Pesta simpel di pinggir kolam, boleh bawa kue sendiri. Senin sampai Kamis, 2 jam.", "Rp 40.000/anak", go="Lihat isi paket", href="ulang-tahun.html#paket", img="il-ultah-hemat", alt=""),
  card("Reguler", "Ditambah nasi box, kue 18 cm, dekor tema, goodie bag, dan gazebo. 2,5 jam.", "Rp 85.000/anak", tag="Paling laris", go="Lihat isi paket", href="ulang-tahun.html#paket", big=True, img="il-ultah-reguler", alt=""),
  card("Premium", "Dekor tema penuh, kue karakter, badut atau MC profesional, dan foto 1 jam. 3 jam.", "Rp 150.000/anak", go="Lihat isi paket", href="ulang-tahun.html#paket", img="il-ultah-premium", alt=""),
])
b += section("arisan", "Arisan & kumpul keluarga", "Mama ngobrol dengan tenang, anak-anak berenang di kolam anak dengan pendampingan orang tua.", [
  card("Arisan santai", "Gazebo 3 jam di hari kerja, pukul 09.00 sampai 13.00. Teh, kopi, snack, nasi box, dan anak boleh berenang.", "Tanya admin", "Tiket masuk Rp 20.000/orang", tag="Hari kerja", go="Booking online", href=BOOK_KOMUNITAS, img="makan-saung", alt="Ibu-ibu makan bersama di saung Pilarmas"),
  card("Arisan plus senam air", "Arisan santai ditambah 30 menit senam air dipandu instruktur.", "Tanya admin", "Tiket masuk Rp 20.000/orang", go="Booking online", href=BOOK_KOMUNITAS, img="il-senam-air", alt=""),
  card("Kumpul keluarga besar dan reuni", "Area semi-privat 4 jam, tiket renang, prasmanan, dan sound sederhana.", "Tanya admin", "Tiket masuk Rp 20.000/orang", go="Booking online", href=BOOK_KOMUNITAS, img="keluarga-makan", alt="Keluarga makan bersama di bawah payung dekat mural"),
  card("Syukuran, halal bihalal, aqiqah", "Tempat, konsumsi, meja, tenda, dan MC sesuai kebutuhan acara.", "Tanya admin", go="Konsultasi acara", wa="acara", img="pendopo-taman", alt="Pendopo Pilarmas dengan lantai kayu"),
], alt=True)
b += section("komunitas", "Gathering komunitas & perusahaan", "Untuk kantor, pabrik, komunitas usaha, hobi, dan majelis taklim.", [
  card("Family gathering kantor dan pabrik", "Renang keluarga karyawan, lomba air, doorprize, prasmanan, dan MC.", "Tanya admin", "Tiket masuk Rp 20.000/orang", go="Minta penawaran", wa="acara", img="lomba-air", alt="Peserta gathering mengikuti lomba di Pilarmas"),
  card("Kopdar komunitas", "Area 3 jam, snack atau nasi box, sound, dan renang bebas.", "Tanya admin", "Tiket masuk Rp 20.000/orang", go="Booking online", href=BOOK_KOMUNITAS, img="kegiatan-saung", alt="Kegiatan bersama di saung Pilarmas"),
  card("Rekreasi majelis taklim", "Jadwal khusus, konsumsi, dan waktu salat yang sudah diatur.", "Tanya admin", "Tiket masuk Rp 20.000/orang", go="Booking online", href=BOOK_KOMUNITAS, img="arisan-ibu", alt="Rombongan ibu-ibu berkumpul di gazebo Pilarmas"),
  card("Lomba renang Pilarmas", "Lomba antar-sekolah dan komunitas yang diadakan Pilarmas. Terbuka untuk sponsor.", "Tanya admin", go="Info lomba dan sponsor", wa="acara", img="il-lomba-renang", alt=""),
])
b += section("sekolah", "Program untuk sekolah", "Untuk TK, PAUD, bimbel, SD, dan SMP. Minimal 20 siswa, gratis 4 guru untuk setiap 20 siswa (berlaku kelipatan).", [
  card("Edu Trip Pilarmas", "Satu hari kunjungan dengan tiga pos belajar:", "Tanya admin", "Paket dengan tiga pos belajar, harga sesuai jumlah siswa", tag="Hanya di Pilarmas", go="Booking jadwal kunjungan", href=BOOK_SEKOLAH, big=True,
       bullets=["Renang dan keselamatan di air", "Dari mana air minum kita? bersama Hydro Pilarmas", "Games bahasa Inggris bersama HD Star"], img="edu-trip", alt="Rombongan TK belajar di kebun anggur Pilarmas"),
  card("Kunjungan rombongan sekolah", "Berenang, trampolin, dan karaoke di kafe, plus kebun anggur edukasi dan area manasik untuk TK dan PAUD.", ("Rp 30.000", "Rp 10.000/siswa"), "Senin–Kamis. Sabtu, Minggu, dan tanggal merah Rp 15.000/siswa. Booking dengan DP minimal Rp 100.000", go="Booking jadwal", href=BOOK_SEKOLAH, img="manasik", alt="Rombongan sekolah di acara manasik Pilarmas"),
  card("Perpisahan dan wisuda TK", "Tempat, dekor, sound, konsumsi, dan renang setelah acara.", "Tanya admin", go="Konsultasi acara", wa="acara", img="perpisahan", alt="Anak-anak tampil di panggung Pilarmas saat acara perpisahan"),
], alt=True)
b += promo("Booking rombongan & acara secara online", "Untuk sekolah, PAUD, bimbel, komunitas, kantor, keluarga besar, dan ulang tahun. Isi tanggal dan jumlah peserta, admin mengonfirmasi lewat WhatsApp.", "Buka formulir booking", href=BOOKING).replace('<section class="promo">', '<section class="promo" id="booking">', 1)
b += section("musiman", "Program musiman", None, [
  card("Splash & Speak Camp", "Lima hari saat libur sekolah: renang pagi, bahasa Inggris bersama HD Star, dan games.", "Mulai Rp 350.000/anak", "Juni sampai Juli, dan Desember", go="Daftar camp", wa="hdstar", img="il-camp", alt=""),
  card("Lomba air 17 Agustus", "Lomba air untuk anak dan keluarga.", "Tanya biaya pendaftaran", "Setiap Agustus", go="Info lomba", wa="acara", img="il-agustus", alt=""),
  card("Paket halal bihalal", "Paket kumpul keluarga besar dan kantor setelah Lebaran.", "Tanya admin", "Bulan Syawal", go="Pesan tempat", wa="acara", img="tenda-taman", alt="Tenda dan taman di samping kolam Pilarmas"),
])
b += kegiatan("kegiatan", "Galeri kegiatan", "Kunjungan sekolah, acara komunitas, dan liburan keluarga yang pernah berlangsung di Pilarmas. Ketuk foto untuk memperbesar.", [
  ("g-libur-perosotan", "Libur akhir tahun", "Desember 2025", "Anak-anak meluncur di perosotan kolam anak saat libur akhir tahun", "tall"),
  ("g-manasik-anak", "Manasik haji anak", "Desember 2025", "Anak-anak berpakaian ihram berlatih tawaf di replika Ka'bah", "tall"),
  ("g-komunitas-ibu", "Kumpul komunitas di saung", "Februari 2026", "Rombongan ibu-ibu berbincang dan makan bersama di saung", "wide"),
  ("g-pentas-sekolah", "Pentas siswa di panggung", "Juni 2026", "Siswa TK tampil di panggung dengan pendamping guru", "tall"),
  ("g-paud-bermain", "Bermain bersama PAUD", "Juni 2026", "Anak PAUD dan orang tua bermain melingkar di aula", "tall"),
  ("g-edutrip-anggur", "Edu Trip kebun anggur", "September 2026", "Siswa TK memegang anggur hasil petik di kebun Pilarmas", "tall"),
  ("g-lomba-gathering", "Lomba saat gathering", "Juli 2025", "Peserta gathering berkaos biru mengikuti lomba di halaman", "tall"),
], "kolam", alt=True)
b += faq("Tanya jawab", [
  ("Kolam buka jam berapa?", "Senin sampai Kamis pukul 08.00–16.30, Sabtu dan Minggu pukul 08.00–16.30. Hari Jumat kolam libur. Saat libur panjang, cek dulu ke admin."),
  ("Di mana lokasinya?", "Kolam Renang Pilar Mas ada di Baros, Kota Sukabumi, Jawa Barat 43161. Cari \"Kolam Renang Pilar Mas\" di Google Maps."),
  ("Apakah ada kolam khusus anak?", "Ada. Kolam anak terpisah dari kolam dewasa. Anak berenang dengan pendampingan orang tua."),
  ("Apakah anak harus didampingi?", "Ya. Anak yang berenang tetap wajib didampingi orang tua atau pendamping dewasa."),
  ("Bagaimana cara memesan tempat untuk acara?", "Isi formulir booking online di halaman ini, atau kirim tanggal, jenis acara, dan jumlah peserta ke admin. Tanggal dikunci setelah DP masuk. DP tidak kembali jika batal, ganti tanggal lewat admin."),
])
b += foot()
write("edu-wisata.html", b)

# ======================= FASILITAS =======================
b = head("Fasilitas Pilarmas", "Fasilitas Pilarmas Sukabumi: kolam dewasa dan anak, taman bermain, Pilarmas Cafeteria dan live musik, saung dan gazebo, GOR badminton, kebun anggur edukasi, dan parkir.", extra=KONEKTOR) + topbar("fasilitas.html")
b += pagehero("Edu Wisata / Fasilitas", "Fasilitas di Pilarmas", "Kolam renang berlatar gunung, taman bermain anak, kafe dengan live musik, saung untuk rombongan, GOR badminton, sampai kebun anggur edukasi. Semuanya di satu kawasan di Baros, Sukabumi.", f'<a class="btn brass" data-wa="kolam" data-msg="Halo admin Pilarmas, saya mau tanya fasilitas di Pilarmas." href="#kontak">{I["wa"]}Tanya admin kolam</a><a class="btn ghost" href="#lokasi">Lihat lokasi</a>', mascot="logo-pilarmas.webp")
b += subnav([("Kolam", "kolam"), ("Taman bermain", "taman"), ("Kuliner", "kuliner"), ("Saung & acara", "saung"), ("Olahraga & edukasi", "olahraga"), ("Galeri", "galeri"), ("Lokasi", "lokasi")])
SEKILAS = [("Kolam utama", "kolam"), ("Kolam anak & perosotan", "kolam"), ("Pelatih renang", "kolam"), ("Taman bermain anak", "taman"), ("Spot foto", "taman"), ("Taman & kolam ikan", "taman"), ("Pilarmas Cafeteria", "kuliner"), ("Live musik", "kuliner"), ("Raja Coffee", "kuliner"), ("Saung taman pinus", "saung"), ("Saung bambu", "saung"), ("Pendopo Laguna", "saung"), ("Gazebo", "saung"), ("Area acara beratap", "saung"), ("GOR badminton", "olahraga"), ("Kebun anggur edukasi", "olahraga"), ("Area manasik", "olahraga"), ("Ruang praktik GHS", "olahraga"), ("Parkir mobil & motor", "lokasi")]
b += f'''<section class="band"><div class="wrap"><div class="sec-head"><h2>Sekilas semua fasilitas</h2><p class="lead">{len(SEKILAS)} fasilitas dalam satu kawasan. Ketuk untuk langsung ke bagiannya.</p></div>
<ul class="facts">{"".join(f'<li><a href="#{a}" style="color:inherit;text-decoration:none">{E(t)}</a></li>' for t, a in SEKILAS)}</ul></div></section>'''
b += section("kolam", "Kolam renang", "Kolam dewasa dan kolam anak dengan pemandangan pegunungan Sukabumi.", [
  card("Kolam utama", "Kolam besar berair jernih dengan latar pegunungan, dikelilingi taman, meja teduh, dan gazebo di pinggir kolam.", "Tiket Rp 20.000, dewasa dan anak", img="kolam-gunung", alt="Kolam utama Pilarmas dengan pegunungan di belakangnya", go="Lihat tiket", href="edu-wisata.html#tiket", big=True),
  card("Kolam anak dan perosotan", "Kolam dangkal dengan perosotan dan air mancur, tempat anak bermain dan belajar renang.", go="Lihat les renang", href="edu-wisata.html#les", img="kolam-bermain", alt="Kolam anak Pilarmas dengan perosotan dan ban renang"),
  card("Suasana kolam", "Kolam ramai tapi tetap nyaman, dengan meja dan kursi untuk orang tua di tepi kolam.", go="Sewa kolam privat", href="edu-wisata.html#tiket", img="renang-siang", alt="Anak-anak berenang di kolam Pilarmas"),
  card("Pelatih renang", "Pelatih bersertifikat PRSI untuk les renang anak mulai usia 6 tahun dan dewasa. Anak berenang dengan pendampingan orang tua.", go="Tanya admin kolam", wa="kolam", msg="Halo admin Pilarmas, saya mau tanya soal pelatih renang.", img="pelatih", alt="Pelatih renang Pilarmas memberi aba-aba di kolam"),
])
b += section("taman", "Taman & area bermain anak", "Setelah berenang, anak masih bisa bermain dan keluarga bisa berfoto.", [
  card("Taman bermain anak", "Area bermain dengan wahana anak, rumput hijau, dan tempat duduk unik dari batang pohon.", img="taman-bermain", alt="Taman bermain anak Pilarmas dengan tulisan LOVE dan wahana anak", go="Tanya admin kolam", wa="kolam", msg="Halo admin Pilarmas, saya mau tanya taman bermain anak.", big=True),
  card("Spot foto", "Tulisan LOVE, patung unta, dan mural warna-warni di sekitar kawasan, cocok untuk foto keluarga.", img="keluarga-makan", alt="Mural warna-warni di area duduk Pilarmas"),
  card("Taman dan kolam ikan", "Taman tertata dengan jalan setapak batu dan kolam ikan di depan gedung dua lantai.", img="taman-kolam-ikan", alt="Taman dan kolam ikan di depan gedung Pilarmas"),
], alt=True)
b += section("kuliner", "Kuliner & bersantai", "Tidak perlu keluar kawasan untuk makan dan minum.", [
  card("Pilarmas Cafeteria", "Kafe kontainer dengan menu makanan berat, camilan, es krim, jus, dan minuman dingin. Harga mulai belasan ribu rupiah.", img="cafeteria", alt="Pilarmas Cafeteria dengan papan daftar menu", go="Tanya menu", wa="kolam", msg="Halo admin Pilarmas, saya mau tanya menu Pilarmas Cafeteria.", big=True),
  card("Area duduk outdoor dan live musik", "Meja di bawah pohon berlampu, ramai di sore hari, dengan panggung kecil untuk live musik.", img="cafeteria-malam", alt="Area duduk outdoor Pilarmas Cafeteria dengan lampu di pohon"),
  card("Raja Coffee Pilar Mas", "Kopi dan minuman hangat untuk orang tua yang menunggu anak berenang atau les.", img="il-kopi", alt=""),
])
b += section("saung", "Saung, gazebo & area acara", "Tempat duduk teduh untuk keluarga, arisan, ulang tahun, dan rombongan.", [
  card("Saung di taman pinus", "Deretan saung di bawah pohon pinus, cocok untuk keluarga yang menunggu anak berenang.", img="taman-pinus", alt="Deretan saung Pilarmas di bawah pohon pinus", go="Booking rombongan", href=BOOK_KOMUNITAS, big=True),
  card("Saung bambu", "Saung lantai kayu dengan mural, untuk arisan, pengajian kecil, dan acara keluarga.", img="saung-bambu-2", alt="Saung Bambu Pilarmas dengan lantai kayu dan mural", go="Tanya admin acara", wa="acara", msg="Halo admin Pilarmas, saya mau tanya sewa Saung bambu."),
  card("Pendopo Laguna", "Pendopo beratap dengan lantai kayu, untuk kegiatan rombongan dan komunitas.", img="pendopo", alt="Pendopo kayu di area Pilarmas", go="Tanya admin acara", wa="acara", msg="Halo admin Pilarmas, saya mau tanya sewa Pendopo Laguna."),
  card("Area beratap dekat kolam", "Area terbuka beratap untuk acara, lomba, dan family gathering.", img="area-acara", alt="Area beratap dengan lantai kayu di dekat kolam Pilarmas", go="Minta penawaran", wa="acara", msg="Halo admin Pilarmas, saya mau tanya area untuk acara."),
  card("Gazebo keluarga", "Gazebo untuk paket ulang tahun Reguler dan arisan santai di hari kerja. Tersedia juga meja, tenda, dan sound sederhana untuk acara.", go="Lihat paket ulang tahun", href="ulang-tahun.html", img="gazebo", alt="Gazebo biru Pilarmas dengan lantai keramik"),
], alt=True)
b += section("olahraga", "Olahraga & edukasi", "Bukan hanya berenang. Ada tempat olahraga dan belajar di luar kelas.", [
  card("GOR badminton", "Lapangan badminton indoor dengan atap tinggi dan lantai karpet lapangan.", img="gor", alt="Lapangan badminton indoor GOR Pilarmas", go="Tanya jadwal sewa", wa="kolam", msg="Halo admin Pilarmas, saya mau tanya jadwal sewa GOR badminton.", big=True),
  card("Kebun anggur edukasi", "Kebun anggur untuk Edu Trip sekolah: anak melihat langsung cara merawat dan memetik anggur.", img="edu-trip", alt="Kunjungan TK ke kebun anggur Pilarmas", go="Lihat Edu Trip", href="edu-wisata.html#sekolah"),
  card("Area manasik", "Area untuk latihan manasik haji anak TK dan PAUD.", img="manasik", alt="Acara manasik rombongan sekolah di Pilarmas", go="Booking rombongan sekolah", href=BOOK_SEKOLAH),
  card("Gedung dan ruang praktik", "Gedung dua lantai tempat kampus Global Hospitality: ruang praktik housekeeping, food and beverage service, dan dapur food production.", img="taman-gedung", alt="Gedung dua lantai dan taman di kawasan Pilarmas", go="Lihat Global Hospitality", href="global-hospitality.html"),
])
b += kegiatan("galeri", "Galeri fasilitas", "Foto asli dari kawasan Pilarmas. Ketuk foto untuk memperbesar.", [
  ("foto-kolam-gunung", "Kolam utama", "", "Kolam utama Pilarmas dengan pegunungan di belakangnya", "tall"),
  ("foto-cafeteria-malam", "Pilarmas Cafeteria", "", "Area duduk outdoor Pilarmas Cafeteria di sore hari", "wide"),
  ("foto-taman-bermain", "Taman bermain anak", "", "Taman bermain anak dengan tulisan LOVE", "tall"),
  ("foto-gor", "GOR badminton", "", "Lapangan badminton indoor", "tall"),
  ("foto-taman-pinus", "Saung di taman pinus", "", "Deretan saung di bawah pohon pinus", "wide"),
  ("foto-tenda-taman", "Taman di samping kolam", "", "Tenda Pilar Mas di taman samping kolam", "tall"),
  ("foto-saung-bambu-2", "Saung bambu", "", "Saung bambu dengan mural", "tall"),
  ("foto-taman-kolam-ikan", "Taman dan kolam ikan", "", "Taman dan kolam ikan di depan gedung", "wide"),
], "kolam", alt=True)
b += f'''<section class="band" id="lokasi"><div class="wrap visit">
  <div><h2>Lokasi & jam buka</h2><p class="lead">Udara Sukabumi yang sejuk, kolam yang bersih, dan tempat duduk teduh untuk orang tua. Parkir mobil dan motor tersedia di dalam kawasan.</p>
  <dl><dt>Lokasi</dt><dd>Baros, Kota Sukabumi, Jawa Barat 43161</dd><dt>Senin–Kamis</dt><dd>08.00–16.30</dd><dt>Sabtu–Minggu</dt><dd>08.00–16.30</dd><dt>Jumat</dt><dd>Libur</dd><dt>Tiket</dt><dd>Rp 20.000, dewasa dan anak</dd></dl>
  <div class="cta"><a class="btn wa" href="https://www.google.com/maps/search/?api=1&query=Kolam+Renang+Pilar+Mas&query_place_id=ChIJv0X-8mlHaC4R28F2sM2gNaU">Buka di Google Maps</a><a class="btn ghost" href="{BOOKING}">Booking rombongan</a></div></div>
  <figure class="map"><img src="assets/peta-pilarmas.webp" alt="Peta ilustrasi kawasan Pilarmas: kolam renang, gazebo, gedung, dan sawah di sekitarnya" width="669" height="909" loading="lazy"><figcaption>Peta ilustrasi kawasan Pilarmas</figcaption></figure>
</div></section>'''
b += foot()
write("fasilitas.html", b)

# ======================= ULANG TAHUN =======================
PK = [("hemat", "Hemat", 40000, 50000, "Pesta simpel, boleh bawa kue sendiri", "Senin sampai Kamis, 2 jam", ["Tiket renang anak", "Area pesta di pinggir kolam", "Snack box: roti 2 pcs dan air mineral", "Balon dan backdrop Happy Birthday", "MC dan games air oleh pelatih kami", "Topi ulang tahun dan undangan digital", "Hadiah untuk yang berulang tahun"], False),
      ("reguler", "Reguler", 85000, 95000, "Paling lengkap untuk harganya", "Sabtu sampai Kamis, 2,5 jam", ["Semua isi paket Hemat", "Gazebo atau area semi-privat", "Nasi box anak: ayam, nasi, minum", "Kue ulang tahun 18 cm", "Dekor tema pilihan", "Goodie bag untuk setiap anak", "Gratis 2 pendamping"], True),
      ("premium", "Premium", 150000, 150000, "Semua kami urus", "Sabtu sampai Kamis, harga sama, 3 jam", ["Semua isi paket Reguler", "Dekor tema penuh dengan arch balon", "Kue karakter atau 2 tingkat", "Badut atau MC profesional", "Es krim dan goodie bag premium", "Dokumentasi foto 1 jam", "Gratis 5 pendamping"], False)]
AD = [("Kue ulang tahun 18 cm", 185000, "acara"), ("Kue karakter atau 2 tingkat", 325000, "acara"), ("Nasi box anak", 22000, "anak"), ("Goodie bag", 10000, "anak"), ("Es krim cup", 7500, "anak"), ("Badut atau MC profesional", 425000, "acara"), ("Dekor tema penuh", 350000, "acara"), ("Dokumentasi foto 1 jam", 250000, "acara"), ("Photobooth dan cetak foto", 450000, "acara"), ("Tambahan waktu 1 jam", 150000, "acara")]
rp = lambda n: "Rp " + f"{n:,}".replace(",", ".")
b = head("Paket ulang tahun Pilarmas", "Paket ulang tahun anak di kolam renang Pilarmas Sukabumi untuk 20 anak, mulai Rp 40.000 per anak.") + topbar("ulang-tahun.html")
b += pagehero("Edu Wisata / Paket ulang tahun", "Ulang tahun si kecil di kolam renang", "Tiket renang, dekor, snack, MC, dan games air sudah kami siapkan. Orang tua tinggal datang dan menikmati acaranya.", f'<a class="btn brass" href="#hitung">Hitung biaya pesta</a><a class="btn ghost" href="{BOOK_ULTAH}">Booking tanggal online</a>', navy=True, mascot="anim-monpil-jump.webp")
b += subnav([("Paket", "paket"), ("Hitung biaya", "hitung"), ("Tema dekor", "tema"), ("Tambahan", "tambahan"), ("Syarat", "syarat"), ("Tanya jawab", "faq")])
b += f'''<section class="band" id="paket"><div class="wrap">
<div class="sec-head"><h2>Pilih paket untuk 20 anak</h2><p class="lead">Harga per anak. Anak tambahan dihitung dengan harga yang sama.</p></div>
<div class="toggle" id="dayToggle" role="group" aria-label="Pilih hari acara"><span class="knob" aria-hidden="true"></span><button aria-pressed="true">Hari kerja</button><button aria-pressed="false">Akhir pekan</button></div>
<div class="pkgs">'''
for key, name, wd, we, sub, when, items, best in PK:
    b += f'''<article class="pkg{' best' if best else ''}"><img class="pkg-ph" src="assets/foto-il-ultah-{key}.webp" alt="" loading="lazy" width="1000" height="750">{'<span class="flag">Paling laris</span>' if best else ''}<h3 style="font-size:26px">{name}</h3><p>{E(sub)}</p><p class="amt"><span data-wd="{wd}" data-we="{we}">{rp(wd)}</span> <small>/anak</small></p><p style="font-size:14px">{E(when)}</p><ul>{"".join(f"<li>{E(i)}</li>" for i in items)}</ul><a class="btn {'brass' if best else 'wa'}" href="#hitung" data-pick="{key}">Pilih {name}</a></article>'''
b += f'''</div>
<ol class="steps" style="margin-top:28px"><li><h3>Pilih paket</h3><p>Tambahkan kue, badut, atau foto kalau perlu.</p></li><li><h3>Kirim ke admin</h3><p>Sebutkan tanggal, jumlah anak, dan usia yang berulang tahun.</p></li><li><h3>Bayar DP 50%</h3><p>Tanggal terkunci, sisanya dilunasi di hari acara.</p></li></ol>
</div></section>
<section class="band" id="hitung" style="background:var(--water-3)"><div class="wrap">
<div class="sec-head"><h2>Hitung biaya pesta</h2><p class="lead">Atur sendiri, lalu kirim rinciannya ke admin lewat WhatsApp.</p></div>
<div class="calc">
  <div>
    <fieldset><legend>Paket</legend>{"".join(f'<label><input type="radio" name="pk" value="{k}"{" checked" if k == "reguler" else ""}> {n}</label>' for k, n, *_ in PK)}</fieldset>
    <fieldset><legend class="lbl" style="width:100%">Jumlah anak <span id="kidsOut">20 anak</span></legend><input type="range" id="kids" min="20" max="60" step="1" value="20" aria-label="Jumlah anak"></fieldset>
    <fieldset><legend>Tambahan</legend>{"".join(f'<label><input type="checkbox" name="ad" data-name="{E(n)}" data-price="{p}" data-per="{per}"> {E(n)} <span style="margin-left:auto;color:var(--sub);white-space:nowrap">{rp(p)}{"/anak" if per == "anak" else ""}</span></label>' for n, p, per in AD)}</fieldset>
  </div>
  <div class="total" aria-live="polite">{char("tanbo", "calc-char")}<p>Perkiraan total</p><span class="big" id="total">Rp 1.700.000</span><ul id="lines"></ul><a class="btn brass" id="calcWa" href="#kontak">{I["wa"]}Kirim ke admin</a><p>Harga akhir dikonfirmasi admin sesuai tanggal acara.</p></div>
</div>
</div></section>
{promo("Sudah pilih paket? Booking tanggalnya online", "Isi tanggal, jumlah tamu, dan rencana acara. Admin mengecek tanggal kosong lalu mengonfirmasi lewat WhatsApp.", "Booking ulang tahun", href=BOOK_ULTAH)}
<section class="band" id="tema"><div class="wrap"><div class="sec-head"><h2>Tema dekor</h2><p class="lead">Untuk paket Reguler dan Premium. Pilih satu saat memesan.</p></div>
<div class="themes">
<div class="theme"><img src="assets/foto-il-tema-laut.webp" alt="" loading="lazy" width="1000" height="750"><span>Petualangan bawah laut</span></div>
<div class="theme"><img src="assets/foto-il-tema-tropis.webp" alt="" loading="lazy" width="1000" height="750"><span>Pesta tropis</span></div>
<div class="theme"><img src="assets/foto-il-tema-duyung.webp" alt="" loading="lazy" width="1000" height="750"><span>Putri duyung</span></div>
<div class="theme"><img src="assets/foto-il-tema-bajak.webp" alt="" loading="lazy" width="1000" height="750"><span>Bajak laut</span></div>
</div></div></section>
<section class="band" id="tambahan" style="background:var(--water-3)"><div class="wrap"><div class="sec-head"><h2>Tambahan</h2><p class="lead">Bisa ditambahkan ke paket mana pun.</p></div>
<div style="overflow-x:auto"><table class="addon"><thead><tr><th>Tambahan</th><th>Harga</th></tr></thead><tbody>{"".join(f"<tr><td>{E(n)}</td><td>{rp(p)}{'/anak' if per == 'anak' else ''}</td></tr>" for n, p, per in AD)}<tr><td>Nasi box pendamping dewasa</td><td>Rp 27.000/orang</td></tr></tbody></table></div>
</div></section>
<section class="band" id="syarat"><div class="wrap terms">
<div><h2 style="margin-bottom:16px">Syarat & ketentuan</h2><ul><li>Minimal 20 anak per acara.</li><li>Pesan paling lambat 5 hari sebelumnya, Premium 7 hari, dengan DP 50%.</li><li>Paket Hemat hanya Senin sampai Kamis. Hari Jumat kolam libur.</li><li>Akhir pekan dan libur nasional: Hemat dan Reguler tambah Rp 10.000 per anak.</li><li>Pendamping di luar kuota gratis membayar tiket biasa.</li><li>Makanan dari luar tidak diperbolehkan, kecuali kue ulang tahun.</li><li>Anak berenang dengan didampingi orang tua.</li></ul></div>
<div class="faq" id="faq"><h2 style="margin-bottom:6px">Tanya jawab</h2>
<details><summary>Boleh bawa kue sendiri?{I["plus"]}</summary><p class="ans">Boleh, di semua paket, tanpa biaya tambahan.</p></details>
<details><summary>Kalau hujan bagaimana?{I["plus"]}</summary><p class="ans">Acara dipindah ke area teduh. Jadwal ulang bisa dibicarakan dengan admin.</p></details>
<details><summary>Apakah DP bisa dikembalikan?{I["plus"]}</summary><p class="ans">Tanyakan kebijakan pembatalan dan jadwal ulang ke admin saat memesan.</p></details>
<details><summary>Berapa usia anak yang cocok?{I["plus"]}</summary><p class="ans">Paket cocok untuk usia 3 sampai 12 tahun. Kolam anak terpisah dari kolam dewasa.</p></details>
</div></div></section>'''
b += foot()
write("ulang-tahun.html", b)

# ======================= HD STAR =======================
b = head("HD Star Course Pilarmas", "Les bahasa Inggris HD Star Course untuk anak dan remaja, dan Kelas BIMBA HD Junior untuk anak usia 4–6 tahun di Sukabumi.") + topbar("hd-star.html")
b += pagehero("HD Star Course", "Anak berani bicara bahasa Inggris", "Kelas kecil, belajar aktif, dan banyak praktik bicara. Ada kelas di luar ruangan supaya anak tidak bosan.", f'<a class="btn brass" href="https://daftarsiswahd.pilarmas.online/">Daftar online</a><a class="btn ghost" data-wa="hdstar" data-msg="Halo HD Star, saya mau tanya kelas untuk anak saya." href="#kontak">{I["wa"]}Tanya admin</a><a class="btn ghost" href="{WEB_HDS}" {EXT}>Website HD Star</a>', mascot="logo-hdstar.webp")
b += subnav([("Kelas", "kelas"), ("HD Junior", "junior"), ("Program khusus", "khusus"), ("Untuk sekolah", "sekolah"), ("Cara daftar", "daftar"), ("Galeri", "kegiatan"), ("Tanya jawab", "faq")])
b += section("kelas", "Kelas sesuai usia", "Setiap murid baru ikut tes penempatan, lalu orang tua menerima laporan perkembangan berkala.", [
  card("Kids English", "Usia 5 sampai 8 tahun. Kosakata, lagu, cerita, dan games.", "Tanya biaya bulanan", tag="Anak", go="Tanya jadwal", wa="hdstar", img="il-kids", alt=""),
  card("Juniors English", "Usia 9 sampai 12 tahun. Percakapan sehari-hari, membaca, dan menulis sederhana.", "Tanya biaya bulanan", tag="Paling diminati", go="Tanya jadwal", wa="hdstar", big=True, img="il-juniors", alt=""),
  card("Teens Conversation", "Usia 13 sampai 17 tahun. Speaking, presentasi, dan persiapan ujian sekolah.", "Tanya biaya bulanan", tag="Remaja", go="Tanya jadwal", wa="hdstar", img="il-teens", alt=""),
  card("Kelas privat", "Satu guru untuk satu murid, jadwal fleksibel, materi sesuai kebutuhan.", "Tanya biaya per pertemuan", tag="Semua usia", go="Tanya jadwal", wa="hdstar", img="il-privat", alt=""),
], ch="tanbo")
# --- HD Junior: Kelas BIMBA usia 4–6 tahun (bagian dari HD Star) ---
# Tampilan khusus memakai warna brand HD Junior (navy #0B2D6B, kuning #FFC700 + aksen ceria). CSS: .hdj di assets/style.css
HDJ_KEUNGGULAN = [("🧸", "Sesuai usia dini", "Materi mengikuti tahap perkembangan anak 4–6 tahun."), ("🎨", "Interaktif & seru", "Lagu, gerak, mewarnai, dan permainan setiap pertemuan."),
                  ("🧩", "Tematik & holistik", "Kognitif, bahasa, sosial, dan motorik tumbuh bersama."), ("🏡", "Sekolah + orang tua", "Buku pegangan supaya belajar berlanjut di rumah."),
                  ("⭐", "Berkarakter", "Mandiri, percaya diri, sopan, dan berani tampil.")]
HDJ_LANGKAH = [("Isi formulir online", "3 langkah singkat: data anak, waktu belajar, dan data orang tua."), ("Admin menghubungi", "Fiska mengonfirmasi jadwal kelas lewat WhatsApp."), ("Mulai belajar", "Anak menerima kaos, rompi, dan buku, lalu mulai kelas.")]
hdj_wa = 'data-wa="hdjunior" data-msg="Halo admin HD Junior, saya mau tanya Kelas BIMBA untuk anak saya." href="#kontak"'
b += f'''<section class="band hdj" id="junior"><div class="wrap">
  <div class="hdj-hero">
    <div class="hdj-copy">
      <img class="hdj-logo" src="assets/logo-hdjunior.webp" alt="HD Junior: Teman Belajar, Bertumbuh dan Berkarakter" width="640" height="380" loading="lazy">
      <p class="hdj-eyebrow"><span>Baru dari HD Star</span><span>Usia 4–6 tahun</span></p>
      <h2>Kelas BIMBA <em>HD Junior</em></h2>
      <p class="hdj-lead">Program belajar anak usia dini dengan metode <b>Student Centre</b>: anak aktif, kreatif, percaya diri, dan senang belajar. Kelasnya di Area Kolam Renang Pilar Mas, Sukabumi.</p>
      <div class="hdj-price"><span class="hdj-promo">Promo pendaftaran</span><s>Rp 400.000</s><strong>Rp 250.000<small>/bulan</small></strong><p>Biaya administrasi Rp 350.000 sekali di awal · paket minimal 6 bulan</p></div>
      <div class="hdj-cta"><a class="btn hdj-btn" href="{DAFTAR_HDJ}">Daftar HD Junior</a><a class="btn hdj-btn-wa" {hdj_wa}>{I["wa"]}Tanya admin</a><a class="btn hdj-btn-wa" href="{WEB_HDJ}" {EXT}>Website HD Junior</a></div>
    </div>
    <figure class="hdj-photo"><img src="assets/foto-hdjunior-anak.webp" alt="Dua anak berseragam HD Junior tersenyum saat belajar" width="570" height="382" loading="lazy">
      <span class="hdj-float hdj-f1">🎒 Student Centre</span><span class="hdj-float hdj-f2">🕘 Pagi · Siang · Sore</span></figure>
  </div>
  <div class="hdj-perks">{"".join(f'<div class="hdj-perk" style="--c:{c}"><span aria-hidden="true">{ic}</span><h3>{E(t)}</h3><p>{E(d)}</p></div>' for (ic, t, d), c in zip(HDJ_KEUNGGULAN, ["#00B6CB", "#FF7A00", "#63B300", "#8E24AA", "#E4002B"]))}</div>
  <div class="hdj-kit">
    <figure><img src="assets/foto-hdjunior-seragam.webp" alt="Kaos program dan rompi HD Junior" width="436" height="520" loading="lazy"><figcaption><b>Kaos program & rompi</b>Navy dengan lis kuning, logo bordir. Sudah termasuk.</figcaption></figure>
    <figure><img src="assets/foto-hdjunior-buku.webp" alt="Buku Pegangan Guru, Buku Pegangan Orang Tua, dan Buku Latihan HD Junior" width="650" height="325" loading="lazy"><figcaption><b>Buku latihan & buku pegangan orang tua</b>Lembar aktivitas tematik, plus panduan mendampingi anak belajar di rumah.</figcaption></figure>
  </div>
  <ol class="hdj-steps">{"".join(f"<li><b>{i}</b><h3>{E(t)}</h3><p>{E(d)}</p></li>" for i, (t, d) in enumerate(HDJ_LANGKAH, 1))}</ol>
  <div class="hdj-cta hdj-cta-end"><a class="btn hdj-btn" href="{DAFTAR_HDJ}">Daftar sekarang</a><a class="btn hdj-btn-wa" {hdj_wa}>{I["wa"]}Chat Fiska 0857-2112-2647</a></div>
</div></section>'''
b += promo("Daftar HD Star secara online", "Isi formulir pendaftaran siswa, lalu admin menghubungi Anda untuk jadwal kelas coba.", "Buka formulir pendaftaran", href="https://daftarsiswahd.pilarmas.online/")
b += section("khusus", "Program khusus", None, [
  card("Kelas pagi hari kerja", "Senin sampai Jumat pagi, untuk anak usia dini, homeschooling, atau anak yang sekolah siang.", "Tanya biaya", tag="Baru", go="Tanya jadwal", wa="hdstar", img="il-pagi", alt=""),
  card("Outdoor English class", "Belajar di luar ruangan dengan role play, games, dan praktik bicara langsung.", "Tanya biaya per sesi", go="Tanya jadwal", wa="hdstar", img="il-outdoor", alt=""),
  card("Spelling Bee Contest", "Lomba mengeja bahasa Inggris yang diadakan HD Star di Edu Wisata Pilarmas. Pantau jadwal lomba berikutnya.", "Tanya jadwal lomba", tag="Event", go="Info lomba berikutnya", wa="hdstar", img="spelling-bee", alt="Peserta Spelling Bee Contest HD Star"),
  card("Splash & Speak Camp", "Lima hari saat libur sekolah: bahasa Inggris dan renang pagi di Edu Wisata Pilarmas.", "Mulai Rp 350.000/anak", "Juni sampai Juli, dan Desember", go="Lihat camp", href="edu-wisata.html#musiman", img="il-camp", alt=""),
], alt=True)
b += section("sekolah", "Kerja sama dengan sekolah", None, [
  card("English day di sekolah", "Tim HD Star datang ke sekolah untuk kegiatan bahasa Inggris satu hari.", "Tanya biaya per siswa", go="Ajukan jadwal", wa="hdstar", img="il-englishday", alt=""),
  card("Edu Trip Pilarmas", "Kunjungan sekolah ke Pilarmas: renang, edukasi air bersih, dan games bahasa Inggris.", "Tanya admin", go="Lihat Edu Trip", href="edu-wisata.html#sekolah", img="kebun-anggur", alt="Siswa memegang anggur di kebun anggur Pilarmas"),
])
b += steps("daftar", "Cara daftar", [("Isi formulir online", "Daftar di daftarsiswahd.pilarmas.online atau chat admin."), ("Kelas coba", "Anak ikut satu sesi dan tes penempatan."), ("Pilih jadwal", "Admin bantu mencari kelas yang pas."), ("Mulai belajar", "Laporan perkembangan dikirim berkala.")], alt=True)
b += kegiatan("kegiatan", "Galeri kegiatan", "Lomba dan kegiatan siswa HD Star. Ketuk foto untuk memperbesar.", [
  ("foto-spelling-bee", "Spelling Bee Contest", "Juni 2026", "Peserta Spelling Bee Contest HD Star di panggung", "tall"),
  ("g-spelling-bee-2", "Peserta tampil di panggung", "Juni 2026", "Peserta menjawab soal di depan juri Spelling Bee HD Star", "tall"),
], "hdstar", extra='<div class="k-note">' + char("tanbo", "k-note-char") + '<h3>Mau anak ikut kegiatan seperti ini?</h3><p>Siswa HD Star berlatih bicara bahasa Inggris di kelas, lalu tampil di acara seperti Spelling Bee.</p><a class="btn brass" href="https://daftarsiswahd.pilarmas.online/">Daftar online</a></div>')
b += faq("Tanya jawab", [("Berapa murid dalam satu kelas?", "Kelas dibuat kecil supaya setiap anak mendapat giliran bicara. Tanyakan jumlah pastinya ke admin."), ("Kalau anak tidak masuk, bisa diganti?", "Tanyakan kebijakan kelas pengganti ke admin saat mendaftar."), ("Apakah ada kelas untuk dewasa?", "Saat ini kelas difokuskan untuk anak dan remaja. Kelas privat bisa untuk dewasa."), ("Anak saya baru 4 tahun, bisa ikut?", "Bisa. Untuk anak 4 sampai 6 tahun ada Kelas BIMBA HD Junior dengan SPP promo Rp 250.000 per bulan. Daftar lewat formulir HD Junior atau tanya admin HD Junior.")])
b += foot()
write("hd-star.html", b)

# ======================= GLOBE.NET =======================
b = head("Globe.Net Pilarmas", "Internet rumah dan usaha Globe.Net di Sukabumi.") + topbar("globe-net.html")
b += pagehero("Globe.Net", "Internet stabil untuk rumah dan usaha", "Cek dulu apakah lokasi Anda sudah terjangkau, lalu pilih paket sesuai kebutuhan.", f'<a class="btn brass" data-wa="globenet" data-msg="Halo Globe.Net, saya mau cek jangkauan internet di alamat saya: " href="#kontak">{I["wa"]}Cek jangkauan</a>', navy=True, mascot="logo-globenet.webp")
b += subnav([("Internet rumah", "rumah"), ("Usaha & kantor", "usaha"), ("Cara pasang", "pasang"), ("Tanya jawab", "faq")])
b += section("rumah", "Internet rumah", "Pilih berdasarkan jumlah perangkat yang dipakai bersamaan.", [
  card("Paket keluarga kecil", "Untuk 2 sampai 4 perangkat: sekolah online, media sosial, dan video.", "Tanya harga dan kecepatan", go="Tanya paket", wa="globenet", img="il-net-kecil", alt=""),
  card("Paket keluarga", "Untuk 4 sampai 8 perangkat, termasuk streaming di TV.", "Tanya harga dan kecepatan", tag="Paling diminati", go="Tanya paket", wa="globenet", big=True, img="il-net-keluarga", alt=""),
  card("Paket kencang", "Untuk banyak perangkat, kerja dari rumah, dan game online.", "Tanya harga dan kecepatan", go="Tanya paket", wa="globenet", img="il-net-kencang", alt=""),
], ch="bungjin")
b += section("usaha", "Internet untuk usaha", None, [
  card("Warung dan UMKM", "Paket usaha kecil, bisa dipakai untuk WiFi pelanggan.", "Tanya harga", go="Tanya paket", wa="globenet", img="il-warung", alt=""),
  card("Kantor dan sekolah", "Kecepatan lebih tinggi dan prioritas penanganan gangguan.", "Minta penawaran", go="Minta penawaran", wa="globenet", img="il-kantor", alt=""),
], alt=True)
b += steps("pasang", "Cara pasang", [("Kirim lokasi", "Kirim titik lokasi ke admin untuk cek jangkauan."), ("Pilih paket", "Admin bantu memilih sesuai kebutuhan."), ("Jadwal pasang", "Teknisi datang sesuai jadwal yang disepakati."), ("Internet aktif", "Pembayaran bulanan, tanpa ribet.")])
b += faq("Tanya jawab", [("Berapa biaya pemasangan?", "Biaya pasang tergantung lokasi dan paket. Tanyakan ke admin saat cek jangkauan."), ("Kalau ada gangguan, hubungi siapa?", "Hubungi admin Globe.Net lewat WhatsApp. Teknisi kami ada di Sukabumi."), ("Apakah ada kontrak minimal?", "Tanyakan ketentuan kontrak ke admin sebelum pemasangan.")])
b += foot()
write("globe-net.html", b)

# ======================= HYDRO =======================
b = head("Hydro Pilarmas", "Air minum galon Hydro Pilarmas, diantar ke rumah, kantor, sekolah, dan warung di Sukabumi.") + topbar("hydro.html")
b += pagehero("Hydro Pilarmas", "Air minum galon, diantar sampai depan pintu", "Pesan lewat WhatsApp untuk rumah, kantor, sekolah, atau warung Anda.", f'<a class="btn brass" data-wa="hydro" data-msg="Halo Hydro Pilarmas, saya mau pesan galon. Alamat: " href="#kontak">{I["wa"]}Pesan galon</a><a class="btn ghost" href="{WEB_HYDRO}" {EXT}>Website Hydro</a>', mascot="logo-hydro.webp")
b += section("layanan", "Layanan Hydro Pilarmas", None, [
  card("Pesan antar", "Isi ulang galon, diantar ke rumah Anda.", "Tanya harga per galon", go="Pesan sekarang", wa="hydro", img="il-antar", alt=""),
  card("Langganan mingguan", "Jadwal antar tetap setiap minggu, tidak perlu pesan ulang. Bayar per bulan.", "Tanya harga langganan", tag="Paling praktis", go="Daftar langganan", wa="hydro", big=True, img="galon-langganan", alt="Galon Hydro Pilarmas dan jadwal antar mingguan"),
  card("Harga agen dan warung", "Harga khusus untuk warung dan agen yang menjual kembali.", "Tanya harga agen", go="Daftar jadi agen", wa="hydro", img="il-agen", alt=""),
  card("Kantor dan sekolah", "Antar rutin dengan tagihan bulanan untuk instansi.", "Minta penawaran", go="Minta penawaran", wa="hydro", img="galon", alt="Galon air minum Hydro Pilarmas 19 liter"),
])
b += promo("Jadi mitra Hydro Pilarmas", "Untuk warung dan reseller galon. Paket mitra dan formulir pendaftarannya ada di website Hydro.", "Daftar jadi mitra", href=MITRA_HYDRO)
b += promo("Kunjungan edukasi air bersih", "Sekolah bisa belajar dari mana air minum berasal sebagai bagian dari Edu Trip Pilarmas.", "Lihat Edu Trip", href="edu-wisata.html#sekolah")
b += faq("Tanya jawab", [("Jam berapa pengantaran?", "Tanyakan jadwal antar ke admin. Pesanan pagi biasanya diantar di hari yang sama."), ("Wilayah mana saja yang dilayani?", "Kirim alamat Anda ke admin untuk memastikan wilayah antar."), ("Bisa bayar bulanan?", "Bisa, untuk pelanggan langganan, kantor, dan sekolah.")])
b += foot()
write("hydro.html", b)

# ======================= GLOBAL HOSPITALITY =======================
b = head("Global Hospitality Pilarmas", "Pelatihan perhotelan dan pendampingan penempatan kerja Global Hospitality, Sukabumi.") + topbar("global-hospitality.html")
b += pagehero("Global Hospitality", "Siapkan karier di dunia perhotelan", "Pelatihan perhotelan dan pendampingan penempatan kerja, dari pendaftaran sampai berangkat.", f'<a class="btn brass" href="https://daftarsiswaghs.pilarmas.online/">Daftar online</a><a class="btn ghost" data-wa="gh" data-msg="Halo Global Hospitality, saya mau konsultasi program pelatihan." href="#kontak">{I["wa"]}Konsultasi gratis</a><a class="btn ghost" href="{WEB_GHS}" {EXT}>Website GHS</a>', navy=True, mascot="logo-gh.webp")
b += subnav([("Program", "program"), ("Alur", "alur"), ("Syarat", "syarat"), ("Tanya jawab", "faq")])
b += section("program", "Program", "Detail program, durasi, dan biaya dijelaskan admin saat konsultasi.", [
  card("Pelatihan perhotelan", "Persiapan kerja di hotel: pelayanan tamu, kebersihan kamar, dan layanan makanan dan minuman.", "Tanya durasi dan biaya", go="Tanya program", wa="gh", img="gh-kamar", alt="Siswa Global Hospitality berlatih merapikan tempat tidur"),
  card("Bahasa untuk kerja", "Latihan bahasa yang dibutuhkan di tempat kerja tujuan.", "Tanya jadwal", go="Tanya program", wa="gh", img="gh-bahasa", alt="Siswa Global Hospitality mengikuti kelas"),
  card("Pendampingan penempatan kerja", "Pendampingan untuk lulusan yang memenuhi syarat, termasuk proses dokumen.", "Tanya negara dan mitra tujuan", tag="Untuk lulusan", go="Tanya penempatan", wa="gh", big=True, img="gh-lulusan", alt="Foto angkatan siswa Global Hospitality berseragam"),
])
b += promo("Daftar Global Hospitality secara online", "Isi formulir pendaftaran calon siswa, lalu admin menghubungi Anda untuk konsultasi dan jadwal seleksi.", "Buka formulir pendaftaran", href="https://daftarsiswaghs.pilarmas.online/")
b += steps("alur", "Alur pendaftaran", [("Isi formulir online", "Daftar di daftarsiswaghs.pilarmas.online atau chat admin untuk konsultasi."), ("Seleksi", "Tes dan wawancara."), ("Pelatihan", "Ikuti program sampai lulus."), ("Penempatan", "Proses dokumen dan keberangkatan.")], alt=True)
b += f'''<section class="band" id="syarat"><div class="wrap terms">
<div><h2 style="margin-bottom:16px">Syarat umum</h2><ul><li>Usia dan pendidikan minimal sesuai program yang dipilih.</li><li>Sehat jasmani dan rohani.</li><li>Dokumen identitas yang masih berlaku.</li><li>Siap mengikuti pelatihan sampai selesai.</li></ul><p style="margin-top:14px;color:var(--sub)">Syarat lengkap tiap program dijelaskan saat konsultasi.</p></div>
<div class="card"><h3>Legalitas</h3><p>Data badan usaha dan izin resmi Global Hospitality ditampilkan di sini.</p><a class="go" data-wa="gh" data-msg="Halo, saya mau menanyakan legalitas Global Hospitality." href="#kontak">Tanya dokumen legalitas</a></div>
</div></section>'''
b += faq("Tanya jawab", [("Berapa total biaya sampai berangkat?", "Biaya berbeda untuk setiap program. Admin akan menjelaskan rinciannya saat konsultasi."), ("Apakah ada jaminan kerja?", "Tanyakan ketentuan penempatan ke admin sebelum mendaftar."), ("Di mana lokasi pelatihan?", "Pelatihan dilaksanakan di Sukabumi. Tanyakan alamat lengkapnya ke admin.")])
b += foot()
write("global-hospitality.html", b)
print("built")
