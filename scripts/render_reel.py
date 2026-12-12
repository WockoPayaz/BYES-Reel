"""Run with bundled Python. Render missing frames only. Use --checks for shot tests."""
import sys,subprocess
from pathlib import Path
from itertools import groupby
R=Path(__file__).resolve().parents[1]
B='D:/Blender/blender.exe'
refined='--pass62' in sys.argv
redesign='--pass61' in sys.argv
polished='--pass6' in sys.argv or redesign or refined
version='pass62' if refined else 'pass61' if redesign else 'pass6' if polished else 'reel'
out=R/'previews'/version;frames=out/'frames';frames.mkdir(exist_ok=True,parents=True)
segments=[(1,52),(53,121),(122,181),(182,284),(285,374),(375,456),(457,629)]
checks=[10,32,65,87,130,145,167,207,269,308,358,397,419,435,472,512,595]
def run(args,log):
    with (out/log).open('w') as f:subprocess.run([B,'-b',*map(str,args)],stdout=f,stderr=f,check=True)
def complete(frame):
    path=frames/f'f{frame:04}.png'
    if not path.is_file() or path.stat().st_size<32:return False
    with path.open('rb') as stream:
        stream.seek(-8,2)
        return stream.read(4)==b'IEND'
selected=int(sys.argv[sys.argv.index('--scene')+1]) if '--scene' in sys.argv else None
for n,(a,b) in enumerate(segments,1):
    if redesign and n not in (4,5,6):continue
    if selected and n!=selected:continue
    project=R/'scenes'/version/f'Scene-{n:02}.blend'
    if refined:
        if not project.exists() or '--build' in sys.argv:
            parent='pass61' if n in (4,5,6) else 'pass6'
            run([R/'scenes'/parent/project.name,'--python-exit-code',1,'--python',R/'scripts/refine_reel.py','--',n],f'build-{n}.log')
    elif redesign:
        if not project.exists() or '--build' in sys.argv:
            run(['--factory-startup','--python-exit-code',1,'--python',R/'scripts/reel_sets.py','--','--pass61',n],f'build-{n}.log')
    elif n==6:
        source=R/'scenes/pass3/CartCraft.blend'
        if not polished:project=source
        elif not project.exists() or '--build' in sys.argv:
            run([source,'--python-exit-code',1,'--python',R/'scripts/pass6_packing.py'],f'build-{n}.log')
    elif not project.exists() or '--build' in sys.argv:
        run(['--factory-startup','--python-exit-code',1,'--python',R/'scripts/reel_sets.py','--',*(['--pass6'] if polished else []),n],f'build-{n}.log')
    if '--build-only' in sys.argv:continue
    requested=[f for f in range(a,b+1) if '--checks' not in sys.argv or f in checks]
    missing=[f for f in requested if '--build' in sys.argv or not complete(f) or (polished and (frames/f'f{f:04}.png').stat().st_mtime < project.stat().st_mtime)]
    for _,group in groupby(enumerate(missing),lambda pair:pair[1]-pair[0]):
        seq=[v for i,v in group]
        # Pass 3 uses local frames 1–82. Keep that numbering inside the editable file.
        offset=374 if n==6 else 0
        if n==7 and seq[0]>=491 and complete(491) and (frames/'f0491.png').stat().st_mtime >= project.stat().st_mtime:
            import shutil
            for f in seq:shutil.copyfile(frames/'f0491.png',frames/f'f{f:04}.png')
            continue
        expr="import bpy;s=bpy.context.scene;s.render.resolution_x=288;s.render.resolution_y=512;s.render.resolution_percentage=100;s.eevee.taa_render_samples=16"
        if polished:
            expr="import bpy;s=bpy.context.scene;s.render.resolution_x=540;s.render.resolution_y=960;s.render.resolution_percentage=100;s.eevee.taa_render_samples=24"
        prefix=frames/('cart' if offset else 'f')
        end=min(seq[-1],491) if n==7 and seq[0]<=491 else seq[-1]
        run([project,'--python-expr',expr,'-o',prefix,'-s',seq[0]-offset,'-e',end-offset,'-a'],f'render-{n}.log')
        for f in seq:
            if offset:(frames/f'cart{f-offset:04}.png').replace(frames/f'f{f:04}.png')
            if f>end:
                import shutil
                shutil.copyfile(frames/'f0491.png',frames/f'f{f:04}.png')
