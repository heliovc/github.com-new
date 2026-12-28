# EP30 own numbers: shrink the universe to six everyday objects (one scale per object)
LY = 9.4607e15; AU = 1.495978707e11
D = dict(earth=12.742e6, moon=3.4748e6, sun=1.3914e9, jupiter=139.82e6, mars=6.779e6, neptune=49.244e6)
def show(name, k, items):
    print(f"\n== {name}: 1 : {1/k:,.3g}")
    for lab, m in items:
        x = m * k
        s = f"{x*1e3:.3g} mm" if x < 1 else (f"{x:.3g} m" if x < 1000 else f"{x/1e3:,.4g} km")
        if x < 1e-3: s = f"{x*1e6:.3g} µm" if x > 1e-6 else (f"{x*1e9:.3g} nm" if x > 1e-9 else f"{x*1e12:.3g} pm")
        print(f"  {lab:28s} {s}")
k1 = 0.05715 / D['earth']
show("POOL BALL = EARTH", k1, [("moon", D['moon']), ("moon dist", 384.4e6), ("Everest", 8849), ("Everest->Challenger", 8849 + 10935),
     ("equ-polar diam diff", 12756.3e3 - 12713.5e3), ("Karman 100 km", 100e3), ("ISS 400 km", 400e3), ("sun", D['sun']), ("sun dist", 149.6e9),
     ("mars", D['mars']), ("proxima 4.2465 ly", 4.2465 * LY), ("obs universe 93 Gly", 93e9 * LY)])
print("  universe at pool-ball scale in ly:", 93e9 * LY * k1 / LY)
print("  light speed mm/s:", 299792458 * k1 * 1e3)
k2 = 0.02 / D['earth']
show("GRAPE = EARTH", k2, [("sun", D['sun']), ("sun dist", 149.6e9), ("jupiter", D['jupiter']), ("neptune", D['neptune']), ("mars", D['mars']),
     ("moon", D['moon']), ("moon dist", 384.4e6)])
print("  walk sun->grape min at 5 km/h:", 149.6e9 * k2 / (5000 / 60))
k3 = 0.239 / D['sun']
show("BASKETBALL = SUN", k3, [("earth", D['earth']), ("earth dist", 149.6e9), ("jupiter", 142.984e6), ("jupiter dist", 778.5e9),
     ("neptune dist", 4495.1e9), ("voyager 173 AU", 173 * AU), ("proxima", 4.2465 * LY)])
print("  light speed cm/s:", 299792458 * k3 * 100)
k4 = 4.5e6 / (1e5 * LY)
show("USA = MILKY WAY", k4, [("neptune orbit diam 60.14 AU", 60.14 * AU), ("sun", D['sun']), ("earth", D['earth']), ("earth orbit diam", 2 * AU),
     ("voyager", 173 * AU), ("proxima", 4.24 * LY), ("galactic centre 26k ly", 26000 * LY), ("andromeda 2.5 Mly", 2.5e6 * LY)])
k5 = 0.26 / (1e5 * LY)
show("PLATE = MILKY WAY", k5, [("earth orbit diam", 2 * AU), ("neptune orbit diam", 60.14 * AU), ("proxima", 4.2465 * LY), ("andromeda", 2.5e6 * LY), ("sun", D['sun'])])
k6 = D['earth'] / (93e9 * LY)
show("EARTH = UNIVERSE", k6, [("milky way", 1e5 * LY), ("andromeda", 2.5e6 * LY), ("proxima", 4.25 * LY), ("solar sys 60 AU", 60 * AU), ("1 ly", LY)])
print("\nratios between settings:", 1/k1, 1/k2, 1/k3, 1/k4, 1/k5, 1/k6)
