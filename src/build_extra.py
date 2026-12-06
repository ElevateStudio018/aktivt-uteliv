"""Bygger tre delsajter i Aktivt Utelivs designpaket (assets/css/site.css):
  /sunnerstabacken/  – besöksguide till Sunnerstabacken (källa: sunnerstabacken.se, hämtad 5 dec 2026)
  /aventyrsskogen/   – höghöjdsbana och zipline (källa: aventyrsskogen.se, hämtad 5 dec 2026)
  /sunnerstastugan/  – café, bastu och lokal (källa: sunnerstastugan.se, hämtad 6 dec 2026)
Fakta kommer från respektive originalsajt. Upplägg och sektioner är egna.
"""
import json
import re
from pathlib import Path
from html import escape as e, unescape

ROOT = Path(__file__).resolve().parent.parent
AS_ORIG = "https://www.aventyrsskogen.se"
AU = "https://uppsala.aktivtuteliv.se"
DEMO = "https://elevatestudio018.github.io/aktivt-uteliv/"  # där bilderna ligger i dag; byts vid lansering
SITE_NAME = {"backen": "Sunnerstabacken", "stugan": "Sunnerstastugan", "skogen": "Äventyrsskogen"}
HEAD_FONT = {"backe": "barlow-condensed", "stuga": "josefin-sans", "skog": "lilita-one"}
TEL, TEL_TXT = "+4618108804", "018-10 88 04"

ICON = {
    "menu": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18"/></svg>',
    "close": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M5 5l14 14M19 5 5 19"/></svg>',
    "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A17 17 0 0 1 3 5a2 2 0 0 1 2-2"/></svg>',
    "prev": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="m15 5-7 7 7 7"/></svg>',
    "next": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" aria-hidden="true"><path d="m9 5 7 7-7 7"/></svg>',
}


def write(path, html):
    out = ROOT / path / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")


def faq_ld(items):
    txt = lambda t: unescape(re.sub(r"<[^>]+>", "", t))
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": txt(a)}} for q, a in items]}


def doc(season, r, title, desc, body, header, footer, theme, site="", canon="", ld=None, font="backe", og_img=""):
    og = [("og:type", "website"), ("og:locale", "sv_SE"), ("og:site_name", SITE_NAME.get(site, "")),
          ("og:title", title), ("og:description", desc), ("og:url", canon), ("og:image", DEMO + og_img if og_img else "")]
    extra = (f'<link rel="canonical" href="{canon}">\n' if canon else "") + "".join(
        f'<meta property="{k}" content="{e(v)}">\n' for k, v in og if v) + '<meta name="twitter:card" content="summary_large_image">\n' + "".join(
        f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in (ld or []))
    return f'''<!doctype html>
<html lang="sv" data-sasong="{season}" data-font="{font}"{f' data-site="{site}"' if site else ""}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="{theme}">
{extra}<link rel="icon" href="{r}assets/img/favicon.svg" type="image/svg+xml">
<link rel="preload" href="{r}assets/fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{r}assets/fonts/{HEAD_FONT[font]}.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{r}assets/css/site.css">
<link rel="stylesheet" href="{r}assets/css/sub.css">
</head>
<body>
{header}
<main id="main">
{body}
</main>
{footer}
<script src="{r}assets/js/site.js" defer></script>
<script src="{r}assets/js/sub.js" defer></script>
</body>
</html>
'''


def head(r, home, mark, nav, top, right, drawer_contact):
    links = "".join(f'<a href="{u}"{" aria-current=page" if cur else ""}>{t}</a>' for t, u, cur in nav)
    dlinks = "".join(f'<a href="{u}">{t}</a>' for t, u, _ in nav)
    return f'''<a class="skip" href="#main">Hoppa till innehållet</a>
<div class="topbar"><p>{top}</p></div>
<header class="site-header">
  <div class="wrap hdr-main">
    <div class="hdr-left"><button class="icon-btn menu-toggle" type="button" aria-label="Öppna menyn" aria-expanded="false" aria-controls="drawer" data-open-menu>{ICON["menu"]}</button>
      <a class="sub-by" href="{AU}/">En del av Sunnersta</a></div>
    <a class="wordmark" href="{home}">{mark}</a>
    <div class="hdr-right">{right}</div>
  </div>
  <nav class="nav-cats" aria-label="Sidans delar">{links}</nav>
</header>
<div class="drawer" id="drawer" aria-hidden="true">
  <div class="drawer__scrim" data-close-menu></div>
  <div class="drawer__panel" role="dialog" aria-modal="true" aria-label="Meny">
    <div class="drawer__top"><span class="wordmark wordmark--sm">{mark}</span><button class="icon-btn" type="button" aria-label="Stäng menyn" data-close-menu>{ICON["close"]}</button></div>
    <nav aria-label="Huvudmeny"><div class="cats">{dlinks}</div></nav>
    <div class="drawer__contact">{drawer_contact}</div>
  </div>
</div>'''


def foot(cols, bottom):
    c = "".join(f'<div><h2>{h}</h2><ul>{"".join(f"<li>{x}</li>" for x in items)}</ul></div>' for h, items in cols)
    return f'''<footer class="site-footer">
  <div class="wrap">
    <div class="foot-grid">{c}</div>
    <div class="foot-bottom">{bottom}</div>
  </div>
</footer>'''


def pic(src, alt, sizes="100vw", srcset="", w=1200, h=800, eager=False, cls=""):
    ss = f' srcset="{srcset}"' if srcset else ""
    c = f' class="{cls}"' if cls else ""
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return f'<img{c} src="{src}"{ss} sizes="{sizes}" width="{w}" height="{h}" alt="{e(alt)}" {load}>'


def au(r, name, widths, alt, sizes="100vw", w=1200, h=800, eager=False, cls=""):
    """Bild ur huvudsajtens bildbank."""
    srcset = ", ".join(f"{r}assets/img/{name}-{x}.webp {x}w" for x in widths)
    return pic(f"{r}assets/img/{name}-{widths[-1]}.webp", alt, sizes, srcset, w, h, eager, cls)


def kicker(t):
    return f'<p class="kicker">{t}</p>'


def btn(href, text, kind="cream", ext=False):
    t = ' rel="noopener"' if ext else ""
    return f'<a class="btn btn--{kind}" href="{href}"{t}>{text}</a>'


def rows(items):
    return '<ul class="rows">' + "".join(f"<li><b>{a}</b><span>{b}</span></li>" for a, b in items) + "</ul>"


def steps(items):
    return '<ol class="steps">' + "".join(f"<li><div><b>{a}</b>{b}</div></li>" for a, b in items) + "</ol>"


def faq(items, title, aside, link):
    qa = "".join(f'<details{" open" if i == 0 else ""}><summary>{e(q)}</summary><div class="ans"><p>{a}</p></div></details>' for i, (q, a) in enumerate(items))
    return f'''<section class="faq" id="fragor" aria-labelledby="faq-h">
  <div class="wrap faq__grid">
    <div class="faq__aside"><h2 id="faq-h">{title}</h2><p>{aside}</p>{link}</div>
    <div class="qa">{qa}</div>
  </div>
</section>'''


def cta_band(h2, p, btns):
    return f'<section class="cta-band on-dark"><div class="wrap"><div><h2>{h2}</h2><p>{p}</p></div><div class="btns">{btns}</div></div></section>'


def rail(cards, label):
    return f'''<div class="rail-wrap">
      <button class="rail-btn rail-btn--prev" type="button" aria-label="Föregående">{ICON["prev"]}</button>
      <div class="rail" tabindex="0" aria-label="{label}">{cards}</div>
      <button class="rail-btn rail-btn--next" type="button" aria-label="Fler">{ICON["next"]}</button>
    </div>'''


def hero_video(src, poster):
    """Filmen laddas av sub.js, så att den kan hoppas över vid datasparläge och minskad rörelse."""
    return f'<video muted loop playsinline preload="none" poster="{poster}" data-src="{src}" data-src-mobil="{src[:-4]}-mobil.mp4" aria-hidden="true"></video>'


def linkrows(items):
    return '<ul class="rows rows--links">' + "".join(
        f'<li><a href="{u}"{x}><b>{a}</b><span>{b}</span></a></li>' for a, b, u, x in items) + "</ul>"


def redirect(path, to):
    write(path, f'<!doctype html><html lang="sv"><head><meta charset="utf-8"><title>Flyttad</title>'
                f'<meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url={to}">'
                f'<link rel="canonical" href="{to}"></head><body><p>Sidan har flyttat: <a href="{to}">{to}</a></p></body></html>\n')


