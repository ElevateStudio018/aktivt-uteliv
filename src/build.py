#!/usr/bin/env python3
"""Bygger den statiska sajten för Aktivt Uteliv Uppsala.

Kör:  python3 src/build.py
Allt innehåll är hämtat från uppsala.aktivtuteliv.se. Bokning, hyrkorg och
webbutik ligger kvar i kundens befintliga system (ORIG).
"""
from pathlib import Path
from html import escape
import json

ROOT = Path(__file__).resolve().parent.parent
ORIG = "https://uppsala.aktivtuteliv.se"
SITE = "https://uppsala.aktivtuteliv.se"

CO = {
    "name": "Aktivt Uteliv Uppsala",
    "phone": "018 – 10 88 04",
    "tel": "+4618108804",
    "email": "uppsala@aktivtuteliv.se",
    "street": "Dag Hammarskjölds väg 270",
    "zip": "756 52",
    "city": "Uppsala",
    "place": "Sunnerstastugan",
    "ig": "https://www.instagram.com/aktivtutelivuppsala/",
    "fb": "https://www.facebook.com/AktivtUtelivUppsala",
}
HOURS = [
    ("Vardagar utanför lov", "15:00–18:00"),
    ("Vardagar under lov", "10:00–18:00"),
    ("Lördag–söndag", "10:00–16:00"),
]

# ---------------------------------------------------------------- ikoner
I = {
    "search": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>',
    "menu": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18"/></svg>',
    "close": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 5l14 14M19 5 5 19"/></svg>',
    "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A17 17 0 0 1 3 5a2 2 0 0 1 2-2"/></svg>',
    "bag": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M5 8h14l-1 13H6L5 8Z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/></svg>',
    "ski": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M3 17 21 7M5 21 21 12"/><circle cx="16" cy="4" r="1.6"/></svg>',
    "wrench": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M14.5 6.5a4 4 0 0 0 5 5L12 19a2.1 2.1 0 0 1-3-3l7.5-7.5Z"/><path d="M14.5 6.5 17 4l3 3-2.5 2.5"/></svg>',
    "key": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><circle cx="8" cy="15" r="4"/><path d="m11 12 9-9M17 6l3 3"/></svg>',
    "prev": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="m15 5-7 7 7 7"/></svg>',
    "next": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="m9 5 7 7-7 7"/></svg>',
    "ig": '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/></svg>',
    "fb": '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M14 8h3V4h-3a4 4 0 0 0-4 4v3H7v4h3v6h4v-6h3l1-4h-4V8Z"/></svg>',
}
def kicker(t):
    return f'<p class="kicker">{t}</p>'

NAV_SERVICE = [("Hyra", "hyra/"), ("Butik", "butik/"), ("Verkstad", "verkstad/"), ("Kurser", "kurser/"),
               ("Företag & grupper", "foretag-grupper/"), ("Om oss", "om-oss/"), ("Besök oss", "besok-oss/")]
NAV_SOMMAR = [("Paddling", "paddling/hyra/"), ("MTB", "mtb/hyra/"), ("Guidade turer", "paddling/upplevelser/"),
              ("Sommarläger", "sommarlager/"), ("Onsdagscykling", "mtb/onsdagscykling/"), ("Hyrpriser", "hyra/priser/")]
NAV_CATS = [("Alpint", "alpint/"), ("Längd", "langd/"), ("Skridskor", "skridskor/"),
            ("Säsongshyra", "sasongshyra/"), ("Fria resdagar", "fria-resdagar/"), ("Skidverkstad", "verkstad/")]


def img(r, name, widths, alt, sizes, w, h, eager=False, cls=""):
    srcset = ", ".join(f"{r}assets/img/{name}-{x}.webp {x}w" for x in widths)
    src = f"{r}assets/img/{name}-{widths[-1]}.webp"
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    c = f' class="{cls}"' if cls else ""
    return f'<img{c} src="{src}" srcset="{srcset}" sizes="{sizes}" width="{w}" height="{h}" alt="{escape(alt)}" {load}>'


SEASON = ('<div class="season" role="group" aria-label="Välj säsong">'
          '<button type="button" data-season="vinter" aria-pressed="false">Vinter</button>'
          '<button type="button" data-season="sommar" aria-pressed="false">Sommar</button></div>')


def header(r, current):
    svc = "".join(f'<a href="{r}{u}"{" aria-current=page" if u == current else ""}>{t}</a>' for t, u in NAV_SERVICE)
    cats = "".join(f'<a href="{r}{u}"{" aria-current=page" if u == current else ""}>{t}</a>' for t, u in NAV_CATS)
    dcats = "".join(f'<a href="{r}{u}">{t}</a>' for t, u in NAV_CATS[:3])
    dcats += f'<a href="{ORIG}/tur-fjall/hyra/">Tur &amp; fjäll</a><a href="{r}sasongshyra/">Säsongshyra</a>'
    cats = cats.replace('<a ', '<a class="only-vinter" ')
    dcats = dcats.replace('<a ', '<a class="only-vinter" ')
    summer = "".join(f'<a class="only-sommar" href="{ORIG}/{u}">{t}</a>' for t, u in NAV_SOMMAR)
    cats += summer
    dcats += summer
    dsvc = "".join(f'<a href="{r}{u}">{t}</a>' for t, u in NAV_SERVICE)
    search = f'''<form class="search" role="search" action="{ORIG}/" method="get">
        <label class="sr-only" for="q-{{id}}">Sök på webbplatsen</label>
        <input id="q-{{id}}" type="search" name="s" placeholder="Sök produkter" autocomplete="off">
        <button type="submit" aria-label="Sök">{I["search"]}</button></form>'''
    return f'''<a class="skip" href="#main">Hoppa till innehållet</a>
<div class="topbar"><p><span class="only-vinter">Fria resdagar när du hyr skidor · Drop-in i skidverkstaden</span><span class="only-sommar">Hyr kajak och mountainbike i Sunnersta</span><span class="tb-x"> · <a href="tel:{CO["tel"]}">{CO["phone"]}</a></span></p></div>
<header class="site-header">
  <div class="wrap hdr-main">
    <div class="hdr-left">
      <button class="icon-btn menu-toggle" type="button" aria-label="Öppna menyn" aria-expanded="false" aria-controls="drawer" data-open-menu>{I["menu"]}</button>
      {search.replace("{id}", "d")}
    </div>
    <a class="logo" href="{r}" aria-label="Aktivt Uteliv Uppsala, till startsidan"><img src="{r}assets/img/aktivt-uteliv-vit.svg" width="128" height="67" alt="Aktivt Uteliv"></a>
    <div class="hdr-right">
      {SEASON}
      <a class="icon-btn" href="tel:{CO["tel"]}" aria-label="Ring {CO["phone"]}">{I["phone"]}<span class="lbl">{CO["phone"]}</span></a>
      <a class="icon-btn" href="{ORIG}/hyrkorg/" aria-label="Hyrkorg">{I["bag"]}<span class="lbl">Hyrkorg</span></a>
    </div>
  </div>
  <div class="wrap hdr-search-mobile">{search.replace("{id}", "m")}{SEASON}</div>
  <nav class="nav-service" aria-label="Tjänster">{svc}</nav>
  <nav class="nav-cats" aria-label="Kategorier">{cats}</nav>
</header>
<div class="drawer" id="drawer" aria-hidden="true">
  <div class="drawer__scrim" data-close-menu></div>
  <div class="drawer__panel" role="dialog" aria-modal="true" aria-label="Meny">
    <div class="drawer__top"><img src="{r}assets/img/aktivt-uteliv-vit.svg" width="96" height="50" alt="Aktivt Uteliv"><button class="icon-btn" type="button" aria-label="Stäng menyn" data-close-menu>{I["close"]}</button></div>
    <nav aria-label="Huvudmeny"><div class="cats">{dcats}</div><div class="svc">{dsvc}</div></nav>
    <div class="drawer__contact"><span>Frågor om hyra, butik eller verkstad</span><a href="tel:{CO["tel"]}">{CO["phone"]}</a><a href="mailto:{CO["email"]}">{CO["email"]}</a></div>
  </div>
</div>'''


