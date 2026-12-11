"""Original die-cut shipping label and printed studio work sheets, packed by Blender."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
R=Path(__file__).resolve().parents[1]
out=R/'assets/pass6';out.mkdir(exist_ok=True)
ink='#182035';cream='#fff4d9';red='#b53325';gold='#e7a34f'
def font(px,kind='arialbd'):
    return ImageFont.truetype('C:/Windows/Fonts/'+kind+'.ttf',px)
def title(d,xy,word,px,color,kind='arialbd'):
    d.text(xy,word,font=font(px,kind),fill=color,anchor='mm')
im=Image.new('RGB',(960,1362),cream);d=ImageDraw.Draw(im)
d.rectangle((0,0,959,370),fill=ink)
logo=Image.open(R/'assets/byes-logo-cream.png').resize((692,178),Image.Resampling.LANCZOS)
im.paste(logo,(134,88),logo)
title(d,(480,307),'BALOCHISTAN YOUTH ENTREPRENEURSHIP SUMMIT',26,cream)
d.rectangle((0,371,959,386),fill=red)
title(d,(480,515),'Register now',106,ink)
title(d,(480,628),'22–23 December 2026',68,red)
d.line((73,692,887,692),fill=ink,width=3)
title(d,(480,961),'Teams of 3–5',64,ink)
d.rounded_rectangle((46,1037,914,1176),18,fill=ink)
title(d,(480,1103),'www.balochistanyes.site',62,cream)
for j in range(76):
    x=63+6*j
    d.rectangle((x,1241,x+(1,2,4,3,1)[j%5],1293),fill=ink)
d.text((679,1250),'BYES  /  26',font=font(26),fill=ink)
im.save(out/'registration.png')

im=Image.new('RGB',(720,506),'#ffedc5');d=ImageDraw.Draw(im)
d.rectangle((0,0,720,75),fill=ink)
title(d,(360,36),'NAP BRICK   /   CONCEPTS',38,cream)
for i,(word,c) in enumerate([('01   SHAPE','#79b795'),('02   LOOK','#6caa8e'),('03   SELL','#79b795')]):
    x=20+234*i
    d.rectangle((x,105,x+210,435),outline='#9b8058',width=3)
    d.rounded_rectangle((x+22,178,x+190,285),16,fill=c,outline=ink,width=4)
    if i>0:
        d.line((x+33,206,x+182,206),fill=ink,width=9)
        for dx in (43,116):d.rounded_rectangle((x+dx,200,x+dx+46,235),6,fill=ink)
    if i==2:d.polygon([(x+163,161),(x+180,119),(x+199,170)],fill=red)
    title(d,(x+106,379),word,25,ink)
im.save(out/'concepts.png')
