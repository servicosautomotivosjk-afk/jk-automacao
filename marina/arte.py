#!/usr/bin/env python3
"""Artes padrão JK (post 1080x1350 e story 1080x1920) a partir de foto real de serviço.

Uso: python3 arte.py <post|story> foto.jpg "TÍTULO\\nEM 2 LINHAS" "subtítulo curto" saida.png --brand pasta
"""
import argparse, os
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter

RED = (214, 32, 39)
WHITE = (255, 255, 255)
MONT = "/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"


def f(path, size, w=None):
    ft = ImageFont.truetype(path, size)
    if w:
        try:
            ft.set_variation_by_axes([w])
        except Exception:
            pass
    return ft


def cover(img, W, H):
    r = max(W / img.width, H / img.height)
    img = img.resize((int(img.width * r), int(img.height * r)), Image.LANCZOS)
    x, y = (img.width - W) // 2, (img.height - H) // 2
    return img.crop((x, y, x + W, y + H))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tipo", choices=["post", "story"])
    ap.add_argument("foto")
    ap.add_argument("titulo")
    ap.add_argument("sub")
    ap.add_argument("saida")
    ap.add_argument("--brand", required=True)
    a = ap.parse_args()
    W, H = (1080, 1350) if a.tipo == "post" else (1080, 1920)
    bg = cover(Image.open(a.foto).convert("RGB"), W, H)
    bg = ImageEnhance.Contrast(bg).enhance(1.08)
    bg = ImageEnhance.Color(bg).enhance(1.12)
    bg = bg.filter(ImageFilter.UnsharpMask(radius=2, percent=60))
    img = bg.convert("RGBA")
    # degradês topo e base
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(g)
    top = int(H * 0.42)
    for i in range(top):
        gd.line([(0, i), (W, i)], fill=(0, 0, 0, int(215 * (1 - i / top))))
    bot = int(H * 0.30)
    for i in range(bot):
        gd.line([(0, H - bot + i), (W, H - bot + i)], fill=(0, 0, 0, int(230 * i / bot)))
    img.alpha_composite(g)
    d = ImageDraw.Draw(img)
    lines = a.titulo.split("\n")
    size = 104 if a.tipo == "post" else 118
    while True:
        fo = f(os.path.join(a.brand, "Oswald-Bold.ttf"), size)
        if max(d.textlength(l, font=fo) for l in lines) <= W - 170 or size < 50:
            break
        size -= 4
    y0 = 90 if a.tipo == "post" else 200
    hh = len(lines) * (fo.size + 12)
    d.rectangle([70, y0 + 10, 84, y0 + hh], fill=RED)
    y = y0
    for ln in lines:
        d.text((112, y + 4), ln, font=fo, fill=(0, 0, 0, 170))
        d.text((108, y), ln, font=fo, fill=WHITE)
        y += fo.size + 12
    fs = f(MONT, 40, 600)
    words, cur, out = a.sub.split(), "", []
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=fs) > W - 190 and cur:
            out.append(cur); cur = w_
        else:
            cur = t
    if cur:
        out.append(cur)
    yy = y + 18
    for ln in out:
        d.text((112, yy + 2), ln, font=fs, fill=(0, 0, 0, 160))
        d.text((110, yy), ln, font=fs, fill=(235, 235, 235))
        yy += fs.size + 10
    lg = Image.open(os.path.join(a.brand, "logo.png")).convert("RGBA")
    lw = 190
    lg = lg.resize((lw, int(lg.height * lw / lg.width)), Image.LANCZOS)
    img.alpha_composite(lg, (64, H - lg.height - 60))
    f1, f2 = f(MONT, 44, 800), f(MONT, 30, 500)
    d.text((290, H - 190), "WhatsApp (41) 3206-7765", font=f1, fill=WHITE)
    d.text((290, H - 130), "Bairro Alto • Curitiba", font=f2, fill=(225, 225, 225))
    d.rectangle([290, H - 80, 410, H - 72], fill=RED)
    img.convert("RGB").save(a.saida, quality=95)
    print("OK", a.saida)


if __name__ == "__main__":
    main()
