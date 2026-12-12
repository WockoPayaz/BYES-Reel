"""Composite approved word cues and encode scene reviews and full preview at 24 fps."""
import csv, subprocess, wave, sys, shutil
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
R=Path(__file__).resolve().parents[1]
refined='--pass62' in sys.argv
redesign='--pass61' in sys.argv or refined
modules_only=redesign and '--modules-only' in sys.argv
polished='--pass6' in sys.argv or redesign
out=R/'previews'/('pass62' if refined else 'pass61' if redesign else 'pass6' if polished else 'reel')
width,height=(540,960) if polished else (288,512)
outline=3 if polished else 2
captioned=out/'captioned';captioned.mkdir(exist_ok=True)
reviews=out/'scenes';reviews.mkdir(exist_ok=True)
cue_dir=R/'planning'/('pass6' if polished else 'pass3')
with (cue_dir/'caption-cues.csv').open(encoding='utf-8-sig') as f:cues=list(csv.DictReader(f))
words={n:c['caption'] for c in cues for n in range(int(c['first_frame']),int(c['last_frame'])+1)}
font=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',36 if polished else 19)
for n in (range(182,457) if modules_only else range(1,630)):
    if redesign and not refined and not 182<=n<=456:
        shutil.copyfile(R/'previews/pass6/captioned'/f'f{n:04}.png',captioned/f'f{n:04}.png')
        continue
    with Image.open(out/'frames'/f'f{n:04}.png') as src:im=src.convert('RGB')
    if n in words:
        d=ImageDraw.Draw(im);word=words[n];bounds=d.textbbox((0,0),word,font=font,stroke_width=outline)
        # The three redesigned sets reserve the lower band for words so that
        # captions never cover the trend, campaign budget or paid-order receipt.
        caption_height=.72 if redesign and 182<=n<=412 else .58
        if refined and (203<=n<=235 or 249<=n<=258 or 301<=n<=326):
            caption_height=.82
        p=(width/2-(bounds[0]+bounds[2])/2,height*caption_height-(bounds[1]+bounds[3])/2)
        d.text(p,word,font=font,fill='white',stroke_width=outline,stroke_fill='#19151a')
    im.save(captioned/f'f{n:04}.png',compress_level=1)
with wave.open(str(R/'previews'/('pass6' if polished else 'pass3')/'Full mix.wav'),'rb') as audio:
    assert audio.getframerate()==48000 and audio.getnframes()==629*2000
    params=audio.getparams();pcm=audio.readframes(audio.getnframes())
ff=r'C:\Program Files\Krita (x64)\bin\ffmpeg.exe'
def encode(path,first,last):
    tmp=out/'excerpt.wav';stride=params.nchannels*params.sampwidth*2000
    with wave.open(str(tmp),'wb') as w:
        w.setparams(params);w.writeframes(pcm[(first-1)*stride:last*stride])
    master_audio=redesign and (first,last)==(1,629)
    sound=R/'previews/pass6/BYES-Reel-pass6.mp4' if master_audio else tmp
    codec=['-c:a','copy'] if master_audio else ['-c:a','aac','-b:a','192k']
    subprocess.run([ff,'-loglevel','error','-y','-framerate','24','-start_number',str(first),'-t',str((last-first+1)/24),'-i',str(captioned/'f%04d.png'),'-i',str(sound),'-map','0:v:0','-map','1:a:0','-c:v','libopenh264','-pix_fmt','yuv420p','-b:v','3500k' if polished else '1500k',*codec,'-movflags','+faststart',str(path)],check=True)
if not modules_only:
    encode(out/('BYES-Reel-pass6.2.mp4' if refined else 'BYES-Reel-pass6.1.mp4' if redesign else 'BYES-Reel-pass6.mp4' if polished else 'BYES-Reel-preview.mp4'),1,629)
for i,(name,a,b) in enumerate([('Party',1,52),('Except-him',53,72),('Checklist',73,121),('Winter-break',122,181),('Tradesmania' if polished else 'Investomania',182,284),('Marketing-Madness',285,374),('CartCraft',375,456),('Registration',457,629)],1):
    if (modules_only or (redesign and not refined)) and i not in (5,6,7):
        if not modules_only:shutil.copyfile(R/'previews/pass6/scenes'/f'{i:02}-{name}.mp4',reviews/f'{i:02}-{name}.mp4')
        continue
    encode(reviews/f'{i:02}-{name}.mp4',a,b)
if modules_only:sys.exit(0)
checks=[10,32,65,87,130,145,167,207,269,308,358,397,419,435,472,512,595]
if polished:checks=[10,32,44,65,87,103,130,145,167,207,225,251,269,292,308,328,349,358,397,419,435,472,512,595]
if redesign:checks=[10,32,44,65,87,103,130,145,167,190,225,251,256,261,292,317,344,349,354,369,381,393,404,419,424,429,435,472,512,595]
if refined:checks=[10,32,44,65,87,103,130,145,167,190,222,241,251,256,261,273,290,312,341,349,366,381,403,419,424,429,435,475,512,595]
font=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',17)
sheet=Image.new('RGB',(190*6,364*((len(checks)+5)//6)),'#172031');d=ImageDraw.Draw(sheet)
for i,n in enumerate(checks):
    x=(i%6)*190;y=(i//6)*364
    shot=Image.open(captioned/f'f{n:04}.png')
    sheet.paste(shot.resize((180,320),Image.Resampling.LANCZOS),(x+5,y+4))
    d.text((x+8,y+331),f'{i+1:02}   /   F{n:03}',font=font,fill='#ffe7be')
sheet.save(out/'shot-contact-sheet.jpg',quality=94)
if polished and not redesign:
    before=R/'previews/reel/captioned'
    pairs=[('Party',32),('Except him',65),('Checklist',87),('Winter break',167),
           ('Tradesmania',225),('Trading payoff',269),('Marketing Madness',308),
           ('NAP BRICK',358),('CartCraft',419),('Stamp payoff',435),
           ('Returning dancer',472),('Registration',595)]
    sheet=Image.new('RGB',(972,4*322),'#172031')
    draw=ImageDraw.Draw(sheet)
    for index,(label,n) in enumerate(pairs):
        x=index%3*324
        y=index//3*322
        draw.text((x+5,y+3),f'{label}   F{n:03}',font=font,fill='white')
        for j,(directory,version) in enumerate([(before,'PASS 5'),(captioned,'PASS 6')]):
            with Image.open(directory/f'f{n:04}.png') as frame:
                sheet.paste(frame.resize((151,268),Image.Resampling.LANCZOS),(x+5+158*j,y+27))
            draw.text((x+5+158*j,y+296),version,font=font,fill='#ffe7be')
    sheet.save(out/'before-after.jpg',quality=92)
for n in ([190,222,261,312,349,366,435,595] if refined else [225,261,317,354,381,435] if redesign else [32,87,225,269,358,435,472,595] if polished else [32,87,269,358,435,472,595]):
    Image.open(captioned/f'f{n:04}.png').save(out/f'review-F{n:03}.jpg',quality=94)
