"""Bygger två fristående delsajter i samma repo:
  /sunnerstabacken/  – guide till Sunnerstabacken (källa: sunnerstabacken.se, hämtad 5 dec 2026)
  /aventyrsskogen/   – höghöjdsbana och zipline (källa: aventyrsskogen.se, hämtad 5 dec 2026)
Allt innehåll kommer från respektive originalsajt. Inget är påhittat.
"""
from pathlib import Path
from html import escape as e

ROOT = Path(__file__).resolve().parent.parent
AS_ORIG = "https://www.aventyrsskogen.se"
AU = "https://uppsala.aktivtuteliv.se"
ARROW = '<svg viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><path d="M4 12 12 4M6 4h6v6" fill="none" stroke="currentColor" stroke-width="1.8"/></svg>'


def write(path, html):
    out = ROOT / path / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(html, encoding="utf-8")


FONTS = {"sb": "family=Big+Shoulders+Display:wght@700;800;900&amp;family=Instrument+Sans:wght@400..700",
         "as": "family=Unbounded:wght@500..800&amp;family=Figtree:wght@400..800"}


def doc(brand, r, title, desc, body, header, footer, theme):
    return f'''<!doctype html>
<html lang="sv" data-brand="{brand}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="{theme}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?{FONTS[brand]}&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}assets/css/mini.css">
</head>
<body>
<a class="skip" href="#main">Hoppa till innehållet</a>
{header}
<main id="main">
{body}
</main>
{footer}
<script src="{r}assets/js/mini.js" defer></script>
</body>
</html>
'''


def btn(href, text, kind="primary", ext=False):
    t = ' target="_blank" rel="noopener"' if ext else ""
    return f'<a class="btn btn--{kind}" href="{href}"{t}>{text}{" " + ARROW if ext else ""}</a>'


def faq(items, hid):
    qs = "".join(f'<details><summary>{e(q)}</summary><p>{a}</p></details>' for q, a in items)
    return f'<div class="faq" aria-labelledby="{hid}">{qs}</div>'


# ---------------------------------------------------------------- Sunnerstabacken
SB_NAV = [("status", "Status"), ("oppettider", "Öppettider"), ("liftkort", "Liftkort"), ("pistkarta", "Backarna"),
          ("skidhyra", "Skidhyra"), ("skidskola", "Skidskola"), ("hitta-hit", "Hitta hit"), ("faq", "Frågor")]


