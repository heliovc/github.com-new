# EP27 own calculations (Earth without a Moon)
Ms, Mm = 1.989e30, 7.342e22; ds, dm = 149.6e6, 384400.0
r = (Ms / Mm) * (dm / ds) ** 3
print("solar/lunar tide ratio", round(r, 3))
print("spring tide units", 1 + r, "neap", 1 - r, "sun-only share of spring", round(r / (1 + r), 3))
print("moonlight/starlight ratio (0.1 vs 0.002 lux)", 0.1 / 0.002)
yrs = 2026.96 - 1969.55; print("years since Apollo 11 mirror", round(yrs, 2), "drift m", round(yrs * 0.038, 2))
print("nail cm/yr", round(3.47 * 12 / 10, 2))
print("drift fraction 1 in", round(384400e3 / (yrs * 0.038) / 1e6), "million")
print("laser round trip s", round(2 * 384400e3 / 2.998e8, 2))
print("days per year at 21.9 h", round(365.25 * 24 / 21.9))
print("ms per century over 620 Myr avg", round((24 - 21.9) * 3.6e6 / 6.2e6, 2))
print("Moon/Earth diameter", round(3474.8 / 12742, 3), "mass", round(7.342e22 / 5.972e24, 4))