def footer(r):
    hours = "".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in HOURS)
    return f'''<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <div class="foot-logo"><img src="{r}assets/img/aktivt-uteliv-vit.svg" width="150" height="78" alt="Aktivt Uteliv" loading="lazy"></div>
        <h2>Kundservice</h2>
        <ul>
          <li><a href="tel:{CO["tel"]}">{CO["phone"]}</a></li>
          <li><a href="mailto:{CO["email"]}">{CO["email"]}</a></li>
        </ul>
        <dl>{hours}</dl>
        <p class="muted" style="margin-top:8px">Café, bastu och skidbacke har egna öppettider.</p>
      </div>
      <div>
        <h2>Hyra och handla</h2>
        <ul>
          <li class="only-vinter"><a href="{r}hyra/">Hyr vinterutrustning</a></li>
          <li class="only-vinter"><a href="{r}sasongshyra/">Säsongshyra</a></li>
          <li class="only-vinter"><a href="{r}fria-resdagar/">Fria resdagar</a></li>
          <li class="only-sommar"><a href="{ORIG}/paddling/hyra/">Hyr kajak, kanot och SUP</a></li>
          <li class="only-sommar"><a href="{ORIG}/mtb/hyra/">Hyr mountainbike</a></li>
          <li class="only-sommar"><a href="{ORIG}/sommarlager/">Sommarläger</a></li>
          <li><a href="{ORIG}/hyra/priser/">Hyrpriser</a></li>
          <li><a href="{r}butik/">Butik</a></li>
          <li class="only-vinter"><a href="{r}verkstad/">Skidverkstad</a></li>
        </ul>
      </div>
      <div>
        <h2>Aktivt Uteliv</h2>
        <ul>
          <li><a href="{r}om-oss/">Om oss</a></li>
          <li><a href="{r}kurser/">Kurser och träning</a></li>
          <li><a href="{r}foretag-grupper/">Företag och grupper</a></li>
          <li><a href="{ORIG}/jobba-hos-oss/">Jobba hos oss</a></li>
          <li><a href="{CO["ig"]}" rel="noopener">{I["ig"]} Instagram</a></li>
          <li><a href="{CO["fb"]}" rel="noopener">{I["fb"]} Facebook</a></li>
        </ul>
      </div>
      <div>
        <h2>Besök oss</h2>
        <ul>
          <li><a href="{r}besok-oss/">{CO["place"]}</a></li>
          <li class="muted">{CO["street"]}<br>{CO["zip"]} {CO["city"]}</li>
          <li><a href="https://www.google.com/maps/search/?api=1&amp;query=Dag+Hammarskj%C3%B6lds+v%C3%A4g+270+Uppsala" rel="noopener">Hitta hit</a></li>
          <li><a href="https://sunnerstabacken.se/" rel="noopener">Sunnerstabacken</a></li>
          <li><a href="https://sunnerstastugan.se/" rel="noopener">Fika och bastu</a></li>
        </ul>
      </div>
    </div>
    <div class="foot-bottom">
      <span>© 2026 Aktivt Uteliv Uppsala</span>
      <span><a href="{ORIG}/villkor/">Köpvillkor</a> · <a href="{ORIG}/integritet/">Integritet och cookies</a> · <a href="{ORIG}/miljoansvar/">Miljöansvar</a></span>
    </div>
  </div>
</footer>'''


def business_ld():
    return {
        "@context": "https://schema.org",
        "@type": "SportingGoodsStore",
        "name": CO["name"],
        "url": SITE + "/",
        "telephone": CO["tel"],
        "email": CO["email"],
        "image": SITE + "/assets/img/stugan-vinter-1672.webp",
        "address": {"@type": "PostalAddress", "streetAddress": CO["street"], "postalCode": CO["zip"].replace(" ", ""),
                    "addressLocality": CO["city"], "addressCountry": "SE"},
        "openingHoursSpecification": [
            {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Saturday", "Sunday"], "opens": "10:00", "closes": "16:00"},
        ],
        "sameAs": [CO["ig"], CO["fb"]],
    }


def page(path, title, desc, body, current="", ld=None, og_img="stugan-vinter-1672"):
    depth = path.count("/")
    r = "../" * depth
    lds = [business_ld()] + (ld or [])
    ld_html = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds)
    canon = f"{SITE}/{path}"
    html = f'''<!doctype html>
<html lang="sv">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:locale" content="sv_SE">
<meta property="og:site_name" content="Aktivt Uteliv Uppsala">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}/assets/img/{og_img}.webp">
<meta name="theme-color" content="#71002e">
<link rel="icon" href="{r}assets/img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{r}assets/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@75..100,400..900&amp;display=swap" rel="stylesheet">
<link id="gf-bricolage" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500..800&amp;display=swap" rel="stylesheet">
<script>{VARIANT_JS}</script>
<link rel="stylesheet" href="{r}assets/css/site.css">
{ld_html}
</head>
<body>
{header(r, current)}
<main id="main">
{body(r)}
</main>
{footer(r)}
<script src="{r}assets/js/site.js" defer></script>
</body>
</html>
'''
    out = ROOT / path / "index.html" if path else ROOT / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")
    PAGES.append(path)


PAGES = []

# Säsong: väljs i sidhuvudet (sparas i webbläsaren), annars efter månad. ?sasong=vinter|sommar tvingar.
# Testläge: ?palett=so|au|granskog|fjallnatt|tjara|mossa|glaciar och ?font=bigshoulders|fraunces|zilla|unbounded|instrumentserif
FONTS = {  # nyckel: (namn i lekpanelen, Google Fonts-familj)
    "bigshoulders": ("Big Shoulders + Barlow", "Big+Shoulders+Display:wght@600;700;800&family=Barlow:wght@400;500;600;700"),
    "fraunces": ("Fraunces", "Fraunces:opsz,wght@9..144,500..700"),
    "zilla": ("Zilla Slab", "Zilla+Slab:wght@500;600;700"),
    "unbounded": ("Unbounded", "Unbounded:wght@500..800"),
    "instrumentserif": ("Instrument Serif", "Instrument+Serif"),
    "oswald": ("Oswald", "Oswald:wght@500..700"),
    "bebas": ("Bebas Neue", "Bebas+Neue"),
    "dmserif": ("DM Serif Display + DM Sans", "DM+Serif+Display&family=DM+Sans:opsz,wght@9..40,400..700"),
    "syne": ("Syne", "Syne:wght@600..800"),
    "spacegrotesk": ("Space Grotesk", "Space+Grotesk:wght@500..700"),
    "youngserif": ("Young Serif + Inter Tight", "Young+Serif&family=Inter+Tight:wght@400..700"),
    "sora": ("Sora", "Sora:wght@500..800"),
    "chivo": ("Chivo", "Chivo:wght@500..900"),
    "anton": ("Anton", "Anton"),
    "familjen": ("Familjen Grotesk", "Familjen+Grotesk:wght@500..700"),
    "playfair": ("Playfair Display", "Playfair+Display:wght@600..800"),
    "cormorant": ("Cormorant Garamond", "Cormorant+Garamond:wght@500;600;700"),
    "bitter": ("Bitter", "Bitter:wght@600..800"),
    "josefin": ("Josefin Sans", "Josefin+Sans:wght@500..700"),
    "barlowcond": ("Barlow Condensed", "Barlow+Condensed:wght@500;600;700;800"),
    "rubik": ("Rubik", "Rubik:wght@500..800"),
    "manrope": ("Manrope", "Manrope:wght@500..800"),
    "epilogue": ("Epilogue", "Epilogue:wght@500..800"),
    "bricolage": ("Bricolage Grotesque (standard)", "Bricolage+Grotesque:opsz,wght@12..96,500..800"),
    "fjalla": ("Fjalla One", "Fjalla+One"),
    "alfaslab": ("Alfa Slab One", "Alfa+Slab+One"),
    "newsreader": ("Newsreader", "Newsreader:opsz,wght@6..72,500..700"),
    "outfit": ("Outfit", "Outfit:wght@500..800"),
}
PALETTES = {"": "Säsong (standard)", "so": "Scandinavian Outdoor", "au": "Aktivt Uteliv", "granskog": "Granskog",
            "fjallnatt": "Fjällnatt", "tjara": "Tjära", "mossa": "Mossa", "glaciar": "Glaciär"}
VARIANT_JS = ("(function(){try{var q=new URLSearchParams(location.search),d=document.documentElement,"
              "F=" + json.dumps({k: v[1] for k, v in FONTS.items()}) + ",S=sessionStorage,p=q.get('palett'),f=q.get('font'),s=q.get('sasong');"
              "window.AU_LEK={fonts:" + json.dumps({k: v[0] for k, v in FONTS.items()}, ensure_ascii=False) + ",palettes:" + json.dumps(PALETTES, ensure_ascii=False) + "};"
              "try{if(q.has('lek'))S.setItem('au-lek','1');if(p===null)p=S.getItem('au-palett');if(f===null)f=S.getItem('au-font');}catch(e){}"
              "if(s!=='vinter'&&s!=='sommar'){try{s=localStorage.getItem('au-sasong')}catch(e){}}"
              "if(s!=='vinter'&&s!=='sommar'){var m=new Date().getMonth();s=(m>=3&&m<=9)?'sommar':'vinter';}"
              "d.setAttribute('data-sasong',s);"
              "window.AU_palett=function(v){if(v)d.setAttribute('data-palett',v);else d.removeAttribute('data-palett');};"
              "window.AU_font=function(v){if(!v||!F[v]){d.removeAttribute('data-font');return;}"
              "if(!document.getElementById('gf-'+v)){var l=document.createElement('link');l.id='gf-'+v;l.rel='stylesheet';"
              "l.href='https://fonts.googleapis.com/css2?family='+F[v]+'&display=swap';document.head.appendChild(l);}d.setAttribute('data-font',v);};"
              "if(f===null)f='bricolage';if(p)AU_palett(p);if(f&&f!=='archivo')AU_font(f);"
              "if(q.get('palett')||q.get('font'))document.addEventListener('DOMContentLoaded',function(){"
              "document.querySelectorAll('a[href]').forEach(function(a){var h=a.getAttribute('href');"
              "if(h&&!/^(https?:|mailto:|tel:|#)/.test(h)){a.setAttribute('href',h.replace(/(#.*)?$/,'?'+q.toString()+'$1'));}});});"
              "}catch(e){}})();")

# ---------------------------------------------------------------- gemensamt
FAQ = [
    ("Betalar jag för resdagarna när jag hyr skidor?",
     "Nej. Principen fungerar för en skiddag, en skidhelg eller en hel skidvecka. Hämta efter 15.00 före de debiterade skiddagarna och lämna före 13.00 efteråt. Kontrollera alltid bokningens sammanställning före betalning."),
    ("Kan jag hyra i Uppsala och ta med utrustningen till fjällen eller Alperna?",
     "Ja. Utrustningen är till för hela din skidresa, inte bara för Sunnerstabacken. Du hämtar färdigpackat före avresan och lämnar tillbaka när du kommit hem."),
    ("Hur väljer jag mellan Rolig, Roligare och Roligast?",
     "Det är vår stege för hur utrustningen känns och vad den hjälper dig att få ut av åkningen. På varje kategori beskriver vi skillnaden, och du kan alltid få personlig hjälp med nivå, storlek och passform."),
    ("Måste jag boka tid i skidverkstaden?",
     "Nej. Det går bra att komma förbi på drop-in. Vi tittar på skidorna, hjälper dig bedöma vad som behövs och berättar ungefär när arbetet kan vara klart."),
    ("Skickar ni varor eller är butiken lokal?",
     "Vårt fokus är Uppsala. Du reserverar varan online och hämtar den hos oss i Sunnersta, där du också kan få hjälp med storlek, passform och val."),
    ("Kan jag hämta förbokad utrustning när ni har stängt?",
     "Ja, efter överenskommelse. Kontakta oss och boka senast en timme före stängning så att vi hinner se bokningen och förbereda utrustningen. Hämtningen gäller först när du har fått vår bekräftelse och kod."),
]