# ================================================================ Sunnerstabacken
SB_FAQ = [
    ("När öppnar backen?", "Målet är att öppna runt 25 december, men det är ett mål och inget löfte. Det krävs tillräckligt med kyla för att producera den snö som behövs."),
    ("När kan snökanonerna starta?", "Det krävs ihållande kyla dag och natt, med dagstemperaturer runt −5 till −6 °C. Snöproduktionen är mest effektiv vid cirka −12 till −18 °C."),
    ("Varför är backen stängd fast det ligger natursnö?", "Natursnö räcker sällan för det slitage som backen får. Det behövs en preparerad grund av konstsnö."),
    ("Öppnar Barnbacken först?", "Ja, när väder och snöproduktion tillåter prioriteras Barnbacken."),
    ("Hur köper jag liftkort?", 'Säsongskort köps via <a href="https://forms.gle/ArYrp7pCe2SXSxgp7" rel="noopener">förköpsformuläret</a>. Dag-, halvdags- och kvällskort säljs på plats i värmestugan vid Åsliften. Det finns ingen onlineförsäljning av dem.'),
    ("Kan jag hyra skidor och snowboard?", f'Aktivt Uteliv hyr ut alpinpaket och snowboards från Sunnerstastugan. <a href="{AU}/alpint/hyra/">Boka utrustning</a>. Uppsala Slalomklubb hyr ut alpinskidor vid Åsliften, men inte snowboards.'),
    ("Passar backen nybörjare?", "Ja. Barnbacken har knapplift och en lätt nedfart. En lektion är ett tryggt sätt att lära sig bromsa, svänga och åka lift."),
    ("Finns det dricksvatten och toalett?", "Vattnet i backens värmestuga går inte att dricka. Toaletter finns. Dricksvatten finns i Sunnerstastugan, som du passerar på väg till backen."),
    ("Var åker man pulka?", "I Gropbacken på andra sidan åsen, inte i de preparerade skidbackarna."),
    ("Vem driver den här sidan?", "Aktivt Uteliv publicerar sidan som en oberoende besöksguide. Uppsala kommun äger anläggningen och Uppsala Slalomklubb publicerar driftinformation och säljer liftkort."),
]
SB_NAV = [("Läget", "#laget"), ("Liftkort", "#liftkort"), ("Pistkarta", "#pistkarta"), ("Hyra", "#hyra"), ("Skidskola", "#lar-dig"),
          ("Hitta hit", "#hitta-hit"), ("Frågor", "#fragor")]


def sb_ld():
    return [
        {"@context": "https://schema.org", "@type": ["SkiResort", "TouristAttraction"], "name": "Sunnerstabacken",
         "alternateName": "Uppsala Alpina Center", "description": "Skidbacke för alpin skidåkning och snowboard i Sunnersta, Uppsala.",
         "url": "https://sunnerstabacken.se/",
         "address": {"@type": "PostalAddress", "streetAddress": "Dag Hammarskjölds väg 270", "postalCode": "756 52",
                     "addressLocality": "Uppsala", "addressCountry": "SE"},
         "geo": {"@type": "GeoCoordinates", "latitude": 59.792725, "longitude": 17.660317}},
        faq_ld(SB_FAQ),
    ]