def sunnerstabacken():
    r = "../"
    im = r + "assets/img/"
    header = f'''<header class="hd">
  <div class="hd__in">
    <a class="logo" href="#top"><span class="logo__mark" aria-hidden="true">▲</span>Sunnerstabacken</a>
    <nav class="nav" aria-label="Sidans delar">{"".join(f'<a href="#{a}">{t}</a>' for a, t in SB_NAV)}</nav>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="sbnav" data-menu>Meny</button>
  </div>
  <nav class="nav-m" id="sbnav" hidden aria-label="Meny">{"".join(f'<a href="#{a}">{t}</a>' for a, t in SB_NAV)}</nav>
</header>'''
    footer = f'''<footer class="ft">
  <div class="ft__in">
    <div><p class="ft__brand">Sunnerstabacken</p><p>Dag Hammarskjölds väg 270, 756 52 Uppsala</p>
      <p><a href="mailto:info@sunnerstabacken.se">info@sunnerstabacken.se</a><br><a href="tel:+4618108804">018-10 88 04</a></p></div>
    <div><p class="ft__h">I backen</p><p><a href="#status">Status</a><br><a href="#oppettider">Öppettider</a><br><a href="#liftkort">Liftkort</a><br><a href="#boka-backen">Boka backen</a></p></div>
    <div><p class="ft__h">Följ backen</p><p><a href="https://www.facebook.com/p/Sunnerstabacken-UAC-100063478006418/" target="_blank" rel="noopener">Facebook: Sunnerstabacken UAC</a><br><a href="https://www.instagram.com/uppsalacrew/" target="_blank" rel="noopener">Instagram: Uppsala Crew</a></p></div>
  </div>
  <p class="ft__note">En oberoende guide av Aktivt Uteliv Uppsala. Vi är inte anläggningens officiella driftkanal. Uppsala kommun äger anläggningen och Uppsala Slalomklubb säljer liftkort.</p>
</footer>'''

    slopes = [("Backe 1 · Barnbacken", "Stängd, väntar på mer snö"), ("Backe 2 · Stora backen", "Stängd, väntar på mer snö"),
              ("Backe 3", "Stängd, väntar på mer snö"), ("Hopp och park", "Inte klar"), ("Snöteamet", "Redo")]
    faqs = [
        ("När öppnar backen?", "Målet är att öppna runt 25 december, men det är ett mål och inget löfte. Det krävs tillräckligt med kyla för att producera den snö som behövs."),
        ("När kan snökanonerna starta?", "Det krävs ihållande kyla dag och natt, med dagstemperaturer runt −5 till −6 °C. Snöproduktionen är mest effektiv vid cirka −12 till −18 °C."),
        ("Varför är backen stängd fast det ligger natursnö?", "Natursnö räcker sällan för den slitage som backen får. Det behövs en preparerad grund av konstsnö."),
        ("Öppnar Barnbacken först 2026/2027?", "Ja, när väder och snöproduktion tillåter prioriteras Barnbacken."),
        ("Hur köper jag liftkort?", 'Säsongskort köps via <a href="#sasongskort">formuläret under Liftkort</a>. Övriga liftkort säljs på plats i värmestugan vid Åsliften.'),
        ("Kan jag hyra skidor och snowboard?", f'Aktivt Uteliv hyr ut alpinpaket och snowboards från Sunnerstastugan. <a href="{AU}/alpint/hyra/">Boka utrustning</a>. USLK hyr ut alpinskidor vid Åsliften, men inte snowboards.'),
        ("Finns det föreningar för park och slalom?", 'Uppsala Crew IF för snowboard, freeski och park. Uppsala Slalomklubb för organiserad alpin träning och tävling. Se <a href="#foreningar">Föreningar</a>.'),
        ("Passar backen nybörjare?", "Ja. Barnbacken har knapplift och en lätt nedfart. En lektion är ett tryggt sätt att lära sig bromsa, svänga och åka lift."),
        ("Finns det dricksvatten och toalett?", "Vattnet i backens värmestuga går inte att dricka. Toaletter finns. Dricksvatten finns i Sunnerstastugan vid Sunnerstagropen, som du passerar på väg till backen."),
        ("Var parkerar jag?", "Stor parkering vid infarten från Dag Hammarskjölds väg och en mindre parkering närmare Sunnerstastugan. Följ den skyltade tidsgränsen på plats."),
        ("Kan man boka hela backen eller liften?", 'Ja, via Uppsala kommuns bokningsservice: <a href="mailto:bokning@uppsala.se">bokning@uppsala.se</a> eller 018-727 13 90, vardagar 09.00–12.00.'),
        ("Vem driver den här sidan?", "Aktivt Uteliv publicerar sidan som en oberoende besöksguide. Uppsala kommun äger anläggningen och Uppsala Slalomklubb publicerar driftinformation och säljer liftkort."),
    ]
    body = f'''
<section class="hero" id="top">
  <img class="hero__img" src="{im}alpint-sol-1080.webp" srcset="{im}alpint-sol-640.webp 640w, {im}alpint-sol-1080.webp 1080w" sizes="100vw" alt="Skidåkare i solsken i en svensk slalombacke" fetchpriority="high">
  <div class="hero__in">
    <p class="eyebrow">Sunnerstaåsen · Uppsala</p>
    <h1>Skidåkning åtta kilometer från stan.</h1>
    <p class="lead">Status, öppettider, liftkort, skidhyra och skidskola för Sunnerstabacken, samlat på ett ställe.</p>
    <div class="cta">{btn("#status", "Se aktuell status")}{btn(f"{AU}/alpint/hyra/", "Boka skidutrustning", "ghost")}</div>
  </div>
</section>

<div class="facts" role="list">
  <div role="listitem"><b>3</b><span>backar</span></div>
  <div role="listitem"><b>2</b><span>liftar</span></div>
  <div role="listitem"><b>8 km</b><span>från centrum</span></div>
  <div role="listitem"><b>A–C</b><span>lätt till medelsvår</span></div>
</div>

<section class="sec" id="status" aria-labelledby="status-h">
  <div class="sec__head"><p class="eyebrow">Aktuellt i Sunnerstabacken</p><h2 id="status-h">Backen är stängd.</h2>
    <p>Senaste uppdatering 27 november 2026 kl. 08.35. Natursnö cirka 6 cm, snödjup i backarna cirka 0 cm. Status uppdateras när vädret ändras.</p></div>
  <ul class="status">{"".join(f'<li><span>{a}</span><b class="{"ok" if t == "Redo" else "off"}">{t}</b></li>' for a, t in slopes)}</ul>
  <p class="note">Läget kan ha ändrats sedan dess. Följ <a href="https://www.facebook.com/p/Sunnerstabacken-UAC-100063478006418/" target="_blank" rel="noopener">Sunnerstabacken UAC på Facebook</a> för dagsfärsk status.</p>
</section>

<section class="sec sec--tint" id="oppettider" aria-labelledby="tid-h">
  <div class="split">
    <div><p class="eyebrow">Säsongen 2026/2027</p><h2 id="tid-h">Öppettider</h2>
      <p>Säsongen har inte startat. Målet är att öppna runt 25 december, beroende på kyla och snöproduktion. Barnbacken öppnar först.</p>
      <p class="note">Tiderna kan ändras vid helgdagar, tävlingar, snöläge eller underhåll. Värmestugan följer backens tider men försäljningen kan stänga före sista liftåket.</p></div>
    <table class="tbl"><caption>Ordinarie tider (beslutade 23 november 2026)</caption>
      <tbody><tr><th scope="row">Måndag–torsdag</th><td>17.00–21.15</td></tr><tr><th scope="row">Fredag</th><td>17.00–20.00</td></tr><tr><th scope="row">Lördag–söndag</th><td>10.00–16.00</td></tr></tbody></table>
  </div>
</section>

<section class="sec" id="liftkort" aria-labelledby="lift-h">
  <div class="sec__head"><p class="eyebrow">Prislista 2026/2027</p><h2 id="lift-h">Liftkort i Sunnerstabacken</h2></div>
  <div class="split">
    <table class="tbl tbl--price"><caption>Priser enligt prisbesked 24 november 2026</caption>
      <thead><tr><th scope="col">Kort</th><th scope="col">Vuxen</th><th scope="col">Ungdom och 65+</th></tr></thead>
      <tbody><tr><th scope="row">Dag</th><td>240 kr</td><td>100 kr</td></tr><tr><th scope="row">Halvdag</th><td>160 kr</td><td>70 kr</td></tr>
      <tr><th scope="row">Kväll</th><td>160 kr</td><td>70 kr</td></tr><tr><th scope="row">Säsong</th><td>1 350 kr</td><td>900 kr</td></tr></tbody></table>
    <div class="card card--accent" id="sasongskort"><p class="eyebrow">Förköp till 15 december 2026</p><h3>Säsongskort till rabatterat pris</h3>
      <p class="price-big">945 kr <small>vuxen</small></p><p class="price-big">630 kr <small>ungdom och 65+</small></p>
      {btn("https://forms.gle/ArYrp7pCe2SXSxgp7", "Köp säsongskort", ext=True)}</div>
  </div>
  <div class="grid3 small">
    <div><h3>Åldersgrupper</h3><p>Vuxen: född 1963–2009. Ungdom och 65+: född 2010–2020 eller 1962 och tidigare. Barn födda 2021 eller senare behöver inget säsongskort.</p></div>
    <div><h3>Giltighet</h3><p>Lördagar och helgdagar med öppet 10.00–16.00 gäller dagkortet hela dagen och halvdagskortet 13.00–16.00. Kvällskortet gäller 17.00–21.15, och från 16.00 de dagar liften har öppet 10.00–20.00.</p></div>
    <div><h3>Så köper du</h3><p>Gå till Uppsala Slalomklubbs värmestuga vid Åsliften, välj dag, halvdag eller kväll och spara kortet under hela besöket. Det finns ingen onlineförsäljning av dag- och kvällskort.</p></div>
  </div>
</section>

<section class="sec sec--tint" id="pistkarta" aria-labelledby="pist-h">
  <div class="split split--img">
    <img src="{im}alpint-barn-640.webp" srcset="{im}alpint-barn-640.webp 640w, {im}alpint-barn-1200.webp 1200w" sizes="(min-width: 900px) 45vw, 100vw" alt="Barn som åker skidor i en liten backe" loading="lazy">
    <div><p class="eyebrow">Backarna</p><h2 id="pist-h">Tre backar och två liftar.</h2>
      <ul class="legend"><li><b class="pill pill--a">A</b>Barnbacken, lätt</li><li><b class="pill pill--b">B</b>Medelsvår</li><li><b class="pill pill--c">C</b>Stora backen</li></ul>
      <p>Backen har en knapplift och en ankarlift. Snökanoner, pistmaskin och kvällsbelysning gör lokal skidåkning möjlig när vädret tillåter.</p>
      <p class="note">Följ alltid skyltar och avspärrningar på plats.</p></div>
  </div>
</section>

<section class="sec" aria-labelledby="hist-h">
  <div class="sec__head"><p class="eyebrow">En liten backe med lång historia</p><h2 id="hist-h">Skidåkning på Sunnerstaåsen sedan 1950-talet.</h2>
    <p>Åsen har två vinterområden: Åsidan för slalom och snowboard, och Gropbacken på andra sidan för pulka och snowracer.</p></div>
  <ol class="timeline"><li><b>1952</b><span>Friluftsfrämjandets skidkurser för barn i Sunnersta finns dokumenterade.</span></li>
    <li><b>1957</b><span>Belysning gör kvällsåkning möjlig.</span></li>
    <li><b>I dag</b><span>Snökanoner, pistmaskin och kvällsbelysning, men öppningen kräver fortfarande kalla perioder.</span></li></ol>
  <p class="note"><b>Ska du åka pulka?</b> Använd Gropbacken, inte de preparerade skidbackarna.</p>
</section>

<section class="sec sec--dark" id="skidhyra" aria-labelledby="hyra-h">
  <div class="split split--img">
    <div><p class="eyebrow">Aktivt Uteliv · Sunnerstastugan</p><h2 id="hyra-h">Skiduthyrning vid Sunnerstastugan.</h2>
      <p>Hyr kompletta paket med skidor, pjäxor och stavar, eller hjälm, snowboard och enstaka delar. Personlig utprovning och egen skidverkstad på samma adress. Boka online så går det fortare på plats.</p>
      <div class="cta">{btn(f"{AU}/alpint/hyra/", "Boka skidor")}{btn(f"{AU}/alpint/hyra/sasongshyra/", "Säsongshyra", "ghost")}{btn(f"{AU}/verkstad/", "Skidverkstad", "ghost")}</div>
      <p class="note">Uppsala Slalomklubb hyr också ut alpinskidor i värmestugan vid Åsliften, men inte snowboards.</p></div>
    <img src="{im}skidutrustning-640.webp" srcset="{im}skidutrustning-640.webp 640w, {im}skidutrustning-1200.webp 1200w" sizes="(min-width: 900px) 45vw, 100vw" alt="Alpinskidor, hjälmar och stavar uppställda i snön" loading="lazy">
  </div>
</section>

<section class="sec" id="skidskola" aria-labelledby="skola-h">
  <div class="sec__head"><p class="eyebrow">Lär dig åka</p><h2 id="skola-h">Skidskola i Sunnerstabacken</h2></div>
  <div class="grid3">
    <article class="card"><p class="eyebrow">Aktivt Uteliv · vinter 2027</p><h3>Helgkurs för barn 6–12 år</h3><p class="price-big">1 249 kr</p>
      <p>90 minuters skidåkning på lördag och söndag, liftkort under lektionen ingår. Egen utrustning eller hyr separat.</p>
      <p class="small">Planerade starter: 2, 9, 16, 23 och 30 januari samt 6 och 13 februari, kl. 10.15. Hämta hyrutrustning minst 30 minuter före start.</p>
      {btn("https://www.tickettailor.com/events/aktivtuteliv/852867", "Boka kursen", ext=True)}</article>
    <article class="card"><p class="eyebrow">Uppsala Slalomklubb</p><h3>Slalomskola</h3><p class="price-big">700 kr <small>per barn</small></p>
      <p>För barn upp till 12 år som kan åka lift och ta sig ner själva. Planerad start i januari 2027, onsdagar 18.00–19.00 när backen är öppen.</p>
      <p class="small">Medlemskap tillkommer: 400 kr per person eller 600 kr per familj. Liftkort köps separat. Hjälm och ryggskydd krävs.</p>
      {btn("https://www.uslk.se/start/?ID=612066", "Till USLK", "ghost", ext=True)}</article>
    <article class="card"><p class="eyebrow">Friluftsfrämjandet Uppsala</p><h3>Skid- och snowboardskola</h3>
      <p>Undervisning i nivågrupper. Medlemskap krävs. Datum och priser för 2027 var inte publicerade vid kontrollen 23 november 2026.</p>
      {btn("https://www.friluftsframjandet.se/regioner/malardalen/lokalavdelningar/uppsala/var-verksamhet/alpin-med-skidskolor/", "Till Friluftsfrämjandet", "ghost", ext=True)}</article>
  </div>
  <p class="note">Fler kurser, snowboard och kurser för äldre barn och vuxna finns hos <a href="{AU}/alpint/kurser/">Aktivt Uteliv</a>.</p>
</section>

<section class="sec sec--tint" id="foreningar" aria-labelledby="for-h">
  <div class="sec__head"><p class="eyebrow">Hitta din förening i backen</p><h2 id="for-h">Föreningar</h2></div>
  <div class="grid2">
    <article class="card"><h3>Uppsala Crew IF</h3><p>Snowboard, freeski och parkåkning. Gemenskap, coachning, tävlingar och event i backen under vintern. Idéer om hopp och rails: Patrik, <a href="mailto:bostrom.patrik@gmail.com">bostrom.patrik@gmail.com</a>, <a href="tel:+46709597149">070-959 71 49</a>.</p>
      {btn("https://www.instagram.com/uppsalacrew/", "Instagram", "ghost", ext=True)}</article>
    <article class="card"><h3>Uppsala Slalomklubb</h3><p>Organiserad alpin träning och tävling för barn och unga. Åkarna ska kunna åka lift och ta sig ner själva. Inte en vanlig skidskola.</p>
      {btn("https://www.uslk.se/", "Till USLK", "ghost", ext=True)}</article>
  </div>
</section>

<section class="sec" id="forsta-besoket" aria-labelledby="forsta-h">
  <div class="sec__head"><p class="eyebrow">Första gången?</p><h2 id="forsta-h">Fyra steg till en bra dag.</h2></div>
  <ol class="steps"><li><b>Kolla status</b><span>Se att rätt backe och lift har öppet just den dagen.</span></li>
    <li><b>Boka utrustning</b><span>Förboka storlekar och hämta vid Sunnerstastugan.</span></li>
    <li><b>Köp liftkort</b><span>Dag-, halvdags- och kvällskort köps vid Åsliften.</span></li>
    <li><b>Börja lugnt</b><span>Starta i Barnbacken, bär hjälm och ta pauser.</span></li></ol>
</section>

<section class="sec sec--tint" aria-labelledby="serv-h">
  <div class="sec__head"><p class="eyebrow">Runt backen</p><h2 id="serv-h">Service runt backen</h2></div>
  <div class="grid3">
    <article class="card card--img"><img src="{im}stugan-vinter-640.webp" alt="Sunnerstastugan en vinterdag" loading="lazy"><h3>Café i Sunnerstastugan</h3><p>Våfflor, varm dryck och en varm paus på helger enligt aktuella tider.</p><a href="{AU}/cafe-sunnerstastugan/">Till caféet</a></article>
    <article class="card card--img"><img src="{im}stugan-detalj-640.webp" alt="Detalj från Sunnerstastugan i vinterskrud" loading="lazy"><h3>Skidverkstad</h3><p>Slipning, vallning, bindningsarbete och reparation av alpinutrustning på samma adress.</p><a href="{AU}/verkstad/">Till verkstaden</a></article>
    <article class="card card--img"><img src="{im}sunnerstagropen-640.webp" alt="Sunnerstagropen vintertid" loading="lazy"><h3>Värmestuga och grill</h3><p>Värmestuga och toaletter vid Åsliften. Vattnet där går inte att dricka. Grillplatser med ved enligt Uppsala kommun.</p></article>
  </div>
</section>

<section class="sec" id="hitta-hit" aria-labelledby="hitta-h">
  <div class="split">
    <div><p class="eyebrow">Hitta till Sunnerstabacken</p><h2 id="hitta-h">Dag Hammarskjölds väg 270, Uppsala.</h2>
      <p>Cirka åtta kilometer söder om centrum. Från Sunnerstastugan följer du gångvägen österut till liftområdet.</p>
      <div class="cta">{btn("https://www.google.com/maps/dir/?api=1&amp;destination=Dag%20Hammarskj%C3%B6lds%20v%C3%A4g%20270%2C%20756%2052%20Uppsala", "Vägbeskrivning", ext=True)}{btn("https://www.ul.se/", "Tidtabeller hos UL", "ghost", ext=True)}</div></div>
    <ul class="rows"><li><b>Bil</b><span>Stor parkering vid infarten från Dag Hammarskjölds väg och en mindre närmare Sunnerstastugan. Följ den skyltade tidsgränsen.</span></li>
      <li><b>Buss</b><span>Stadsbuss 8 stannar vid hållplatsen Sunnerstabacken nära infarten.</span></li>
      <li><b>Tillgänglighet</b><span>Parkering för rörelsehindrade enligt Destination Uppsala.</span></li></ul>
  </div>
</section>

<section class="sec sec--dark" id="boka-backen" aria-labelledby="boka-h">
  <div class="split">
    <div><p class="eyebrow">För grupper</p><h2 id="boka-h">Boka hela backen eller liften.</h2>
      <p>Bokning av liften eller anläggningen sköts av Uppsala kommuns bokningsservice, skilt från liftkort och skidhyra.</p></div>
    <ul class="rows"><li><b>E-post</b><span><a href="mailto:bokning@uppsala.se">bokning@uppsala.se</a> (helst först)</span></li>
      <li><b>Telefon</b><span><a href="tel:+46187271390">018-727 13 90</a>, måndag–fredag 09.00–12.00</span></li>
      <li><b>Utrustning och skidskola</b><span><a href="mailto:info@sunnerstabacken.se">info@sunnerstabacken.se</a> eller <a href="tel:+4618108804">018-10 88 04</a></span></li></ul>
  </div>
</section>

<section class="sec" id="faq" aria-labelledby="faq-h">
  <div class="split"><div><p class="eyebrow">Snabba svar före besöket</p><h2 id="faq-h">Vanliga frågor</h2>
    <p class="note">Priser enligt prisbesked 24 november 2026. Tider, dricksvatten och snöproduktion enligt försäsongsmötet 23 november 2026. Skidskolor kontrollerade 27 november 2026.</p></div>
  {faq(faqs, "faq-h")}</div>
</section>
'''
    write("sunnerstabacken", doc("sb", r, "Sunnerstabacken | Öppettider, liftkort och skidhyra i Uppsala",
                                 "Status, öppettider, liftkort, backar, skidhyra och skidskola i Sunnerstabacken, åtta kilometer söder om Uppsala centrum.",
                                 body, header, footer, "#12304a"))