PRODUCTS = [
    ("supershape-e-rally-without-binding", "Supershape e-Rally + PRD 12 GW", "10 499 kr", "Alpinskidor"),
    ("worldcup-rebels-e-xsr-with-binding-pr-11-gw", "Worldcup Rebels e.XSR + PR 11 GW", "7 499 kr", "Alpinskidor"),
    ("kaliber-110-mv-gw", "Kaliber 110 MV GW", "5 499 kr", "Pjäxor"),
    ("cube3-80-w", "Cube3 80 W", "3 999 kr", "Pjäxor"),
    ("edge-90-hv", "Edge 90 HV", "3 799 kr", "Pjäxor"),
    ("transit", "Transit snowboard", "3 499 kr", "Snowboard"),
    ("cinema-pro-black", "Cinema Pro hjälm, svart", "2 499 kr", "Hjälm"),
    ("faero-white", "Faero hjälm, vit", "1 399 kr", "Hjälm"),
]


def product_card(r, slug, name, price, kind):
    return f'''<a class="card" href="{ORIG}/alpint/butik/">
  <div class="card__img"><img src="{r}assets/img/{slug}-480.webp" width="480" height="480" alt="HEAD {escape(name)}" loading="lazy" decoding="async"></div>
  <div class="card__meta"><span class="card__brand">HEAD</span><span class="card__price">{price}</span><span class="card__name">{escape(name)}</span></div>
</a>'''


def faq_block(r, items, title="Bra att veta före besöket.", aside="Vanliga frågor om hyra, butik, verkstad och kodskåp.", cls="", hid="faq-h"):
    qa = "".join(f'<details{" open" if i == 0 else ""}><summary>{escape(q)}</summary><div class="ans"><p>{escape(a)}</p></div></details>' for i, (q, a) in enumerate(items))
    return f'''<section class="faq {cls}" aria-labelledby="{hid}">
  <div class="wrap faq__grid">
    <div class="faq__aside"><h2 id="{hid}">{title}</h2><p>{aside}</p><a class="link" href="{r}besok-oss/#kontakt">Hittar du inte svaret? Kontakta oss</a></div>
    <div class="qa">{qa}</div>
  </div>
</section>'''


def faq_ld(items):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}


def crumbs(r, trail):
    items = f'<li><a href="{r}">Start</a></li>' + "".join(
        f'<li><a href="{r}{u}">{t}</a></li>' if u else f'<li aria-current="page">{t}</li>' for t, u in trail)
    return f'<nav class="crumbs wrap" aria-label="Brödsmulor"><ol>{items}</ol></nav>'


def page_head(r, h1, lead, ctas="", image=None, kick="Aktivt Uteliv · Sunnersta"):
    im = ""
    if image:
        name, widths, alt, w, h = image
        im = f'<div class="page-head__img">{img(r, name, widths, alt, "(min-width: 960px) 50vw, 100vw", w, h, eager=True)}</div>'
    return f'''<div class="wrap page-head">
  <div>{kicker(kick)}<h1>{h1}</h1><p class="lead">{lead}</p>{f'<div class="intro__cta">{ctas}</div>' if ctas else ""}</div>
  {im}
</div>'''


def split(h2, body, cls="band", id_=""):
    i = f' id="{id_}"' if id_ else ""
    return f'<section class="{cls}"{i}><div class="wrap split"><h2>{h2}</h2><div class="body">{body}</div></div></section>'


def rows(items):
    return '<ul class="rows">' + "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in items) + "</ul>"


def steps(items):
    return '<ol class="steps">' + "".join(f"<li><div><b>{a}</b>{b}</div></li>" for a, b in items) + "</ol>"


def cta_band(r, h2, p, btns):
    return f'<section class="cta-band on-dark"><div class="wrap"><div><h2>{h2}</h2><p>{p}</p></div><div class="btns">{btns}</div></div></section>'


FRIA = rows([
    ("En skiddag", "Hämta dag 1 · åk dag 2 · lämna dag 3."),
    ("En skidhelg", "Hämta torsdag · res fredag · åk lördag–söndag · lämna måndag."),
    ("En skidvecka", "Resdagar före och efter 7 dagar på snö."),
])
KODSKAP = "Kontakta oss och boka senast en timme före stängning. Utrustningen måste hinna förberedas. Hämtning via kodskåp gäller först efter vår personliga bekräftelse och kod. Kontrollera öppettiderna för din hämtningsdag."


# ---------------------------------------------------------------- startsidan
FAQ_SOMMAR = [
    ("Vad ingår när jag hyr kajak, kanot eller SUP?",
     "Paddel, flytväst och en introduktion ingår. Vi hjälper dig att komma i gång och att välja en farkost som passar sällskapet, erfarenheten och den tur du vill göra."),
    ("Ingår hjälm när jag hyr mountainbike?",
     "Ja. Mountainbike och hjälm ingår i hyran. Vid utlämningen går vi igenom cykelns viktigaste funktioner och kontrollerar inställningen."),
    ("Vart kan jag paddla från Sunnersta?",
     "För en kort tur kan du hålla dig nära bryggan och Sunnerstabadet. Med mer tid och rätt förhållanden finns Skarholmen, Vårdsätra och fler mål på Ekoln. Kontrollera alltid vind och väder för hela turen, även återvägen."),
    ("Vilka åldrar passar sommarlägren för?",
     "Friluftslägret är för barn 6–12 år och MTB-lägret för barn 9–12 år. Kontakta oss före bokning om barnet ligger precis utanför åldern eller om du är osäker på vilket läger som passar."),
    ("Måste barnet kunna simma för att gå på läger?",
     "Båda lägren kan innehålla aktiviteter vid eller på vatten. Om barnet inte kan simma 200 meter utan hjälp ska det anges i bokningen och stämmas av med oss i förväg. Vi tillhandahåller flytväst vid paddling."),
    ("Kan jag hämta förbokad utrustning när ni har stängt?",
     "Ja, efter överenskommelse. Kontakta oss och boka senast en timme före stängning så att vi hinner förbereda utrustningen. Hämtningen gäller först när du har fått vår bekräftelse och kod."),
]

RENT_SOMMAR = [
    ("p-kajak", "Paddling", "Kajak, 1 person", "300 kr", "paddling/hyra/"),
    ("p-kanot", "Paddling", "Kanadensare", "375 kr", "paddling/hyra/"),
    ("p-sup", "Paddling", "SUP", "300 kr", "paddling/hyra/"),
    ("p-bigsup", "Paddling", "Big SUP för grupper", "700 kr", "paddling/hyra/"),
    ("p-mtb-full", "MTB", "Heldämpad mountainbike", "500 kr", "mtb/hyra/"),
    ("p-mtb-hardtail", "MTB", "Hardtail", "375 kr", "mtb/hyra/"),
    ("p-mtb-junior", "MTB", "Juniorcykel, 3 timmar", "250 kr", "mtb/hyra/"),
    ("p-cykelhjalm", "MTB", "Cykelhjälm", "80 kr", "mtb/hyra/"),
]


def rent_card(r, slug, kind, name, price, path):
    pre = "" if "3 timmar" in name else "<small>från</small>"
    return f'''<a class="card" href="{ORIG}/{path}">
  <div class="card__img card__img--white"><img src="{r}assets/img/{slug}-480.webp" width="480" height="480" alt="{escape(name)}" loading="lazy" decoding="async"></div>
  <div class="card__meta"><span class="card__brand">{kind}</span><span class="card__price">{pre}{price}</span><span class="card__name">{escape(name)}</span></div>
</a>'''


def cat_grid(r, cats):
    return "".join(
        f'<a class="cat reveal" href="{u}">{img(r, n, w, a, "(min-width: 900px) 25vw, 50vw", 800, 1000)}<span>{t}</span></a>'
        for n, w, t, u, a in cats)


def mosaic(r, tiles):
    return "".join(f'<a class="tile tile--{k} reveal" href="{u}">{img(r, n, w, a, s, 1200, 800)}<span>{t}</span></a>' for k, n, w, a, t, u, s in tiles)


def rail(r, cards, label):
    return f'''<div class="rail-wrap">
      <button class="rail-btn rail-btn--prev" type="button" aria-label="Föregående">{I["prev"]}</button>
      <div class="rail" tabindex="0" aria-label="{label}">{cards}</div>
      <button class="rail-btn rail-btn--next" type="button" aria-label="Fler">{I["next"]}</button>
    </div>'''