def sunnerstabacken():
    r = "../"
    nav = [(t, u, False) for t, u in SB_NAV]
    header = head(r, "#top", "Sunnerstabacken", nav,
                  "Oberoende besöksguide från Aktivt Uteliv · senaste läge 27 november 2026",
                  f'<a class="icon-btn" href="tel:{TEL}" aria-label="Ring {TEL_TXT}">{ICON["phone"]}<span class="lbl">Skidhyra {TEL_TXT}</span></a>',
                  f'<span>Skidhyra och skidskola</span><a href="tel:{TEL}">{TEL_TXT}</a><a href="mailto:info@sunnerstabacken.se">info@sunnerstabacken.se</a>')
    footer = foot([
        ("Sunnerstabacken", ["<span class=\"muted\">Dag Hammarskjölds väg 270<br>756 52 Uppsala</span>",
                             '<a href="https://www.google.com/maps/dir/?api=1&amp;destination=Dag%20Hammarskj%C3%B6lds%20v%C3%A4g%20270%2C%20756%2052%20Uppsala" rel="noopener">Vägbeskrivning</a>']),
        ("I backen", ['<a href="#laget">Läget i backen</a>', '<a href="#liftkort">Liftkort</a>', '<a href="#lar-dig">Skidskolor</a>', '<a href="#hitta-hit">Hitta hit</a>']),
        ("Kontakt", [f'<a href="tel:{TEL}">{TEL_TXT}</a>', '<a href="mailto:info@sunnerstabacken.se">info@sunnerstabacken.se</a>',
                     '<a href="https://www.facebook.com/p/Sunnerstabacken-UAC-100063478006418/" rel="noopener">Facebook: Sunnerstabacken UAC</a>',
                     '<a href="https://www.instagram.com/uppsalacrew/" rel="noopener">Instagram: Uppsala Crew</a>']),
        ("Mer i Sunnersta", [f'<a href="{AU}/">Aktivt Uteliv</a>', '<a href="../sunnerstastugan/">Sunnerstastugan: café och bastu</a>', '<a href="../aventyrsskogen/">Äventyrsskogen</a>']),
    ], '<span>En oberoende guide av Aktivt Uteliv Uppsala. Uppsala kommun äger anläggningen och Uppsala Slalomklubb säljer liftkort.</span>')

    slopes = [("Barnbacken", "Knapplift · lätt nedfart", "Stängd", "off"),
              ("Stora backen", "Ankarlift", "Stängd", "off"),
              ("Backe 3", "Medelsvår", "Stängd", "off"),
              ("Hopp och park", "Byggs av Uppsala Crew", "Inte klar", "off")]
    slope_rows = "".join(f'<li><span><b>{t}</b><small>{k}</small></span><span class="pill-st pill-st--{c}">{s}</span></li>' for t, k, s, c in slopes)
    lift = [("Dagkort", "240 kr", "100 kr", "Hela öppetdagen"), ("Halvdag", "160 kr", "70 kr", "13.00–16.00 på helger"),
            ("Kvällskort", "160 kr", "70 kr", "17.00–21.15"), ("Säsongskort", "1 350 kr", "900 kr", "Hela säsongen"),
            ("Säsongskort i förköp", "945 kr", "630 kr", "Till 15 december 2026")]
    lift_rows = "".join(f'<tr{" data-until=2026-12-15" if "förköp" in a else ""}><th scope="row">{a}<small>{d}</small></th><td class="p">{b}</td><td class="p">{c}</td></tr>' for a, b, c, d in lift)
    SB_KORT = "https://forms.gle/ArYrp7pCe2SXSxgp7"
    SB_FB = "https://www.facebook.com/p/Sunnerstabacken-UAC-100063478006418/"

    body = f'''
<section class="hero hero--full hero--video" id="top">
  {pic(r + "assets/media/sunnerstabacken-poster.webp", "Sunnerstabacken en solig vinterdag, med nedfarten, liften och värmestugan", w=1280, h=720, eager=True)}
  {hero_video(r + "assets/media/sunnerstabacken-hero.mp4", r + "assets/media/sunnerstabacken-poster.webp")}
  <div class="wrap hero__inner">
    <p class="kicker">Sunnerstaåsen · Uppsala</p>
    <h1 class="hero__title">Sunnerstabacken</h1>
    <p class="hero__lede">Tre backar, två liftar, skidskola och skidhyra. 8 km från Uppsala centrum.</p>
    <a class="btn btn--cream" href="{SB_KORT}" target="_blank" rel="noopener">Köp säsongskort</a>
  </div>
</section>

<section class="planner" id="laget" aria-label="Planera dagen i backen">
  <div class="wrap">
    <div class="planner__box" data-planner>
      <div class="planner__tabs" role="tablist" aria-label="Välj del" hidden>
        <button type="button" role="tab" aria-selected="true" aria-controls="pl-backar" id="pt-backar">Backarna</button>
        <button type="button" role="tab" aria-selected="false" aria-controls="pl-fakta" id="pt-fakta">Fakta</button>
        <button type="button" role="tab" aria-selected="false" aria-controls="pl-kort" id="pt-kort">Liftkort</button>
      </div>
      <div class="planner__cols">
        <div class="planner__col" id="pl-backar" aria-labelledby="pl-backar-h">
          <h2 id="pl-backar-h">Vart vill du åka?</h2>
          <ul class="planner__slopes">{slope_rows}</ul>
          <p class="planner__note">Läget 27 november 2026. Målet är att öppna runt 25 december, med Barnbacken först.</p>
          <a class="link" href="{SB_FB}" rel="noopener">Dagsfärsk status på Facebook</a>
        </div>
        <div class="planner__col" id="pl-fakta" aria-labelledby="pl-fakta-h">
          <h2 id="pl-fakta-h">Fakta</h2>
          <dl class="planner__facts">
            <div><dt>Backar</dt><dd>3</dd></div>
            <div><dt>Liftar</dt><dd>2</dd></div>
            <div><dt>Natursnö</dt><dd>cirka 6 cm</dd></div>
            <div><dt>Från centrum</dt><dd>8 km</dd></div>
          </dl>
          <dl class="planner__hours">
            <div><dt>Måndag–torsdag</dt><dd>17.00–21.15</dd></div>
            <div><dt>Fredag</dt><dd>17.00–20.00</dd></div>
            <div><dt>Lördag–söndag</dt><dd>10.00–16.00</dd></div>
          </dl>
          <p class="planner__note">Ordinarie tider när backen är öppen.</p>
        </div>
        <div class="planner__col planner__col--buy" id="pl-kort" aria-labelledby="pl-kort-h">
          <h2 id="pl-kort-h">Köp liftkort</h2>
          <dl class="planner__prices">
            <div><dt>Dagkort</dt><dd>240 kr</dd></div>
            <div><dt>Kvällskort</dt><dd>160 kr</dd></div>
            <div data-until="2026-12-15"><dt>Säsongskort i förköp<small>till 15 december</small></dt><dd>945 kr</dd></div>
            <div data-from="2026-12-16" hidden><dt>Säsongskort</dt><dd>1 350 kr</dd></div>
          </dl>
          <p class="planner__note">Vuxenpriser. Dag- och kvällskort säljs i värmestugan vid Åsliften.</p>
          <div class="planner__cta">{btn(SB_KORT, "Köp säsongskort", "cream", True)}<a class="link" href="#liftkort">Alla priser</a></div>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="band band--loose" id="liftkort" aria-labelledby="lift-h">
  <div class="wrap split">
    <div><h2 id="lift-h">Liftkort 2026/2027</h2><p class="split-note">Säsongskort köps i förköp via formuläret. Dag-, halvdags- och kvällskort köps i Uppsala Slalomklubbs värmestuga vid Åsliften.</p>
      <div class="intro__cta">{btn(SB_KORT, "Köp säsongskort", "blue", True)}</div></div>
    <div class="body">
      <table class="price"><caption class="sr-only">Liftkort i Sunnerstabacken</caption>
        <thead><tr><th scope="col">Kort</th><th scope="col">Vuxen</th><th scope="col">Ungdom och 65+</th></tr></thead>
        <tbody>{lift_rows}</tbody></table>
      <p class="note">Vuxen: född 1963–2009. Ungdom och 65+: född 2010–2020 eller 1962 och tidigare. Barn födda 2021 eller senare behöver inget säsongskort. Priser enligt prisbesked 24 november 2026.</p>
    </div>
  </div>
</section>

<section class="band band--loose" id="pistkarta" aria-labelledby="pist-h">
  <div class="wrap">
    <div class="sec-head"><h2 id="pist-h">Pistkarta</h2><a class="link" href="{r}assets/img/sb-pistkarta.svg">Öppna kartan i full storlek</a></div>
    <figure class="pistmap">
      <img src="{r}assets/img/sb-pistkarta.svg" width="1400" height="900" alt="Schematisk pistkarta över Sunnerstabacken med barnbacken A och 3A, huvudbacken C, backe B, Barnliften, Åsliften, värmestugan, Sunnerstastugan, gångvägar och två parkeringar" loading="lazy" decoding="async">
      <figcaption>Kartan är schematisk och inte skalenlig. Följ skyltningen på plats.</figcaption>
    </figure>
  </div>
</section>

<section class="band band--loose" id="hyra" aria-labelledby="hyra-h">
  <div class="wrap media-split">
    <figure class="media-split__img">{au(r, "sb-hyra", [480, 960], "Alpinskidor, hjälmar och stavar uppställda i snön", "(min-width: 900px) 50vw, 100vw", 960, 639)}</figure>
    <div class="media-split__body">
      <h2 id="hyra-h">Hyr på vägen upp</h2>
      <p>Aktivt Uteliv hyr ut kompletta alpinpaket, hjälmar och snowboards i Sunnerstastugan, som du passerar på väg till liften. Utrustningen provas ut på plats och skidverkstaden ligger på samma adress.</p>
      <div class="intro__cta">{btn(f"{AU}/alpint/hyra/", "Boka skidor och snowboard", "blue")}</div>
      <ul class="plain-links"><li><a class="link" href="{AU}/alpint/hyra/sasongshyra/">Säsongshyra av utrustning</a></li><li><a class="link" href="{AU}/verkstad/">Skidverkstad</a></li></ul>
    </div>
  </div>
</section>

<section class="band band--loose" id="lar-dig" aria-labelledby="skola-h">
  <div class="wrap split">
    <div><h2 id="skola-h">Skidskola</h2><p class="split-note">Tre arrangörer har kurser i backen.</p>
      <figure class="split-fig">{au(r, "sb-skidskola", [480, 850], "Barnskidskola i Sunnerstabacken", "(min-width: 960px) 30vw, 100vw", 850, 478)}</figure></div>
    <div class="body">
      <ul class="offer">
        <li><span class="offer__who">Aktivt Uteliv</span><b>Helgkurs för barn 6–12 år</b><span class="offer__price">1 249 kr</span>
          <p>90 minuter på lördag och söndag, liftkort under lektionen ingår. Starter 2, 9, 16, 23 och 30 januari samt 6 och 13 februari kl. 10.15.</p><a class="link" href="https://www.tickettailor.com/events/aktivtuteliv/852867" rel="noopener">Boka kursen</a></li>
        <li><span class="offer__who">Uppsala Slalomklubb</span><b>Slalomskola för barn upp till 12 år</b><span class="offer__price">700 kr</span>
          <p>För barn som kan åka lift och ta sig ner själva. Onsdagar 18.00–19.00 från januari 2027. Medlemskap 400 kr per person eller 600 kr per familj tillkommer. Hjälm och ryggskydd krävs.</p><a class="link" href="https://www.uslk.se/start/?ID=612066" rel="noopener">Till USLK</a></li>
        <li><span class="offer__who">Friluftsfrämjandet Uppsala</span><b>Skid- och snowboardskola</b><span class="offer__price">Medlemskap krävs</span>
          <p>Undervisning i nivågrupper. Datum och priser för 2027 var inte publicerade 27 november 2026.</p><a class="link" href="https://www.friluftsframjandet.se/regioner/malardalen/lokalavdelningar/uppsala/var-verksamhet/alpin-med-skidskolor/" rel="noopener">Till Friluftsfrämjandet</a></li>
      </ul>
      <p class="note">Snowboard och kurser för äldre barn och vuxna finns hos <a href="{AU}/alpint/kurser/">Aktivt Uteliv</a>.</p>
    </div>
  </div>
</section>

<section class="band band--loose" id="foreningar" aria-labelledby="for-h">
  <div class="wrap split">
    <div><h2 id="for-h">Föreningar i backen</h2><p class="split-note">Två fristående föreningar för dig som vill åka mer, träna eller tävla.</p></div>
    <div class="body">{rows([
        ("Uppsala Crew IF", 'Snowboard, freeski och parkåkning. Föreningen är aktiv i backen under vintern med coachning, tävlingar och evenemang. <a href="https://www.instagram.com/uppsalacrew/" rel="noopener">Uppsala Crew på Instagram</a>'),
        ("Uppsala Slalomklubb", 'Organiserad alpin träning och tävling för barn och ungdomar som kan åka lift och ta sig ner själva. Slalomskolan är vägen in till träningsgrupperna. <a href="https://www.uslk.se/sida/?ID=612062" rel="noopener">Träning och medlemskap hos USLK</a>')])}</div>
  </div>
</section>

<section class="band band--loose" id="hitta-hit" aria-labelledby="hitta-h">
  <div class="wrap split">
    <div><h2 id="hitta-h">Hitta hit</h2><p class="split-note">Dag Hammarskjölds väg 270, 756 52 Uppsala. Från Sunnerstastugan följer du gångvägen österut till liftområdet.</p>
      <div class="intro__cta">{btn("https://www.google.com/maps/dir/?api=1&amp;destination=Dag%20Hammarskj%C3%B6lds%20v%C3%A4g%20270%2C%20756%2052%20Uppsala", "Vägbeskrivning", "blue", True)}</div></div>
    <div class="body">{rows([
        ("Bil", "Stor parkering vid infarten från Dag Hammarskjölds väg och en mindre närmare Sunnerstastugan. Följ den skyltade tidsgränsen."),
        ("Buss", "Stadsbuss 8 stannar vid hållplatsen Sunnerstabacken nära infarten. Se aktuella avgångar hos UL."),
        ("Värmestuga", "Värmestuga och toaletter vid Åsliften. Vattnet där går inte att dricka, dricksvatten finns i Sunnerstastugan."),
        ("Boka hela backen", 'Uppsala kommuns bokningsservice: <a href="mailto:bokning@uppsala.se">bokning@uppsala.se</a> eller <a href="tel:+46187271390">018-727 13 90</a>, måndag–fredag 09.00–12.00.')])}</div>
  </div>
</section>

{faq(SB_FAQ, "Frågor och svar", "Tider, dricksvatten och snöproduktion enligt försäsongsmötet 23 november 2026.", f'<a class="link" href="tel:{TEL}">Frågor om hyra och skidskola: {TEL_TXT}</a>')}
{cta_band("Snart åker vi.", "Boka utrustningen i förväg, så står den klar när backen öppnar.", btn(f"{AU}/alpint/hyra/", "Boka skidutrustning", "white") + btn(f"{AU}/alpint/kurser/", "Se skidkurser", "cream"))}
<script>
(function () {{
  var box = document.querySelector("[data-planner]"); if (!box) return;
  var tabs = box.querySelectorAll("[role=tab]"), bar = box.querySelector(".planner__tabs");
  bar.hidden = false; box.classList.add("is-tabbed");
  function pick(t) {{
    tabs.forEach(function (x) {{
      var on = x === t; x.setAttribute("aria-selected", on ? "true" : "false");
      document.getElementById(x.getAttribute("aria-controls")).classList.toggle("is-on", on);
    }});
  }}
  tabs.forEach(function (t) {{ t.addEventListener("click", function () {{ pick(t); }}); }});
  pick(tabs[0]);
}})();
</script>
'''
    write("sunnerstabacken", doc("vinter", r, "Sunnerstabacken | Läget, liftkort och skidhyra i Uppsala",
                                 "Läget i backen, öppettider, liftkort, skidhyra och skidskolor i Sunnerstabacken, åtta kilometer söder om Uppsala centrum.",
                                 body, header, footer, "#1d2a30", "backen", "https://sunnerstabacken.se/", sb_ld(),
                                 og_img="assets/media/sunnerstabacken-poster.webp"))