# ---------------------------------------------------------------- Äventyrsskogen
COURSES = [
    ("gul", "Gul", "Hinderbana", "En lätt och lekfull första bana nära marken.", "Lätt", "Nära marken",
     "En lekfull start nära marken.", "Här möter du enkla balansmoment, skogsfigurer och en avslutande zipline. Gul passar barn, familjer och alla som klättrar för första gången.",
     ["Ekorren", "Ekollonet", "W-tunneln", "Djurväggen", "Larven", "Zigzag", "Zipline"], [("gul-krypgang", "Planerat moment: krypgången")], "#f2c230"),
    ("lila", "Lila", "Hinderbana", "Lite mer höjd, fler balansmoment och två ziplines.", "Lätt", "Lite höjd",
     "Mer balans och två ziplines.", "Lila passar dig som vill ha lite mer höjd och fler balansmoment. Banan börjar med släden och innehåller bland annat klätternät, stora fotsteg och två ziplines.",
     ["Släden", "Hängande H", "Klätternät", "Klik-klak", "Big Foot", "Stegklättring", "Två ziplines"], [("lila-sladen", "Planerat moment: släden")], "#8a5bc4"),
    ("orange", "Orange", "Hinderbana", "Mer variation och lite mer höjd, utan att vara en svår bana.", "Lätt till medel", "Lite höjd",
     "Mer variation och mer höjd.", "Här väntar bland annat svampar, klättervägg, tibetansk bro, tunnor och två ziplines. Orange passar dig som vill fortsätta efter de lättaste banorna.",
     ["Svamparna", "U-slingor", "Klättervägg", "Tibetansk bro", "Tunnorna", "White Mamba", "Två ziplines"], [("orange-svampar", "Planerat moment: svamparna"), ("orange-tunnor", "Planerat moment: tunnorna")], "#ec7a26"),
    ("vit", "Vit", "Hinderbana", "En högre bana som kräver lite mer mod och teknik.", "Medel", "Högt",
     "Högre och mer utmanande.", "Slackline, nät, repfönster och hängande moment gör banan varierad och lagom utmanande. Vit är nästa steg för dig som vill klättra högre.",
     ["Slackline", "U-nät", "Repfönster", "Klättergardiner", "Hängande vågor", "Hängande fladdermus", "Två ziplines"], [("vit-vaggang", "Planerat moment: väggången"), ("vit-rektanglar", "Planerat moment: rektanglarna")], "#e9e4d8"),
    ("rod", "Röd", "Hinderbana", "Parkens högsta och mest krävande hinderbana.", "Utmanande", "Mycket högt",
     "Parkens största hinderutmaning.", "Här behövs mer styrka, koncentration och smidighet, men banan ska fortfarande vara rolig och möjlig att klara.",
     ["Brädbro", "Stigbyglar", "Stairway to heaven", "Hängande X&O", "Nätpyramid", "Gångnät", "Tre ziplines"], [("rod-pyramider", "Planerat moment: pyramiderna"), ("rod-stockar", "Planerat moment: stockgången")], "#d23c2f"),
    ("gron-zipline", "Grön Zipline", "Ziplinebana", "Fem ziplines genom skogen, med en hängbro som enda hinder.", "Lätt", "Högt",
     "Zipline genom skogen.", "Momenten är enkla, medan höjden och farten ger rejält med pirr. Grön Zipline passar dig som framför allt vill åka zipline.",
     ["Fem ziplines", "Hängbro", "Tät skog", "Snabba växlingar"], [("gron-zipline-foto", "Zipline mellan träden")], "#4f9a4a"),
    ("stora-zipline", "Stora Zipline", "Ziplinebana", "Elva ziplines genom området och över Sunnerstaåsen.", "Lätt", "Maximalt pirr",
     "Zipline över Sunnerstaåsen.", "Turen avslutas med en cirka 300 meter lång zipline ner mot Sunnerstastugan. Banan är tekniskt ganska lätt, men höjden och längden ger rejält med pirr.",
     ["Elva ziplines", "Tre hängbroar", "Två trappor", "Tre skorstenar", "Avslutande zipline cirka 300 meter"], [("stora-skorsten", "Planerat moment: skorstenen")], "#1f6b46"),
]
AS_NAV = [("banor/", "Banor"), ("priser/", "Priser"), ("grupper/", "Grupper"), ("planera-besoket/", "Planera besöket"), ("oppettider/", "Öppettider")]
PRICES = [("4–5 år", "Mini", "195 kr", "Begränsad bantillgång"), ("6–8 år", "Barn", "315 kr", "Medföljande vuxen kan krävas"),
          ("9–14 år", "Junior", "395 kr", "Bantillgång enligt slutliga regler"), ("15–64 år", "Vuxen", "445 kr", "Preliminärt ordinarie pris"),
          ("65+", "Senior", "375 kr", "Legitimation kan behövas")]