def home(r):
    W, S = "only-vinter", "only-sommar"
    big, small = "(min-width: 900px) 50vw, 100vw", "(min-width: 900px) 25vw, 50vw"
    cats_v = cat_grid(r, [
        ("kat-skidor", [480, 800], "Skidor", f"{r}alpint/", "Skidåkare som sprutar puder i en brant bland björkar"),
        ("kat-langd", [480, 800], "Längd", f"{r}langd/", "Två längdskidåkare i ett preparerat spår"),
        ("kat-hjalmar", [480, 800], "Hjälmar", f"{r}butik/", "Skidhjälmar och skidor uppställda i snön"),
        ("kat-pjaxor", [480, 512], "Pjäxor", f"{r}butik/", "Närbild av en alpinpjäxa och bindning i snön")])
    cats_s = cat_grid(r, [
        ("kat-kajak", [480], "Kajak", f"{ORIG}/paddling/hyra/", "Kajakpaddlare i rad mot en ljus horisont"),
        ("kat-sup", [480, 512], "Kanot &amp; SUP", f"{ORIG}/paddling/hyra/", "Vy från en kajak över en stilla sjö"),
        ("kat-mtb", [480, 640], "MTB", f"{ORIG}/mtb/hyra/", "Mountainbikecyklister på en skogsstig"),
        ("kat-lager", [480, 640], "Läger", f"{ORIG}/sommarlager/", "Marshmallows som grillas över en lägereld")])
    cards_v = "".join(product_card(r, *p) for p in PRODUCTS)
    cards_s = "".join(rent_card(r, *p) for p in RENT_SOMMAR)
    events = [
        ("05", "dec", "Lördag i Sunnersta", "Melodikrysset", "Sunnerstastugan · 09:30", "https://www.tickettailor.com/events/aktivtuteliv/2329948"),
        ("12", "dec", "Lördag i Sunnersta", "Melodikrysset", "Sunnerstastugan · 09:30", "https://upplevelse.aktivtuteliv.se/events/aktivtuteliv/"),
        ("02", "jan", "Skidskola", "Skidskola för barn 6–12 år", "Sunnerstabacken · 10:15", "https://www.tickettailor.com/events/aktivtuteliv/852867"),
    ]
    ev = "".join(f'''<a class="event" href="{u}" rel="noopener">
  <span class="event__date"><b>{d}</b><span>{m}</span></span>
  <span><span class="event__kicker">{k}</span><br><span class="event__title">{t}</span><br><span class="event__place">{p}</span></span>
  <span class="event__go">Boka plats</span></a>''' for d, m, k, t, p, u in events)
    mos_v = mosaic(r, [
        ("a", "stugan-detalj", [640, 1200], "Snö på en tallgren med Sunnerstastugan i bakgrunden", "En hel dag i Sunnersta: backe, spår, fika och bastu", f"{r}besok-oss/", big),
        ("b", "langd-motion", [640, 1200], "Längdskidåkare i ett vinterlandskap", "Hyr längdskidor för klassiskt och skate", f"{r}langd/", small),
        ("c", "turfjall", [640, 1200], "Två skidåkare på tur uppför en solig fjällsluttning", "Turskidor, stighudar och fjällpulka", f"{ORIG}/tur-fjall/hyra/", small),
        ("d", "konferens", [640, 1200], "Tältkåta med sittplatser, projektor och blädderblock", "Vinteraktiviteter för företag och grupper", f"{r}foretag-grupper/", small),
        ("e", "lopning", [480, 800], "En grupp löpare på en skogsstig", "Träna kondition och fys med oss i Sunnersta", f"{r}kurser/", small),
        ("f", "sunnerstagropen", [640, 1200], "Morgondimma och solljus över Sunnerstagropen", "Äventyrsskogen öppnar 2027 med höghöjdsbanor och zipline", "https://aventyrsskogen.se/", big),
    ])
    mos_s = mosaic(r, [
        ("a", "uteplats-tarp", [640, 1200], "Bord och bänkar under tarpen vid Sunnerstastugan", "En hel dag i Sunnersta: vatten, MTB-leder, fika, grill och bastu", f"{r}besok-oss/", big),
        ("b", "mtb-barn", [640, 960], "Barn med hjälm på en mountainbike i skogen", "MTB-läger för barn 9–12 år", f"{ORIG}/sommarlager/mtb-lager/", small),
        ("c", "mtb-dack", [480, 800], "Närbild av mountainbikedäck på en stig", "MTB-tips och leder runt Sunnersta", f"{ORIG}/mtb-tips-uppsala/", small),
        ("d", "konferens", [640, 1200], "Tältkåta med sittplatser, projektor och blädderblock", "Möte, mat och aktivitet för grupper", f"{r}foretag-grupper/", small),
        ("e", "lopning", [480, 800], "En grupp löpare på en skogsstig", "Träna kondition och fys med oss i Sunnersta", f"{r}kurser/", small),
        ("f", "sunnerstagropen", [640, 1200], "Morgondimma och solljus över Sunnerstagropen", "Äventyrsskogen öppnar 2027 med höghöjdsbanor och zipline", "https://aventyrsskogen.se/", big),
    ])
    hours = "".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in HOURS)

    return f'''
<section class="hero">
  <h1 class="sr-only">Aktivt Uteliv Uppsala: hyra, butik och verkstad i Sunnersta</h1>
  {img(r, "stugan-vinter", [640, 1024, 1672], "Snötäckt Sunnerstastugan med människor framför stugan", "100vw", 1672, 941, eager=True, cls=W)}
  {img(r, "kajak", [640, 1024, 1600], "Kajakpaddlare på vattnet vid Sunnersta", "100vw", 1600, 1065, cls=S)}
  <div class="wrap hero__inner {W}">
    <p class="hero__title">Vinter i Sunnersta.</p>
    <a class="btn btn--cream" href="{r}hyra/">Hyr vinterutrustning</a>
  </div>
  <div class="wrap hero__inner {S}">
    <p class="hero__title">Sommar i Sunnersta.</p>
    <a class="btn btn--cream" href="{ORIG}/paddling/hyra/">Hyr kajak, kanot och SUP</a>
  </div>
</section>

<section class="cats" aria-labelledby="cats-h">
  <div class="wrap">
    <div class="sec-head"><h2 id="cats-h"><span class="{W}">Hyr och handla</span><span class="{S}">Hyr och upplev</span></h2></div>
    <div class="cat-grid {W}">{cats_v}</div>
    <div class="cat-grid {S}">{cats_s}</div>
  </div>
</section>

<section class="products {W}" aria-labelledby="prod-h">
  <div class="wrap">
    <div class="sec-head"><h2 id="prod-h">Utvalt i alpinbutiken</h2><a class="link" href="{r}butik/">Se hela butiken</a></div>
    {rail(r, cards_v, "Produkter")}
  </div>
</section>
<section class="products {S}" aria-labelledby="prod-hs">
  <div class="wrap">
    <div class="sec-head"><h2 id="prod-hs">Hyr för sommaren</h2><a class="link" href="{ORIG}/hyra/priser/">Alla hyrpriser</a></div>
    {rail(r, cards_s, "Hyrutrustning")}
  </div>
</section>

<section class="promo {W}" aria-label="Säsongshyra och skidverkstad">
  <div class="wrap promo__grid">
    <div class="promo-tile promo-tile--img">
      {img(r, "alpint-sol", [640, 1080], "Skidåkare på en solbelyst snösluttning", "(min-width: 900px) 60vw, 100vw", 1080, 720)}
      <div class="promo-tile__inner"><h2>Säsongshyra</h2><p>Hela vintern till den 30 april. Växer barnet ur skidorna eller pjäxorna byter vi storlek gratis.</p><a class="btn btn--cream" href="{r}sasongshyra/">Se paket och villkor</a></div>
    </div>
    <div class="promo-tile promo-tile--blue on-dark">
      <div class="promo-tile__inner"><div><h2>Skidverkstad</h2><p style="margin-top:14px">Lämna in på drop-in under öppettid. Ingen förbokning behövs.</p></div>
        <ul class="panel-links"><li><a href="{r}verkstad/#alpint">Alpint och snowboard</a></li><li><a href="{r}verkstad/#langd">Längdservice</a></li><li><a href="{r}verkstad/#skridskor">Skridskoslipning</a></li></ul></div>
    </div>
  </div>
</section>
<section class="promo {S}" aria-label="Sommarläger och guidade turer">
  <div class="wrap promo__grid">
    <div class="promo-tile promo-tile--img">
      {img(r, "lager", [640, 1200], "Barn och ledare springer på en gräsäng nedanför en backe", "(min-width: 900px) 60vw, 100vw", 1200, 900)}
      <div class="promo-tile__inner"><h2>Sommarläger</h2><p>Friluftsläger för 6–12 år och MTB-läger för 9–12 år i Sunnerstagropen. Mindre grupper, lunch och mellanmål ingår.</p><a class="btn btn--cream" href="{ORIG}/sommarlager/">Välj sommarläger</a></div>
    </div>
    <div class="promo-tile promo-tile--blue on-dark">
      <div class="promo-tile__inner"><div><h2>Guidade turer</h2><p style="margin-top:14px">Utrustning, guide och fika ingår på bäversafarin och skymningspaddlingen.</p></div>
        <ul class="panel-links"><li><a href="{ORIG}/paddling/upplevelser/baversafari/">Bäversafari på SUP</a></li><li><a href="{ORIG}/paddling/upplevelser/">Skymningspaddling på Ekoln</a></li><li><a href="{ORIG}/mtb/onsdagscykling/">Onsdagscykling MTB</a></li></ul></div>
    </div>
  </div>
</section>

<section class="events" aria-labelledby="ev-h">
  <div class="wrap">
    <div class="sec-head"><h2 id="ev-h">På gång i Sunnersta</h2><a class="link" href="https://upplevelse.aktivtuteliv.se/events/aktivtuteliv/" rel="noopener">Hela kalendern</a></div>
    <div class="event-list">{ev}</div>
    <p class="note">Svensk lokal tid. Välj en aktivitet för lediga platser och bokningsvillkor.</p>
  </div>
</section>

<section class="mosaic" aria-labelledby="mos-h">
  <div class="wrap">
    <div class="sec-head"><h2 id="mos-h">Mer att göra i Sunnersta</h2></div>
    <div class="mosaic__grid {W}">{mos_v}</div>
    <div class="mosaic__grid {S}">{mos_s}</div>
  </div>
</section>

{faq_block(r, FAQ, cls=W)}
{faq_block(r, FAQ_SOMMAR, title="Bra att veta inför sommaren.", aside="Vanliga frågor om paddling, MTB och sommarläger.", cls=S, hid="faq-hs")}
'''