# ================================================================ Äventyrsskogen
COURSES = [
    ("gul", "Gul", "Hinderbana", "En lätt och lekfull första bana nära marken.", "Lätt", "Nära marken",
     "Här möter du enkla balansmoment, skogsfigurer och en avslutande zipline. Gul passar barn, familjer och alla som klättrar för första gången.",
     ["Ekorren", "Ekollonet", "W-tunneln", "Djurväggen", "Larven", "Zigzag", "Zipline"], [("gul-krypgang", "Planerat moment: krypgången")], "#d9a900"),
    ("lila", "Lila", "Hinderbana", "Lite mer höjd, fler balansmoment och två ziplines.", "Lätt", "Lite höjd",
     "Lila passar dig som vill ha lite mer höjd och fler balansmoment. Banan börjar med släden och innehåller bland annat klätternät, stora fotsteg och två ziplines.",
     ["Släden", "Hängande H", "Klätternät", "Klik-klak", "Big Foot", "Stegklättring", "Två ziplines"], [("lila-sladen", "Planerat moment: släden")], "#7c4ca5"),
    ("orange", "Orange", "Hinderbana", "Mer variation och lite mer höjd, utan att vara en svår bana.", "Lätt till medel", "Lite höjd",
     "Här väntar bland annat svampar, klättervägg, tibetansk bro, tunnor och två ziplines. Orange passar dig som vill fortsätta efter de lättaste banorna.",
     ["Svamparna", "U-slingor", "Klättervägg", "Tibetansk bro", "Tunnorna", "White Mamba", "Två ziplines"], [("orange-svampar", "Planerat moment: svamparna"), ("orange-tunnor", "Planerat moment: tunnorna")], "#e66b25"),
    ("vit", "Vit", "Hinderbana", "En högre bana som kräver lite mer mod och teknik.", "Medel", "Högt",
     "Slackline, nät, repfönster och hängande moment gör banan varierad och lagom utmanande. Vit är nästa steg för dig som vill klättra högre.",
     ["Slackline", "U-nät", "Repfönster", "Klättergardiner", "Hängande vågor", "Hängande fladdermus", "Två ziplines"], [("vit-vaggang", "Planerat moment: väggången"), ("vit-rektanglar", "Planerat moment: rektanglarna")], "#aab2ad"),
    ("rod", "Röd", "Hinderbana", "Parkens högsta och mest krävande hinderbana.", "Utmanande", "Mycket högt",
     "Här behövs mer styrka, koncentration och smidighet, men banan ska fortfarande vara rolig och möjlig att klara.",
     ["Brädbro", "Stigbyglar", "Stairway to heaven", "Hängande X&O", "Nätpyramid", "Gångnät", "Tre ziplines"], [("rod-pyramider", "Planerat moment: pyramiderna"), ("rod-stockar", "Planerat moment: stockgången")], "#bd3837"),
    ("gron-zipline", "Grön Zipline", "Ziplinebana", "Fem ziplines genom skogen, med en hängbro som enda hinder.", "Lätt", "Högt",
     "Momenten är enkla, medan höjden och farten ger rejält med pirr. Grön Zipline passar dig som framför allt vill åka zipline.",
     ["Fem ziplines", "Hängbro", "Tät skog", "Snabba växlingar"], [("gron-zipline-foto", "Zipline mellan träden")], "#3c8b56"),
    ("stora-zipline", "Stora Zipline", "Ziplinebana", "Elva ziplines genom området och över Sunnerstaåsen.", "Lätt", "Maximalt pirr",
     "Turen avslutas med en cirka 300 meter lång zipline ner mot Sunnerstastugan. Banan är tekniskt ganska lätt, men höjden och längden ger rejält med pirr.",
     ["Elva ziplines", "Tre hängbroar", "Två trappor", "Tre skorstenar", "Avslutande zipline cirka 300 meter"], [("stora-skorsten", "Planerat moment: skorstenen")], "#16261f"),
]
COURSE_H = {"gul": "#806400", "lila": "#6c3f91", "orange": "#b94e16", "vit": "#59635e", "rod": "#9d2d33",
            "gron-zipline": "#256b3d", "stora-zipline": "#16261f"}  # rubrikfärg per bana, enligt aventyrsskogen.se
COURSE_INK = {"gul": "#16261f", "vit": "#16261f"}  # mörk siffra på de ljusa banfärgerna
AS_CANON = {"": "/", "banor/": "/banor/", "grupper/": "/grupper/", "besok/": "/planera-besoket/"}


def cvar(c):
    return f'--c:{c[9]};--ch:{COURSE_H[c[0]]};--ct:{COURSE_INK.get(c[0], "#fff")}'


AS_PAGES = [("Banguide", "banor/"), ("Grupper och priser", "grupper/"), ("Besöket", "besok/")]
PRICES = [("Mini", "4–5 år", "195 kr", "Begränsad bantillgång"), ("Barn", "6–8 år", "315 kr", "Medföljande vuxen kan krävas"),
          ("Junior", "9–14 år", "395 kr", "Bantillgång enligt slutliga regler"), ("Vuxen", "15–64 år", "445 kr", "Preliminärt ordinarie pris"),
          ("Senior", "65+", "375 kr", "Legitimation kan behövas")]
AS_FAQ = [
    ("När öppnar Äventyrsskogen?", "En smygpremiär planeras 2027. Datumet är ännu inte bestämt och meddelas när allt är klart."),
    ("Är föranmälan en biljett?", "Nej. Du visar bara att du vill få information och förtur när bokningen öppnar. Ingen plats reserveras och ingen betalning görs."),
    ("Hur lång tid tar ett besök?", "Entrén gäller tre timmars klättring enligt den preliminära prisbilden."),
    ("Ingår utrustningen?", "Enligt nuvarande plan ingår sele, hjälm och säkerhetsgenomgång i entrén."),
    ("Måste alla i sällskapet klättra?", "Nej. Besökare som inte klättrar går in gratis enligt den preliminära prisbilden."),
    ("Hur säkert är det?", "Alla deltagare får en säkerhetsgenomgång före klättringen. Med Saferoller är du kontinuerligt kopplad till säkerhetsvajern genom hela banan."),
    ("Vilken bana passar ett barn som klättrar första gången?", "Gul ligger nära marken och har enkla balansmoment och en avslutande zipline. Ålders- och längdgränser per bana publiceras före öppningen."),
]


def as_head(r, cur):
    nav = [("Start", r or "./", cur == "")] + [(t, f"{r}{u}", cur == u) for t, u in AS_PAGES]
    return head(r, r or "./", f'<img src="{r}../assets/img/aventyrsskogen-rund.svg" alt="" width="40" height="40">Äventyrsskogen', nav,
                "Smygpremiär planeras 2027 · föranmälan till biljettsläppet är öppen",
                f'<a class="btn btn--cream btn--hdr" href="{AS_ORIG}/boka/" rel="noopener">Få förtur</a>',
                f'<span>Föranmälan och biljettförtur</span><a href="{AS_ORIG}/boka/" rel="noopener">Öppna föranmälan</a>')


def as_foot(r):
    return foot([
        ("Äventyrsskogen", ['<span class="muted">Vid Sunnerstastugan på Sunnerstaåsen, cirka 8 km söder om centrala Uppsala.</span>', '<span class="muted">Smygpremiär planeras 2027.</span>']),
        ("Parken", [f'<a href="{r}{u}">{t}</a>' for t, u in AS_PAGES] + [f'<a href="{AS_ORIG}/boka/" rel="noopener">Föranmälan</a>']),
        ("Banorna", [f'<a href="{r}banor/#{c[0]}">{c[1]}</a>' for c in COURSES[:5]]),
        ("Mer i Sunnersta", [f'<a href="{AU}/">Aktivt Uteliv: paddling, MTB och mer</a>', f'<a href="{r}../sunnerstastugan/">Sunnerstastugan: café och bastu</a>', f'<a href="{r}../sunnerstabacken/">Sunnerstabacken</a>']),
    ], "<span>Parken är under uppbyggnad. Priser, regler, banbehörighet och tider är preliminära och kan ändras före öppningen.</span>")


def as_ld():
    return [{"@context": "https://schema.org", "@type": "TouristAttraction", "name": "Äventyrsskogen",
             "description": "Höghöjdsbana med fem hinderbanor och två ziplinebanor på Sunnerstaåsen i Uppsala. Smygpremiär planeras 2027.",
             "url": AS_ORIG + "/", "address": {"@type": "PostalAddress", "addressLocality": "Uppsala", "addressCountry": "SE"}},
            faq_ld(AS_FAQ)]


def as_doc(path, r, title, desc, body, cur):
    write(f"aventyrsskogen/{path}".rstrip("/"), doc("sommar", r + "../", title, desc, body, as_head(r, cur), as_foot(r), "#0a281f", "skogen",
                                                   AS_ORIG + AS_CANON[path], None if path else as_ld(), "skog", "aventyrsskogen/img/hero.webp"))


def price_table(full=True):
    rws = "".join(f'<tr><th scope="row">{n}<small>{a}</small></th><td class="p">{p}<small>3 timmar</small></td>{f"<td class=t>{x}</td>" if full else ""}</tr>' for n, a, p, x in PRICES)
    th = '<th scope="col">Villkor</th>' if full else ""
    return f'<table class="price"><caption class="sr-only">Preliminära entrépriser 2027</caption><thead><tr><th scope="col">Biljett</th><th scope="col">Pris</th>{th}</tr></thead><tbody>{rws}</tbody></table>'


