"""Tillfälligt: hämtar kundens bild- och filmfiler, kör patch.py och bygger delsajterna. Tas bort efter körning."""
import hashlib, io, subprocess, sys, time, urllib.request
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
AS = "https://www.aventyrsskogen.se/wp-content/themes/aventyrsskogen-native/assets/"
SS = "https://sunnerstastugan.se/wp-content/themes/sunnerstastugan/assets/images/"
SB = "https://sunnerstabacken.se/wp-content/plugins/sunnerstabacken-guide/assets/img/"
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"

COPY = [  # målfil, källa, början på sha256
    ("assets/media/aventyrsskogen-hero.mp4", AS + "media/slowmo-climber-hero.mp4", "2efe8667045219a5"),
    ("assets/img/sb-pistkarta.svg", SB + "pistkarta-sunnerstabacken.svg", "b57fda7beeafd1d7"),
    ("assets/img/ss-cafe-1400.webp", SS + "cafe-1400.webp", "b016c84132398008"),
    ("assets/img/ss-cafe-480.webp", SS + "cafe-480.webp", "855d4f7ee4422579"),
    ("assets/img/ss-cafe-960.webp", SS + "cafe-960.webp", "8832ebc5fdeb1895"),
    ("assets/img/stugan-sommar-1080.webp", SS + "stugan-1080.webp", "b7ec6ecf5c2184ee"),
    ("aventyrsskogen/img/hero.webp", AS + "media/slowmo-climber-poster.webp", "ede4a757383715e1"),
    ("aventyrsskogen/img/zipline-300m.webp", AS + "media/zipline-rider-300m-640.webp", "549c7babed2a5ee6"),
    ("aventyrsskogen/img/gron-zipline-foto.webp", AS + "course-photos/gron-zipline-640.webp", "1c6f2161d10af105"),
    ("aventyrsskogen/img/gul-krypgang.webp", AS + "course-photos/gul-640.webp", "c463b040cb1e62fc"),
    ("aventyrsskogen/img/lila-sladen.webp", AS + "course-photos/lila-640.webp", "cc9587120484b7de"),
    ("aventyrsskogen/img/orange-svampar.webp", AS + "course-photos/orange-svampar-640.webp", "7dd14f6e4f0ffd73"),
    ("aventyrsskogen/img/orange-tunnor.webp", AS + "course-photos/orange-tunnor-640.webp", "36bbb2f19cafbd3c"),
    ("aventyrsskogen/img/rod-pyramider.webp", AS + "course-photos/rod-pyramider-640.webp", "bb4fd5ad1db936cb"),
    ("aventyrsskogen/img/rod-stockar.webp", AS + "course-photos/rod-stockar-640.webp", "93be8c4b6a9e88e0"),
    ("aventyrsskogen/img/stora-skorsten.webp", AS + "course-photos/stora-zipline-640.webp", "1c9f2cabe04d3c22"),
    ("aventyrsskogen/img/vit-rektanglar.webp", AS + "course-photos/vit-rektanglar-640.webp", "856f544393dd06a0"),
    ("aventyrsskogen/img/vit-vaggang.webp", AS + "course-photos/vit-vagggang-640.webp", "6ddfc2a26d84530e"),
]
PLANS = [  # bana, början på sha256 för kundens banillustration
    ("gron-zipline", "cb3d1c07578dc7d5"), ("gul", "8da350ae946deb6b"), ("lila", "0faab8e572bec2b9"),
    ("orange", "d53254d391732e5a"), ("rod", "34524220b6ab1934"), ("stora-zipline", "1d14efd100fd15f8"),
    ("vit", "b8c43f2f53ce8c3d"),
]
BUILT = [  # fil efter patch och bygge, början på sha256
    ("src/build_extra.py", "6bdfeb9eee2cfa58"), ("assets/css/sub.css", "f0cc18f9e5d9d796"),
    ("assets/img/BILDKALLOR.txt", "013ff60f4643a578"), ("sunnerstabacken/index.html", "d38b8c69f21a19d6"),
    ("sunnerstastugan/index.html", "0ca15e03488f1287"), ("aventyrsskogen/index.html", "6bed57220723f6b8"),
    ("aventyrsskogen/banor/index.html", "f21db5ee4c4c7c9a"), ("aventyrsskogen/grupper/index.html", "70403371c3da293f"),
    ("aventyrsskogen/besok/index.html", "d54e7c1ffd3159c1"),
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


for dst, url, sha in COPY:
    out = ROOT / dst
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(get(url, sha))
    print("hämtad", dst)
for slug, sha in PLANS:
    im = Image.open(io.BytesIO(get(AS + f"course-plans/{slug}.webp", sha)))
    assert im.size == (1819, 1287), im.size
    for w, h in ((1600, 1132), (900, 637)):
        im.resize((w, h), Image.LANCZOS).save(ROOT / f"aventyrsskogen/img/karta-{slug}-{w}.webp", "WEBP", quality=82, method=6)
    print("karta", slug)

subprocess.run([sys.executable, str(HERE / "patch.py"), str(ROOT)], check=True)
subprocess.run([sys.executable, str(ROOT / "src/build_extra.py")], check=True)
for f, sha in BUILT:
    got = hashlib.sha256((ROOT / f).read_bytes()).hexdigest()
    assert got.startswith(sha), f"{f}: {got[:16]} i stället för {sha}"
print("allt stämmer")
