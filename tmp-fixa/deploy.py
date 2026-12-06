"""Tillfälligt: lägger in typsnitt, gör lättare mobilfilmer, ändrar generator och stilmall och bygger delsajterna. Tas bort efter körning."""
import hashlib, json, re, shutil, subprocess, sys, time, urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
CDN = "https://cdn.jsdelivr.net/npm/"
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
FONTS = [  # målfil, källa, början på sha256
    ("archivo.woff2", "@fontsource-variable/archivo@5.3.1/files/archivo-latin-wdth-normal.woff2", "e3a28eade21a900c"),
    ("bricolage.woff2", "@fontsource-variable/bricolage-grotesque@5.3.1/files/bricolage-grotesque-latin-opsz-normal.woff2", "a79fdb52d4a5c765"),
    ("fraunces.woff2", "@fontsource-variable/fraunces@5.3.1/files/fraunces-latin-opsz-normal.woff2", "7234ed860a9cc830"),
    ("lilita-one.woff2", "@fontsource/lilita-one@5.3.1/files/lilita-one-latin-400-normal.woff2", "d2575d4fa3632580"),
]
BUILT = [  # fil efter ändring och bygge, början på sha256
    ("src/build_extra.py", "fabcf723ae8732cb"), ("assets/css/sub.css", "577a4b7138aed500"), ("assets/js/sub.js", "582fb7ef81460d50"),
    ("sunnerstabacken/index.html", "8e0320e4ce7b8777"), ("sunnerstastugan/index.html", "26399f901c2397e6"),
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
fonts.mkdir(parents=True, exist_ok=True)
for name, src, sha in FONTS:
    (fonts / name).write_bytes(get(CDN + src, sha))
    print("typsnitt", name)
(fonts / "KALLOR.txt").write_text(
    "Typsnitten i den här mappen (latin, woff2) kommer från Fontsource 5.3.1 via cdn.jsdelivr.net.\n"
    "Archivo, Bricolage Grotesque, Fraunces och Lilita One är licensierade under SIL Open Font License 1.1:\n"
    "https://openfontlicense.org\n", encoding="utf-8")

for n in ("aventyrsskogen", "sunnerstabacken"):
    out = ROOT / f"assets/media/{n}-hero-mobil.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(ROOT / f"assets/media/{n}-hero.mp4"), "-vf", "crop=ih*9/16:ih,scale=480:854",
                    "-c:v", "libx264", "-crf", "32", "-preset", "slow", "-pix_fmt", "yuv420p", "-an", "-movflags", "+faststart", str(out)], check=True)
    info = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,codec_name",
                                      "-of", "json", str(out)], check=True, capture_output=True, text=True).stdout)["streams"][0]
    assert (info["width"], info["height"], info["codec_name"]) == (480, 854, "h264"), info
    assert 200_000 < out.stat().st_size < 1_000_000, out.stat().st_size
    print("mobilfilm", n, out.stat().st_size)

ed("src/build_extra.py", "build.ed")
ed("assets/css/sub.css", "css.ed")
shutil.copyfile(HERE / "sub.js", ROOT / "assets/js/sub.js")
subprocess.run([sys.executable, str(ROOT / "src/build_extra.py")], check=True)
for f, sha in BUILT:
    got = hashlib.sha256((ROOT / f).read_bytes()).hexdigest()
    assert got.startswith(sha), f"{f}: {got[:16]} i stället för {sha}"
print("allt stämmer")