def as_home():
    r, im = "", "img/"
    cards = "".join(f'''<a class="card course-card" href="banor/#{c[0]}" style="{cvar(c)}">
  <div class="card__img">{pic(f"{im}{c[8][0][0]}.webp", c[8][0][1], "(min-width: 1200px) 20vw, (min-width: 768px) 25vw, 50vw", w=600, h=600)}<span class="card__tag">{i + 1:02d}</span></div>
  <div class="card__meta"><span class="card__brand">{c[1]}</span><span class="card__price">{c[4]}</span><span class="card__name">{c[3]}</span></div></a>''' for i, c in enumerate(COURSES))
    body = f'''
<section class="hero hero--full hero--video">
  {pic(f"{im}hero.webp", "Klättrare i sele på en hinderbana högt upp bland tallarna", w=1280, h=720, eager=True)}
  {hero_video(r + "../assets/media/aventyrsskogen-hero.mp4", im + "hero.webp")}
  <div class="wrap hero__inner">
    <p class="kicker">Sunnerstaåsen · Uppsala · 2027</p>
    <h1 class="hero__title">Äventyrsskogen</h1>
    <p class="hero__lede">Sju banor med hinder och zipline bland tallarna. Smygpremiär planeras 2027.</p>
    <a class="btn btn--cream" href="banor/">Se alla sju banor</a>
  </div>
</section>

<section class="intro">
  <div class="wrap">
    <div class="intro__grid">
      <div>
        {kicker("Höghöjdsbana och zipline")}
        <h2 class="intro-h">Från marken till <span class="hl">trädtopparna.</span></h2>
        <p class="intro__text">Fem hinderbanor och två ziplinebanor byggs på Sunnerstaåsen, vid Sunnerstastugan. Börja på en lätt bana nära marken och arbeta dig uppåt mot mer höjd, fart och en avslutande zipline på cirka 300 meter ner mot stugan.</p>
        <div class="intro__cta">{btn(f"{AS_ORIG}/boka/", "Få förtur till biljetterna", "blue", True)}{btn("grupper/", "Planera för en grupp", "line")}</div>
      </div>
      <figure class="intro__media">
        {pic(f"{im}zipline-300m.webp", "Ziplineåkare som vinkar mot kameran högt över trädtopparna", "(min-width: 960px) 40vw, 100vw", w=400, h=600)}
        <div class="hours-card">
          <span class="hours-card__kicker">Status december 2026</span>
          <dl><dt>Smygpremiär</dt><dd>2027</dd><dt>Datum</dt><dd>Meddelas senare</dd><dt>Föranmälan</dt><dd>Öppen</dd></dl>
          <a href="{AS_ORIG}/boka/" rel="noopener">Anmäl dig till biljettförtur</a>
        </div>
      </figure>
    </div>
    <ul class="usp-strip">
      <li><span class="n">7</span><strong>banor</strong><span>Fem hinderbanor och två ziplinebanor</span></li>
      <li><span class="n">80</span><strong>planerade hinder</strong><span>Cirka, från balans nära marken till nätpyramider</span></li>
      <li><span class="n">850</span><strong>meter zipline</strong><span>Mer än så totalt i parken, enligt planen</span></li>
    </ul>
  </div>
</section>

<section class="products" aria-labelledby="ban-h">
  <div class="wrap">
    <div class="sec-head"><h2 id="ban-h">Sju banor, lättast först</h2><a class="link" href="banor/">Till banguiden</a></div>
    {rail(cards, "Banor")}
    <p class="note">Teknisk nivå visas på varje kort. Höjd och pirr anges separat i banguiden. Bilderna visar exempel på planerade moment, och det färdiga utförandet kan ändras under bygget. <a href="{AS_ORIG}/banor/" rel="noopener">Rösta på banornas namn</a></p>
  </div>
</section>

<section class="promo" aria-label="Grupper och säkerhet">
  <div class="wrap promo__grid">
    <div class="promo-tile promo-tile--img">
      {pic(f"{im}rod-stockar.webp", "Stockgång med rep mellan höga tallar på den röda banan", "(min-width: 900px) 50vw, 100vw", w=600, h=600)}
      <div class="promo-tile__inner"><h2>Kopplad hela vägen</h2><p>Alla får en säkerhetsgenomgång före klättringen. Med Saferoller är du kontinuerligt kopplad till säkerhetsvajern genom hela banan.</p>{btn("besok/", "Inför besöket")}</div>
    </div>
    <div class="promo-tile promo-tile--blue on-dark">
      <div class="promo-tile__inner"><div><h2>Ta med gruppen</h2><p style="margin-top:14px">Företag, skolor och föreningar kan anmäla intresse redan innan parken öppnar.</p></div>
        <ul class="panel-links"><li><a href="grupper/#foretag">Företagsdag</a></li><li><a href="grupper/#skola">Skola och förening</a></li><li><a href="grupper/#kalas">Barnkalas och möhippa</a></li></ul></div>
    </div>
  </div>
</section>

<section class="band band--loose" aria-labelledby="pris-h">
  <div class="wrap split">
    <div><h2 id="pris-h">Preliminär prisbild 2027</h2><p class="split-note">Priserna kan ändras innan bokningen öppnar. Sele, hjälm och säkerhetsgenomgång planeras ingå. Den som inte klättrar går in gratis.</p>
      <div class="intro__cta">{btn("grupper/", "Gruppriser och rabatter", "line")}</div></div>
    <div class="body">{price_table(False)}</div>
  </div>
</section>

{faq(AS_FAQ, "Innan du kommer.", "Det vi vet i dag. Slutliga regler publiceras före öppningen.", '<a class="link" href="besok/">Mer om besöket</a>')}
{cta_band("Först i kön.", "Föranmälan är gratis och tar mindre än en minut. Du får besked när biljetterna till smygpremiären släpps.", btn(f"{AS_ORIG}/boka/", "Öppna föranmälan", "white", True))}
'''
    as_doc("", r, "Höghöjdsbana och zipline i Uppsala | Äventyrsskogen",
           "Sju banor med hinder och zipline på Sunnerstaåsen i Uppsala. Smygpremiär planeras 2027. Se banor, preliminära priser och gruppupplägg.", body, "")


def page_top(kick, h1, lead, media, ctas=""):
    return f'''<div class="wrap page-head">
  <div>{kicker(kick)}<h1>{h1}</h1><p class="lead">{lead}</p>{f'<div class="intro__cta">{ctas}</div>' if ctas else ""}</div>
  <div class="page-head__img">{media}</div>
</div>'''


def as_banor():
    r, im = "../", "../img/"
    ladder = "".join(f'<li><a href="#{c[0]}" style="{cvar(c)}"><span class="ladder__no">{i + 1:02d}</span><b>{c[1]}</b><span>{c[4]} · {c[5]}</span></a></li>' for i, c in enumerate(COURSES))
    secs = []
    for i, c in enumerate(COURSES):
        slug, name, kind, short, lvl, height, txt, moments, photos, color = c
        ph = "".join(f'<figure>{pic(f"{im}{f}.webp", cap, "(min-width: 900px) 25vw, 50vw", w=600, h=600)}<figcaption>{e(cap)}</figcaption></figure>' for f, cap in photos)
        secs.append(f'''<section class="band band--loose course-sec" id="{slug}" style="{cvar(c)}" aria-labelledby="{slug}-h">
  <div class="wrap">
    <div class="course-sec__head"><span class="course-sec__no">{i + 1:02d}</span><div><p class="kicker">{kind}</p><h2 id="{slug}-h">{name}</h2></div></div>
    <div class="course-sec__grid">
      <a class="course-sec__map" href="{im}karta-{slug}-1600.webp">{pic(f"{im}karta-{slug}-900.webp", f"Banillustration för {name} med moment och sträckning", "(min-width: 960px) 58vw, 100vw", f"{im}karta-{slug}-900.webp 900w, {im}karta-{slug}-1600.webp 1600w", 900, 637)}</a>
      <div class="course-sec__body">
        <p class="lead-s">{short}</p><p>{txt}</p>
        {rows([("Teknisk nivå", lvl), ("Höjd och pirr", height), ("Ålder och längd", "Publiceras före öppning")])}
        <p class="moments">{" · ".join(e(m) for m in moments)}</p>
        <div class="course-sec__pics">{ph}</div>
        <a class="link" href="{AS_ORIG}/banor/{slug}/" rel="noopener">Rösta om namnet på {name}</a>
      </div>
    </div>
  </div>
</section>''')
    body = f'''{page_top("Banguide · fem hinderbanor och två ziplinebanor", "Sju banor, en stege.", "Banorna är ordnade från lättast till mest krävande. Teknisk nivå och höjdkänsla visas var för sig, eftersom en bana kan vara lätt att genomföra men ändå ge rejält med pirr.",
                     pic(f"{im}stora-skorsten.webp", "Skorsten av nät högt upp mellan tallarna", "(min-width: 960px) 50vw, 100vw", w=600, h=600, eager=True))}
<nav class="wrap ladder" aria-label="Banorna i ordning"><ol>{ladder}</ol></nav>
{"".join(secs)}
{cta_band("Vilken bana blir din första?", "Föranmäl dig så får du förtur när biljetterna släpps.", btn(f"{AS_ORIG}/boka/", "Öppna föranmälan", "white", True))}'''
    as_doc("banor/", r, "Banguide: sju banor med hinder och zipline | Äventyrsskogen",
           "Alla sju banor i Äventyrsskogen på en sida: nivå, höjd, planerade moment och banillustrationer, från Gul nära marken till Stora Zipline.", body, "banor/")


