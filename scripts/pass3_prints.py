"""Paint flat original shirt, face and shop graphics at their final UV aspect."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
out=Path(__file__).resolve().parents[1]/"assets/pass3/prints"
out.mkdir(parents=True,exist_ok=True)
def font(size,bold=True):
    return ImageFont.truetype("C:/Windows/Fonts/"+("arialbd.ttf" if bold else "arial.ttf"),size)
for name,base,trim in [('hero','#334cb1','#edc058'),('dancer','#ba4a6c','#ffe284'),('sleeper','#43886c','#fff0d0')]:
    im=Image.new('RGB',(512,512),base)
    d=ImageDraw.Draw(im)
    if name=='hero':
        for x,y in [(40,175),(443,136),(93,352),(309,325),(388,237),(31,439),(473,369)]:
            d.polygon([(x,y-5),(x+2,y-1),(x+6,y),(x+2,y+2),(x,y+6),(x-2,y+2),(x-5,y),(x-1,y-1)],fill='#b6c9ee')
        d.polygon([(185,0),(325,0),(256,110)],fill='#f3ddad')
        d.polygon([(241,28),(271,28),(266,54),(246,54)],fill='#9c2927')
        d.polygon([(247,54),(265,54),(284,193),(256,220),(230,192)],fill='#eb3d31')
        d.polygon([(255,61),(265,61),(284,193),(256,220)],fill='#bb2925')
        d.polygon([(175,0),(248,19),(229,64)],fill='#eee9d8')
        d.polygon([(337,0),(263,19),(284,64)],fill='#eee9d8')
        d.text((256,392),'DISPATCH',font=font(68),fill=trim,anchor='mm',stroke_width=1)
        d.line((86,435,426,435),fill=trim,width=4)
        # Keep the original print pixels and give the complete logo room for its fine lettering.
        im=im.resize((2048,2048),Image.Resampling.NEAREST)
        with Image.open(out.parents[1]/'byes-logo-cream.png') as source:
            width=1680
            logo=source.resize((width,round(width*source.height/source.width)),Image.Resampling.LANCZOS)
            im.paste(logo,((im.width-width)//2,930),logo.getchannel('A'))
    elif name=='dancer':
        for y in (140,175,350,385): d.rectangle((0,y,512,y+12),fill=trim)
        d.text((256,268),'07',font=font(112),fill='#fff0dc',anchor='mm')
    else:
        for x in range(0,520,44):d.rectangle((x,0,x+8,512),fill='#75ae8e')
        d.polygon([(176,0),(336,0),(256,71)],fill=trim)
    im.save(out/(name+'.png'))
for mood in ['focus','blink','shock','smile','sleep']:
    im=Image.new('RGBA',(384,224));d=ImageDraw.Draw(im)
    for x in (111,273):
        if mood in ('blink','sleep'):d.arc((x-17,70,x+17,93),0,180,fill='#26171c',width=7)
        else:
            rx,ry=(21,29) if mood=='shock' else (13,19)
            d.ellipse((x-rx,86-ry,x+rx,86+ry),fill='#24151c')
            d.ellipse((x-7,72,x-1,80),fill='#fff3c8')
        if mood=='focus':
            sign=1 if x<190 else -1
            d.line((x-17,48-sign*5,x+17,48+sign*5),fill='#4a2d29',width=6)
    if mood=='shock':
        d.ellipse((169,134,215,196),fill='#29151c')
        d.ellipse((177,155,208,188),fill='#bf3b35')
    elif mood=='smile':d.arc((145,105,237,179),8,170,fill='#29151c',width=10)
    else:d.rounded_rectangle((167,153,217,160),3,fill='#28191c')
    im.save(out/('face-'+mood+'.png'))
im=Image.new('RGB',(480,420),'#fff2cf');d=ImageDraw.Draw(im)
d.rectangle((0,0,480,68),fill='#202842')
d.text((22,13),'CartCraft',font=font(39),fill='#ffe075')
d.rounded_rectangle((26,91,229,276),12,fill='#edc454')
d.rounded_rectangle((54,133,203,217),16,fill='#72b99c',outline='#457a69',width=5)
d.line((65,157,194,157),fill='#242033',width=7)
for x in (80,145): d.rounded_rectangle((x,153,x+39,178),5,fill='#242033')
d.text((249,108),'NAP',font=font(36),fill='#23233a')
d.text((249,151),'BRICK',font=font(36),fill='#23233a')
d.text((250,222),'QTY  01',font=font(25),fill='#64564a')
d.rectangle((25,302,454,389),fill='#b8382c')
d.text((240,346),'PACK ORDER',font=font(39),anchor='mm',fill='white')
im.save(out/'order.png')
