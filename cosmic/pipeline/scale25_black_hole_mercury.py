# Scale Short #25 — Our Galaxy's Black Hole Fits Inside Mercury's Orbit (Cosmic Scale)
# Format: "small vs giant". Sagittarius A*: about 4 million Suns (EHT 2022 release: "4 million times more massive than our Sun";
# GRAVITY Collaboration 2022: 4.30 million), about 27,000 light-years away (NASA/EHT). EHT image released 12 May 2022, made by linking
# radio observatories around the world into one Earth-sized telescope. NASA: Mercury's mean distance from the Sun 57.9 million km; Sun radius 696,000 km.
# Own calc: Schwarzschild radius 2GM/c² = 2.953 km × 4.3e6 = 12.7 million km -> horizon 25.4 million km wide = 18.3 Suns;
# Mercury's orbit is 115.8 million km wide = 4.5 horizons across.
# Visual NEW: "sgra" (horizon to scale inside Mercury's orbit, Suns across the horizon, Earth-sized telescope). Loop: tail returns to the hook.
TITLE = "Our Galaxy's Black Hole Fits Inside Mercury's Orbit"
THEME = {"accent": (255, 150, 70), "accent2": (150, 200, 255), "tint": (30, 10, 2)}
BIG = {"num": "4 MILLION SUNS", "top": "INSIDE MERCURY'S ORBIT"}

BEATS = [
 {"say": "Four million Suns, inside Mercury's orbit.", "vis": {"type": "sgra", "mode": "hook"}},
 {"say": "At the center of our galaxy sits Sagittarius A star. A black hole with the mass of about four million Suns.",
  "vis": {"type": "sgra", "mode": "mass", "head": {"num": "SAGITTARIUS A*", "top": "OUR GALAXY'S BLACK HOLE"}}},
 {"say": "Its event horizon, the point of no return, is about twenty five million kilometers wide. Eighteen Suns, side by side.",
  "vis": {"type": "sgra", "mode": "row", "head": {"num": "18 SUNS WIDE", "top": "THE EVENT HORIZON"}}},
 {"say": "Sounds huge. But put it where our Sun is, and it sits deep inside the orbit of Mercury, the closest planet.",
  "vis": {"type": "sgra", "mode": "mercury", "head": {"num": "INSIDE MERCURY", "top": "SAME SCALE"}}},
 {"say": "In twenty twenty two, astronomers linked radio telescopes across the planet to photograph it, from twenty seven thousand light years away.",
  "vis": {"type": "sgra", "mode": "far", "head": {"num": "FIRST PHOTO: 2022", "top": "EVENT HORIZON TELESCOPE"}}},
 {"say": "What should we shrink down next? Four million Suns, inside Mercury's orbit.",
  "vis": {"type": "sgra", "mode": "tail"}},
]

SOURCES = ["Event Horizon Telescope / ESO (12 May 2022): first image of Sagittarius A*, the black hole at the centre of the Milky Way, about 4 million times the mass of the Sun, about 27,000 light-years away; observatories around the world linked into one Earth-sized virtual telescope",
           "GRAVITY Collaboration (2022), Astronomy & Astrophysics: mass of Sagittarius A* about 4.30 million solar masses",
           "NASA: Mercury's mean distance from the Sun 57.9 million km; Sun radius 696,000 km",
           "Own calculations: event horizon radius 2GM/c² = 2.953 km × 4.3 million = 12.7 million km, so about 25.4 million km wide = 18.3 Suns; Mercury's orbit is 115.8 million km wide, about 4.5 horizons across"]
