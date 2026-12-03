from PIL import Image, ImageDraw, ImageFont, ImageFilter
B='../reel/brand/'
OS=B+'Oswald-Bold.ttf'; MS='/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
RED=(214,30,38); BG=(14,14,16)
def ms(sz,w=700):
    f=ImageFont.truetype(MS,sz)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
logo=Image.open(B+'logo.png').convert('RGBA')
def bg(w,h):
    im=Image.new('RGB',(w,h),BG); d=ImageDraw.Draw(im)
    for i in range(0,w+h,60): d.line([(i,0),(i-h,h)],fill=(22,22,25),width=18)
    g=Image.new('L',(w,h),0); ImageDraw.Draw(g).ellipse([w*0.25,h*0.1,w*0.75,h*0.9],fill=90)
    g=g.filter(ImageFilter.GaussianBlur(w//8)); red=Image.new('RGB',(w,h),(90,10,14))
    return Image.composite(red,im,g)
# perfil 800x800
p=bg(800,800); l=logo.copy(); l.thumbnail((560,560)); p.paste(l,((800-l.width)//2,(800-l.height)//2-10),l)
p.save('JK_YouTube_Perfil_800.png')
# capa 2560x1440, área segura 1546x423 central (y 508-931)
W,H=2560,1440; c=bg(W,H); d=ImageDraw.Draw(c)
x0=(W-1546)//2; y0=(H-423)//2
l=logo.copy(); l.thumbnail((380,330)); c.paste(l,(x0+10,y0+(423-l.height)//2),l)
tx=x0+430
d.text((tx,y0+20),'JK OFICINA AUTOMOTIVA',font=ImageFont.truetype(OS,96),fill='white')
d.rectangle([tx,y0+150,tx+1080,y0+160],fill=RED)
d.text((tx,y0+180),'Câmbio automático • Injeção eletrônica • Ar-condicionado',font=ms(35,600),fill=(230,230,230))
d.text((tx,y0+240),'A gente mostra o defeito, explica e só faz com sua aprovação.',font=ms(31,500),fill=(190,190,190))
d.rounded_rectangle([tx,y0+310,tx+560,y0+395],radius=14,fill=RED)
d.text((tx+28,y0+326),'WhatsApp (41) 3206-7765',font=ms(40,800),fill='white')
d.text((tx+600,y0+330),'Bairro Alto • Curitiba/PR',font=ms(38,600),fill=(230,230,230))
c.save('JK_YouTube_Capa_2560x1440.jpg',quality=92)
# prévia com marcação da área segura
pv=c.copy(); dd=ImageDraw.Draw(pv); dd.rectangle([x0,y0,x0+1546,y0+423],outline=(0,200,255),width=4)
pv.resize((1280,720)).save('previa_capa.png')
