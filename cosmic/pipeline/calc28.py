# EP28 own numbers: planets placed at the Moon's mean distance (384,400 km, centre to centre). NASA NSSDC fact sheets.
import math
D = 384400.0
MOON = dict(m=7.346e22, d=3474.8, alb=0.12)
ME = 5.972e24; RE = 6371.0
P = {  # mass kg, equatorial diameter km, mean diameter km, geometric albedo (NSSDC)
 "Mercury": (3.301e23, 4879, 4879, 0.142), "Mars": (6.417e23, 6792, 6779, 0.170), "Venus": (4.867e24, 12104, 12104, 0.689),
 "Neptune": (1.024e26, 49528, 49244, 0.442), "Uranus": (8.681e25, 51118, 50724, 0.488),
 "Saturn": (5.683e26, 120536, 116460, 0.499), "Jupiter": (1.898e27, 142984, 139822, 0.538)}
G = 6.674e-11
moon_ang = 2 * math.degrees(math.asin(MOON["d"] / 2 / D))
print("Moon angular %.3f deg" % moon_ang)
Tm = 2 * math.pi * math.sqrt((D * 1e3) ** 3 / (G * (ME + MOON["m"]))) / 86400
print("Moon period %.2f d ; barycentre %.0f km from Earth centre" % (Tm, D * MOON["m"] / (ME + MOON["m"])))
for n, (m, de, dm, al) in P.items():
    ang = 2 * math.degrees(math.asin(de / 2 / D))
    bright = (dm / MOON["d"]) ** 2 * al / MOON["alb"]
    tide = m / MOON["m"]
    T = 2 * math.pi * math.sqrt((D * 1e3) ** 3 / (G * (ME + m))) / 86400
    bary_from_earth = D * m / (ME + m); bary_from_planet = D - bary_from_earth
    print(f"{n:8s} ang {ang:5.2f} deg = {ang/moon_ang:5.1f} Moons | bright {bright:7.0f}x | tide {tide:8.1f}x | month {T:6.2f} d = {T*24:5.1f} h | "
          f"bary {bary_from_earth:9.0f} km from Earth ctr, {bary_from_planet:8.0f} from planet ctr (planet r {de/2:.0f}) | mass {m/ME:.3f} ME")
# Saturn rings: A ring outer edge 136,775 km; F ring 140,180 km
for rr in (136775, 140180):
    print("rings span %.1f deg" % (2 * math.degrees(math.asin(rr / D))))
# Jupiter shadow: Earth orbital speed around barycentre and eclipse length
m = P["Jupiter"][0]; T = 2 * math.pi * math.sqrt((D * 1e3) ** 3 / (G * (ME + m)))
v = 2 * math.pi * D / T * (m / (ME + m))  # km/s, Earth's speed around barycentre
print("Earth speed around Jupiter %.1f km/s, eclipse ~ %.2f h (shadow ~ 2 R_J)" % (v, 142984 / v / 3600))
print("Jupiter angular radius %.1f deg vs Moon orbit tilt 5.1 deg" % (math.degrees(math.asin(71492 / D))))
# Io comparison
print("Io distance 421,700 km: Jupiter angle %.1f deg" % (2 * math.degrees(math.asin(71492 / 421700))))
# Roche limit (fluid) for Earth around Jupiter / Saturn
for n in ("Jupiter", "Saturn"):
    m, de, dm, al = P[n]; rho_p = m / (4 / 3 * math.pi * (dm / 2 * 1e3) ** 3); rho_e = 5514
    print(n, "density %.0f, fluid Roche for Earth %.0f km" % (rho_p, 2.44 * de / 2 * (rho_p / rho_e) ** (1 / 3)))
# lux under full planet: full Moon 0.1-0.25 lux
for n in ("Venus", "Jupiter", "Saturn"):
    m, de, dm, al = P[n]; b = (dm / MOON["d"]) ** 2 * al / MOON["alb"]; print(n, "lux %.0f-%.0f" % (0.1 * b, 0.25 * b))
# Hill radius of Earth with each partner at 1 AU (to check pair stays bound)
AU = 1.496e8; MS = 1.989e30
for n, (m, *_ ) in P.items():
    print(n, "pair Hill radius %.2e km" % (AU * ((m + ME) / (3 * MS)) ** (1 / 3)))
# Tidal locking of Earth by Jupiter at 384,400 km (Gladman et al. 1996 formula): t = w a^6 I Q / (3 G m_p^2 k2 R^5)
w = 2 * math.pi / 86164; a = D * 1e3; R = RE * 1e3; I = 0.3307 * ME * R ** 2
for n in ("Jupiter", "Saturn", "Venus"):
    for Q, k2 in ((12, 0.3), (100, 0.3)):
        t = w * a ** 6 * I * Q / (3 * G * P[n][0] ** 2 * k2 * R ** 5) / 3.156e7
        print(f"lock by {n}: Q={Q} k2={k2}: {t:,.0f} years")
# heat released while Earth's spin brakes from 23.93 h to the orbital period: E = 1/2 I (w - n)^2
m = P["Jupiter"][0]; nn = 2 * math.pi / (2 * math.pi * math.sqrt(a ** 3 / (G * (ME + m))))
E = 0.5 * I * (w - nn) ** 2
boil = 1.4e21 * (4186 * 85 + 2.26e6)  # ocean mass x (heat 15->100 C + vaporise)
print("despin heat %.2e J, ocean boil %.2e J, ratio %.1f" % (E, boil, E / boil))
