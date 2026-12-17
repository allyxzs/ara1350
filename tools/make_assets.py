#!/usr/bin/env python3
"""Generate assets/print.png and assets/demo.gif (PIL only, offline).
Draws the real UI language: pointe-pink ballet barre, ribbon-hung programme
cards in chronological order, archive metrics below."""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
BG, PINK, LIGHT, CREAM, MUTED, RAIL = (28,13,21),(255,143,171),(255,183,201),(255,240,244),(255,183,201),(201,123,146)
PIECES=[(1938,"Harbour Reel","folk",56.1),(1962,"Studio Etudes","ballet",70.3),(1994,"Pointe & Ribbon","ballet",62.5),
        (2008,"Riverbed Duet","contemporary",68.9),(2016,"Carnival Steps","street",62.8),(2023,"Tide Line","contemporary",56.2)]

def font(sz,bold=False):
    p="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p,sz) if os.path.exists(p) else ImageFont.load_default()

def frame(w=1200,h=760,upto=6):
    im=Image.new("RGB",(w,h),BG); d=ImageDraw.Draw(im)
    d.text((48,36),"ARA 1350",font=font(20,True),fill=MUTED)
    d.text((48,62),"Dance Curator",font=font(52,True),fill=CREAM)
    d.text((48,126),"Select and contextualise a dance archive, at the barre",font=font(22),fill=MUTED)
    for i,l in enumerate(["EN","PT","ES"]):
        x=980+i*62; d.rounded_rectangle([x,44,x+52,82],19,fill=PINK if i==0 else (66,32,46))
        d.text((x+13,54),l,font=font(17,True),fill=(51,16,29) if i==0 else CREAM)
    # barre rail + supports
    d.rounded_rectangle([48,216,w-48,232],8,fill=RAIL)
    d.rectangle([74,232,84,300],fill=(110,58,76)); d.rectangle([w-84,232,w-74,300],fill=(110,58,76))
    cw=168
    for i,(year,title,style,score) in enumerate(PIECES[:upto]):
        x=58+i*(cw+14)
        for y in range(224,272,10): d.line([x+cw//2,y,x+cw//2,y+6],fill=PINK,width=3)  # ribbon
        d.rounded_rectangle([x,272,x+cw,272+190],18,fill=(56,26,40),outline=PINK,width=2)
        d.text((x+14,288),str(year),font=font(30,True),fill=LIGHT)
        # wrap title crudely
        words,title_lines,cur=title.split(),[],""
        for wd in words:
            if len(cur)+len(wd)>15: title_lines.append(cur); cur=wd
            else: cur=(cur+" "+wd).strip()
        title_lines.append(cur)
        for j,ln in enumerate(title_lines): d.text((x+14,330+j*24),ln,font=font(17,True),fill=CREAM)
        d.text((x+14,408),style,font=font(15),fill=MUTED)
        d.text((x+14,430),f"score {score}/100",font=font(15),fill=MUTED)
    for i,(v,l) in enumerate([("65 / 75","Programme minutes"),("8","Archive items"),("1","Urgent preservation"),("5","Rights cleared")]):
        x=48+i*278; d.rounded_rectangle([x,506,x+258,616],20,fill=(48,24,36),outline=(100,55,72))
        d.text((x+20,524),v,font=font(36,True),fill=LIGHT); d.text((x+20,574),l,font=font(17),fill=MUTED)
    d.text((48,656),"Local & private - 127.0.0.1:13500 - EN / PT / ES",font=font(17),fill=MUTED)
    return im

os.makedirs(os.path.join(ROOT,"assets"),exist_ok=True)
frame().save(os.path.join(ROOT,"assets","print.png"))
frames=[frame(960,608,upto=n) for n in range(1,7)]+[frame(960,608,6)]*2
frames[0].save(os.path.join(ROOT,"assets","demo.gif"),save_all=True,append_images=frames[1:],duration=650,loop=0)
print("assets written")
