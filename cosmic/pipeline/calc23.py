import numpy as np
# J2000 mean elements (a AU, e, i deg, L, long.peri, long.node) - JPL approximate (Standish)
EL={'Mercury':(0.38709927,0.20563593,7.00497902,252.25032350,77.45779628,48.33076593),
'Venus':(0.72333566,0.00677672,3.39467605,181.97909950,131.60246718,76.67984255),
'Earth':(1.00000261,0.01671123,-0.00001531,100.46457166,102.93768193,0.0),
'Mars':(1.52371034,0.09339410,1.84969142,-4.55343205,-23.94362959,49.55953891),
'Jupiter':(5.20288700,0.04838624,1.30439695,34.39644051,14.72847983,100.47390909),
'Saturn':(9.53667594,0.05386179,2.48599187,49.95424423,92.59887831,113.66242448),
'Uranus':(19.18916464,0.04725744,0.77263783,313.23810451,170.95427630,74.01692503),
'Neptune':(30.06992276,0.00859048,1.77004347,-55.12002969,44.96476227,131.78422574)}
def pos(name,tdays):
    a,e,i,L,w,O=EL[name]; P=365.25*a**1.5
    M=np.radians(L-w)+2*np.pi*tdays/P
    E=M.copy()
    for _ in range(30): E=E-(E-e*np.sin(E)-M)/(1-e*np.cos(E))
    xp=a*(np.cos(E)-e); yp=a*np.sqrt(1-e*e)*np.sin(E)
    wp=np.radians(w-O); O=np.radians(O); i=np.radians(i)
    cw,sw,cO,sO,ci,si=np.cos(wp),np.sin(wp),np.cos(O),np.sin(O),np.cos(i),np.sin(i)
    x=(cw*cO-sw*sO*ci)*xp+(-sw*cO-cw*sO*ci)*yp
    y=(cw*sO+sw*cO*ci)*xp+(-sw*sO+cw*cO*ci)*yp
    z=(sw*si)*xp+(cw*si)*yp
    return np.stack([x,y,z],1)
t=np.arange(0,365.25*10000,1.0)
P={n:pos(n,t) for n in EL}
AU=149.5978707
E=P['Earth']
d={n:np.linalg.norm(P[n]-E,axis=1) for n in EL if n!='Earth'}
dsun=np.linalg.norm(E,axis=1)
for n in ['Mercury','Venus','Mars','Jupiter']:
    print(n,'avg AU %.3f  avg Mkm %.0f  min %.1f max %.1f'%(d[n].mean(),d[n].mean()*AU,d[n].min()*AU,d[n].max()*AU))
print('Sun avg',dsun.mean())
arr=np.stack([d['Mercury'],d['Venus'],d['Mars']]); w=arr.argmin(0)
for k,n in enumerate(['Mercury','Venus','Mars']): print('closest frac',n,(w==k).mean())
print('Venus farther than Sun frac',(d['Venus']>dsun).mean(),' Mercury farther than Sun', (d['Mercury']>dsun).mean())
print('Venus beyond 1.5 AU frac',(d['Venus']>1.5).mean())
# Neptune averages
N=P['Neptune']
for n in EL:
    if n!='Neptune': print('Neptune-',n,'%.2f'%np.linalg.norm(P[n]-N,axis=1).mean())
for n in ['Mercury','Venus','Mars']:
    a=EL[n][0]; print('synodic',n,1/abs(1/a**1.5-1)*365.25)
# 1 AU = 1 km map
for n in EL: print(n,'map m', round(EL[n][0]*1000))
# light time
print('Venus min light min',38.2e6/299792.458/60,'Moon x',38.2e6/384400)