# ---------------------------------------------------------------- undersidor
def hyra(r):
    grid = f'''<div class="links-grid four">
  <a href="{r}alpint/">{img(r, "alpint-puder", [640, 960], "Skidåkare i lössnö på en bergssluttning", "(min-width: 1024px) 25vw, (min-width: 640px) 50vw, 100vw", 960, 640)}<span>Alpint</span></a>
  <a href="{r}langd/">{img(r, "langd-klassisk", [640, 1200], "Närbild av längdskidåkning i ett snötäckt skidspår", "(min-width: 1024px) 25vw, (min-width: 640px) 50vw, 100vw", 1200, 794)}<span>Längd</span></a>
  <a href="{r}skridskor/">{img(r, "stugan-detalj", [640, 1200], "Snö på en tallgren med Sunnerstastugan i bakgrunden", "(min-width: 1024px) 25vw, (min-width: 640px) 50vw, 100vw", 1200, 801)}<span>Skridskor</span></a>
  <a href="{ORIG}/tur-fjall/hyra/">{img(r, "skidtur", [640, 1080], "Tre skidåkare på tur uppför en snöig fjällsluttning", "(min-width: 1024px) 25vw, (min-width: 640px) 50vw, 100vw", 1080, 719)}<span>Tur &amp; fjäll</span></a>
</div>'''
    return (crumbs(r, [("Hyra", None)]) +
            page_head(r, "Hyr vinterutrustning i Uppsala",
                      "Hyr alpint, längdskidor, långfärdsskridskor eller utrustning för tur och fjäll. Välj aktivitet och datum för aktuellt pris och tillgänglighet.",
                      f'<a class="btn btn--blue" href="{ORIG}/hyra/">Välj datum och boka</a><a class="btn btn--line" href="{ORIG}/hyra/priser/">Se hyrpriser</a>',
                      ("skidutrustning", [640, 1200], "Skidor och hjälmar uppställda i snön", 1200, 799)) +
            f'<section class="band"><div class="wrap"><div class="sec-head"><h2>Välj aktivitet</h2></div>{grid}</div></section>' +
            split("Så fungerar hyran", steps([
                ("Välj aktivitet", "Börja med användningen, inte med en lång lista av enskilda produkter."),
                ("Välj datum", "Bokningssystemet visar rätt pris och vad som finns ledigt för perioden."),
                ("Lämna rätt uppgifter", "Längd, vikt, skostorlek, nivå och resmål gör förberedelsen säkrare."),
                ("Hämta i Sunnersta", "Prova passformen och säg till direkt om något behöver justeras."),
            ]), "band band--loose") +
            split("Hämta i Sunnersta och använd där du vill",
                  "<p>Boka utrustningen före resan eller vinterdagen och hämta den i Sunnersta. Vi förbereder rätt kategori och kontrollerar storlek och inställningar utifrån uppgifterna i bokningen.</p>"
                  "<p>Välj först alpint, längd, långfärd eller tur och fjäll. På nästa sida kan du jämföra paket och enskilda delar. Slutligt pris och tillgänglighet visas för den period du väljer.</p>"
                  f'<p class="notice"><strong>Hämtning utanför öppettid?</strong> {KODSKAP}</p>') +
            cta_band(r, "Fria resdagar", "Hämta efter 15.00 och lämna före 13.00. Du betalar för skiddagarna, inte för tiden det tar att hämta, resa och lämna.",
                     f'<a class="btn btn--cream" href="{r}fria-resdagar/">Så räknas dagarna</a>'))


def alpint(r):
    return (crumbs(r, [("Alpint", None)]) +
            page_head(r, "Alpint i Uppsala",
                      "Hyr alpina skidor, få hjälp i alpinbutiken, lämna in skidorna på service eller hitta en kurs. Allt samlat i Sunnersta.",
                      f'<a class="btn btn--blue" href="{ORIG}/alpint/hyra/">Hyr alpint</a><a class="btn btn--line" href="{r}butik/">Alpinbutiken</a>',
                      ("alpint-puder", [640, 960], "Skidåkare i lössnö på en bergssluttning", 960, 640)) +
            split("Fyra vägar inom alpint", rows([
                ("Hyra", f'Kompletta paket, skidor, pjäxor, snowboard och tillbehör för resan eller enstaka dagar. <a class="link" href="{ORIG}/alpint/hyra/">Boka</a>'),
                ("Butik", f'Alpinskidor, pjäxor, hjälmar, skydd och utvalda snowboardprodukter med lokal hjälp. <a class="link" href="{r}butik/">Till butiken</a>'),
                ("Verkstad", f'Vallning, kantslipning, belagslagning, montering och service efter bedömning. <a class="link" href="{r}verkstad/#alpint">Prislista</a>'),
                ("Skidskola", f'Aktuella kurser och privatlektioner visas när bokningsbara tider finns. <a class="link" href="{ORIG}/alpint/kurser/">Skidskola</a>'),
            ]), "band band--loose") +
            split("Rätt hjälp före nästa skiddag",
                  "<p>Vi hjälper både barn och vuxna att välja efter nivå, passform och hur utrustningen ska användas. Om du är osäker är det oftast enklast att beskriva åkningen än att välja en viss modell på egen hand.</p>"
                  "<p><strong>Rolig, Roligare och Roligast</strong> är vår stege för hur utrustningen känns och vad den hjälper dig att få ut av åkningen.</p>") +
            split("Fria resdagar", f"<p>Hämta efter 15.00 och lämna före 13.00. Välj den faktiska hyrperioden och kontrollera vilka dagar som debiteras i bokningen.</p>{FRIA}"
                  f'<p><a class="link" href="{r}fria-resdagar/">Se fler exempel</a></p>', "band band--soft") +
            cta_band(r, "Säsongshyra", "Hyr skidor eller snowboard hela vintern till den 30 april. Fria storleksbyten för växande barn.",
                     f'<a class="btn btn--cream" href="{r}sasongshyra/">Läs mer</a>'))


def langd(r):
    return (crumbs(r, [("Längd", None)]) +
            page_head(r, "Hyr längdskidor i Uppsala",
                      "Välj ett komplett paket för klassiskt eller skate. Skidor, pjäxor och stavar går också att hyra var för sig.",
                      f'<a class="btn btn--blue" href="{ORIG}/langd/hyra/">Välj datum och boka</a><a class="btn btn--line" href="{r}verkstad/#langd">Längdservice</a>',
                      ("langd-klassisk", [640, 1200], "Närbild av längdskidåkning i ett snötäckt skidspår", 1200, 794)) +
            split("Välj kategori", rows([
                ("Komplett längdpaket", "Skidor, pjäxor och stavar i samma bokning."),
                ("Klassiskt", "För preparerade klassiska spår och varierad motionsåkning."),
                ("Skate", "Skidor, pjäxor och längre stavar för skate på preparerat underlag."),
                ("Barn och familj", "Ett enklare flöde för flera åkare och rätt längder till barn."),
            ]), "band band--loose") +
            split("Utrustning som passar åkstil och åkare",
                  "<p>Välj klassiskt när du vill åka i traditionella spår och skate när du vill åka med friare skär på en bredare preparerad bädd. Utrustningen skiljer sig mellan teknikerna.</p>"
                  "<p>Ange längd, vikt, skostorlek, erfarenhet och planerad användning. Vi kontrollerar skidans spann, pjäxans passform och stavlängden när bokningen förbereds.</p>") +
            split("Fria resdagar", f"<p>Hämta efter 15.00 och lämna före 13.00.</p>{FRIA}", "band band--soft") +
            split("Hämtning utanför öppettid", f"<p>{KODSKAP}</p>"))


def skridskor(r):
    return (crumbs(r, [("Skridskor", None)]) +
            page_head(r, "Hyr långfärdsskridskor i Uppsala",
                      "Hyr långfärdspaket, lösa skenor, hockeyskridskor eller säkerhetsutrustning. Välj datum för pris och tillgänglighet och hämta i Sunnersta.",
                      f'<a class="btn btn--blue" href="{ORIG}/skridskor/hyra/">Välj datum och boka</a><a class="btn btn--line" href="{r}verkstad/#skridskor">Skridskoslipning</a>') +
            split("Välj kategori", rows([
                ("Långfärdspaket", "Skenor och pjäxor, med möjlighet att lägga till säkerhetsutrustning."),
                ("Lösa skenor", "För dig som har kompatibla pjäxor och känner till bindningssystemet."),
                ("Hockeyskridskor", "För isbana och annan åkning där vanliga skridskor är rätt val."),
                ("Säkerhetspaket", "Utrustning för naturis som ett komplement till kunskap och sällskap."),
            ]), "band band--loose") +
            split("Välj efter underlaget du ska åka på",
                  "<p>Långfärdsskridskor är gjorda för längre turer och används ofta med längdliknande pjäxor. Hockeyskridskor och andra vanliga skridskor passar bättre för isbana och kortare familjeåkning.</p>"
                  "<p class=\"notice\">För naturis räcker det inte att hyra skridskor. Du behöver kunskap för att bedöma is, sällskap och komplett säkerhetsutrustning som du kan använda.</p>") +
            split("Hämtning utanför öppettid", f"<p>{KODSKAP}</p>", "band band--soft"))