def as_header(r, cur):
    links = "".join(f'<a href="{r}{u}"{" aria-current=\"page\"" if cur == u else ""}>{t}</a>' for u, t in AS_NAV)
    return f'''<header class="hd">
  <div class="hd__in">
    <a class="logo" href="{r}"><img src="{r}../assets/img/aventyrsskogen-rund.svg" alt="" width="36" height="36">Äventyrsskogen</a>
    <nav class="nav" aria-label="Huvudmeny">{links}</nav>
    <a class="btn btn--primary btn--sm hd__cta" href="{r}boka/">Få förtur</a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="asnav" data-menu>Meny</button>
  </div>
  <nav class="nav-m" id="asnav" hidden aria-label="Meny">{links}<a href="{r}boka/">Få förtur</a></nav>
</header>'''


def as_footer(r):
    return f'''<footer class="ft">
  <div class="ft__in">
    <div><p class="ft__brand">Äventyrsskogen</p><p>Vid Sunnerstastugan på Sunnerstaåsen, cirka 8 km söder om centrala Uppsala.</p><p>Smygpremiär planeras 2027.</p></div>
    <div><p class="ft__h">Parken</p><p>{"<br>".join(f'<a href="{r}{u}">{t}</a>' for u, t in AS_NAV)}</p></div>
    <div><p class="ft__h">En hel dag i Sunnersta</p><p><a href="{AU}/">Aktivt Uteliv: paddling, MTB och mer</a><br><a href="{AU}/cafe-sunnerstastugan/">Café i Sunnerstastugan</a><br><a href="{r}../sunnerstabacken/">Sunnerstabacken</a></p></div>
  </div>
  <p class="ft__note">Parken är under uppbyggnad. Priser, regler, banbehörighet och tider är preliminära och kan ändras före öppningen.</p>
</footer>'''


