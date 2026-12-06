# Scale Short #33 — Split the Solar System Into 10,000 Beads. Earth Doesn't Get One (Cosmic Scale)
# Format: "small vs giant" by mass. NASA NSSDC fact sheets (kg): Sun 1.989e30; Jupiter 1.898e27; Saturn 5.683e26; Neptune 1.024e26;
# Uranus 8.681e25; Earth 5.972e24; Venus 4.867e24; Mars 6.42e23; Mercury 3.30e23. NASA: the Sun holds 99.8% of the solar system's mass.
# Own calc (Sun + 8 planets): Sun 99.866% -> 9,987 of 10,000 beads; planets 13.4 beads (Jupiter 9.53, Saturn 2.85, Neptune 0.51, Uranus 0.44,
# Earth 0.030); one Earth-sized share = 1 / 333,500 of the total. Moons, asteroids, comets add < 0.001% and are left out.
# Visual NEW: "beadjar" (glass jar of 100 × 100 beads drawn by code, fractional-pie beads, zoomed single bead, jar of 333,000).
TITLE = "Split the Solar System Into 10,000 Beads. Earth Doesn't Get One"
THEME = {"accent": (255, 205, 90), "accent2": (120, 190, 255), "tint": (30, 18, 8)}
BIG = {"num": "10,000 BEADS", "top": "EARTH DOESN'T GET ONE"}

BEATS = [
 {"say": "Ten thousand beads. Earth doesn't get one.", "vis": {"type": "beadjar", "mode": "hook"}},
 {"say": "Take everything in the solar system, and split its mass into ten thousand equal beads.",
  "vis": {"type": "beadjar", "mode": "pour", "head": {"num": "10,000 BEADS", "top": "= ALL THE MASS"}}},
 {"say": "The Sun takes nine thousand nine hundred eighty seven of them. Ninety nine point eight seven percent.",
  "vis": {"type": "beadjar", "mode": "sun", "head": {"num": "99.87%", "top": "IS THE SUN"}}},
 {"say": "That leaves thirteen beads for every planet. Jupiter takes nine and a half. Saturn, almost three.",
  "vis": {"type": "beadjar", "mode": "rest", "head": {"num": "13 BEADS", "top": "FOR ALL 8 PLANETS"}}},
 {"say": "And Earth, with every ocean and mountain, gets three hundredths of one bead.",
  "vis": {"type": "beadjar", "mode": "earth", "head": {"num": "0.03 BEAD", "top": "THAT'S EARTH"}}},
 {"say": "To give Earth one whole bead, you'd need a jar of three hundred thirty three thousand.",
  "vis": {"type": "beadjar", "mode": "big", "head": {"num": "333,000 BEADS", "top": "TO GIVE EARTH ONE"}}},
 {"say": "What should we split next? Ten thousand beads. Earth doesn't get one.",
  "vis": {"type": "beadjar", "mode": "tail"}},
]

SOURCES = ["NASA Science, Sun facts: the Sun holds 99.8% of the solar system's mass",
           "NASA NSSDC planetary fact sheets (kg): Sun 1.989 × 10^30; Jupiter 1.898 × 10^27; Saturn 5.683 × 10^26; Neptune 1.024 × 10^26; Uranus 8.681 × 10^25; Earth 5.972 × 10^24; Venus 4.867 × 10^24; Mars 6.42 × 10^23; Mercury 3.30 × 10^23",
           "Own calculations (Sun + 8 planets): Sun 99.87% = 9,987 of 10,000 beads; planets 13.4 beads (Jupiter 9.5, Saturn 2.9, Neptune 0.5, Uranus 0.4); Earth 0.03 bead, or 1 in about 333,500; moons and small bodies add less than 0.001%",
           "Jar and beads are illustrations drawn by code"]