def butik(r):
    cards = "".join(product_card(r, *p) for p in PRODUCTS)
    return (crumbs(r, [("Butik", None)]) +
            page_head(r, "Butik för skidor och friluftsliv i Uppsala",
                      "Handla alpint, längd, långfärd, skidvård och utvalda friluftsprodukter. Se lager online och få personlig hjälp i Sunnersta.",
                      f'<a class="btn btn--blue" href="{ORIG}/butik/">Se lager och beställ</a>') +
            f'''<section class="band"><div class="wrap"><div class="sec-head"><h2>Ur alpinbutiken</h2><a class="link" href="{ORIG}/alpint/butik/">Alla produkter</a></div>
<div class="prod-grid">{cards}</div><p class="note">Priser enligt webbutiken. Beställ online och hämta i Sunnerstastugan.</p></div></section>''' +
            split("Välj avdelning", rows([
                ("Alpinbutik", f'Skidor, pjäxor, hjälmar, skydd, begagnat och utvalda snowboardprodukter. <a class="link" href="{ORIG}/alpint/butik/">Öppna</a>'),
                ("Längd", f'Pjäxor, stavar, skidvård och utvalda längdprodukter. <a class="link" href="{ORIG}/langd/butik/">Öppna</a>'),
                ("Långfärd", f'Skridskor, pjäxor och säkerhetsutrustning. <a class="link" href="{ORIG}/skridskor/butik/">Öppna</a>'),
                ("Tur och friluftsliv", f'Stighudar, kök, pannlampor och andra utvalda produkter. <a class="link" href="{ORIG}/butik/friluftsliv/">Öppna</a>'),
                ("Vallor och skidvård", f'Vallor och tillbehör för att sköta skidorna själv. <a class="link" href="{ORIG}/butik/vallor-skidvard/">Öppna</a>'),
            ]), "band band--loose") +
            split("Handla efter behov", rows([
                ("Alpinskidor", "Välj efter nivå, underlag, svängtyp och vad du vill få ut av åkningen."),
                ("Pjäxor", "Passform och stöd behöver provas med rätt strumpa och i lugn och ro."),
                ("Hjälm och skydd", "Prova passformen och kontrollera kompatibilitet med övrig utrustning."),
                ("Begagnat och demo", "För varje vara ser du skick, storlek, genomförd kontroll och aktuella villkor."),
            ])) +
            split("En lokal skidbutik för val som behöver bli rätt",
                  "<p>Butiken har alpint som tydligaste inriktning och kompletteras med utvalda produkter för längd, långfärd, tur och friluftsliv.</p>"
                  "<p>Berätta hur du åker, vad du använder i dag och vad du vill förändra. Då blir samtalet mer träffsäkert än om det börjar med den dyraste modellen eller en lång lista tekniska egenskaper.</p>",
                  "band band--soft"))


def price_table(caption, rows_):
    body = "".join(f'<tr><th scope="row">{a}<small>{b}</small></th><td class="p">{c}<small>{d}</small></td><td class="t">{e}</td></tr>' for a, b, c, d, e in rows_)
    return f'<table class="price"><caption class="sr-only">{caption}</caption><thead><tr><th scope="col">Tjänst och innehåll</th><th scope="col">Pris</th><th scope="col">Ungefärlig klartid</th></tr></thead><tbody>{body}</tbody></table>'


def verkstad(r):
    alp = [
        ("Maskinvallning", "Glidvallning och polering.", "149 kr", "per skidpar", "Inom 24 timmar"),
        ("Sidokantslipning", "Slipning av skidans stålkanter.", "299 kr", "per skidpar", "1–2 dagar"),
        ("Handvallning, alpint", "Glidvallning med vallajärn och polering.", "399 kr", "per skidpar", "2–3 dagar"),
        ("Handvallning, snowboard", "Glidvallning med vallajärn och polering.", "499 kr", "per snowboard", "2–3 dagar"),
        ("Belagsreparation", "Lagning av skador i belaget. Omfattningen bedöms vid inlämning.", "Från 249 kr", "per skida", "2–3 dagar"),
        ("Snowboardservice", "Planslipning av belag, kantservice och vallning.", "649 kr", "per snowboard", "2–3 dagar"),
        ("Stansning av belag", "Större belagslagning där vanlig ifyllnad inte räcker.", "Från 799 kr", "per skada", "2–3 dagar"),
        ("Premiumplusservice", "Omfattande renovering. Slutligt pris bekräftas efter skadebedömning.", "Från 1 299 kr", "per skidpar", "2–3 dagar"),
        ("Montering av vanlig alpinbindning", "Montering efter kontroll av bindning, pjäxa och skida.", "599 kr", "per skidpar", "Efter bedömning"),
        ("Ommontering av vanlig alpinbindning", "Efter kontroll av tidigare hål, bindning, pjäxa och skida.", "699 kr", "per skidpar", "Efter bedömning"),
        ("Montering av tech- eller hybridbindning", "Efter kontroll av kompatibilitet och arbetsomfattning.", "Från 899 kr", "per skidpar", "Efter bedömning"),
    ]
    lng = [
        ("Glidvallning Bas", "Enklare glidvallning med sickling och borstning.", "249 kr", "per skidpar", "1–2 dagar"),
        ("Rengöring", "Borttagning av fästvalla eller tejp.", "199 kr", "per skidpar", "1–2 dagar"),
        ("Fästvallning med tejp", "Fäste med vallatejp.", "199 kr", "per skidpar", "1–2 dagar"),
        ("Fästvallning med burk eller klister", "Fästvalla anpassad till aktuellt före.", "249 kr", "per skidpar", "1–2 dagar"),
        ("Mättning och grundpreparering", "Belaget mättas med grundvalla.", "399 kr", "per skidpar", "2–3 dagar"),
        ("Stenslipning och strukturslipning", "Bearbetning av belagets glidyta och struktur.", "449 kr", "per skidpar", "2–3 dagar"),
        ("Glidvallning Motion", "Mättning, glidvalla för motionsåkning och rillning efter före.", "549 kr", "per skidpar", "2–3 dagar"),
        ("Glidvallning Race", "Mättning, glidvalla för tävling och rillning efter före.", "649 kr", "per skidpar", "Efter bedömning"),
        ("Standardservice längd", "Stenslipning och struktur, mättning och glidvalla av grundkvalitet.", "749 kr", "per skidpar", "2–3 dagar"),
        ("Motionsservice", "Stenslipning och struktur, mättning och glidvalla för motionsåkning.", "849 kr", "per skidpar", "2–3 dagar"),
        ("Tävlingsservice", "Stenslipning och struktur, mättning och glidvalla för tävling.", "949 kr", "per skidpar", "2–3 dagar"),
        ("Byte av skin", "Arbetskostnad för byte av fästskin. Material tillkommer.", "299 kr", "per skidpar + material", "Efter bedömning"),
        ("Spannmätning", "Kontroll av skidans spann i förhållande till åkaren.", "149 kr", "per skidpar", "Efter bedömning"),
        ("Trugbyte", "Arbetskostnad för byte av truga. Material tillkommer.", "149 kr", "per stav + material", "Efter bedömning"),
    ]
    skr = [
        ("Slipning av hockeyskridskor", "Ordinarie skålslipning med bibehållen kurvprofil.", "149 kr", "per par", "Efter bedömning"),
        ("Slipning av nya hockeyskridskor", "Första slipning. Ändring av kurvprofil prissätts separat.", "199 kr", "per par", "Efter bedömning"),
        ("Slipning av långfärdsskridskor", "Ordinarie planslipning med bibehållen profil.", "249 kr", "per par", "Efter bedömning"),
    ]
    return (crumbs(r, [("Verkstad", None)]) +
            page_head(r, "Skidverkstad och skridskoslipning i Uppsala",
                      "Skidservice och skridskoslipning i Sunnerstastugan. Kom förbi under öppettid, ingen förbokning behövs.",
                      f'<a class="btn btn--blue" href="#alpint">Se prislistan</a><a class="btn btn--line" href="{r}besok-oss/">Öppettider</a>') +
            split("Lämna in på drop-in",
                  "<p>Välkommen med din utrustning under våra öppettider. Vi tar emot, bedömer skicket och kommer överens om arbete, pris och när det ska vara klart.</p>"
                  "<p>Planera gärna efter klartiden i prislistan. Vi löser ofta jobbet snabbare, så berätta när du behöver utrustningen. Vid hög belastning kan ett extra snabbt arbete innebära ett expresstillägg. Det kommer vi alltid överens om innan arbetet börjar.</p>"
                  "<p>Sunnerstastugans café finns i samma lokaler. Vid ett mindre arbete som kan bli klart medan du väntar passar det fint med en kaffe och kaka.</p>",
                  "band band--loose") +
            split("Alpint och snowboard", "<p>Priser inklusive moms.</p>" + price_table("Priser för alpint och snowboard", alp), "band", "alpint") +
            split("Längdservice", "<p>För klassiskt, skate och skinskidor. Bas är vår enklare glidvallning; Motion och Race innehåller även mättning och rillning. Priser inklusive moms.</p>" + price_table("Priser för längdservice", lng), "band", "langd") +
            split("Skridskoslipning", "<p>Priserna gäller ordinarie slipning per par. Vi kontrollerar skenorna vid inlämning. Profiländring eller större skador bedöms separat.</p>" + price_table("Priser för skridskoslipning", skr), "band", "skridskor") +
            cta_band(r, "Skidhotell", "Lämna skidorna hos oss efter vintern och kombinera sommarförvaring med service. Kontakta oss om plats, inlämning och hämtning.",
                     f'<a class="btn btn--cream" href="{r}besok-oss/#kontakt">Kontakta oss</a>'))


