"""Procedural seamless stereo rainfall and wind beds. No external recordings."""
from pathlib import Path
import numpy as np,wave
hz=24000; n=hz*14
rng=np.random.default_rng(65346)
f=np.fft.rfftfreq(n,1/hz)
def band(mid,spread):
 shape=np.exp(-.5*(np.log((f+1)/mid)/spread)**2)
 v=np.fft.irfft(np.fft.rfft(rng.standard_normal(n))*shape,n)
 return v/v.std()
def save(name,buff):
 v=np.stack(buff,axis=1)
 with wave.open(str(Path('data/orbit')/name),'wb')as w:
  w.setnchannels(2);w.setsampwidth(2);w.setframerate(hz)
  w.writeframes((.84*v/abs(v).max()*32767).astype('<i2').tobytes())
rains=[];winds=[]
for k in range(2):
 t=np.arange(n)/hz
 swell=.98+.123*np.sin(4*np.pi*np.arange(n)/n+.37*k)+.048*np.sin(10*np.pi*np.arange(n)/n)
 rain=(.419*band(1000,1.3)+.631*band(5150,.44)+.38*band(321,.82))*swell
 for j in range(5400):
  start=int(rng.integers(0,n));dur=int(rng.integers(92,1104))
  u=np.arange(dur)/hz
  pitch=rng.uniform(922,5800)
  pulse=(np.sin(6.283*(pitch*u+6205*u**2))+.463*rng.normal(size=dur))*np.exp(-u*rng.uniform(181,941))
  rain[(start+np.arange(dur))%n]+=pulse*(.36+2.17*rng.uniform()**3)
 rains.append(rain)
 winds.append((band(124,.84)+.184*band(902,.73))*swell**2)
save('rain.wav',rains);save('snow.wav',winds)
