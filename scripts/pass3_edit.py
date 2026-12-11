"""Rebuild the frame sheet, board, comparison plates and mux from the isolated pass."""
import csv,json,re,subprocess,wave
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
R=Path(__file__).resolve().parents[1]
plan=R/"planning/pass3";preview=R/"previews/pass3"
def read_csv(path):
    with path.open(encoding="utf-8-sig",newline="") as f:return list(csv.DictReader(f))
def write_csv(path,rows):
    with path.open("w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
cues=read_csv(plan/"caption-cues.csv")
timing=json.loads((plan/"timing.json").read_text(encoding="utf-8"))
shots=read_csv(R/"planning/shot-list.csv")
cuts=[1,20,53,73,122,137,156,182,244,285,337,375,413,427,457,491,549,timing['frames']+1]
beats=[
"F1–19 approach the doorway. First word F4.",
"F20 arms up, delayed dancer follows on F34. Hold after the phrase.",
"F53 cut to still hero. F65 eyes drop. Hold pencil through F72.",
"F73 poised pencil. Tip contacts F80, 85, 90. Page flips F92. Hold on identical list.",
"F122 controller up. F129 thumb mash. Screen avatar hits wall F135.",
"F137 sleeper rolls. F149 pillow turns with him.",
"F156 scroll. F165 eyes track. Hold after break.",
"F182 chart already fills monitor, with INVESTOMANIA on terminal bezel. Pencil tracks candle F190. Hand hovers from F214.",
"F244 frontal reset. Clicks F251, 256, 261. Screens rise F253, 258, 263. Hold cap above the bank.",
"F285 product and shutter visible. MARKETING MADNESS printed along the paper sweep. F294 square the pillow. F319 set the card.",
"F337 catalog frame. Exposures F344, 349, 354. Freeze each for two frames. Pillow wears glasses at F354.",
"F375 opening on store listing and carton. Performed head turn F391–399. Camera widens through F400. Stamp lifts to F409.",
"F413 contact insert. First strike F419, hold F420. Second strike F424, hold F425. Duplicated cartons appear F424.",
"F427 cut wide on recovery. Third strike F429, hold F430. Tower rises F429–433, shock F434. Top carton tips from F439 to F456.",
"F457 catch from reverse angle. Crooked-hat guest catches on F460, reads from F477. Pan down on turn.",
"F491 label visible in full. Stationary through F629. Keep center caption band free, including the supplied extra word.",
"F549 continues the same take. Date caption starts with the recorded number. Leave the label in place through F629."
]
out=[]
for i,row in enumerate(shots):
    a,b=cuts[i],cuts[i+1];data={k:v for k,v in row.items() if 'estimate' not in k}
    if i==15:data['Caption content']='Register for BYES now.'
    out.append(dict(Shot=data.pop('Shot'),First_frame=a,Last_frame=b-1,Start_s=f"{(a-1)/24:.6f}",End_s_exclusive=f"{(b-1)/24:.6f}",Duration_frames=b-a,Action_markers=beats[i],**data))
write_csv(plan/"shot-list.csv",out)
source=(R/"planning/storyboard.md").read_text(encoding='utf-8-sig')
source=re.sub(r'\*\*Estimated running time.*?\n',f"**Audio edit 01 · 629 frames at 24 fps · {629/24:.3f} s.** One-based inclusive frame numbers. The word boundaries and attacks are quantized to the nearest picture frame. Refer to caption-cues.csv for every word.\n",source,count=1)
for i,row in enumerate(out):
    pattern=rf"(### {i+1:02} · [^\n]*?) · [\d.]+–[\d.]+ s \([\d.]+ s\)"
    source,n=re.subn(pattern,rf"\1 · F{row['First_frame']}–{row['Last_frame']} · {float(row['Start_s']):.3f}–{float(row['End_s_exclusive']):.3f} s\n\n{beats[i]}",source)
    assert n==1
source=source.replace('about 4.35 s','5.79 s').replace('## Creative decisions for review','## Approved creative decisions').replace('**Caption** · Register for BYES.','**Caption** · Register for BYES now.')
source=source.replace('# BYES • storyboard for review','# BYES • audio-locked review storyboard')
(plan/"storyboard.md").write_text(source,encoding="utf-8")
def frame(t):return 1+int(t*24+.5)
info=['# Audio edit 01','', 'The 19.200 s mono master contains nine narration phrases. Independent local recognition returned the nine expected meanings, with “now” appended after BYES. The module names and BYES acronym are rendered with their approved spellings. The approved script stays verbatim. The edit preserves the entire recording, including “now”, its speed, pitch and original inter-phrase pauses. Four 1.500 s inserts make room for sound. The 629-frame mix ends at 26.208333 s, including a reading tail.','',
'Word boundaries use local PocketSphinx forced alignment to the supplied text, constrained by the phrase energy envelope. They are acoustic estimates. Picture placements are exact integers at 24 fps. Frame 1 begins at t=0. End times in the shot list are exclusive.','',
'| Cue | Words in master | Source speech (s) | Mix speech (s) | Caption frames |','|---|---|---|---|---|']
for i,(line,a,b) in enumerate(timing['lines']):
    cg=[c for c in cues if c['cue']==f'N{i+1:02}']
    shift=sum(1.5 for k in timing['splices'] if k<a)
    info.append(f"| N{i+1:02} | {line} | {a:.3f}–{b:.3f} | {a+shift:.3f}–{b+shift:.3f} | {cg[0]['first_frame']}–{cg[-1]['last_frame']} |")
info+=['','## Huss contact sheet','','The isolated 2.30 s file has two similar groups of three rapid attacks. This edit uses source 0.315–0.995 s once per gag. Attack picks at 0.365, 0.590 and 0.780 s follow the leading energy rise in 5 ms windows. These picks precede the peak. Rounding to the nearest video frame keeps picture error within half a frame. The original 10.06 s music file loops with 200 ms crossfades under the voices and a one-second end fade.','',
'| Action | First attack (s / frame) | Second | Third |','|---|---|---|---|']
for act,times,frames in zip(['Pencil ticks','Trading clicks','Shutter exposures','Carton stamps'],timing['hits'],timing['hit_frames']):
    info.append('| '+act+' | '+' | '.join(f'{t:.3f} / F{f}' for t,f in zip(times,frames))+' |')
info+=['','## Pauses and caption clears','','Inclusive frame ranges below have no active word or Huss caption. They include both natural pauses and the visual holds between effects and narration. The score continues underneath.','']
active={f for c in cues for f in range(int(c['first_frame']),int(c['last_frame'])+1)}
from itertools import groupby
info+= [', '.join(f'F{g[0]}–{g[-1]}' for _,grp in groupby((i for i in range(1,630) if i not in active),key=lambda i,c=iter(range(630)):i-next(c)) if (g:=list(grp)))]
(plan/"audio-timeline.md").write_text('\n'.join(info)+'\n',encoding='utf-8')
# Burn captions into review frames only. Editable source and clean frames remain available.
font=ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf",28)
capdir=preview/'captioned';capdir.mkdir(exist_ok=True)
for j in range(1,83):
    global_frame=374+j
    im=Image.open(preview/'frames'/f'cart_{j:04}.png').convert('RGB')
    cap=next((c['caption'] for c in cues if int(c['first_frame'])<=global_frame<=int(c['last_frame'])),None)
    if cap:
        draw=ImageDraw.Draw(im);bb=draw.textbbox((0,0),cap,font=font,stroke_width=2)
        pos=(216-(bb[0]+bb[2])/2,768*.58-(bb[1]+bb[3])/2)
        draw.text(pos,cap,font=font,fill='white',stroke_width=2,stroke_fill='#19151a')
    im.save(capdir/f'cart_{j:04}.png')
    if j in (4,23,45,55,61):im.save(preview/f'still-F{global_frame}.png')
ff=r'C:\Program Files\Krita (x64)\bin\ffmpeg.exe'
with wave.open(str(preview/'Full mix.wav'),'rb') as aud:
    aud.setpos(374*2000);pcm=aud.readframes(82*2000)
with wave.open(str(preview/'CartCraft excerpt.wav'),'wb') as outwav:
    outwav.setparams((2,2,48000,0,'NONE',''));outwav.writeframes(pcm)
subprocess.run([ff,'-hide_banner','-loglevel','error','-y','-framerate','24','-start_number','1','-i',str(capdir/'cart_%04d.png'),'-i',str(preview/'CartCraft excerpt.wav'),'-c:v','libopenh264','-b:v','2800k','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',str(preview/'CartCraft.mp4')],check=True)
small=ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf",17)
def plate(name,files,labels):
    sheet=Image.new('RGB',(360*len(files),686),'#1e2230');d=ImageDraw.Draw(sheet)
    for i,(f,label) in enumerate(zip(files,labels)):
        sheet.paste(Image.open(f).convert('RGB').resize((360,640),Image.Resampling.LANCZOS),(360*i,46))
        d.text((360*i+12,13),label,font=small,fill='#f0e4c6')
    sheet.save(preview/name,quality=94)
plate('comparison-contact.jpg',[R/'analysis/pass3/ref-51.jpg',R/'previews/still-41.png',preview/'still-F419.png'],['REFERENCE   /   00:51','PASS 1   /   STAMP','PASS 3   /   CONTACT'])
plate('comparison-tower.jpg',[R/'analysis/pass3/ref-12.jpg',R/'previews/still-100.png',preview/'still-F435.png'],['REFERENCE   /   00:12','PASS 1   /   REACTION','PASS 3   /   TOWER'])
