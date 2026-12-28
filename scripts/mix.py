from scipy.io import wavfile
from scipy.signal import butter,sosfilt,resample_poly
from scipy.ndimage import maximum_filter1d,gaussian_filter1d
import numpy as np
R=48000
import json
from pathlib import Path
if any(Path(k+'.wav').exists() for k in ['Score','Effects','Music-and-Effects','Mix']):
 raise FileExistsError('Use a fresh mix folder')
N=len(wavfile.read('narration.wav')[1])
def read(k):
 sr,a=wavfile.read(k+'.wav');assert sr==R
 return a.astype('f')/32768
def db(x):return 20*np.log10(np.maximum(x,1e-7))
def gain(x):return 10**(x/20)
def filt(a,f,type='high'):
 return sosfilt(butter(2,f,type,fs=R,output='sos'),a,axis=0).astype('f')
def env(a):
 b=a[:len(a)//480*480].reshape(len(a)//480,-1)
 return np.mean(b**2,1)**.5
def smooth(a):return np.interp(np.arange(N),np.arange(len(a))*480,a).astype('f')[:,None]
def save(k,a):
 print(k,round(db(abs(a).max()),2),round(db(np.mean(a**2)**.5),2))
 wavfile.write(k+'.wav',R,(np.clip(a,-1,1)*32767).astype('int16'))
voice=read('narration').reshape(N,1)
talk=gaussian_filter1d(np.clip((db(maximum_filter1d(env(voice),29,origin=6))+41)/16,0,1),7)
music=read('music')[:N]
assert music.shape==(N,2), 'Supply full-length stereo music'
music=filt(music,42)
music-=.36*filt(music,[900,4300],'bandpass')
vol=gaussian_filter1d(np.clip(-28-db(maximum_filter1d(env(music),135)),-18,4),31)
music*=smooth(gain(vol-4.7*talk))
fx=np.zeros_like(music)
def cue(k,start,level,rate=100,pan=0,offset=0,length=None,fade=.08,attack=.008,cut=40):
 a=filt(read(k),cut)
 a=a[round(offset*R):]
 if rate!=100:a=resample_poly(a,100,rate,axis=0)
 i=round(start*R);a=a[:min(N-i,round((length or N/R)*R))]
 a*=gain(level-db(env(a).max()))
 a*=np.sqrt([1-pan,1+pan])
 u=np.arange(len(a))/R
 a*=np.minimum(1,np.minimum(u/attack,(len(a)/R-u)/fade))[:,None]
 fx[i:i+len(a)]+=a
for event in json.loads(Path('cues.json').read_text(encoding='utf-8-sig')):cue(**event)
fx*=smooth(gain(-3.8*talk))
bed=fx+music
bed[-8160:]*=np.linspace(1,0,8160)[:,None]
mix=bed+voice
mix*=min(1.15,.81/abs(mix).max())
save('Score',music)
save('Effects',fx)
save('Music-and-Effects',bed)
save('Mix',mix)
print('speech margin dB',np.percentile((db(env(voice))-db(env(bed)))[db(env(voice))>-28],[5,50]))
