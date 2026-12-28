"""Join matching MP4 clips or replace a soundtrack without re-encoding pictures."""
import argparse,json,subprocess as sp,tempfile
from pathlib import Path
def probe(p,kind='video'):
    streams=json.loads(sp.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(p)]))['streams']
    return next(s for s in streams if s['codec_type']==kind)
def digest(p):
    return sp.check_output(['ffmpeg','-v','error','-i',str(p),'-map','0:v:0','-c','copy','-f','hash','-'])
ap=argparse.ArgumentParser(description=__doc__)
ap.add_argument('output',type=Path)
ap.add_argument('clips',nargs='+',type=Path)
ap.add_argument('--audio',type=Path,help='complete mix, otherwise silent')
a=ap.parse_args()
vs=[probe(p) for p in a.clips]
for key in ('codec_name','width','height','r_frame_rate','pix_fmt','time_base'):
    if len({v[key] for v in vs})!=1: ap.error('Mismatched '+key)
duration=sum(float(v['duration']) for v in vs)
if a.audio and abs(float(probe(a.audio,'audio')['duration'])-duration)>.04: ap.error('Match the audio to picture duration first')
with tempfile.TemporaryDirectory() as tmp:
    manifest=Path(tmp)/'clips.ffconcat'
    source=['-i',str(a.clips[0])]
    if len(vs)>1:
        paths=[p.resolve().as_posix() for p in a.clips]
        if any('\n' in p or '\r' in p for p in paths): ap.error('Invalid path')
        manifest.write_text(''.join("file '"+p.replace("'","'\\''")+"'\n" for p in paths),encoding='utf8')
        source=['-f','concat','-safe','0','-i',str(manifest)]
    sound=['-i',str(a.audio),'-map','1:a:0','-c:a','aac','-b:a','256k'] if a.audio else ['-an']
    sp.run(['ffmpeg','-v','error','-n',*source,*sound,'-map','0:v:0','-c:v','copy','-movflags','faststart',str(a.output)],check=True)
result=probe(a.output)
if abs(float(result['duration'])-duration)>.04: raise RuntimeError('Video duration mismatch')
if len(vs)==1 and digest(a.clips[0])!=digest(a.output): raise RuntimeError('Picture stream changed')
print(result['width'],result['height'],result['r_frame_rate'],result['duration'])
