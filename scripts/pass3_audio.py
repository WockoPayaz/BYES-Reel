"""Align approved words to the local master, insert four triplets, and export review timing."""
import csv
import json
import math
import subprocess
import sys
import wave
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
polish = "--pass6" in sys.argv
OUT = ROOT / ("previews/pass6" if polish else "previews/pass3")
OUT.mkdir(parents=True,exist_ok=True)
PLAN = ROOT / "planning/pass3"
PLAN.mkdir(exist_ok=True)
FF = r"C:\Program Files\Krita (x64)\bin\ffmpeg.exe"
RATE = 48000

def decode(name, rate, channels):
    raw = subprocess.check_output([FF, "-loglevel", "error", "-i", str(ROOT / "audio" / name), "-ar", str(rate), "-ac", str(channels), "-f", "f32le", "-"])
    return np.frombuffer(raw, "<f4").reshape(-1, channels)

speech = decode("master.mp3", RATE, 1)
if polish:
    # Replace only the module name inside the original line. Keep the natural
    # attack and decay of the supplied take and the master on both sides.
    speech = speech.copy()
    take = decode("tradesmania.mp3", RATE, 1)
    noun = take[round(.105*RATE):round(.945*RATE)].copy()
    start, end = round(7.38*RATE), round(8.44*RATE)
    original = speech[start:end].copy()

    def active_rms(samples):
        hops = samples[:len(samples)//480*480].reshape(-1,480)
        power = np.mean(hops*hops,axis=1)
        return np.sqrt(np.mean(power[power > 10**(-42/10)]))

    noun *= active_rms(original) / active_rms(noun)
    fade = round(.010*RATE)
    ramp = np.linspace(0,1,fade)[:,None]
    replacement = np.zeros_like(original)
    replacement[:len(noun)] = noun
    replacement[:fade] = original[:fade]*(1-ramp) + replacement[:fade]*ramp
    replacement[-fade:] = original[-fade:]*ramp
    speech[start:end] = replacement
fx = decode("huss-huss-huss.mp3", RATE, 2)
music = decode("background_music.mp3", RATE, 2)
# Insert at silent source samples, retaining every decoded narration sample.
splices = [3.0, 8.625, 11.0, 12.625]
slot = 1.5
def timeline(t):
    return t + sum(slot for cut in splices if t >= cut)
def frame(t):
    return 1 + math.floor(t * 24 + .5)
pieces = []
last = 0
for cut in splices:
    k = round(cut*RATE)
    pieces.extend([speech[last:k],np.zeros((round(slot*RATE),1))])
    last=k
pieces.append(speech[last:])
voice=np.concatenate(pieces)
length=math.ceil((len(voice)/RATE+1.0)*24)
mix=np.zeros((length*2000,2))
mix[:len(voice)]+=voice * .88
# First complete triplet. A second similar cluster occurs later in the supplied effect.
excerpt=fx[round(.315*RATE):round(.995*RATE)].copy()
fade=round(.008*RATE)
excerpt[:fade]*=np.linspace(0,1,fade)[:,None]
excerpt[-fade:]*=np.linspace(1,0,fade)[:,None]
hits=[]
for i,cut in enumerate(splices):
    start=cut+i*slot+.23
    k=round(start*RATE)
    mix[k:k+len(excerpt)]+=.66*excerpt
    hits.append([round(start+offset-.315,3) for offset in [.365,.590,.780]])
# Overlap loop seams, leave narration and breaths at their recorded speed.
overlap=round(.2*RATE)
bed=music.copy()
while len(bed)<len(mix):
    ramp=np.linspace(0,1,overlap)[:,None]
    bed=np.concatenate([bed[:-overlap],bed[-overlap:]*(1-ramp)+music[:overlap]*ramp,music[overlap:]])
if polish:
    # Keep speech forward. Ease the bed up through the natural gaps and each triple.
    seconds=np.arange(len(mix))/RATE
    gain=np.full(len(mix),.55)
    for group in hits:
        a,b=group[0],group[-1]
        swell=np.interp(seconds,[a-.34,a-.05,b+.14,b+.52],[0,1,1,0])
        gain+=(1.42-.55)*(.5-.5*np.cos(np.pi*swell))
    gain+=.09*np.clip((seconds-24.85)/.35,0,1)
    bed=bed[:len(mix)]*gain[:,None]
else:
    bed=bed[:len(mix)]*.13
bed[-RATE:]*=np.linspace(1,0,RATE)[:,None]
mix+=bed
mix*=min(10**(5.6/20),(.84 if polish else .94)/np.max(np.abs(mix)))
with wave.open(str(OUT/"Full mix.wav"),"wb") as out:
    out.setparams((2,2,RATE,0,"NONE",""))
    out.writeframes((mix*32767).astype("<i2").tobytes())

if polish:
    print("Pass 6 music gains: 0.55 during voice, 1.42 during hits. Frames:",length)
    sys.exit(0)
from pocketsphinx import Decoder

lines=(ROOT/"audio/narration-text.txt").read_text(encoding="utf-8-sig").splitlines()
# Historical Pass 3 captions describe the original, unedited master.
lines=[l.replace("Tradesmania","Investomania") for l in lines if l.strip()]
bounds=[(0,2.05),(2.0,3.50),(3.48,5.95),(6,8.60),(8.75,10.99),(11.05,12.6),(12.90,14.35),(14.39,16.85),(16.9,19.2)]
texts=["in this town everyone is out partying","except him","while everyone else is wasting their winter break","he is preparing to trade in investomania","building ideas for marketing madness","mastering cartcraft","don't be like the others","register for byes","twenty second to twenty third december"]
raw=decode("master.mp3",16000,1)
words=[]
timings=[]
for i,((a,b),text,line) in enumerate(zip(bounds,texts,lines)):
    decoder=Decoder()
    for word,phones in {"investomania":"IH N V EH S T OW M EY N IY AH","cartcraft":"K AA R T K R AE F T"}.items():
        if not decoder.lookup_word(word): decoder.add_word(word,phones,True)
    if i==7:
        text="register for b y e s now"
        line="Register for BYES now."
    data=(raw[round(a*16000):round(b*16000)]*32767).astype("<i2").tobytes()
    decoder.set_align_text(text)
    decoder.start_utt()
    decoder.process_raw(data,False,True)
    decoder.end_utt()
    tokens=[s for s in decoder.seg() if not s.word.startswith("<")]
    if len(tokens)!=len(text.split()): raise ValueError((text,[s.word for s in tokens]))
    group=[(tokens[0],tokens[-2]),(tokens[-1],tokens[-1])] if i==8 else [(s,s) for s in tokens]
    if i==7: group=[(tokens[0],tokens[0]),(tokens[1],tokens[1]),(tokens[2],tokens[5]),(tokens[6],tokens[6])]
    # Constrain forced-alignment edges to the phrase energy envelope (10 ms hops).
    sample=raw[round(a*16000):round(b*16000),0]
    hops=sample[:len(sample)//160*160].reshape(-1,160)
    active=np.flatnonzero(np.mean(hops*hops,axis=1)>10**(-43/10))
    lo=a+active[0]*.01
    hi=a+(active[-1]+1)*.01
    for token,(first,end) in zip(line.split(),group):
        start=max(lo,a+first.start_frame*.01)
        stop=min(hi,a+(end.end_frame+1)*.01)
        words.append(dict(cue=f"N{i+1:02}",caption=token,source_s=round(start,3),mix_s=round(timeline(start),3),first_frame=frame(timeline(start)),last_frame=max(frame(timeline(start)),frame(timeline(stop))-1)))
    first,end=tokens[0],tokens[-1]
    timings.append([line,round(max(lo,a+first.start_frame*.01),3),round(min(hi,a+(end.end_frame+1)*.01),3)])
for i,group in enumerate(hits):
    for j,t in enumerate(group):
        words.append(dict(cue=f"H{i+1}.{j+1}",caption="HUSS!",source_s="",mix_s=t,first_frame=frame(t),last_frame=frame(t)+2))
words.sort(key=lambda r:r["first_frame"])
with (PLAN/"caption-cues.csv").open("w",encoding="utf-8",newline="") as f:
    writer=csv.DictWriter(f,fieldnames=words[0]);writer.writeheader();writer.writerows(words)
summary=dict(frames=length,hits=hits,hit_frames=[[frame(t) for t in group] for group in hits],lines=timings,splices=splices)
(PLAN/"timing.json").write_text(json.dumps(summary,indent=2,ensure_ascii=False),encoding="utf-8")
print(json.dumps(summary,ensure_ascii=False))
