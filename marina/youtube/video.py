#!/usr/bin/env python3
"""Gerador de VÍDEO HORIZONTAL (YouTube 16:9) da JK Oficina Automotiva – Marina.

Uso: python3 video.py config.json saida.mp4
config.json:
{
  "brand": "pasta com logo.png e Oswald-Bold.ttf",
  "titulo": "PEUGEOT 3008 THP", "subtitulo": "Motor aberto: o que encontramos",
  "blocos": [
     {"tipo": "card", "titulo": "O PROBLEMA", "texto": "Vazamento de óleo...", "dur": 4},
     {"tipo": "clip", "arquivo": "v.mp4", "inicio": 0, "dur": 6, "texto": "Legenda", "etapa": "DIAGNÓSTICO"}
  ],
  "outro": "A gente mostra o defeito, explica e só faz com sua aprovação.",
  "musica": "trilha.m4a"
}
Clipes verticais viram 16:9 com fundo desfocado. Áudio original NÃO é usado (só trilha).
"""
import json, os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

W, H = 1920, 1080
RED = (214, 32, 39)
WHITE = (255, 255, 255)
MONT = "/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf"
FPS = 30


def font(path, size, weight=None):
    f = ImageFont.truetype(path, size)
    if weight:
        try:
            f.set_variation_by_axes([weight])
        except Exception:
            pass
    return f


def wrap(draw, txt, fnt, maxw):
    out = []
    for par in txt.split("\n"):
        line = ""
        for w in par.split():
            t = (line + " " + w).strip()
            if draw.textlength(t, font=fnt) <= maxw:
                line = t
            else:
                out.append(line)
                line = w
        out.append(line)
    return out


def bg(brand):
    im = Image.new("RGB", (W, H), (14, 14, 16))
    d = ImageDraw.Draw(im)
    for i in range(0, W + H, 70):
        d.line([(i, 0), (i - H, H)], fill=(22, 22, 25), width=22)
    return im.convert("RGBA")


def logo(brand, w):
    lg = Image.open(os.path.join(brand, "logo.png")).convert("RGBA")
    return lg.resize((w, int(lg.height * w / lg.width)), Image.LANCZOS)