def as_grupper():
    r, im = "../", "../img/"
    gp = [("foretag", "Företaget", "425 kr exkl. moms", "Per person, minst 15. Utanför öppettid: planerat minimipris 8 500 kr.", "Skapa en heldag med klättring, Gropens Mästare, möte, mat, bastu, MTB eller paddling."),
          ("foretag-dag", "Företagsdagen", "från 895 kr exkl. moms", "Aktivitet och mat. Boka hela parken preliminärt från 25 000 kr.", "Hela dagen i Sunnersta med aktivitet och mat."),
          ("skola", "Skolan", "275 kr per elev", "Vardag, minst 20 deltagare. Heldagsförslag 645 kr per elev.", "Rörelse, samarbete och friluftsliv för både elever och medföljande vuxna."),
          ("forening", "Föreningen", "295 kr per person", "Ungdomsförening på vardag. Helg: planerad grupprabatt 10 procent.", "En aktiv avslutning eller lagdag med utmaningar på flera nivåer."),
          ("kalas", "Barnkalaset", "från 2 995 kr", "Planerat för upp till tio deltagare. Plats för kalaset och servering kan läggas till.", "Ett äventyrskalas som är enkelt att planera."),
          ("mohippa", "Möhippan och svensexan", "795 kr per paket", "Klättring och Gropens Mästare. Huvudpersonen gratis vid tio betalande.", "Kombinera med paddling, bastu eller grill.")]
    grows = "".join(f'<tr id="{a}"><th scope="row">{n}<small>{d}</small></th><td class="p">{p}</td><td class="t">{t}</td></tr>' for a, n, p, t, d in gp)
    body = f'''{page_top("Grupper och priser", "Hela gruppen i trädtopparna.", "Företag, skolor, föreningar och kalas kan anmäla intresse redan innan parken öppnar. Alla belopp är preliminära.",
                     pic(f"{im}orange-svampar.webp", "Svampformade steg högt upp mellan träden på den orange banan", "(min-width: 960px) 50vw, 100vw", w=600, h=600, eager=True),
                     btn(f"{AS_ORIG}/grupper/", "Skicka gruppförfrågan", "blue", True))}
<section class="band band--loose" aria-labelledby="gp-h">
  <div class="wrap">
    <div class="sec-head"><h2 id="gp-h">Gruppriser</h2></div>
    <table class="price price--wide"><caption class="sr-only">Preliminära gruppriser</caption><thead><tr><th scope="col">Grupp</th><th scope="col">Pris</th><th scope="col">Villkor</th></tr></thead><tbody>{grows}</tbody></table>
    <p class="note">Konsumentpriser visas inklusive moms. Företag och offentlig sektor visas exklusive moms.</p>
  </div>
</section>
<section class="band band--soft" aria-labelledby="entre-h">
  <div class="wrap split">
    <div><h2 id="entre-h">Entré för enskilda besökare</h2><p class="split-note">Tre timmars klättring. Sele, hjälm och säkerhetsgenomgång planeras ingå. Den som inte klättrar går in gratis.</p></div>
    <div class="body">{price_table(True)}</div>
  </div>
</section>
<section class="band band--loose" aria-labelledby="rab-h">
  <div class="wrap split">
    <h2 id="rab-h">Rabatter och heldag</h2>
    <div class="body">{rows([
        ("Familjen · 10 procent", "Planerad familjerabatt. 15 procent på vardagar för minst fyra personer, varav minst en vuxen och ett barn."),
        ("Återbesök · 20 procent", "Planerad rabatt vid nytt besök inom 30 dagar på utvalda tider."),
        ("Heldagsäventyret · 649–849 kr", "Tre timmars klättring, lunch och cirka 90 minuters ytterligare aktivitet. Inte obegränsad klättring.")])}</div>
  </div>
</section>
<section class="promo" aria-label="Mer i Sunnersta">
  <div class="wrap promo__grid">
    <div class="promo-tile promo-tile--img">
      {au(r + "../", "konferens", [640, 1200], "Tältkåta med sittplatser, projektor och blädderblock", "(min-width: 900px) 60vw, 100vw", w=1200, h=900)}
      <div class="promo-tile__inner"><h2>Möte, mat och bastu</h2><p>Sunnerstastugan ligger intill parken med café, grill och möjlighet till mat för grupper.</p>{btn(f"{AU}/foretag-grupper/", "Gruppaktiviteter hos Aktivt Uteliv", "cream")}</div>
    </div>
    <div class="promo-tile promo-tile--blue on-dark">
      <div class="promo-tile__inner"><div><h2>Bygg en heldag</h2></div>
        <ul class="panel-links"><li><a href="{AU}/paddling/hyra/">Paddling på Ekoln</a></li><li><a href="{AU}/mtb/hyra/">MTB på åsen</a></li><li><a href="{AU}/cafe-sunnerstastugan/">Café och bastu</a></li></ul></div>
    </div>
  </div>
</section>
{cta_band("Berätta om gruppen.", "Skicka en förfrågan så hör Äventyrsskogen av sig när upplägget för 2027 är klart.", btn(f"{AS_ORIG}/grupper/", "Skicka gruppförfrågan", "white", True))}'''
    as_doc("grupper/", r, "Grupper och priser 2027 | Äventyrsskogen Uppsala",
           "Preliminära priser för entré, familjer, skolor, föreningar, företag, barnkalas och möhippor i Äventyrsskogen på Sunnerstaåsen i Uppsala.", body, "grupper/")


def as_besok():
    r, im = "../", "../img/"
    body = f'''{page_top("Inför besöket", "Från buss till sele.", "Resväg, säsongsplan och föranmälan. Det som ännu inte är bestämt säger vi rakt ut.",
                     pic(f"{im}gron-zipline-foto.webp", "Zipline mellan träden på den gröna banan", "(min-width: 960px) 50vw, 100vw", w=600, h=400, eager=True))}
<section class="band band--loose" aria-labelledby="plan-h">
  <div class="wrap split">
    <h2 id="plan-h">Säsongen som planeras</h2>
    <div class="body"><ol class="timeline">
      <li><span class="when">2027</span><b>Smygpremiär</b>Datumet är ännu inte bestämt och meddelas när allt är klart.</li>
      <li><span class="when">Första säsongen</span><b>Öppettider och gruppbesök</b>Publiceras när premiärdatumet är klart.</li>
      <li><span class="when">Sommarlov</span><b>Öppet dagligen</b>Ambitionen efter öppningen. Exakta tider meddelas senare.</li>
      <li><span class="when">Höst och vinter</span><b>Begränsat schema</b>Och gruppförfrågningar även utanför ordinarie öppettid.</li></ol>
      <p class="note">Tiderna är preliminära och går ännu inte att boka.</p></div>
  </div>
</section>
<section class="band band--soft" aria-labelledby="dit-h">
  <div class="wrap split">
    <div><h2 id="dit-h">Ta dig dit</h2><p class="split-note">Vid Sunnerstastugan på Sunnerstaåsen, cirka åtta kilometer söder om centrala Uppsala, nära platsen där Fyrisån mynnar i Ekoln.</p></div>
    <div class="body">{rows([
        ("Buss", "Gröna stadsbussen linje 8 går till Sunnersta. Regionbuss 101 stannar vid Sunnerstabacken. Kontrollera aktuell avgång i UL-appen."),
        ("Bil", "Gott om parkeringsplatser i direkt anslutning till Sunnerstastugan och Sunnerstaåsen."),
        ("Elsparkcykel", "Arbete pågår för att zonerna ska utökas till Sunnerstastugan. Kontrollera i operatörens app."),
        ("Mat och dryck", "Café, grill och mat för grupper i Sunnerstastugan intill parken.")])}</div>
  </div>
</section>
<section class="band band--loose" aria-labelledby="pack-h">
  <div class="wrap split">
    <h2 id="pack-h">Det här vet vi inte än</h2>
    <div class="body">{rows([
        ("Kläder och skor", "Välj kläder för rörelse och väder. Slutliga utrustningsråd kommer med deltagarinformationen."),
        ("Tillgänglighet", "Markförhållanden och stöd för olika behov verifieras före öppningen."),
        ("Väder", "Regler för vind, åska, regn och ombokning publiceras före öppningen."),
        ("Ålder och längd", "Gränser per bana publiceras före öppningen.")])}</div>
  </div>
</section>
<section class="band band--soft" aria-labelledby="fa-h">
  <div class="wrap split">
    <div><h2 id="fa-h">Föranmälan i tre steg</h2><p class="split-note">Kostnadsfritt, ingen betalning, avsluta när du vill. Föranmälan är inte en bindande bokning.</p>
      <div class="intro__cta">{btn(f"{AS_ORIG}/boka/", "Öppna föranmälan", "blue", True)}</div></div>
    <div class="body">{steps([
        ("Öppna föranmälan", "Formuläret för biljettförtur finns på Äventyrsskogens bokningssida."),
        ("Ange din e-post", "Du får information om biljettsläpp, smygpremiär och nya tider. Nyhetsbrevet väljer du själv."),
        ("Boka när det släpps", "Välj datum, tid och deltagare och slutför bokningen.")])}</div>
  </div>
</section>
{cta_band("Vi ses på åsen.", "Följ Äventyrsskogen för besked om premiärdatum och biljettsläpp.", btn(f"{AS_ORIG}/boka/", "Få förtur", "white", True))}'''
    as_doc("besok/", r, "Inför besöket: resväg, säsong och föranmälan | Äventyrsskogen",
           "Så tar du dig till Äventyrsskogen på Sunnerstaåsen, vad som planeras för säsongen 2027 och hur föranmälan till biljettsläppet fungerar.", body, "besok/")


