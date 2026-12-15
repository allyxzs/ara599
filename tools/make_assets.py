#!/usr/bin/env python3
"""Gera assets/print.png e assets/demo.gif (820x460): planetário da
família 5xx — 99 estrelas em espiral de ângulo áureo, cores por
categoria. O GIF acende as constelações uma a uma. Catálogo real."""
import math
import os
import sys
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))
from central import core  # noqa: E402

W, H = 820, 460
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
CORES = {
    "Pré-existentes": (232, 200, 114),
    "Madrugada · 521–550": (159, 195, 216),
    "Leva de terça · 501–515": (168, 216, 168),
    "Leva de terça · 551–598": (216, 168, 200),
    "Hub final": (255, 255, 255),
}
ORDEM = ["Pré-existentes", "Leva de terça · 501–515", "Madrugada · 521–550",
         "Leva de terça · 551–598", "Hub final"]


def fonte(tam, bold=False):
    try:
        return ImageFont.truetype(SERIF_B if bold else SERIF, tam)
    except OSError:
        return ImageFont.load_default()


def cena(t):
    img = Image.new("RGB", (W, H), (11, 17, 32))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([30, 18, 790, 442], 26, fill=(16, 24, 46), outline=(58, 74, 117), width=3)
    d.text((410, 52), "PLANETÁRIO DOS DOMÍNIOS", font=fonte(27, True), fill=(243, 234, 216), anchor="mm")
    d.text((410, 80), "ARA 599 · Central Suprema de Domínios · 99 agentes (501–599)", font=fonte(15), fill=(169, 182, 216), anchor="mm")
    todos = core.agentes()
    acesas = ORDEM[:max(1, math.ceil(t * len(ORDEM)))]
    for i, a in enumerate(todos):
        x_pct, y_pct = core.posicao_estrela(i, len(todos))
        x = 70 + x_pct / 100 * 680
        y = 104 + y_pct / 100 * 288
        cor = CORES[a["categoria"]] if a["categoria"] in acesas else (52, 64, 96)
        r = 7 if a["numero"] == 599 else 4
        d.ellipse([x - r - 3, y - r - 3, x + r + 3, y + r + 3], fill=tuple(c // 3 for c in cor))
        d.ellipse([x - r, y - r, x + r, y + r], fill=cor)
        if a["numero"] in (501, 521, 550, 599) and a["categoria"] in acesas:
            d.text((x + 10, y), str(a["numero"]), font=fonte(13, True), fill=(243, 234, 216), anchor="lm")
    # estrela cadente atravessando a cúpula (muda a cada quadro)
    sx = 90 + int(620 * t); sy = 120 + int(60 * t)
    d.line([sx - 46, sy - 14, sx, sy], fill=(169, 182, 216), width=2)
    d.ellipse([sx - 3, sy - 3, sx + 3, sy + 3], fill=(255, 255, 255))
    # legenda
    x = 52
    for cat in ORDEM:
        cor = CORES[cat] if cat in acesas else (52, 64, 96)
        d.ellipse([x, 414, x + 11, 425], fill=cor)
        rotulo = cat.replace("Leva de terça · ", "").replace("Madrugada · ", "madrugada ")
        d.text((x + 16, 420), rotulo, font=fonte(12), fill=(169, 182, 216), anchor="lm")
        x += 16 + int(d.textlength(rotulo, font=fonte(12))) + 26
    return img


def main():
    os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
    cena(1.0).save(os.path.join(ROOT, "assets", "print.png"))
    quadros = [cena(i / 11) for i in range(12)]
    quadros[0].save(os.path.join(ROOT, "assets", "demo.gif"), save_all=True,
                    append_images=quadros[1:], duration=140, loop=0)
    print("assets gerados: print.png, demo.gif (12 quadros)")


if __name__ == "__main__":
    main()
