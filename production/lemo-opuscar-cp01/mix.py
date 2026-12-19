"""Deterministic 5-second procedural phone/room/title sound for CP-LEMO-01."""
import math, os, wave, struct

SR = 44100
DUR = 5.0
N = int(SR * DUR)
out = os.path.join(os.path.dirname(__file__), 'out', 'mix.wav')
os.makedirs(os.path.dirname(out), exist_ok=True)

def env(t, start, length):
    x=(t-start)/length
    if x < 0 or x > 1: return 0.0
    return math.sin(math.pi*x)**2

with wave.open(out, 'wb') as f:
    f.setnchannels(2); f.setsampwidth(2); f.setframerate(SR)
    for i in range(N):
        t=i/SR
        room=0.012*math.sin(2*math.pi*43*t)+0.006*math.sin(2*math.pi*71*t)
        phone=0.0
        for start in (0.08,0.48):
            e=env(t,start,.25)
            phone += e*(0.08*math.sin(2*math.pi*740*t)+0.045*math.sin(2*math.pi*1110*t))
        swell=env(t,.78,1.55)*0.018*math.sin(2*math.pi*(110+18*(t-.78))*t)
        thump=env(t,3.72,.24)*0.12*math.sin(2*math.pi*78*t)*math.exp(-max(0,t-3.72)*18)
        title=env(t,3.78,.8)*(0.025*math.sin(2*math.pi*440*t)+0.018*math.sin(2*math.pi*660*t))
        s=max(-.5,min(.5,room+phone+swell+thump+title))
        l=s*(1+0.02*math.sin(t*3)); r=s*(1-0.02*math.sin(t*3))
        f.writeframesraw(struct.pack('<hh',int(l*32767),int(r*32767)))
print(out)
