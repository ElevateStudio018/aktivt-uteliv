"""Ändringar 6 dec: egen hero på Stugan, film lokalt på Äventyrsskogen, pistkarta/föreningar/strukturerad data på Backen, rundad stil på alla tre."""
import sys
from pathlib import Path
ROOT = Path(sys.argv[1])
def sub(t, a, b, n=1):
    assert t.count(a) == n, (t.count(a), a[:90])
    return t.replace(a, b)

p = ROOT / "src/build_extra.py"; t = p.read_text(encoding="utf-8")
t = sub(t, "from pathlib import Path\nfrom html import escape as e\n", "import json\nimport re\nfrom pathlib import Path\nfrom html import escape as e, unescape\n")
t = sub(t, 'def doc(season, r, title, desc, body, header, footer, theme, site=""):\n    return f\'\'\'<!doctype html>',
        'def doc(season, r, title, desc, body, header, footer, theme, site="", canon="", ld=None):\n'
        '    extra = (f\'<link rel="canonical" href="{canon}">\\n\' if canon else "") + "".join(\n'
        '        f\'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\\n\' for x in (ld or []))\n'
        "    return f'''<!doctype html>")
t = sub(t, '<meta name="theme-color" content="{theme}">\n<link rel="icon"', '<meta name="theme-color" content="{theme}">\n{extra}<link rel="icon"')

# ---- Sunnerstabacken
t = sub(t, 'SB_NAV = [("Läget", "#laget"), ("Liftkort", "#liftkort"), ("Hyra", "#hyra"),', 'SB_NAV = [("Läget", "#laget"), ("Liftkort", "#liftkort"), ("Pistkarta", "#pistkarta"), ("Hyra", "#hyra"),')
t = sub(t, '\n\ndef sunnerstabacken():', '''

def sb_ld():
    txt = lambda s: unescape(re.sub(r"<[^>]+>", "", s))
    return [
        {"@context": "https://schema.org", "@type": ["SkiResort", "TouristAttraction"], "name": "Sunnerstabacken",
         "alternateName": "Uppsala Alpina Center", "description": "Skidbacke för alpin skidåkning och snowboard i Sunnersta, Uppsala.",
         "url": "https://sunnerstabacken.se/",
         "address": {"@type": "PostalAddress", "streetAddress": "Dag Hammarskjölds väg 270", "postalCode": "756 52",
                     "addressLocality": "Uppsala", "addressCountry": "SE"},
         "geo": {"@type": "GeoCoordinates", "latitude": 59.792725, "longitude": 17.660317}},
        {"@context": "https://schema.org", "@type": "FAQPage",
         "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": txt(a)}} for q, a in SB_FAQ]},
    ]


def sunnerstabacken():''')
t = sub(t, '<section class="band band--loose" id="hyra" aria-labelledby="hyra-h">', '''<section class="band band--loose" id="pistkarta" aria-labelledby="pist-h">
  <div class="wrap">
    <div class="sec-head"><h2 id="pist-h">Pistkarta</h2><a class="link" href="{r}assets/img/sb-pistkarta.svg">Öppna kartan i full storlek</a></div>
    <figure class="pistmap">
      <img src="{r}assets/img/sb-pistkarta.svg" width="1400" height="900" alt="Schematisk pistkarta över Sunnerstabacken med barnbacken A och 3A, huvudbacken C, backe B, Barnliften, Åsliften, värmestugan, Sunnerstastugan, gångvägar och två parkeringar" loading="lazy" decoding="async">
      <figcaption>Kartan är schematisk och inte skalenlig. Följ skyltningen på plats.</figcaption>
    </figure>
  </div>
</section>

<section class="band band--loose" id="hyra" aria-labelledby="hyra-h">''')
HH = '<section class="band band--loose" id="hitta-hit" aria-labelledby="hitta-h">\n  <div class="wrap split">\n    <div><h2 id="hitta-h">Hitta hit</h2><p class="split-note">Dag Hammarskjölds väg 270, 756 52 Uppsala. Från Sunnerstastugan'
t = sub(t, HH, '''<section class="band band--loose" id="foreningar" aria-labelledby="for-h">
  <div class="wrap split">
    <div><h2 id="for-h">Föreningar i backen</h2><p class="split-note">Två fristående föreningar för dig som vill åka mer, träna eller tävla.</p></div>
    <div class="body">{rows([
        ("Uppsala Crew IF", 'Snowboard, freeski och parkåkning. Föreningen är aktiv i backen under vintern med coachning, tävlingar och evenemang. <a href="https://www.instagram.com/uppsalacrew/" rel="noopener">Uppsala Crew på Instagram</a>'),
        ("Uppsala Slalomklubb", 'Organiserad alpin träning och tävling för barn och ungdomar som kan åka lift och ta sig ner själva. Slalomskolan är vägen in till träningsgrupperna. <a href="https://www.uslk.se/sida/?ID=612062" rel="noopener">Träning och medlemskap hos USLK</a>')])}</div>
  </div>
</section>

''' + HH)
t = sub(t, 'body, header, footer, "#1d2a30", "backen"))', 'body, header, footer, "#1d2a30", "backen", "https://sunnerstabacken.se/", sb_ld()))')

