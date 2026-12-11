"""Composite approved word cues and encode scene reviews and full preview at 24 fps."""
import csv, subprocess, wave
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
R=Path(__file__).resolve().parents[1]
out=R/'previews/reel'
captioned=out/'captioned';captioned.mkdir(exist_ok=True)
reviews=out/'scenes';reviews.mkdir(exist_ok=True)
with (R/'planning/pass3/caption-cues.csv').open(encoding='utf-8-sig') as f:cues=list(csv.DictReader(f))
words={n:c['caption'] for c in cues for n in range(int(c['first_frame']),int(c['last_frame'])+1)}
font=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',19)
for n in range(1,630):
    with Image.open(out/'frames'/f'f{n:04}.png') as src:im=src.convert('RGB')
    if n in words:
        d=ImageDraw.Draw(im);word=words[n];bounds=d.textbbox((0,0),word,font=font,stroke_width=2)
        p=(144-(bounds[0]+bounds[2])/2,512*.58-(bounds[1]+bounds[3])/2)
        d.text(p,word,font=font,fill='white',stroke_width=2,stroke_fill='#19151a')
    im.save(captioned/f'f{n:04}.png')
with wave.open(str(R/'previews/pass3/Full mix.wav'),'rb') as audio:
    assert audio.getframerate()==48000 and audio.getnframes()==629*2000
    params=audio.getparams();pcm=audio.readframes(audio.getnframes())
ff=r'C:\Program Files\Krita (x64)\bin\ffmpeg.exe'
def encode(path,first,last):
    tmp=out/'excerpt.wav';stride=params.nchannels*params.sampwidth*2000
    with wave.open(str(tmp),'wb') as w:
        w.setparams(params);w.writeframes(pcm[(first-1)*stride:last*stride])
    subprocess.run([ff,'-loglevel','error','-y','-framerate','24','-start_number',str(first),'-t',str((last-first+1)/24),'-i',str(captioned/'f%04d.png'),'-i',str(tmp),'-c:v','libopenh264','-pix_fmt','yuv420p','-b:v','1500k','-c:a','aac','-b:a','192k','-movflags','+faststart',str(path)],check=True)
encode(out/'BYES-Reel-preview.mp4',1,629)
for i,(name,a,b) in enumerate([('Party',1,52),('Except-him',53,72),('Checklist',73,121),('Winter-break',122,181),('Investomania',182,284),('Marketing-Madness',285,374),('CartCraft',375,456),('Registration',457,629)],1):
    encode(reviews/f'{i:02}-{name}.mp4',a,b)
checks=[10,32,65,87,130,145,167,207,269,308,358,397,419,435,472,512,595]
sheet=Image.new('RGB',(190*6,364*3),'#172031');d=ImageDraw.Draw(sheet)
for i,n in enumerate(checks):
    x=(i%6)*190;y=(i//6)*364
    shot=Image.open(captioned/f'f{n:04}.png')
    sheet.paste(shot.resize((180,320),Image.Resampling.LANCZOS),(x+5,y+4))
    d.text((x+8,y+331),f'{i+1:02}   /   F{n:03}',font=font,fill='#ffe7be')
sheet.save(out/'shot-contact-sheet.jpg',quality=94)
for n in [32,87,269,358,435,472,595]:
    Image.open(captioned/f'f{n:04}.png').save(out/f'review-F{n:03}.jpg',quality=94)