def course_card(r, c, i):
    slug, name, kind, short, lvl, height, *_ , color = c
    return f'''<a class="course" href="{r}banor/{slug}/" style="--c:{color}">
  <span class="course__no">{i:02d}</span><span class="course__kind">{kind}</span>
  <span class="course__name">{name}</span><span class="course__txt">{short}</span>
  <span class="course__meta"><span>Teknik: {lvl}</span><span>Höjd: {height}</span></span></a>'''


def prices_html(full):
    return "".join(f'''<div class="pcard"><span class="pcard__age">{a}</span><span class="pcard__name">{n}</span><span class="pcard__price">{p}</span>
      <span class="pcard__dur">3 timmar · preliminärt</span>{f'<span class="pcard__note">{x}</span>' if full else ""}</div>''' for a, n, p, x in PRICES)


def premiere_band(r):
    return f'''<section class="sec sec--dark band-cta"><div class="band-cta__in"><div><p class="eyebrow">Få besked först</p>
  <h2>Biljetterna släpps senare.</h2><p>Anmäl dig till premiärlistan så berättar vi när priser, villkor och de första tiderna är klara.</p></div>
  {btn(f"{r}boka/", "Få förtur till smygpremiären")}</div></section>'''


def as_home():
    r = ""
    im = "img/"
    body = f'''
<section class="hero hero--as">
  <img class="hero__img" src="{im}hero.webp" alt="Klättrare i sele på en hinderbana högt upp bland tallarna" fetchpriority="high">
  <div class="hero__in">
    <p class="eyebrow">Sunnerstaåsen · Uppsala · Smygpremiär planeras 2027</p>
    <h1>Klättra och flyg genom skogen.</h1>
    <p class="lead">Äventyrsskogen öppnar på Sunnerstaåsen i Uppsala 2027. Börja på en lätt bana nära marken och fortsätt mot mer höjd, fart och zipline.</p>
    <div class="cta">{btn("boka/", "Få förtur till smygpremiären")}{btn("banor/", "Upptäck banorna", "ghost")}</div>
  </div>
</section>
<div class="facts" role="list">
  <div role="listitem"><b>7</b><span>banor totalt</span></div>
  <div role="listitem"><b>≈ 80</b><span>planerade hinder</span></div>
  <div role="listitem"><b>&gt; 850 m</b><span>planerad zipline</span></div>
  <div role="listitem"><b>≈ 300 m</b><span>avslutande zipline</span></div>
</div>
<p class="facts__note">Parken är under uppbyggnad. Uppgifterna kan justeras före öppningen.</p>

<section class="sec" aria-labelledby="banor-h">
  <div class="sec__head"><p class="eyebrow">Välj ditt äventyr</p><h2 id="banor-h">Sju banor för olika nivåer.</h2>
    <p>Fem hinderbanor och två ziplinebanor. Börja lugnt nära marken eller välj mer höjd, fart och pirr.</p></div>
  <div class="courses">{"".join(course_card(r, c, i + 1) for i, c in enumerate(COURSES))}</div>
</section>

<section class="sec sec--dark" aria-labelledby="zip-h">
  <div class="split split--img">
    <div><p class="eyebrow">Parkens längsta ziplinebana</p><h2 id="zip-h">300 meter zipline.</h2>
      <p>Själva banan är inte tekniskt svår, men höjden och längden ger rejält med pirr. Stora Zipline avslutas ner mot Sunnerstastugan.</p>
      <p><b>Trygghet genom hela äventyret.</b> Med Saferoller är du kontinuerligt kopplad till säkerhetsvajern genom hela banan.</p>
      <div class="cta">{btn("banor/stora-zipline/", "Om Stora Zipline")}</div></div>
    <img src="{im}zipline-300m.webp" alt="Ziplineåkare som vinkar mot kameran högt över trädtopparna" loading="lazy" class="img-tall">
  </div>
</section>

<section class="sec" aria-labelledby="vem-h">
  <div class="sec__head"><p class="eyebrow">En park för fler</p><h2 id="vem-h">Vem tar du med?</h2></div>
  <div class="chips">{"".join(f'<a class="chip" href="grupper/">{t}</a>' for t in ["Familjen", "Företaget", "Skolan", "Föreningen", "Barnkalaset", "Möhippan och svensexan"])}</div>
</section>

<section class="sec sec--tint" aria-labelledby="pris-h">
  <div class="sec__head"><p class="eyebrow">Preliminär prisbild 2027</p><h2 id="pris-h">Tre timmar. Ett stort äventyr.</h2>
    <p>Priserna kan ändras innan bokningen öppnar. Enligt nuvarande plan ingår sele, hjälm och säkerhetsgenomgång. Besökare som inte klättrar går in gratis.</p></div>
  <div class="pcards">{prices_html(False)}</div>
  <div class="cta">{btn("priser/", "Se hela prisbilden", "ghost")}</div>
</section>

<section class="sec" aria-labelledby="namn-h">
  <div class="split split--img">
    <img src="{im}karta-stora-zipline-900.webp" srcset="{im}karta-stora-zipline-900.webp 900w, {im}karta-stora-zipline-1600.webp 1600w" sizes="(min-width: 900px) 50vw, 100vw" alt="Banillustration för Stora Zipline med alla moment och sträckning" loading="lazy">
    <div><p class="eyebrow">Omröstningen är öppen</p><h2 id="namn-h">Vad ska banorna heta?</h2>
      <p>Hjälp till att döpa alla sju banor. Välj ett förslag eller skicka in ett eget, och dela gärna omröstningen så att fler kan vara med och bestämma.</p>
      {btn(f"{AS_ORIG}/banor/", "Rösta på banornas namn", ext=True)}</div>
  </div>
</section>

<section class="sec sec--tint" aria-labelledby="dag-h">
  <div class="sec__head"><p class="eyebrow">Klättringen är bara början</p><h2 id="dag-h">En hel dag i Sunnersta.</h2>
    <p>Fortsätt äventyret med mat, paddling, MTB, bastu och café vid Sunnerstastugan.</p></div>
  <div class="cta">{btn(f"{AU}/", "Aktiviteter och utrustning", "ghost")}{btn(f"{AU}/cafe-sunnerstastugan/", "Mat, bastu och Sunnerstastugan", "ghost")}</div>
</section>
{premiere_band(r)}'''
    write("aventyrsskogen", doc("as", "../", "Höghöjdsbana och zipline i Uppsala | Äventyrsskogen",
                                "Klättra höghöjdsbanor och åk zipline på Sunnerstaåsen i Uppsala. Sju banor för barn, familjer, grupper och företag. Planerad premiär 2027.",
                                body, as_header(r, ""), as_footer(r), "#183326"))