def sasong(r):
    return (crumbs(r, [("Hyra", "hyra/"), ("Säsongshyra", None)]) +
            page_head(r, "Hyr skidor eller snowboard hela säsongen",
                      "Växer barnet ur skidorna eller pjäxorna? Vi byter storlek gratis. Du behåller utrustningen hemma till den 30 april.",
                      f'<a class="btn btn--blue" href="{r}besok-oss/">Öppettider och vägbeskrivning</a>',
                      ("alpint-barn", [640, 1200], "Barn med hjälm som åker alpina skidor", 1200, 799)) +
            split("Det här ingår", rows([
                ("Personlig utprovning", "Vi väljer storlek efter längd, vikt, erfarenhet och passform och ställer in utrustningen på plats."),
                ("Nyservat och kontrollerat", "Utrustningen kontrolleras och servas i vår egen verkstad innan du tar med den hem."),
                ("Fria storleksbyten", "Om skidorna eller pjäxorna blir för små under vintern byter vi storlek utan extra kostnad."),
            ]), "band band--loose") +
            split("Paket för hela säsongen",
                  "<p><strong>I skidpaketen:</strong> skidor, pjäxor och stavar.</p><p><strong>I snowboardpaketen:</strong> snowboard, bindningar och boots.</p>"
                  "<p>Har du redan delar av utrustningen? Hyr det du saknar till den 30 april. Priserna är inklusive moms och gäller per par för skidor, pjäxor och stavar. Hjälm och ryggskydd hyrs per styck.</p>"
                  f'<p><a class="link" href="{ORIG}/alpint/hyra/sasongshyra/">Se aktuella säsongspriser</a></p>') +
            split("Kom in så provar vi ut rätt",
                  "<p>Säsongshyra går inte att boka eller reservera online. Utrustningen hyrs ut i Sunnersta enligt först till kvarn, och alla som ska hyra behöver vara med vid utprovningen.</p>"
                  "<p>Åk när det passar under vintern och lämna tillbaka senast den 30 april. Vill du använda utrustningen längre kontaktar du oss om en förlängning.</p>",
                  "band band--soft"))


def fria(r):
    tl = lambda items: '<ol class="steps">' + "".join(f"<li><div><b>{a}</b>{b}</div></li>" for a, b in items) + "</ol>"
    return (crumbs(r, [("Hyra", "hyra/"), ("Fria resdagar", None)]) +
            page_head(r, "Så fungerar fria resdagar vid skidhyra",
                      "Du betalar för skiddagarna, inte för tiden som behövs för att hämta, resa och lämna. Hämta efter 15.00 och lämna före 13.00.",
                      f'<a class="btn btn--blue" href="{ORIG}/alpint/hyra/">Boka skidhyra</a>',
                      ("alpint-sol", [640, 1080], "Skidåkare på en solbelyst snösluttning", 1080, 720)) +
            split("Romme eller Kungsberget över dagen", tl([("Dag 1 · Hämta efter 15.00", "Fri hämtning."), ("Dag 2 · Res och åk skidor", "Betala för 1 skiddag."), ("Dag 3 · Lämna före 13.00", "Fri återlämning.")]), "band band--loose") +
            split("Två dagar på snö", tl([("Torsdag · Hämta efter 15.00", "Fri hämtning."), ("Fredag · Res till skidorten", "Fri resa."), ("Lördag–söndag · Åk skidor", "Betala för 2 skiddagar."), ("Måndag · Lämna före 13.00", "Fri återlämning.")])) +
            split("Sju dagar på snö", tl([("Dag 1 · Hämta efter 15.00", "Fri hämtning."), ("Dag 2 · Res till skidorten", "Fri resa."), ("Dag 3–9 · Åk skidor", "Betala för 7 skiddagar."), ("Dag 10–11 · Res hem och lämna före 13.00", "Fri resa och återlämning.")])) +
            split("Så bokar du rätt period", steps([
                ("Öppna utrustningen", "Välj det du vill hyra i vårt bokningssystem."),
                ("Välj faktiska tider", "Ange hämtningstid och återlämningstid."),
                ("Kontrollera sammanställningen", "Där visas vilka dagar som debiteras innan du betalar."),
            ]) + '<p style="margin-top:16px">Krånglar det online? Kom in i butiken så lägger vi upp hyran med rätt hämtning, skiddagar och återlämning.</p>', "band band--soft"))


def kurser(r):
    return (crumbs(r, [("Kurser", None)]) +
            page_head(r, "Kurser, träning och aktiviteter i Uppsala",
                      "Boka kurser, guidade aktiviteter och egna konditions- och fyspass med Aktivt Uteliv i Sunnersta.",
                      f'<a class="btn btn--blue" href="https://upplevelse.aktivtuteliv.se/events/aktivtuteliv/" rel="noopener">Se kalendern och boka</a><a class="btn btn--line" href="{ORIG}/alpint/kurser/">Skidskola</a>',
                      ("lopning", [480, 800], "En grupp löpare på en skogsstig", 800, 800)) +
            split("Träna med Aktivt Uteliv",
                  "<p>Kom ut, få upp pulsen och träna tillsammans med oss i Sunnersta. Våra egna konditions- och fyspass kombinerar löpning, intervaller och styrka med gemenskap och tid utomhus.</p>" +
                  rows([("Kondition", "Intervaller för att få upp pulsen."), ("Styrka och fys", "Med kroppen och utemiljön som redskap."), ("Tillsammans", "Du arbetar utifrån dina förutsättningar.")]),
                  "band band--loose") +
            split("Inför passet",
                  "<p>Ta med kläder efter väder, skor för underlaget och vatten. Aktuellt upplägg, tider, pris och eventuella deltagarkrav framgår vid bokningen.</p>"
                  "<p>Stanna gärna för en fika i Sunnerstastugan efteråt när caféet är öppet.</p>") +
            split("Kurser på snö", rows([
                ("Skidskola", f'Alpina kurser för barn och privatlektioner när bokningsbara tider finns. <a class="link" href="{ORIG}/alpint/kurser/">Skidskola</a>'),
                ("Längdkurser", f'Lär dig grunderna eller utveckla tekniken. <a class="link" href="{ORIG}/langd/kurser/">Längdkurser</a>'),
                ("Skridskokurser", f'Kurser i långfärdsåkning och säkerhet. <a class="link" href="{ORIG}/skridskor/kurser/">Skridskokurser</a>'),
            ]), "band band--soft"))


def foretag(r):
    return (crumbs(r, [("Företag och grupper", None)]) +
            page_head(r, "Vinteraktiviteter för företag och grupper",
                      "Planera en vinteraktivitet för företag, förening eller privat grupp i Sunnersta. Vi föreslår upplägg efter deltagare, mål, väder och säsong.",
                      f'<a class="btn btn--blue" href="{ORIG}/foretag-grupper/forfragan/">Be om ett förslag</a>',
                      ("konferens", [640, 1200], "Tältkåta med sittplatser, projektor och blädderblock", 1200, 900)) +
            split("Populära aktiviteter för grupper", rows([
                ("Gropens Mästare", "Lagutmaningar med samarbete, klurighet och tävlingsglädje."),
                ("Längdskidkurs för gruppen", "Lär er grunderna eller utveckla tekniken tillsammans med en instruktör."),
                ("Alpin skidkurs för gruppen", "En gemensam stund i backen med instruktion efter gruppens förutsättningar."),
                ("Springskytte", "Kombinera puls och precision i en gemensam utmaning."),
            ]) + "<p>Vi bekräftar upplägg, pris och tillgänglighet för ert datum. Skidaktiviteter anpassas efter snö- och väderläge.</p>", "band band--loose") +
            f'''<section class="band"><div class="wrap"><div class="sec-head"><h2>Mer för gruppen</h2></div><div class="links-grid">
  <a href="{ORIG}/foretag-grupper/konferens/">{img(r, "uteplats-tarp", [640, 1200], "Bord och bänkar under tarpen vid Sunnerstastugan", "(min-width: 640px) 50vw, 100vw", 1200, 900)}<span>Möte, mat och AW</span></a>
  <a href="{ORIG}/fester-evenemang/">{img(r, "fest", [640, 1200], "Gäster samlade vid långbord inne i Sunnerstastugan", "(min-width: 640px) 50vw, 100vw", 1200, 900)}<span>Fester och evenemang</span></a>
</div></div></section>''' +
            split("En vinterdag där gruppen gör något tillsammans",
                  "<p>Berätta datum, gruppstorlek, ambitionsnivå och syfte. Vi återkommer med ett genomförbart förslag och en reservplan när väder eller snöförhållanden kan påverka aktiviteten.</p>",
                  "band band--soft"))


def om(r):
    return (crumbs(r, [("Om oss", None)]) +
            page_head(r, "Om Aktivt Uteliv Uppsala",
                      "Från en testvinter med skiduthyrning till aktiviteter året runt i Sunnersta. Nästa steg är Äventyrsskogen 2027.",
                      "", ("stugan-sommar", [480, 768], "Gäster vid borden framför Sunnerstastugan på sommaren", 768, 768)) +
            split("Det började med en enkel idé",
                  "<p>Vi ville göra det lättare att komma ut. Rätt utrustning, personlig hjälp och möjlighet att prova utan att behöva köpa allt själv. Sedan dess har idén vuxit, men det är fortfarande samma nyfikenhet som driver oss.</p>",
                  "band band--loose") +
            split("Resan hittills", '''<ol class="timeline">
<li><span class="when">Brantingstorg</span><b>Tre månader för att pröva idén</b>I en tillfällig lokal testade vi vinteruthyrning under tre månader, kvällar tisdag till torsdag och helger 10–16. Efter den första vintern kände vi att idén höll.</li>
<li><span class="when">Bergsbrunnagatan</span><b>Mer än vinteruthyrning</b>Vinteruthyrningen fick sällskap av sommarutrustning, aktiviteter och evenemang. När innehållet växte började vi leta efter en plats med naturen direkt utanför dörren.</li>
<li><span class="when">13 december 2019</span><b>Lucia i Sunnerstastugan</b>Här fanns skogen, vattnet, stigarna och backarna nära varandra. Strax därefter kom pandemin och en oväntad start på den nya resan.</li>
<li><span class="when">I dag</span><b>En mötesplats året runt</b>Uthyrning, butik och verkstad möts med kurser, träningar, läger och evenemang. Sunnerstastugans café är en naturlig del av besöket.</li>
<li><span class="when">2027</span><b>Äventyrsskogen</b>Vår största satsning hittills, med höghöjdsbanor och zipline i Sunnersta. Samtidigt utvecklar vi mat- och restaurangutbudet.</li>
</ol>''') +
            cta_band(r, "Jobba hos oss", "Vi tar emot öppna ansökningar för tim- och säsongsarbete inom uthyrning, aktiviteter, café och Äventyrsskogen.",
                     f'<a class="btn btn--cream" href="{ORIG}/jobba-hos-oss/">Läs mer och ansök</a>'))