def as_redirects():
    base = "https://elevatestudio018.github.io/aktivt-uteliv/aventyrsskogen/"
    for old, new in [("priser", "grupper/"), ("planera-besoket", "besok/"), ("oppettider", "besok/"), ("boka", "besok/")]:
        redirect(f"aventyrsskogen/{old}", base + new)
    for c in COURSES:
        redirect(f"aventyrsskogen/banor/{c[0]}", f"{base}banor/#{c[0]}")


# ================================================================ Sunnerstastugan
SS_ORIG = "https://sunnerstastugan.se"
SS_MAIL = "uppsala@aktivtuteliv.se"
SS_MAPS = "https://www.google.com/maps/dir/?api=1&amp;destination=Sunnerstastugan%2C%20Dag%20Hammarskj%C3%B6lds%20v%C3%A4g%20270%2C%20756%2052%20Uppsala"
SS_NAV = [("Bastu", "#bastu"), ("Café", "#cafe"), ("På gång", "#pa-gang"), ("Hyra stugan", "#lokal"),
          ("Utanför dörren", "#asen"), ("Hitta hit", "#hitta-hit"), ("Frågor", "#fragor")]
SS_FAQ = [
    ("Hur många ryms i bastun?", "Bekvämt 4–6 personer och högst 8 personer per bastu. Det finns två bastur, båda med dusch och omklädning i anslutning."),
    ("Ingår dusch och ombyte i bastutiden?", "Ja. Hela besöket, inklusive dusch och ombyte, ska rymmas inom de två bokade timmarna. Bokning över natten går inte."),
    ("Hur avbokar jag bastun?", "Avbokningsvillkoren visas i Booqable när du bokar. Kontrollera totalsumman där innan du betalar och hör av dig om den avviker från prisöversikten."),
    ("När har ni våffelbuffé?", "Alla helger och lov, under caféets öppettider. På vardagar är caféutbudet enklare."),
    ("Har ni vegetariskt och allergianpassat?", "Fråga inför besöket om dagens alternativ och ingredienser, så hjälper personalen dig att kontrollera vad som finns."),
    ("Serverar ni öl och vin?", "Ja. Sunnerstastugan har fullständiga rättigheter och serverar alkoholfria alternativ, öl och vin till mat och arrangemang."),
    ("Kan en grupp förboka fika eller mat?", "Ja. Skicka datum, ungefärligt antal och önskemål, så återkommer stugan med ett upplägg."),
    ("När kommer grillkvällarna tillbaka?", "Sommarsäsongen 2026 är avslutad. En större satsning planeras sommaren 2027 och datum, tider och meny publiceras när de är bekräftade."),
]


def ss_ld():
    return [{"@context": "https://schema.org", "@type": "CafeOrCoffeeShop", "name": "Sunnerstastugan",
             "description": "Café, bastu och lokal vid Sunnerstaåsen i Uppsala.", "url": SS_ORIG + "/",
             "telephone": TEL, "email": SS_MAIL,
             "address": {"@type": "PostalAddress", "streetAddress": "Dag Hammarskjölds väg 270", "postalCode": "756 52",
                         "addressLocality": "Uppsala", "addressCountry": "SE"},
             "parentOrganization": {"@type": "Organization", "name": "Aktivt Uteliv Uppsala", "url": AU + "/"}},
            faq_ld(SS_FAQ)]