def as_page(path, cur, title, desc, eyebrow, h1, lead, inner):
    depth = path.count("/") + 1
    r = "../" * depth
    body = f'''<section class="phead"><div class="phead__in"><p class="eyebrow">{eyebrow}</p><h1>{h1}</h1>{f'<p class="lead">{lead}</p>' if lead else ""}</div></section>
{inner}{premiere_band(r)}'''
    write(f"aventyrsskogen/{path}", doc("as", r + "../", title, desc, body, as_header(r, cur), as_footer(r), "#183326"))


def as_subpages():
    # Banor
    rows = []
    for i, c in enumerate(COURSES):
        slug, name, kind, short, lvl, height, h2, txt, moments, photos, color = c
        rows.append(f'''<article class="cview" style="--c:{color}">
  <img src="../img/karta-{slug}-900.webp" srcset="../img/karta-{slug}-900.webp 900w, ../img/karta-{slug}-1600.webp 1600w" sizes="(min-width: 900px) 55vw, 100vw" alt="Banillustration för {name}" loading="lazy">
  <div><p class="eyebrow">{kind} · bana {i + 1:02d}</p><h2>{name}</h2><p>{short}</p>
    <dl class="scales"><div><dt>Teknisk nivå</dt><dd>{lvl}</dd></div><div><dt>Höjd och pirr</dt><dd>{height}</dd></div></dl>
    <p class="small">Några moment: {" · ".join(e(m) for m in moments[:4])}</p>
    <a class="btn btn--ghost" href="{slug}/">Upptäck banan</a></div></article>''')
    inner = f'''<section class="sec">{"".join(rows)}</section>
<section class="sec sec--tint"><div class="split"><div><p class="eyebrow">Två skalor ger en tydligare bild</p><h2>Högt behöver inte vara svårt.</h2></div>
  <p>En bana kan vara lätt att genomföra men ändå ge rejält med pirr. Därför visar vi teknisk nivå och höjdkänsla var för sig.</p></div></section>'''
    as_page("banor", "banor/", "Sju klätterbanor och ziplines | Äventyrsskogen",
            "Jämför Äventyrsskogens fem hinderbanor och två ziplinebanor i Uppsala. Se nivå, höjd och moment och hitta en bana som passar.",
            "Fem hinderbanor och två ziplinebanor", "Sju banor. Från marken till trädtopparna.", "Se nivå, höjd och planerade moment för varje bana.", inner)

    for i, c in enumerate(COURSES):
        slug, name, kind, short, lvl, height, h2, txt, moments, photos, color = c
        nxt = COURSES[(i + 1) % len(COURSES)]
        pics = "".join(f'<figure><img src="../../img/{f}.webp" alt="{e(cap)}" loading="lazy"><figcaption>{e(cap)}</figcaption></figure>' for f, cap in photos)
        inner = f'''<section class="sec" style="--c:{color}">
  <figure class="map"><a href="../../img/karta-{slug}-1600.webp"><img src="../../img/karta-{slug}-900.webp" srcset="../../img/karta-{slug}-900.webp 900w, ../../img/karta-{slug}-1600.webp 1600w" sizes="(min-width: 1100px) 1100px, 100vw" alt="Komplett banillustration för {name} med moment och banans sträckning"></a>
    <figcaption>Komplett banillustration · källa: Äventyrsskogens kundkarta 2026 · tryck för att öppna stort</figcaption></figure>
  <div class="split"><div><p class="eyebrow">Upplevelsen</p><h2>{h2}</h2><p>{txt}</p></div>
    <div><dl class="scales"><div><dt>Teknisk nivå</dt><dd>{lvl}</dd></div><div><dt>Höjd och pirr</dt><dd>{height}</dd></div>
      <div><dt>Ålder och längd</dt><dd>Publiceras före öppning</dd></div><div><dt>Tidsåtgång</dt><dd>Publiceras före öppning</dd></div></dl>
      <h3>Moment som planeras</h3><ul class="tags">{"".join(f"<li>{e(m)}</li>" for m in moments)}</ul></div></div>
</section>
<section class="sec sec--tint"><div class="sec__head"><p class="eyebrow">Några av momenten</p><h2>Några moment i {name}.</h2>
  <p>Bilderna visar exempel på moment som planeras för banan. Det färdiga utförandet kan ändras under bygget.</p></div><div class="pics">{pics}</div></section>
<section class="sec"><div class="split"><div><p class="eyebrow">Omröstningen är öppen</p><h2>Vad ska {name} heta?</h2><p>Välj ett förslag eller skicka in ett eget på Äventyrsskogens omröstning. En röst per bana och dygn.</p>
  {btn(f"{AS_ORIG}/banor/{slug}/", "Rösta om namnet", ext=True)}</div>
  <a class="next" href="../{nxt[0]}/" style="--c:{nxt[10]}"><span>Nästa bana</span><b>{nxt[1]}</b></a></div></section>'''
        as_page(f"banor/{slug}", "banor/", f"{name} – {kind.lower()} | Äventyrsskogen",
                f"{short} Se nivå, planerade moment och banillustration inför öppningen i Uppsala 2027.",
                f"{kind} · bana {i + 1:02d}", name, short, inner)

    # Priser
    groups = [("Skolan", "275 kr per elev", "Vardag, minst 20 deltagare. Heldagsförslag 645 kr per elev."),
              ("Föreningen", "295 kr per person", "Ungdomsförening på vardag. Helg: planerad grupprabatt 10 procent."),
              ("Företaget", "425 kr exklusive moms", "Per person, minst 15. Utanför öppettid: planerat minimipris 8 500 kr."),
              ("Möhippan och svensexan", "795 kr per paket", "Klättring och Gropens Mästare. Huvudpersonen gratis vid tio betalande."),
              ("Barnkalaset", "från 2 995 kr", "Planerat för upp till tio deltagare. Plats för kalaset och servering kan läggas till."),
              ("Företagsdagen", "från 895 kr exklusive moms", "Aktivitet och mat. Boka hela parken preliminärt från 25 000 kr.")]
    inner = f'''<section class="sec"><div class="sec__head"><p class="eyebrow">Entré till parken</p><h2>Tre timmars klättring.</h2>
  <p>Enligt nuvarande plan ingår sele, hjälm och säkerhetsgenomgång. Besökare som inte klättrar går in gratis.</p></div><div class="pcards">{prices_html(True)}</div></section>
<section class="sec sec--tint"><div class="sec__head"><p class="eyebrow">Mer av dagen</p><h2>Rabatter och heldagspaket.</h2></div><div class="grid3">
  <div class="card"><p class="eyebrow">Familjen</p><p class="price-big">10 procent</p><p>Planerad familjerabatt. 15 procent på vardagar för minst fyra personer, varav minst en vuxen och ett barn.</p></div>
  <div class="card"><p class="eyebrow">Besök nummer två</p><p class="price-big">20 procent</p><p>Planerad återbesöksrabatt inom 30 dagar på utvalda tider.</p></div>
  <div class="card"><p class="eyebrow">Heldagsäventyret</p><p class="price-big">649–849 kr</p><p>Tre timmars klättring, lunch och cirka 90 minuters ytterligare aktivitet. Inte obegränsad klättring.</p></div></div></section>
<section class="sec"><div class="sec__head"><p class="eyebrow">Grupper</p><h2>Priser för grupper.</h2>
  <p>Konsumentpriser visas inklusive moms. Företag och offentlig sektor visas exklusive moms. Samtliga belopp är preliminära.</p></div>
  <div class="grid3">{"".join(f'<div class="card"><h3>{n}</h3><p class="price-big">{p}</p><p>{t}</p><a href="../grupper/">Planera gruppen</a></div>' for n, p, t in groups)}</div></section>'''
    as_page("priser", "priser/", "Priser för höghöjdsbana 2027 | Äventyrsskogen",
            "Se preliminära priser för tre timmars klättring i Äventyrsskogen, familjerabatter, återbesök och gruppaktiviteter i Uppsala.",
            "Priserna är preliminära", "Priser 2027", "Slutliga priser, åldersgränser, banbehörighet och villkor publiceras före biljettförsäljningen.", inner)

    # Grupper
    gr = [("Företag", "Skapa en heldag med klättring, Gropens Mästare, möte, mat, bastu, MTB eller paddling."),
          ("Skolor", "Rörelse, samarbete och friluftsliv i ett upplägg som fungerar för både elever och medföljande vuxna."),
          ("Föreningar", "En aktiv avslutning eller lagdag med utmaningar på flera nivåer."),
          ("Barnkalas", "Ett äventyrskalas som är enkelt att planera. Vi hjälper er med information om vuxna, mat, kläder och säkerhet."),
          ("Möhippa och svensexa", "Kombinera klättring och zipline med paddling, bastu, grill eller Gropens Mästare."),
          ("Privata grupper", "Boka egen tid för ett större sällskap. Vi anpassar upplägget efter gruppens önskemål och förutsättningar.")]
    inner = f'''<section class="sec"><div class="grid3">{"".join(f'<article class="card"><span class="course__no">{i + 1:02d}</span><h2 class="h3">{t}</h2><p>{x}</p>{btn(f"{AS_ORIG}/grupper/", "Skicka förfrågan", "ghost", ext=True)}</article>' for i, (t, x) in enumerate(gr))}</div></section>
<section class="sec sec--tint"><div class="sec__head"><p class="eyebrow">Klättringen är början</p><h2>En heldag i Sunnersta.</h2></div>
  <div class="chips">{"".join(f'<span class="chip">{t}</span>' for t in ["Höghöjdspark", "Mat och fika", "Gropens Mästare", "MTB", "Paddling", "Bastu"])}</div>
  <div class="cta">{btn("../priser/", "Se gruppriser", "ghost")}</div></section>'''
    as_page("grupper", "grupper/", "Företagsevent och gruppaktiviteter i Uppsala | Äventyrsskogen",
            "Planera klättring, zipline, mat och fler aktiviteter för företag, skolor, föreningar, barnkalas och privata grupper i Uppsala.",
            "Grupper och event", "Klättring för hela gruppen.", "Företag, skolor, föreningar och andra grupper kan anmäla intresse redan innan parken har öppnat.", inner)

    # Planera besöket
    pl = [("Hitta hit", "Äventyrsskogen ligger vid Sunnerstastugan i Sunnerstaåsen, cirka åtta kilometer söder om centrala Uppsala. Här är det nära till platsen där Fyrisån mynnar i Ekoln, Mälarens nordligaste vik."),
          ("Bil och parkering", "Det finns gott om parkeringsplatser i direkt anslutning till Sunnerstastugan och Sunnerstaåsen."),
          ("Buss", "Gröna stadsbussen linje 8 går till Sunnersta. Regionbuss 101 stannar vid Sunnerstabacken. Kontrollera alltid aktuell avgång i UL-appen."),
          ("Elsparkcykel", "Vi arbetar för att elsparkcykelzonerna ska utökas till Sunnerstastugan. Kontrollera i operatörens app om det går att avsluta resan här."),
          ("Kläder och skor", "Välj kläder för rörelse och väder. Slutliga utrustningsråd publiceras tillsammans med deltagarinformationen."),
          ("Säkerhet", "Alla deltagare får en säkerhetsgenomgång före klättringen. Med Saferoller är du kontinuerligt kopplad till säkerhetsvajern genom hela banan."),
          ("Mat och dryck", "Sunnerstastugan ligger nära parken med café, grill och möjlighet till mat för grupper."),
          ("Tillgänglighet", "Detaljer om parkens tillgänglighet, markförhållanden och stöd för olika behov verifieras före öppningen."),
          ("Väder", "Information om vind, åska, regn och ombokning publiceras före öppningen.")]
    inner = f'''<section class="sec"><ol class="rows rows--num">{"".join(f"<li><b>{t}</b><span>{x}</span></li>" for t, x in pl)}</ol></section>
<section class="sec sec--tint"><div class="split split--img"><img src="../img/rod-pyramider.webp" alt="Höga nätpyramider mellan träden på den röda banan" loading="lazy">
  <div><p class="eyebrow">Utrustad för äventyret</p><h2>Tryggt från mark till trädtopp.</h2><p>Sele, hjälm och en tydlig genomgång ingår i planeringen. Saferoller följer säkerhetsvajern kontinuerligt genom banan.</p>
  <ul class="checks"><li>Utrustningen görs redo inför varje klättring</li><li>Kontinuerligt säkerhetssystem med Saferoller</li></ul></div></div></section>'''
    as_page("planera-besoket", "planera-besoket/", "Planera besöket | Äventyrsskogen Uppsala",
            "Inför besöket i Äventyrsskogen: resväg, parkering, buss, kläder, mat, säkerhet och praktisk information om Sunnerstaåsen i Uppsala.",
            "Inför besöket", "Planera besöket.", "Resväg, parkering, kläder, mat och säkerhet.", inner)

    # Öppettider
    st = [("Smygpremiär", "En smygpremiär planeras 2027. Datumet är ännu inte bestämt och meddelas när allt är klart."),
          ("Första säsongen", "Öppettider och tider för gruppbesök publiceras när premiärdatumet är klart."),
          ("Sommarlov", "Efter öppningen är ambitionen att hålla öppet dagligen under sommarlovet. Exakta tider meddelas senare."),
          ("Höst och vinter", "Begränsat schema och gruppförfrågningar även utanför ordinarie öppettid.")]
    inner = f'''<section class="sec"><div class="sec__head"><p class="eyebrow">Så planerar vi säsongen</p><h2>Säsongen tar form. Öppettider kommer.</h2></div>
  <ol class="steps">{"".join(f"<li><b>{t}</b><span>{x}</span></li>" for t, x in st)}</ol>
  <p class="note">Tiderna är preliminära och går ännu inte att boka.</p></section>
<section class="sec sec--tint"><div class="split"><div><p class="eyebrow">Anmäl intresse redan nu</p><h2>Planerar du för en grupp?</h2>
  <p>Företag, skolor, föreningar och andra grupper kan anmäla intresse även innan parken har öppnat för vanliga besök.</p></div>
  <div class="cta">{btn("../grupper/", "Läs om gruppbokning", "ghost")}</div></div></section>'''
    as_page("oppettider", "oppettider/", "Öppettider och premiär 2027 | Äventyrsskogen",
            "Smygpremiär planeras 2027 på Sunnerstaåsen i Uppsala. Datum meddelas senare. Få tidiga besked via nyhetsbrev och anmäl dig till biljettförtur.",
            "Aktuell status", "Smygpremiär planeras 2027.", "Datumet är ännu inte bestämt. Få tidiga besked via nyhetsbrevet, biljettförtur och sociala medier.", inner)

    # Boka
    bq = [("Är föranmälan en biljett?", "Nej. Du visar bara att du vill få information och förtur när bokningen öppnar. Ingen plats reserveras och ingen betalning görs.")]
    inner = f'''<section class="sec"><div class="split"><div class="card card--accent"><p class="eyebrow">Föranmälan 2027</p><h2 class="h3">Äventyrsskogen, Sunnerstaåsen</h2>
  <ul class="checks"><li>Smygpremiär 2027, datum meddelas senare</li><li>Fem hinderbanor</li><li>Två ziplinebanor</li><li>Cirka tre timmars äventyr</li></ul>
  {btn(f"{AS_ORIG}/boka/", "Öppna föranmälan", ext=True)}<p class="small">Kostnadsfritt · ingen betalning · avsluta när du vill</p></div>
  <div><p class="eyebrow">Tre enkla steg</p><h2>Säkra din plats längst fram.</h2>
  <ol class="steps steps--col"><li><b>Öppna föranmälan</b><span>Formuläret för biljettförtur finns på Äventyrsskogens bokningssida.</span></li>
    <li><b>Ange din e-post</b><span>Fyll i adressen där du vill få information om biljettsläpp, smygpremiär och nya tider. Du väljer själv om du också vill ha nyhetsbrevet.</span></li>
    <li><b>Boka när det släpps</b><span>När biljetterna är klara väljer du datum, tid och deltagare och slutför bokningen.</span></li></ol></div></div></section>
<section class="sec sec--tint"><div class="split"><div><p class="eyebrow">Det här väntar</p><h2>Från första steget till fullt skogsflyg.</h2>
  <p>Fem hinderbanor och två ziplinebanor skapar en naturlig resa från marknära balans till höjd, fart och parkens långa final.</p>{btn("../banor/", "Upptäck alla sju banor", "ghost")}</div>
  <dl class="scales"><div><dt>Tid i parken</dt><dd>Cirka tre timmar</dd></div><div><dt>Utrustning</dt><dd>Sele och hjälm planeras ingå</dd></div>
  <div><dt>Säkerhet</dt><dd>Genomgång före klättring</dd></div><div><dt>Plats</dt><dd>Sunnerstaåsen i Uppsala</dd></div></dl></div></section>
<section class="sec"><div class="split"><div><p class="eyebrow">Bra att veta</p><h2>Innan du föranmäler dig.</h2></div>{faq(bq, "bq")}</div></section>'''
    as_page("boka", "", "Boka höghöjdsbana och zipline | Äventyrsskogen",
            "Föranmäl dig till Äventyrsskogen och få förtur när biljetterna till smygpremiären och säsongen 2027 släpps.",
            "Föranmälan är öppen", "Ditt äventyr börjar här.", "Föranmäl dig och få förtur när de första biljetterna släpps. Det tar mindre än en minut och är inte en bindande bokning.", inner)


if __name__ == "__main__":
    sunnerstabacken()
    as_home()
    as_subpages()
    print("Byggde Sunnerstabacken (1 sida) och Äventyrsskogen (14 sidor)")
