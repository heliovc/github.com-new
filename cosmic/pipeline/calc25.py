import math
import numpy as np
Re, Rm = 6371.0, 1737.4
k = Rm/Re
print("k", k)
print("mass k^3", k**3, "moon mass 0.0123 ratio moon/new", 0.012300/k**3)
print("g", 9.80*k, "g units", k)
print("escape", 11.19*k, "orbit", 7.9*k)
print("surface", 510.1*k*k, "land", 149*k*k)
print("circ", 2*math.pi*Rm, "days at 40", 2*math.pi*Rm/40, "earth", 40075/40/365)
print("horizon", math.sqrt(2*Rm*1.7/1000), "earth", math.sqrt(2*Re*1.7/1000))
print("75kg feels", 75*k, "jump 50cm ->", 0.5/k, "fall 1m t", math.sqrt(2/9.8), math.sqrt(2/(9.8*k)))
print("pressure (same air per m2)", k, "alt equiv isothermal H=8.5", -8.5*math.log(k))
print("everest scaled", 8849/k)
print("surf/vol factor", 1/k)
kB=1.380649e-23; amu=1.6605e-27
for name,m in [("H",1.008),("He",4.0),("H2O",18),("O",16),("N2",28),("O2",32),("CO2",44)]:
    for T in (1000,):
        vrms=math.sqrt(3*kB*T/(m*amu))/1000
        print(name,T,"vrms",round(vrms,2),"6x",round(6*vrms,2))
# barycenter / period
Mn = k**3; Mm=0.0123
print("bary km", 384400*Mm/(Mn+Mm))
print("period days", 27.32*math.sqrt((1+Mm)/(Mn+Mm)))
au=1.496e8; mE=3.003e-6
rh = au*((Mn+Mm)*mE/3)**(1/3); print("Hill", rh, "moon/rh", 384400/rh, "half", rh/2)
print("Hill old", au*((1+Mm)*mE/3)**(1/3))
print("earth from moon deg", 2*math.degrees(math.atan(Rm/384400)), "moon deg",2*math.degrees(math.atan(Rm/384400)))
