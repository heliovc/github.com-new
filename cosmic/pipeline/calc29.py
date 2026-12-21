# EP29 own calculations: What if Earth were hollow? (NASA NSSDC: R = 6,371 km, M = 5.972e24 kg, mean density 5,514 kg/m3)
import math
G = 6.674e-11; R = 6.371e6; M = 5.972e24; g0 = G * M / R**2
rho_rock, rho_iron, rho_mean = 2700.0, 7870.0, 3 * M / (4 * math.pi * R**3)
def shell(t, rho):
    ri = R - t; m = 4 / 3 * math.pi * rho * (R**3 - ri**3); g = G * m / R**2
    # mean membrane stress: hemisphere-to-hemisphere pull F = pi * integral(rho g(r) r^2 dr), over the annulus pi(R^2 - ri^2)
    n = 2000; F = 0
    for i in range(n):
        r = ri + (i + 0.5) * t / n; mr = 4 / 3 * math.pi * rho * (r**3 - ri**3)
        F += math.pi * rho * G * mr / r**2 * r * r * t / n
    return m, g, F / (math.pi * (R**2 - ri**2))
if __name__ == "__main__":
    print("g0", round(g0, 3), "mean density", round(rho_mean))
    print("all-granite solid Earth weight fraction", round(rho_rock / rho_mean, 3))
    for t in [1e3, 10e3, 17e3, 30e3, 100e3, 1000e3]:
        m, g, s = shell(t, rho_rock)
        print(f"granite shell {t/1e3:6.0f} km  mass {m/M:.4f} M  g {g/g0*100:6.2f}%  70kg->{70*g/g0:6.2f} kg  stress {s/1e6:8.1f} MPa")
    lo, hi = 1e3, 2e6
    for _ in range(60):
        mid = (lo + hi) / 2
        if shell(mid, rho_rock)[2] < 150e6: lo = mid
        else: hi = mid
    m, g, s = shell(lo, rho_rock); print("max granite shell at 150 MPa:", round(lo / 1e3, 1), "km  g%", round(g / g0 * 100, 2), "70kg->", round(70 * g / g0, 2))
    ri = (R**3 - 3 * M / (4 * math.pi * rho_iron))**(1 / 3); m, g, s = shell(R - ri, rho_iron)
    print("iron shell with Earth's mass: inner radius", round(ri / 1e3), "km thickness", round((R - ri) / 1e3), "stress GPa", round(s / 1e9), "x granite", round(s / 150e6))
    print("cavity crossing at 5 km/h (17 km shell):", round(2 * (R - 17e3) / 5e3 / 24, 1), "days")
    for k, nm in [(0.4, "uniform"), (0.3307, "Earth"), (2 / 3, "hollow")]:
        print(nm, "rolling accel factor", round(1 / (1 + k), 3), "time rel. to Earth", round(math.sqrt((1 + k) / 1.3307), 3))
    print("Kola 12,262 m share of radius %", round(12262 / 6371e3 * 100, 2))
    print("Bennu 1,190 vs CM chondrite grain ~2,200 empty share", round(1 - 1190 / 2200, 2))