def sunnerstastugan():
    r = "../"
    nav = [(t, u, False) for t, u in SS_NAV]
    header = head(r, "#top", "Sunnerstastugan", nav,
                  "Café, bastu och lokal vid Sunnerstaåsen · Dag Hammarskjölds väg 270, Uppsala",
                  f'<a class="icon-btn" href="tel:{TEL}" aria-label="Ring {TEL_TXT}">{ICON["phone"]}<span class="lbl">{TEL_TXT}</span></a>',
                  f'<span>Café, bastu och lokal</span><a href="tel:{TEL}">{TEL_TXT}</a><a href="mailto:{SS_MAIL}">{SS_MAIL}</a>')
    footer = foot([
        ("Sunnerstastugan", ['<span class="muted">Dag Hammarskjölds väg 270<br>756 52 Uppsala</span>', f'<a href="{SS_MAPS}" rel="noopener">Vägbeskrivning</a>']),
        ("I stugan", ['<a href="#bastu">Bastu och omklädning</a>', '<a href="#cafe">Café och våffelbuffé</a>', '<a href="#lokal">Hyra stugan och grupper</a>', '<a href="#asen">Utanför dörren</a>']),
        ("Kontakt", [f'<a href="tel:{TEL}">{TEL_TXT}</a>', f'<a href="mailto:{SS_MAIL}">{SS_MAIL}</a>', f'<a href="{SS_ORIG}/kontakt/" rel="noopener">Skicka en fråga</a>']),
        ("Mer i Sunnersta", [f'<a href="{AU}/">Aktivt Uteliv Uppsala</a>', '<a href="../sunnerstabacken/">Sunnerstabacken</a>', '<a href="../aventyrsskogen/">Äventyrsskogen</a>', '<a href="https://upplevelse.aktivtuteliv.se/" rel="noopener">Aktivitetskalender</a>']),
    ], '<span>Sunnerstastugan drivs av Aktivt Uteliv Uppsala. Öppettider och priser enligt sunnerstastugan.se 6 december 2026.</span>')

    bastu_pris = [("Vardag, slut senast 15.00", "Måndag–fredag", "500 kr"),
                  ("Vardag, slut senast 19.00", "Måndag–fredag, passet fortsätter efter 15.00", "600 kr"),
                  ("Fredagskväll, slut senast 22.00", "Fredag, passet fortsätter efter 19.00", "900 kr"),
                  ("Helg, slut senast 15.00", "Lördag–söndag", "600 kr"),
                  ("Helgkväll, slut senast 22.00", "Lördag–söndag, passet fortsätter efter 15.00", "900 kr")]
    bastu_rows = "".join(f'<tr><th scope="row">{a}<small>{b}</small></th><td class="p">{c}<small>2 timmar</small></td></tr>' for a, b, c in bastu_pris)
    events = [("12", "dec", "Lördag i Sunnersta", "Melodikrysset", "Sunnerstastugan · 09.30", "https://www.tickettailor.com/events/aktivtuteliv/2329948", "2026-12-12"),
              ("02", "jan", "Skidskola", "Skidskola för barn 6–12 år", "Sunnerstabacken · 10.15", "https://www.tickettailor.com/events/aktivtuteliv/852867", "2027-01-02")]
    ev = "".join(f'''<a class="event" href="{u}" rel="noopener" data-until="{until}"><span class="event__date"><b>{d}</b><span>{m}</span></span>
  <span><span class="event__kicker">{k}</span><br><span class="event__title">{t}</span><br><span class="event__place">{pl}</span></span>
  <span class="event__go">Boka</span></a>''' for d, m, k, t, pl, u, until in events)
    ext = ' rel="noopener"'
    ute = linkrows([
        ("Elljusspår och naturstig", "Elljusspåret är 3,4 km, natur- och kulturstigen 3 km.", f"{SS_ORIG}/sunnerstaasen/", ext),
        ("MTB-bana", "Markerad bana, cirka 3,5–4 km.", f"{AU}/mtb/", ""),
        ("Paddling", "På Fyrisån och Ekoln.", f"{AU}/paddling/hyra/", ""),
        ("Pulkabacke", "I Sunnerstagropen.", f"{SS_ORIG}/sunnerstaasen/", ext),
        ("Sunnerstabacken", "Tre backar och två liftar.", "../sunnerstabacken/", ""),
        ("Längdspår", "När snön tillåter.", f"{AU}/langd/", ""),
        ("Äventyrsskogen", "Höghöjdsbana och zipline. Smygpremiär planeras 2027.", "../aventyrsskogen/", "")])

    body = f'''
<section class="hero hero--full hero--stuga" id="top">
  {au(r, "stugan-sommar", [480, 768, 1080], "Gäster vid borden framför Sunnerstastugan på sommaren", w=1080, h=1080, eager=True)}
  <div class="wrap hero__inner">
    <p class="kicker">Sunnerstaåsen · Uppsala</p>
    <h1 class="hero__title">Sunnerstastugan</h1>
    <p class="hero__lede">Café med våffelbuffé, två bastur och en lokal för cirka 60 gäster. Mitt i friluftsområdet.</p>
    <a class="btn btn--cream" href="#bastu">Boka bastu</a>
  </div>
</section>

<section class="intro">
  <div class="wrap">
    <div class="intro__grid">
      <div>
        {kicker("Café, bastu och lokal i friluftsområdet")}
        <h2 class="intro-h">Börja turen här. <span class="hl">Sluta i värmen.</span></h2>
        <p class="intro__text">Stugan ligger där spåren, backen, skogen och vattnet möts, på Dag Hammarskjölds väg 270. Hit kommer man med leriga skor och barnvagn för en kaffe, efter löprundan för bastu, och med hela föreningen för en kväll i lokalen.</p>
        <div class="intro__cta">{btn("#bastu", "Bastupriser och tider", "blue")}{btn("#lokal", "Hyr stugan", "line")}</div>
      </div>
      <figure class="intro__media">
        {au(r, "fest", [640, 1200], "Gäster samlade vid långbord inne i Sunnerstastugan", "(min-width: 960px) 40vw, 100vw", w=1200, h=900)}
        <div class="hours-card">
          <span class="hours-card__kicker">Caféets tider i december</span>
          <dl><dt>Måndag–fredag</dt><dd>15.00–18.00</dd><dt>Lördag–söndag</dt><dd>10.00–16.00</dd></dl>
          <a href="{SS_ORIG}/cafe/" rel="noopener">Avvikelser vid helgdagar och lov</a>
        </div>
      </figure>
    </div>
  </div>
</section>

<section class="band band--loose" id="bastu" aria-labelledby="bastu-h">
  <div class="wrap split">
    <div><h2 id="bastu-h">Bastu i två timmar</h2><p class="split-note">Priset gäller hela sällskapet, inklusive moms. Passerar passet en prisgräns får hela passet det högre priset: måndag 14–16 kostar 600 kr, lördag 14–16 kostar 900 kr.</p>
      <div class="intro__cta">{btn(f"{SS_ORIG}/bastu-och-omklad/", "Boka i Booqable", "blue", True)}</div></div>
    <div class="body">
      <table class="price"><caption class="sr-only">Bastuns priser för två timmar</caption>
        <thead><tr><th scope="col">Pass</th><th scope="col">Pris</th></tr></thead>
        <tbody>{bastu_rows}</tbody></table>
      <p class="note">I 900 kr ingår kvällstillägget på 300 kr. Kontrollera totalsumman i Booqable innan du betalar.</p>
      <details class="fold"><summary>Innan du väljer tid</summary>
        {rows([
        ("Bokningsbara tider", "Måndag–torsdag 10.00–19.00. Fredag–söndag 10.00–22.00. Bokningssystemet kan visa andra tider, men bara dessa gäller."),
        ("Nyckel", "Ankomst och nyckelöverlämning senast 18.00 på vardagar och 17.00 på helger. Senare start ordnas med stugan i förväg."),
        ("Storlek", "Bekvämt för 4–6 personer, högst 8 per bastu."),
        ("Dusch och ombyte", "Ingår i de två timmarna. Bastuns tider gäller separat från caféets.")])}
        <p class="note">Frågor om bokningen: <a href="tel:{TEL}">{TEL_TXT}</a> eller <a href="mailto:{SS_MAIL}">{SS_MAIL}</a>.</p></details>
    </div>
  </div>
</section>

<section class="promo" id="cafe" aria-label="Café och våffelbuffé">
  <div class="wrap promo__grid">
    <div class="promo-tile promo-tile--img">
      {au(r, "ss-cafe", [480, 960, 1400], "Fika och bakverk i cafédisken på Sunnerstastugan", "(min-width: 900px) 60vw, 100vw", 1400, 808)}
      <div class="promo-tile__inner"><h2>Våffelbuffé varje helg och lov</h2><p>På vardagar finns kaffe, fika och ett enklare utbud. Helger och lov är utbudet större och våffelbuffén står framme under öppettiden.</p>{btn(f"{SS_ORIG}/cafe/", "Caféets öppettider", "cream", True)}</div>
    </div>
    <div class="promo-tile promo-tile--blue on-dark">
      <div class="promo-tile__inner"><div><h2>Fullständiga rättigheter</h2><p style="margin-top:14px">Alkoholfritt, öl och vin till mat och arrangemang. Grupper kan förboka fika eller mat.</p></div>
        <ul class="panel-links"><li><a href="{SS_ORIG}/kontakt/" rel="noopener">Fråga om dagens utbud</a></li><li><a href="#lokal">Förboka för en grupp</a></li><li><a href="#asen">Gör en utflykt av det</a></li></ul></div>
    </div>
  </div>
</section>

<section class="events" id="pa-gang" aria-labelledby="gang-h">
  <div class="wrap">
    <div class="sec-head"><h2 id="gang-h">På gång</h2><a class="link" href="https://upplevelse.aktivtuteliv.se/" rel="noopener">Hela aktivitetskalendern</a></div>
    <div class="event-list">{ev}</div>
    <p class="event-empty" hidden>Inget inplanerat just nu. Kommande kurser och turer finns i aktivitetskalendern.</p>
    <p class="note">Kurser, gemensamma turer och evenemang med Aktivt Uteliv. Öppna aktiviteten för lediga platser och villkor.</p>
  </div>
</section>

<section class="band band--loose" id="lokal" aria-labelledby="lokal-h">
  <div class="wrap split">
    <div><h2 id="lokal-h">Hyr stugan</h2><p class="split-note">Födelsedag, jubileum, föreningsträff eller möte. Ni kan ordna allt själva eller låta stugan hjälpa till med hela festen. En förfrågan reserverar inte datumet. Bokningen gäller efter bekräftelse.</p>
      <div class="intro__cta">{btn(f"{AU}/besok-oss/hyr-sunnerstastugan/", "Lokalhyra och villkor", "blue")}{btn(f"{SS_ORIG}/kontakt/", "Skicka datum och antal", "line", True)}</div>
      <figure class="split-fig">{au(r, "uteplats-tarp", [640, 1200], "Bord och bänkar under tarpen vid Sunnerstastugan", "(min-width: 960px) 30vw, 100vw", w=1200, h=900)}</figure></div>
    <div class="body">{rows([
        ("Plats", "Cirka 60 gäster sitter bekvämt inomhus. Upp till 80 sittande kan gå med tätare möblering."),
        ("Utrustning", "Kök, diskmaskin, kaffebryggare, tekokare och projektor. Städutrustning och förbrukningsartiklar till toaletterna ingår. Ljud, ljus och servis stäms av separat."),
        ("Ute", "Uteplats med tarp under säsong. Tillgång och tider bekräftas i bokningen."),
        ("Mat och dryck", "Fråga om fika, mat och porslin. Egen servering eller alkohol behöver klaras ut i förväg."),
        ("Grupper", f'Kickoff, skolbesök, möhippa eller föreningsdag. Börja med en aktivitet, samlas i stugan och avsluta i bastun. Pris, kapacitet och bemanning bekräftas i offerten. <a href="{AU}/foretag-grupper/">Gruppaktiviteter hos Aktivt Uteliv</a>')])}</div>
  </div>
</section>

<section class="band band--soft" id="asen" aria-labelledby="asen-h">
  <div class="wrap split">
    <div><h2 id="asen-h">Utanför dörren</h2><p class="split-note">Mulleriket, motorikstationer och öppna ytor för barnen. Längre bort: Lunsentorpet, cirka fyra kilometer från Sunnersta, och Upplandsleden. Kontrollera alltid aktuellt läge och underlag.</p>
      <a class="link" href="{SS_ORIG}/sunnerstaasen/" rel="noopener">Leder och mål på åsen</a></div>
    <div class="body">{ute}</div>
  </div>
</section>

<section class="band band--loose" id="hitta-hit" aria-labelledby="hitta-h">
  <div class="wrap split">
    <div><h2 id="hitta-h">Hitta hit</h2><p class="split-note">Dag Hammarskjölds väg 270, 756 52 Uppsala.</p>
      <div class="intro__cta">{btn(SS_MAPS, "Vägbeskrivning", "blue", True)}{btn("https://www.ul.se/", "Planera resa med UL", "line", True)}</div></div>
    <div class="body">{rows([
        ("Cykel och gång", "Gång- och cykelvägen längs Fyrisån knyter ihop området med centrala Uppsala."),
        ("Buss", "Kontrollera aktuell resa och hållplats i UL:s reseplanerare."),
        ("Bil", "Följ skyltning och parkeringsreglerna i friluftsområdet.")])}
      <div class="contact-big" style="margin-top:var(--sp-4)"><a href="tel:{TEL}">{TEL_TXT}</a><a href="mailto:{SS_MAIL}">{SS_MAIL}</a></div></div>
  </div>
</section>

{faq(SS_FAQ, "Bra att veta.", "Om bastun, caféet och grupper.", f'<a class="link" href="{SS_ORIG}/kontakt/" rel="noopener">Skicka en fråga</a>')}
{cta_band("Vi ses vid åsen.", "Boka bastun, ta med någon på våfflor eller samla gruppen i stugan.", btn(f"{SS_ORIG}/bastu-och-omklad/", "Boka bastu", "white", True) + btn("#lokal", "Hyr stugan", "cream"))}
'''
    write("sunnerstastugan", doc("sommar", r, "Sunnerstastugan | Café, bastu och lokal på Sunnerstaåsen i Uppsala",
                                 "Bastu i tvåtimmarspass, café med våffelbuffé på helger och lov, och en lokal för cirka 60 gäster vid Sunnerstaåsen i Uppsala.",
                                 body, header, footer, "#17372d", "stugan", SS_ORIG + "/", ss_ld(), "stuga",
                                 "assets/img/stugan-sommar-1080.webp"))


if __name__ == "__main__":
    sunnerstabacken()
    sunnerstastugan()
    as_home()
    as_banor()
    as_grupper()
    as_besok()
    as_redirects()
    print("Byggde Sunnerstabacken, Sunnerstastugan (1 sida var) och Äventyrsskogen (4 sidor + omdirigeringar)")
