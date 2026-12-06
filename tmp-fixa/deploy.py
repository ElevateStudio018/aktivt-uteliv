"""Tillfälligt: byter rubriktypsnitt på Sunnerstabacken och Sunnerstastugan och bygger delsajterna. Tas bort efter körning."""
import hashlib, re, subprocess, sys, time, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
CDN = "https://cdn.jsdelivr.net/npm/"
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
FONTS = [  # målfil, källa, början på sha256
    ("barlow-condensed.woff2", "@fontsource/barlow-condensed@5.3.1/files/barlow-condensed-latin-700-normal.woff2", "3787a5a419171630"),
    ("josefin-sans.woff2", "@fontsource-variable/josefin-sans@5.3.1/files/josefin-sans-latin-wght-normal.woff2", "21efe1559a026f9a"),
]
SWAP = [  # ändringar i generatorn
    ('HEAD_FONT = {"bricolage": "bricolage", "stuga": "fraunces", "skog": "lilita-one"}',
     'HEAD_FONT = {"backe": "barlow-condensed", "stuga": "josefin-sans", "skog": "lilita-one"}'),
    ('ld=None, font="bricolage", og_img=""', 'ld=None, font="backe", og_img=""'),
]
BUILT = [  # fil efter ändring och bygge, början på sha256
    ("src/build_extra.py", "26e3d0bc03db9d67"), ("assets/css/sub.css", "b70d7e7a5e8d3ced"), ("assets/fonts/KALLOR.txt", "7fa2a23447dfe472"),
    ("sunnerstabacken/index.html", "052c7f0f449c744e"), ("sunnerstastugan/index.html", "a04a1e7a99b9e522"),
    ("aventyrsskogen/index.html", "78a11813cfdc80f5"), ("aventyrsskogen/banor/index.html", "0c345a89b3d39dc8"),
    ("aventyrsskogen/grupper/index.html", "b7be7c954707b1c1"), ("aventyrsskogen/besok/index.html", "bdd847a3c5078fa9"),
]


def get(url, sha):
    err = None
    for _ in range(6):
        try:
            data = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=90).read()
            got = hashlib.sha256(data).hexdigest()
            assert got.startswith(sha), f"fel innehåll från {url}: {got[:16]}"
            return data
        except Exception as x:
            err = x
            time.sleep(4)
    raise SystemExit(f"kunde inte hämta {url}: {err}")


def ed(path, script):
    """Kör ett ed-skript (diff -e) på en fil. Kommandona kommer nedifrån och upp, så radnumren håller."""
    lines = (ROOT / path).read_text(encoding="utf-8").split("\n")
    s = (HERE / script).read_text(encoding="utf-8").split("\n")
    i = 0
    while i < len(s):
        cmd = s[i]
        i += 1
        if not cmd:
            continue
        m = re.fullmatch(r"(\d+)(?:,(\d+))?([acd])", cmd)
        a, b, new = int(m[1]), int(m[2] or m[1]), []
        if m[3] in "ac":
            while s[i] != ".":
                new.append(s[i])
                i += 1
            i += 1
        if m[3] == "a":
            lines[a:a] = new
        else:
            lines[a - 1:b] = new
    (ROOT / path).write_text("\n".join(lines), encoding="utf-8")


fonts = ROOT / "assets/fonts"
for name, src, sha in FONTS:
    (fonts / name).write_bytes(get(CDN + src, sha))
    print("typsnitt", name)
for old in ("bricolage.woff2", "fraunces.woff2"):
    (fonts / old).unlink()
(fonts / "KALLOR.txt").write_text(
    "Typsnitten i den här mappen (latin, woff2) kommer från Fontsource 5.3.1 via cdn.jsdelivr.net.\n"
    "Archivo, Barlow Condensed, Josefin Sans och Lilita One är licensierade under SIL Open Font License 1.1:\n"
    "https://openfontlicense.org\n", encoding="utf-8")

gen = ROOT / "src/build_extra.py"
text = gen.read_text(encoding="utf-8")
for a, b in SWAP:
    assert text.count(a) == 1, a
    text = text.replace(a, b)
gen.write_text(text, encoding="utf-8")
ed("assets/css/sub.css", "css.ed")
subprocess.run([sys.executable, str(gen)], check=True)
for f, sha in BUILT:
    got = hashlib.sha256((ROOT / f).read_bytes()).hexdigest()
    assert got.startswith(sha), f"{f}: {got[:16]} i stället för {sha}"
print("allt stämmer")