def card(brand, titulo, texto, path, big=False):
    im = bg(brand)
    d = ImageDraw.Draw(im)
    osw = os.path.join(brand, "Oswald-Bold.ttf")
    lg = logo(brand, 260 if not big else 420)
    im.alpha_composite(lg, ((W - lg.width) // 2, 90 if not big else 120))
    y = (90 + lg.height + 60) if not big else (120 + lg.height + 50)
    ft = font(osw, 110 if big else 96)
    for ln in wrap(d, titulo, ft, W - 240):
        w = d.textlength(ln, font=ft)
        d.text(((W - w) / 2, y), ln, font=ft, fill=WHITE)
        y += ft.size + 10
    d.rectangle([(W - 600) / 2, y + 15, (W + 600) / 2, y + 27], fill=RED)
    y += 70
    fb = font(MONT, 48, 600)
    for ln in wrap(d, texto, fb, W - 360):
        w = d.textlength(ln, font=fb)
        d.text(((W - w) / 2, y), ln, font=fb, fill=(225, 225, 225))
        y += 66
    im.convert("RGB").save(path)


def lower_third(brand, texto, etapa, path):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    osw = os.path.join(brand, "Oswald-Bold.ttf")
    fb = font(MONT, 46, 700)
    lines = wrap(d, texto, fb, W - 520)
    bh = 40 + 62 * len(lines)
    y0 = H - bh - 70
    d.rectangle([0, y0, W, y0 + bh], fill=(0, 0, 0, 185))
    d.rectangle([0, y0, 14, y0 + bh], fill=RED)
    y = y0 + 20
    for ln in lines:
        d.text((60, y), ln, font=fb, fill=WHITE)
        y += 62
    if etapa:
        fe = font(osw, 40)
        tw = d.textlength(etapa, font=fe)
        d.rectangle([60, y0 - 62, 60 + tw + 40, y0 - 6], fill=RED)
        d.text((80, y0 - 58), etapa, font=fe, fill=WHITE)
    lg = logo(brand, 150)
    im.alpha_composite(lg, (W - lg.width - 40, 30))
    fw = font(MONT, 34, 700)
    wtxt = "WhatsApp (41) 3206-7765"
    tw = d.textlength(wtxt, font=fw)
    d.rectangle([W - tw - 80, H - 60, W, H], fill=RED)
    d.text((W - tw - 50, H - 54), wtxt, font=fw, fill=WHITE)
    im.save(path)


def run(cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)


def still_to_mp4(png, dur, out):
    run(["ffmpeg", "-y", "-loop", "1", "-t", str(dur), "-i", png, "-f", "lavfi", "-t", str(dur),
         "-i", "anullsrc=r=48000:cl=stereo", "-vf", f"fps={FPS},format=yuv420p,fade=t=in:st=0:d=0.4",
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-c:a", "aac", "-shortest", out])


def clip_to_mp4(src, ini, dur, overlay, out):
    fc = (f"[0:v]split[a][b];[a]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=30:5,eq=brightness=-0.15[bg];"
          f"[b]scale=-2:{H},eq=contrast=1.06:saturation=1.12,unsharp=5:5:0.6[fg];"
          f"[bg][fg]overlay=(W-w)/2:0[v1];[v1][1:v]overlay=0:0,fps={FPS},format=yuv420p,fade=t=in:st=0:d=0.3[v]")
    run(["ffmpeg", "-y", "-ss", str(ini), "-t", str(dur), "-i", src, "-loop", "1", "-t", str(dur), "-i", overlay,
         "-f", "lavfi", "-t", str(dur), "-i", "anullsrc=r=48000:cl=stereo",
         "-filter_complex", fc, "-map", "[v]", "-map", "2:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
         "-c:a", "aac", "-shortest", out])


def main(cfg_path, out):
    cfg = json.load(open(cfg_path))
    base = os.path.dirname(os.path.abspath(cfg_path))
    brand = os.path.join(base, cfg["brand"])
    tmp = tempfile.mkdtemp()
    parts = []
    p = os.path.join(tmp, "intro.png")
    card(brand, cfg["titulo"], cfg.get("subtitulo", ""), p, big=True)
    o = os.path.join(tmp, "000.mp4"); still_to_mp4(p, 5, o); parts.append(o)
    for i, b in enumerate(cfg["blocos"], 1):
        o = os.path.join(tmp, f"{i:03d}.mp4")
        if b["tipo"] == "card":
            p = os.path.join(tmp, f"c{i}.png"); card(brand, b["titulo"], b["texto"], p)
            still_to_mp4(p, b.get("dur", 4), o)
        else:
            p = os.path.join(tmp, f"o{i}.png"); lower_third(brand, b["texto"], b.get("etapa", ""), p)
            clip_to_mp4(os.path.join(base, b["arquivo"]), b["inicio"], b["dur"], p, o)
        parts.append(o)
    p = os.path.join(tmp, "outro.png")
    card(brand, "JK OFICINA AUTOMOTIVA", cfg["outro"] + "\nRua Domingos Fernandes Maia, 204 – Bairro Alto, Curitiba\nWhatsApp (41) 3206-7765", p)
    o = os.path.join(tmp, "999.mp4"); still_to_mp4(p, 7, o); parts.append(o)
    lst = os.path.join(tmp, "l.txt")
    open(lst, "w").write("".join(f"file '{x}'\n" for x in parts))
    silent = os.path.join(tmp, "silent.mp4")
    run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", silent])
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", silent]))
    mus = cfg.get("musica")
    if mus:
        run(["ffmpeg", "-y", "-i", silent, "-stream_loop", "-1", "-i", os.path.join(base, mus),
             "-filter_complex", f"[1:a]volume=0.55,afade=t=out:st={dur-3}:d=3[m]",
             "-map", "0:v", "-map", "[m]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-t", str(dur), out])
    else:
        os.replace(silent, out)
    print(out, round(dur, 1), "s")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
