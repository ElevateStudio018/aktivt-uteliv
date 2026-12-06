"""Tillfälligt: byter rubriktypsnitt på Sunnerstabacken till Outfit och bygger delsajterna. Tas bort efter körning."""
import hashlib, re, subprocess, sys, time, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
CDN = "https://cdn.jsdelivr.net/npm/"
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
FONTS = [  # målfil, källa, början på sha256
    ("outfit.woff2", "@fontsource-variable/outfit@5.3.1/files/outfit-latin-wght-normal.woff2", "6c18d579fd87c377"),
]
SWAP = [  # ändringar i generatorn
    ('"backe": "barlow-condensed"', '"backe": "outfit"'),
]
BUILT = [  # fil efter ändring och bygge, början på sha256
    ("src/build_extra.py", "1e4dc4b10d7e20b9"), ("assets/css/sub.css", "a8c50ef30bf34ad3"),
    ("assets/fonts/KALLOR.txt", "c791fdddb9d224a2"), ("sunnerstabacken/index.html", "30453dcec1418de7"),
    ("sunnerstastugan/index.html", "a04a1e7a99b9e522"), ("aventyrsskogen/index.html", "78a11813cfdc80f5"),
    ("aventyrsskogen/banor/index.html", "0c345a89b3d39dc8"), ("aventyrsskogen/grupper/index.html", "b7be7c954707b1c1"),
    ("aventyrsskogen/besok/index.html", "bdd847a3c5078fa9"),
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
(fonts / "barlow-condensed.woff2").unlink()
(fonts / "KALLOR.txt").write_text(
    "Typsnitten i den här mappen (latin, woff2) kommer från Fontsource 5.3.1 via cdn.jsdelivr.net.\n"
    "Archivo, Josefin Sans, Lilita One och Outfit är licensierade under SIL Open Font License 1.1:\n"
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