# ---- Äventyrsskogen
t = sub(t, 'doc("sommar", r + "../", title, desc, body, as_head(r, cur), as_foot(r), "#1d3d30"))',
        'doc("sommar", r + "../", title, desc, body, as_head(r, cur), as_foot(r), "#1d3d30", "skogen", "" if path else AS_ORIG + "/"))')
t = sub(t, '''<section class="hero hero--full">
  {pic(f"{im}hero.webp", "Klättrare i sele på en hinderbana högt upp bland tallarna", w=1280, h=720, eager=True)}
''', '''<section class="hero hero--full hero--video">
  {pic(f"{im}hero.webp", "Klättrare i sele på en hinderbana högt upp bland tallarna", w=1280, h=720, eager=True)}
  <video autoplay muted loop playsinline preload="metadata" poster="{im}hero.webp" aria-hidden="true">
    <source src="{r}../assets/media/aventyrsskogen-hero.mp4" type="video/mp4">
  </video>
''')

# ---- Sunnerstastugan
t = sub(t, 'SS_IMG = SS_ORIG + "/wp-content/themes/sunnerstastugan/assets/images/"\nAS_MEDIA = AS_ORIG + "/wp-content/themes/aventyrsskogen-native/assets/media/"\n', "")
t = sub(t, '''<section class="hero hero--full hero--video" id="top">
  <img src="{AS_MEDIA}slowmo-climber-poster.webp" width="1280" height="720" alt="" fetchpriority="high">
  <video autoplay muted loop playsinline preload="metadata" poster="{AS_MEDIA}slowmo-climber-poster.webp" aria-hidden="true">
    <source src="{AS_MEDIA}slowmo-climber-hero.mp4" type="video/mp4">
  </video>
''', '''<section class="hero hero--full hero--stuga" id="top">
  {au(r, "stugan-sommar", [480, 768, 1080], "Gäster vid borden framför Sunnerstastugan på sommaren", w=1080, h=1080, eager=True)}
''')
t = sub(t, '{au(r, "stugan-sommar", [480, 768], "Gäster vid borden framför Sunnerstastugan på sommaren", "(min-width: 960px) 40vw, 100vw", w=768, h=768)}',
        '{au(r, "fest", [640, 1200], "Gäster samlade vid långbord inne i Sunnerstastugan", "(min-width: 960px) 40vw, 100vw", w=1200, h=900)}')
t = sub(t, '{pic(f"{SS_IMG}cafe-1400.webp", "Fika och bakverk i cafédisken på Sunnerstastugan", "(min-width: 900px) 60vw, 100vw", f"{SS_IMG}cafe-480.webp 480w, {SS_IMG}cafe-960.webp 960w, {SS_IMG}cafe-1400.webp 1400w", 1400, 808)}',
        '{au(r, "ss-cafe", [480, 960, 1400], "Fika och bakverk i cafédisken på Sunnerstastugan", "(min-width: 900px) 60vw, 100vw", 1400, 808)}')
t = sub(t, 'body, header, footer, "#1d3d30"))', 'body, header, footer, "#1d3d30", "stugan", SS_ORIG + "/"))')
assert "SS_IMG" not in t and "AS_MEDIA" not in t
p.write_text(t, encoding="utf-8")

# ---- CSS
p = ROOT / "assets/css/sub.css"; c = p.read_text(encoding="utf-8")
a = c.index("/* Sunnerstabacken: rundare former och mer luft */"); b = c.index("/* Bild och text sida vid sida */")
c = c[:a] + open(Path(__file__).with_name("round.css"), encoding="utf-8").read() + "\n" + c[b:]
p.write_text(c, encoding="utf-8")

p = ROOT / "assets/img/BILDKALLOR.txt"; s = p.read_text(encoding="utf-8")
if not s.endswith("\n"): s += "\n"
s += "sb-pistkarta  sunnerstabacken.se (kundens egen pistkarta)\nss-cafe, stugan-sommar-1080  sunnerstastugan.se (kundens egna bilder)\nassets/media/aventyrsskogen-hero.mp4  aventyrsskogen.se (kundens egen film)\nassets/media/sunnerstabacken-hero.mp4  bildspel av kundens foton från sunnerstabacken.se\n"
p.write_text(s, encoding="utf-8")
print("ok")
