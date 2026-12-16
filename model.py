"""RIFFVORA A1. Run under Python 3 with NumPy. Reduced models only."""
from pathlib import Path
import numpy as np
o=Path(__file__).resolve().parent
f=np.geomspace(10,40000,4096)
s=2j*np.pi*f
def db(a):return 20*np.log10(np.maximum(1e-10,abs(a)))
def clip(r):
 # Time step solution, ideal op amp. v is voltage across D2, D3, C12.
 # Backward Euler HP leg and feedback KCL. Illustrative diode parameters.
 dt=1/192000
 t=np.arange(1920)*dt
 x=.1*np.sin(2*np.pi*1000*t)
 c=v=0.;y=[]
 for xi in x:
  i=(xi-c)/(4700+dt/100e-9)
  c+=i*dt/100e-9
  a=1/r+100e-12/dt;b=i+v*100e-12/dt
  lo=-1.;hi=1.
  for _ in range(34):
   v=(lo+hi)/2
   if a*v+2*2.5e-9*np.sinh(v/.045)>b:hi=v
   else:lo=v
  y.append(v+xi)
 return np.array(y[-192:])
def tone(r):
 z=1/(s*10e-9+1/100000)
 return z/(r+1/(s*1e-6)+z)
# Ideal converter, gain one. Maximum repeat + maximum mix.
# Nodal solution for driven forward path and broken loop.
# A connected to virtual earth via R16 and PRE via R17.
# A = -s C19 R16 PRE. Similarly B = -s C27 R21 WET.
zin=22000+1/(s*1e-6);zfb=13000+1/(s*1e-6)
k=s*1e-9*10000
mfb=1/10000+k*(1/zin+1/zfb+2/10000+s*5.6e-9)
recon=-1/(1+k*(3+s*10000*5.6e-9))
zc=1/(s*1e-6)
den=2/25000+1/(94000+zc)+1/zfb+1/zc
pot=1/(zc*den)
fac=1/((94000+zc)*den)
mfb-=k/(den*zfb**2)
loop=-(pot/zfb)/mfb*recon
forward=-(1/zin+fac/zfb)/mfb*recon
ms=lambda r:np.interp(r,[2.4,2.8,3.4,4,4.5,4.9,5.4,5.8,6.4,7.2,8.2,9.2,10.5,12.1,14.3,17.2,21.3,27.6],[57,62,68.1,75.9,81,86.3,92.2,97.1,104.3,113.7,124.1,136.6,151,171,196,228,273,342])
rows=[]
for r in (0,6.25,12.5,18.75,25):
 R=2.7+r*100/(100+r)
 rows.append(f'Time {4*r:.0f}%   {R:.3f} kohm   {ms(R):.1f} ms')
for r in (1e4,51e4):
 small=1+1/(1/r+s*100e-12)/(4700+1/(s*100e-9))
 rows.append(f'Rf {r/1000:.0f}k   linear gain at 1 kHz (diodes open) {np.interp(1000,f,abs(small)):.2f} V/V   nonlinear peak at 100 mVpk input {max(abs(clip(r))):.3f} V')
for r in (2200,27200):
 rows.append(f'Tone series {r} ohms   4 kHz response {np.interp(4000,f,db(tone(r))):.2f} dB')
rows.extend([f'Peak external loop magnitude {max(abs(loop)):.4f} ({max(db(loop)):.2f} dB)',f'First pass at 1 kHz {np.interp(1000,f,abs(forward)):.3f} V/V'])
print(*rows,sep='\n')
(o/'Model_results.txt').write_text('\n'.join(rows))
np.savetxt(o/'Frequency.csv',np.column_stack((f,db(tone(2200)),db(tone(27200)),db(forward),db(loop))),delimiter=',',header='Hz,Bright_dB,Dark_dB,Send_to_wet_dB,External_loop_dB',comments='',fmt='%.5f')

