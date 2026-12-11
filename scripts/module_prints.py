"""Printable campaign artwork and screen states for the three competition modules."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

OUT = Path(__file__).resolve().parents[1] / 'assets/pass61'
OUT.mkdir(exist_ok=True)
navy, paper, orange, lime = '#142c38', '#fff1cb', '#ff711e', '#c4ed65'
def label(d, p, words, size, color, font='arialbd', anchor='la'):
    d.text(p, words, font=ImageFont.truetype('C:/Windows/Fonts/'+font+'.ttf',size), fill=color, anchor=anchor)

def tin(d,x,y,k):
    def box(a,b,c,e): return (x+a*k,y+b*k,x+c*k,y+e*k)
    d.rounded_rectangle(box(0,0,112,181),round(14*k),fill=orange,outline=navy,width=max(1,round(4*k)))
    d.ellipse(box(1,-5,111,12),fill=paper,outline=navy,width=max(1,round(3*k)))
    d.ellipse(box(32,-2,69,5),fill=navy)
    d.polygon([(x+3*k,y+73*k),(x+109*k,y+49*k),(x+109*k,y+99*k),(x+3*k,y+123*k)],fill=lime)
    label(d,(x+56*k,y+86*k),'TILT',round(40*k),navy,anchor='mm')
    d.arc(box(17,118,98,167),0,180,fill=paper,width=max(2,round(6*k)))

for stage in range(4):
    im=Image.new('RGB',(800,640),navy); d=ImageDraw.Draw(im)
    label(d,(32,16),'Tradesmania',57,paper)
    d.rounded_rectangle((565,24,768,84),14,fill='#28474d')
    label(d,(667,54),'PAPER  SIM',30,lime,anchor='mm')
    label(d,(35,103),'BTC / USD',49,'white')
    label(d,(764,121),'FX   EUR/USD',31,'#97c3bd',anchor='ra')
    for x in range(66,750,72):d.line((x,195,x,475),fill='#32505c',width=2)
    for y in range(205,473,60):d.line((34,y,765,y),fill='#3c5561',width=2)
    vals=[410,373,388,346,359,327,348,304,319,288,298,253,228,242,194]
    for i,v in enumerate(vals):
        x=65+i*48; prev=vals[max(0,i-1)]+(14 if i==0 else 0)
        color='#57dbac' if v<prev else '#ff7d77'
        d.line((x,min(v,prev)-16,x,max(v,prev)+17),fill=color,width=4)
        d.rectangle((x-12,min(v,prev),x+12,max(v,prev)),fill=color)
    if stage>=1:d.line((53,453,648,283),fill='#e7c356',width=7)
    if stage>=2:
        d.line((410,235,758,235),fill=paper,width=3)
        d.ellipse((696,158,774,244),outline=lime,width=8)
    messages=['READ THE CHART','UPTREND','BREAKOUT','BUY FILLED']
    d.rounded_rectangle((27,505,773,614),16,fill=lime if stage==3 else '#244650')
    label(d,(402,558),messages[stage],62,navy if stage==3 else paper,anchor='mm')
    if stage==3:
        d.rectangle((0,0,800,96),fill=lime)
        label(d,(400,48),'SIM BUY FILLED',62,navy,anchor='mm')
    im.save(OUT/f'trade-{stage}.png')

# Both sides of the same physical campaign proof.
im=Image.new('RGB',(650,780),'#f3e7cc');d=ImageDraw.Draw(im)
d.rectangle((0,0,650,102),fill=navy);label(d,(325,51),'FAILED AD',67,paper,anchor='mm')
label(d,(325,143),'TILT   /   CITRUS SODA',39,navy,anchor='mm')
d.rectangle((45,194,605,468),fill='#c5c0ae')
label(d,(325,256),'Beverage.',70,'#625f59',anchor='mm');tin(d,288,309,.66)
label(d,(325,520),'SALES DOWN',63,'#a42e2a',anchor='mm')
for j,v in enumerate([106,86,59,40,18]):
    x=90+j*76;d.rectangle((x,695-v,x+48,695),fill='#ae5344')
d.line((105,565,493,648),fill='#a12a29',width=9);d.polygon([(469,645),(508,654),(497,617)],fill='#a12a29')
label(d,(326,737),'$30 LEFT',49,navy,anchor='mm');im.save(OUT/'failed.png')
im=Image.new('RGB',(650,780),orange);d=ImageDraw.Draw(im)
d.polygon([(0,268),(650,28),(650,440),(0,686)],fill=lime)
d.ellipse((-230,360,448,1038),outline=paper,width=23)
label(d,(35,11),'TILT',112,navy,'ariblk')
label(d,(40,145),'CITRUS SODA',37,navy)
tin(d,365,195,1.77)
label(d,(30,445),'CRACK',88,navy,'ariblk')
label(d,(28,544),'THE ZEST.',91,navy,'ariblk')
d.rectangle((0,686,650,780),fill=navy)
label(d,(325,733),'ONE POST   /   $30',50,paper,anchor='mm')
im.save(OUT/'campaign.png')

for state in range(2):
    im=Image.new('RGB',(680,600),paper);d=ImageDraw.Draw(im)
    d.rectangle((0,0,680,119),fill=navy);label(d,(24,23),'TILT / SHOP',62,paper)
    label(d,(657,60),'CartCraft',35,lime,anchor='rm')
    d.rounded_rectangle((23,144,276,446),18,fill=lime);tin(d,69,177,1.40)
    label(d,(304,152),'CITRUS',65,navy);label(d,(304,228),'SODA',65,navy)
    label(d,(305,338),'PRICE   $3',43,navy);label(d,(305,395),'COST    $1',43,navy)
    d.rectangle((17,473,663,582),fill=navy if not state else '#21644e')
    label(d,(340,528),'STORE LIVE' if not state else 'PAID   /   PACK  1',53,paper,anchor='mm')
    im.save(OUT/f'shop-{state}.png')
