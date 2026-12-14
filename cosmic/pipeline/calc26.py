# EP26 own calculations (Sun -> black hole of the same mass)
import math
G=6.674e-11; c=2.998e8; Ms=1.989e30; AU=1.496e11; Rs_sun=6.957e8; sigma=5.670e-8; hbar=1.0546e-34; kB=1.380649e-23
rs=2*G*Ms/c**2; print("Schwarzschild radius km", rs/1e3, "diameter km", 2*rs/1e3)
print("shrink factor (radius)", Rs_sun/rs)
print("light time Sun->Earth s", AU/c, "min", AU/c/60)
for n,a in [("Mercury",0.387),("Venus",0.723),("Mars",1.524),("Jupiter",5.203),("Saturn",9.537),("Uranus",19.19),("Neptune",30.07)]:
    t1=a*AU/c; t2=abs(a-1)*AU/c  # dark front reaches planet, then its last reflected light reaches Earth (planet at opposition / inferior conj.)
    print(n, "front reaches min", round(t1/60,1), "seen dark from Earth (closest config) min", round((t1+t2)/60,1), "h", round((t1+t2)/3600,2))
print("Moon dark after extra s", 384400e3/c)
# Einstein ring for a source far behind, lens at 1 AU
thE=math.sqrt(2*rs/AU); print("Einstein ring radius arcsec", thE*206265, "diameter", 2*thE*206265)
print("Sun limb deflection arcsec", 4*G*Ms/(c**2*Rs_sun)*206265)
# angular size of horizon from 1 AU
print("horizon diameter as seen arcsec", 2*rs/AU*206265)
# Hawking temp & lifetime
TH=hbar*c**3/(8*math.pi*G*Ms*kB); print("Hawking T K", TH)
tev=5120*math.pi*G**2*Ms**3/(hbar*c**4)/3.156e7; print("evaporation yr", tev)
# geothermal equilibrium: Earth heat flow 47 TW
q=47e12/(4*math.pi*6.371e6**2); T=(q/sigma)**0.25; print("heat flux W/m2",q,"T K",T,"C",T-273.15)
# density as a black hole: mass / volume inside horizon
V=4/3*math.pi*rs**3; print("mean density inside horizon kg/m3", Ms/V)
# gravity at 1 AU unchanged; orbital speed
print("Earth orbital speed km/s", math.sqrt(G*Ms/AU)/1e3)
# heliosphere: solar wind 400 km/s to 94 AU termination shock and 121 AU heliopause
for d in (94,121): print(d,"AU at 400 km/s years", d*AU/400e3/3.156e7)
# tidal stretch at Sun's old surface distance vs near horizon for a 2 m person
for r in (Rs_sun, 1000e3, 100e3, rs):
    print("r km",r/1e3,"g's",G*Ms/r**2/9.81,"tidal over 2 m in g", 2*G*Ms*2/r**3/9.81)
