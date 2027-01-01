"""Render the 1200x630 WhatsApp/social link-preview cards into images/preview-*.jpg.

Run from the repo root:  python tools/build_previews.py   (needs Microsoft Edge + Pillow)
"""
import subprocess
import tempfile
from pathlib import Path
from urllib.parse import urlencode

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
CARD = (ROOT / "tools" / "preview-card.html").as_uri()
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

EN = dict(top="You're invited to the wedding of", date="11 February 2027  •  Sai Vitthala Lawns, Shirdi", lang="en")
MR = dict(top="॥ शुभविवाह ॥", date="११ फेब्रुवारी २०२७  •  साई विठ्ठला लॉन्स, शिर्डी", lang="mr")
CARDS = {
    "preview-en-groom": dict(EN, a="Sai", b="Ashwini"),
    "preview-en-bride": dict(EN, a="Ashwini", b="Sai"),
    "preview-mr-groom": dict(MR, a="साई", b="अश्विनी"),
    "preview-mr-bride": dict(MR, a="अश्विनी", b="साई"),
}

for name, params in CARDS.items():
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
        png = Path(tmp) / "card.png"
        subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                        "--allow-file-access-from-files", "--virtual-time-budget=8000",
                        "--window-size=1200,630", f"--user-data-dir={tmp}",
                        f"--screenshot={png}", f"{CARD}?{urlencode(params)}"],
                       check=True, capture_output=True)
        img = Image.open(png).convert("RGB").crop((0, 0, 1200, 630))
        out = ROOT / "images" / f"{name}.jpg"
        img.save(out, quality=85, optimize=True, progressive=True)
        print("wrote", out.relative_to(ROOT), out.stat().st_size // 1024, "KB")
