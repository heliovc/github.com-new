# Ranking #43 — Top 5 Shiniest Moons in the Solar System (Cosmic Scale)
# Ranked by geometric albedo measured at true opposition with Hubble (Verbiscer, French, Showalter & Helfenstein 2007, Science 315:815,
# "Enceladus: Cosmic Graffiti Artist Caught in the Act"): Enceladus 1.375, Tethys 1.229, Dione 0.998, Mimas 0.962, Rhea 0.949 — the
# moons inside Saturn's E ring, coated by ice grains from Enceladus' plumes. Our Moon: geometric albedo 0.12 (NASA NSSDC Moon fact sheet).
# Geometric albedo = brightness at zero phase angle relative to a perfectly white, flat (Lambertian) disc of the same size; icy surfaces
# backscatter strongly, so values above 1 are possible. Own calc: 0.949 / 0.12 = 7.9× our Moon; 1.375 / 0.12 = 11.5×.
# Visual NEW: "albedo". Theme NEW: frost white / ice blue on Saturn-gold dusk.
TITLE = "Top 5 Shiniest Moons in the Solar System"
THEME = {"accent": (255, 214, 120), "accent2": (170, 225, 255), "star_col": (230, 240, 255), "tint": (40, 30, 20),
         "bar": "TOP 5 SHINIEST MOONS", "hook": "albedo", "outro": "albedo",
         "outro_note": "all five orbit Saturn"}

HOOK = {"say": "This moon looks brighter than pure white.",
        "big": "138%", "top": "#1 reflects more than a white disc", "sub": "the 5 shiniest moons (geometric albedo)"}

ITEMS = [
 {"rank": 5, "name": "Rhea", "short": "Rhea", "tag": "Saturn's second-biggest moon", "num": 94.9, "dec": 1, "suffix": "%", "unit": "geometric albedo",
  "source": "Verbiscer et al. 2007, Science (Hubble)", "vis": {"type": "albedo", "kind": "plain", "note": "8 times shinier than our Moon"},
  "say": "Number five. Rhea. Ninety five percent. Eight times shinier than our Moon."},
 {"rank": 4, "name": "Mimas", "short": "Mimas", "tag": "the moon with one giant crater", "num": 96.2, "dec": 1, "suffix": "%", "unit": "geometric albedo",
  "source": "Verbiscer et al. 2007, Science (Hubble)", "vis": {"type": "albedo", "kind": "mimas", "note": "its crater is a third of its width"},
  "say": "Number four. Mimas, the moon with one giant crater. Ninety six percent."},
 {"rank": 3, "name": "Dione", "short": "Dione", "tag": "ice cliffs on one side", "num": 99.8, "dec": 1, "suffix": "%", "unit": "geometric albedo",
  "source": "Verbiscer et al. 2007, Science (Hubble)", "vis": {"type": "albedo", "kind": "dione", "note": "just under the 100% line"},
  "say": "Number three. Dione. Ninety nine point eight percent. As white as a perfect white disc."},
 {"rank": 2, "name": "Tethys", "short": "Tethys", "tag": "past the 100% line", "num": 122.9, "dec": 1, "suffix": "%", "unit": "geometric albedo",
  "source": "Verbiscer et al. 2007, Science (Hubble)", "vis": {"type": "albedo", "kind": "tethys", "note": "yes, over 100%"},
  "say": "Number two. Tethys. A hundred and twenty three percent. Yes, over a hundred."},
 {"rank": 1, "name": "Enceladus", "short": "Enceladus", "tag": "it paints the other four", "num": 137.5, "dec": 1, "suffix": "%", "unit": "geometric albedo",
  "source": "Verbiscer et al. 2007, Science (Hubble)", "vis": {"type": "albedo", "kind": "enceladus", "note": "its geysers snow on itself"},
  "say": "And number one. Enceladus. A hundred and thirty eight percent. Its geysers spray fresh ice over itself, and over the other four."},
]

OUTRO = {"say": "Over a hundred percent means it bounces sunlight back better than a perfectly white flat disc. Our Moon? Twelve percent. Which moon should we measure next? Subscribe to Cosmic Scale."}

SOURCES = ["Verbiscer, French, Showalter & Helfenstein (2007), Science 315, 815: \"Enceladus: Cosmic Graffiti Artist Caught in the Act\" — Hubble geometric albedos at true opposition: Enceladus 1.375, Tethys 1.229, Dione 0.998, Mimas 0.962, Rhea 0.949; the E-ring moons are coated with ice grains from Enceladus",
           "NASA NSSDC Moon fact sheet: geometric albedo of our Moon 0.12",
           "Geometric albedo compares an object with a perfectly white, flat disc of the same size seen face-on with the Sun behind the viewer; fresh frost scatters light back toward the Sun so strongly that values above 100% are possible",
           "Own calculations: Rhea 0.949 ÷ 0.12 ≈ 8 times our Moon; Enceladus ≈ 11.5 times",
           "Moons and light beams are drawn by code at one common exposure (illustrative)"]