def besok(r):
    hours = "".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in HOURS)
    return (crumbs(r, [("Besök oss", None)]) +
            page_head(r, "Öppettider, kontakt och vägbeskrivning",
                      f"{CO['place']}, {CO['street']}, {CO['zip']} {CO['city']}. Butik, verkstad, skidbacke, längdspår, café och bastu nära varandra.",
                      f'<a class="btn btn--blue" href="https://www.google.com/maps/search/?api=1&amp;query=Dag+Hammarskj%C3%B6lds+v%C3%A4g+270+Uppsala" rel="noopener">Öppna i kartan</a><a class="btn btn--line" href="tel:{CO["tel"]}">Ring oss</a>',
                      ("stugan-vinter", [640, 1024, 1672], "Snötäckt Sunnerstastugan med människor framför stugan", 1672, 941)) +
            split("Ordinarie öppettider", f'<dl class="hours">{hours}</dl><p>Café, bastu och skidbacke har egna öppettider. Avvikande öppettider visas på <a class="link" href="{ORIG}/kontakt/">dagens status</a>.</p>', "band band--loose") +
            split("Längst ner på Dag Hammarskjölds väg",
                  "<p>Du hittar oss strax före Flottsundsbron, inne i Sunnerstaåsens friluftsområde. Följ skyltarna mot Sunnerstabacken och Sunnerstastugan. När du ser backen och stugan är du framme.</p>" +
                  rows([("Bil", "Gott om avgiftsfri parkering. På den stora parkeringen gäller normalt högst fyra timmar, den mindre tillåter upp till 48 timmar. Skyltningen på plats gäller alltid."),
                        ("Buss", "Busshållplatsen ligger nära Sunnerstastugan. Kontrollera aktuell linje, avgång och restid hos UL före resan."),
                        ("Cykel", "Cirka 30 minuter från centrum. Cykla söderut mot Sunnersta och fortsätt mot Flottsundsbron."),
                        ("Till fots", "Cirka 8,5 km från centrum. Räkna med ungefär 90 minuter från centrala Uppsala.")])) +
            split("Kodskåp utanför öppettid", f"<p>Förbokad och bekräftad utrustning kan hämtas eller lämnas via kodskåp utanför öppettid. {KODSKAP}</p>", "band band--soft") +
            f'''<section class="band band--loose" id="kontakt"><div class="wrap split">
  <div><h2>Vad funderar du på?</h2><div class="contact-big" style="margin-top:24px"><a href="tel:{CO["tel"]}">{CO["phone"]}</a><a href="mailto:{CO["email"]}">{CO["email"]}</a></div></div>
  <form class="form" action="mailto:{CO["email"]}" method="post" enctype="text/plain">
    <div class="row2">
      <label>Ämne<select name="Ämne" required><option value="">Välj ämne</option><option>Hyra</option><option>Kodskåp</option><option>Butik</option><option>Verkstad</option><option>Kurser och aktiviteter</option><option>Företag och grupper</option><option>Sommarläger</option><option>Jobb</option><option>Annat</option></select></label>
      <label>E-post<input type="email" name="E-post" autocomplete="email" required placeholder="namn@exempel.se"></label>
    </div>
    <label>Din fråga<textarea name="Fråga" required placeholder="Ange gärna bokningsnummer, datum eller vilken utrustning det gäller"></textarea></label>
    <label class="check"><input type="checkbox" required> Jag godkänner att uppgifterna används för att besvara min fråga. Läs vår&nbsp;<a class="link" href="{ORIG}/integritet/">integritetspolicy</a>.</label>
    <button class="btn btn--blue" type="submit">Skicka fråga</button>
  </form>
</div></section>''')


# ---------------------------------------------------------------- bygg
page("", "Aktivt Uteliv Uppsala | Skidhyra, butik och skidverkstad i Sunnersta",
     "Hyr skidor och skridskor, handla i vår lokala butik eller lämna in utrustningen i verkstaden. Personlig hjälp i Sunnersta, Uppsala.",
     home, "", [faq_ld(FAQ)])
page("hyra/", "Hyr skidor och skridskor i Uppsala | Aktivt Uteliv",
     "Hyr alpint, längdskidor, långfärdsskridskor eller utrustning för tur och fjäll. Välj aktivitet och datum för aktuellt pris och tillgänglighet.", hyra, "hyra/", og_img="skidutrustning-1200")
page("alpint/", "Alpint i Uppsala: hyra, butik och skidservice | Aktivt Uteliv",
     "Hyr alpina skidor, få hjälp i alpinbutiken, lämna in skidorna på service eller hitta en kurs. Allt samlat i Sunnersta, Uppsala.", alpint, "alpint/", og_img="alpint-puder-960")
page("langd/", "Hyr längdskidor i Uppsala för klassiskt och skate | Aktivt Uteliv",
     "Välj ett komplett paket för klassiskt eller skate. Skidor, pjäxor och stavar går också att hyra var för sig.", langd, "langd/", og_img="langd-klassisk-1200")
page("skridskor/", "Hyr långfärdsskridskor i Uppsala | Aktivt Uteliv",
     "Hyr långfärdspaket, lösa skenor, hockeyskridskor eller säkerhetsutrustning. Välj datum för pris och tillgänglighet och hämta i Sunnersta.", skridskor, "skridskor/")
page("butik/", "Skidbutik och friluftsbutik i Uppsala | Aktivt Uteliv",
     "Handla alpint, längd, långfärd, skidvård och utvalda friluftsprodukter. Se lager online och få personlig hjälp i Sunnersta.", butik, "butik/")
page("verkstad/", "Skidverkstad i Uppsala för alpint och längd | Aktivt Uteliv",
     "Skidservice och skridskoslipning i Sunnerstastugan. Lämna in på drop-in under öppettid. Se priser och ungefärliga klartider.", verkstad, "verkstad/")
page("sasongshyra/", "Säsongshyra av skidor och snowboard i Uppsala | Aktivt Uteliv",
     "Hyr skidor eller snowboard hela vintern till den 30 april. Växer barnet ur skidorna eller pjäxorna byter vi storlek gratis.", sasong, "sasongshyra/", og_img="alpint-barn-1200")
page("fria-resdagar/", "Fria resdagar när du hyr skidor i Uppsala | Aktivt Uteliv",
     "Se hur hämtning, resa, skiddagar, hemresa och återlämning räknas när du hyr skidor hos Aktivt Uteliv i Sunnersta.", fria, "fria-resdagar/", og_img="alpint-sol-1080")
page("kurser/", "Kurser och utomhusträning i Uppsala | Aktivt Uteliv",
     "Boka kurser, guidade aktiviteter och egna konditions- och fyspass med Aktivt Uteliv i Sunnersta, Uppsala.", kurser, "kurser/", og_img="lopning-800")
page("foretag-grupper/", "Vinteraktiviteter för företag och grupper i Uppsala | Aktivt Uteliv",
     "Planera en vinteraktivitet för företag, förening eller privat grupp i Sunnersta. Vi föreslår upplägg efter deltagare, mål, väder och säsong.", foretag, "foretag-grupper/", og_img="konferens-1200")
page("om-oss/", "Om Aktivt Uteliv Uppsala",
     "Från en testvinter med skiduthyrning till aktiviteter året runt i Sunnersta. Här är vår historia och nästa steg: Äventyrsskogen 2027.", om, "om-oss/", og_img="stugan-sommar-768")
page("besok-oss/", "Öppettider, kontakt och vägbeskrivning | Aktivt Uteliv Uppsala",
     "Se öppettider, adress och vägbeskrivning till Aktivt Uteliv i Sunnersta. Kontakta oss om bokning, butik eller verkstad.", besok, "besok-oss/")

# sitemap, robots, llms
(ROOT / "sitemap.xml").write_text(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
    "".join(f"  <url><loc>{SITE}/{p}</loc></url>\n" for p in PAGES) + "</urlset>\n", encoding="utf-8")
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
(ROOT / "llms.txt").write_text(f"""# Aktivt Uteliv Uppsala

> Uthyrning, butik och skidverkstad i Sunnerstastugan, Uppsala. Alpint, längd, långfärdsskridskor, tur och fjäll, kurser och aktiviteter för företag och grupper.

## Kontakt
- Adress: {CO['street']}, {CO['zip']} {CO['city']} ({CO['place']})
- Telefon: {CO['phone']}
- E-post: {CO['email']}
- Öppettider: vardagar utanför lov 15–18, vardagar under lov 10–18, lördag–söndag 10–16

## Sidor
""" + "".join(f"- {SITE}/{p}\n" for p in PAGES), encoding="utf-8")
print("Byggde", len(PAGES), "sidor")
