"""Prints the picture of the model and the model file as notices, so that they can be read without a login. send.py pack | send.py <part>"""

import base64
import io
import sys
from pathlib import Path

from PIL import Image

SIZE = 3600
if sys.argv[1] == "pack":
    im = Image.open("figures/simulink_model.png" if Path("figures/simulink_model.png").exists() else "figures/simscape_model.png").convert("RGB")
    box = im.convert("L").point(lambda x: 255 if x < 250 else 0).getbbox()
    im = im.crop(box)
    model = next(x for x in [*Path("simulink").glob("*.slx"), *Path("simscape").glob("*.slx")] if not x.name.endswith("_lib.slx"))
    for width in (2000, 1800, 1600, 1400, 1200, 1000):
        small = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS) if im.width > width else im
        f = io.BytesIO()
        small.quantize(24).save(f, "PNG", optimize=True)
        if (len(f.getvalue()) + model.stat().st_size) * 4 / 3 < 40 * SIZE - 200:
            break
    text = f"{small.width}x{small.height}|" + base64.b64encode(f.getvalue()).decode() + "|" + model.name + "|" + base64.b64encode(model.read_bytes()).decode()
    Path("parts.txt").write_text(text)
    print(len(text), "characters", small.size)
else:
    text, part = Path("parts.txt").read_text(), int(sys.argv[1])
    for k in range(10 * part, 10 * part + 10):
        if text[k * SIZE : (k + 1) * SIZE]:
            print(f"::notice title=part {k:02d}::{text[k * SIZE : (k + 1) * SIZE]}")
