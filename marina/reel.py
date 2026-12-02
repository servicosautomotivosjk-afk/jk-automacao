#!/usr/bin/env python3
"""Gerador de REELS 9:16 da JK Oficina Automotiva (Marina – Marketing).

Uso: python3 reel.py config.json saida.mp4
config.json:
{
  "brand": "pasta com logo.png e Oswald-Bold.ttf",
  "intro": "MOTOR ABERTO NA JK",
  "intro_sub": "Peugeot 3008 – reparo de vazamento",
  "cenas": [{"arquivo": "video.mp4", "inicio": 5, "dur": 3, "texto": "MOTOR DESMONTADO\\nPEÇA POR PEÇA"}, ...],
  "outro": "A gente mostra o defeito,\\nexplica e só faz com\\nsua aprovação.",
  "musica": "opcional.mp3"
}
"""
import json, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1920
RED = (214, 32, 39)
WHITE = (255, 255, 255)
MONT = "/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"


def font(path, size, weight=None):
    f = ImageFont.truetype(path, size)
    if weight:
        try:
            f.set_variation_by_axes([weight])
        except Exception:
            pass
    return f


def text_block(draw, txt, fnt, y, fill=WHITE, shadow=True, spacing=12):
    lines = txt.split("\n")
    for ln in lines:
        w = draw.textlength(ln, font=fnt)
        x = (W - w) / 2
        if shadow:
            draw.text((x + 4, y + 4), ln, font=fnt, fill=(0, 0, 0, 200))
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += fnt.size + spacing
    return y


def logo_img(brand, width):
    lg = Image.open(os.path.join(brand, "logo.png")).convert("RGBA")
    r = width / lg.width
    return lg.resize((width, int(lg.height * r)), Image.LANCZOS)


def footer(img, brand):
    d = ImageDraw.Draw(img)
    # faixa inferior escura com degradê
    grad = Image.new("RGBA", (W, 420), (0, 0, 0, 0))
    gd = ImageDraw.Draw(grad)
    for i in range(420):
        gd.line([(0, i), (W, i)], fill=(0, 0, 0, int(220 * i / 420)))
    img.alpha_composite(grad, (0, H - 420))
    lg = logo_img(brand, 170)
    img.alpha_composite(lg, (60, H - lg.height - 70))
    f1 = font(MONT, 40, 800)
    f2 = font(MONT, 30, 500)
    d.text((270, H - 205), "WhatsApp (41) 3206-7765", font=f1, fill=WHITE)
    d.text((270, H - 150), "Bairro Alto • Curitiba", font=f2, fill=(230, 230, 230))
    d.rectangle([270, H - 100, 270 + 120, H - 92], fill=RED)


def overlay_cena(brand, texto, path):
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    fo = font(os.path.join(brand, "Oswald-Bold.ttf"), 92)
    lines = texto.split("\n")
    bh = len(lines) * (fo.size + 14) + 60
    # degradê superior p/ leitura
    grad = Image.new("RGBA", (W, bh + 200), (0, 0, 0, 0))
    gd = ImageDraw.Draw(grad)
    for i in range(bh + 200):
        gd.line([(0, i), (W, i)], fill=(0, 0, 0, int(190 * (1 - i / (bh + 200)))))
    img.alpha_composite(grad, (0, 0))
    d.rectangle([80, 170, 80 + 14, 170 + bh - 40], fill=RED)
    y = 180
    for ln in lines:
        d.text((124, y + 4), ln, font=fo, fill=(0, 0, 0, 180))
        d.text((120, y), ln, font=fo, fill=WHITE)
        y += fo.size + 14
    footer(img, brand)
    img.save(path)


def card(brand, titulo, sub, path, outro=False):
    img = Image.new("RGBA", (W, H), (12, 12, 12, 255))
    d = ImageDraw.Draw(img)
    # detalhe diagonal vermelho
    d.polygon([(0, H * 0.78), (W, H * 0.70), (W, H * 0.73), (0, H * 0.81)], fill=RED)
    lg = logo_img(brand, 520 if not outro else 380)
    img.alpha_composite(lg, ((W - lg.width) // 2, 260 if not outro else 200))
    fo = font(os.path.join(brand, "Oswald-Bold.ttf"), 110 if not outro else 78)
    y = (260 + lg.height + 90) if not outro else (200 + lg.height + 80)
    y = text_block(d, titulo, fo, y)
    if sub:
        fs = font(MONT, 44, 600)
        text_block(d, sub, fs, y + 30, fill=(225, 225, 225), shadow=False)
    if outro:
        f1 = font(MONT, 58, 800)
        text_block(d, "WhatsApp (41) 3206-7765", f1, int(H * 0.84), shadow=False)
        f2 = font(MONT, 36, 500)
        text_block(d, "R. Domingos Fernandes Maia, 204 – Bairro Alto", f2, int(H * 0.84) + 90, fill=(220, 220, 220), shadow=False)
    img.convert("RGB").save(path)


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        sys.exit(r.stderr[-2000:])


def main(cfg_path, out):
    cfg = json.load(open(cfg_path))
    base = os.path.dirname(os.path.abspath(cfg_path))
    brand = os.path.join(base, cfg["brand"]) if not os.path.isabs(cfg["brand"]) else cfg["brand"]
    tmp = tempfile.mkdtemp()
    parts = []
    # intro
    card(brand, cfg["intro"], cfg.get("intro_sub", ""), f"{tmp}/intro.png")
    run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-t", "2.2", "-i", f"{tmp}/intro.png",
         "-vf", "scale=1080:1920,zoompan=z='1+0.0008*on':d=1:s=1080x1920:fps=30,format=yuv420p",
         "-r", "30", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", f"{tmp}/p0.mp4"])
    parts.append(f"{tmp}/p0.mp4")
    for i, c in enumerate(cfg["cenas"], 1):
        src = c["arquivo"] if os.path.isabs(c["arquivo"]) else os.path.join(base, c["arquivo"])
        overlay_cena(brand, c["texto"], f"{tmp}/o{i}.png")
        vf = ("[0:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,"
              "eq=contrast=1.08:saturation=1.15:brightness=0.02,unsharp=5:5:0.6,fps=30,"
              "fade=t=in:st=0:d=0.25[v];[v][1:v]overlay=0:0,format=yuv420p")
        run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(c["inicio"]), "-t", str(c["dur"]), "-i", src,
             "-i", f"{tmp}/o{i}.png", "-filter_complex", vf, "-an", "-r", "30",
             "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", f"{tmp}/p{i}.mp4"])
        parts.append(f"{tmp}/p{i}.mp4")
    card(brand, cfg["outro"], "", f"{tmp}/outro.png", outro=True)
    n = len(parts)
    run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-t", "3.5", "-i", f"{tmp}/outro.png",
         "-vf", "scale=1080:1920,fade=t=in:st=0:d=0.3,format=yuv420p", "-r", "30",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", f"{tmp}/p{n}.mp4"])
    parts.append(f"{tmp}/p{n}.mp4")
    with open(f"{tmp}/list.txt", "w") as fl:
        for p in parts:
            fl.write(f"file '{p}'\n")
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{tmp}/list.txt",
         "-c", "copy", f"{tmp}/video.mp4"])
    mus = cfg.get("musica")
    if mus:
        mus = mus if os.path.isabs(mus) else os.path.join(base, mus)
        run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{tmp}/video.mp4", "-i", mus, "-shortest",
             "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
             "-af", "afade=t=out:st=999:d=1", f"{out}"])
    else:
        run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{tmp}/video.mp4", "-c", "copy",
             "-movflags", "+faststart", out])
    print("OK", out)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
