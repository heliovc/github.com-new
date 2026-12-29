# Scale Short #71 — It Takes 746 Copies of Every Planet to Outweigh the Sun (Cosmic Scale)
# Format: everyday object (a playground seesaw) + number in the title (week 21/12 guideline).
# NASA planetary fact sheet (10^24 kg): Mercury 0.330, Venus 4.87, Earth 5.97, Mars 0.642, Jupiter 1,898, Saturn 568, Uranus 86.8,
# Neptune 102 -> 2,666.6. NASA Sun fact sheet: ~1,988,400 × 10^24 kg.
# Own calc: planets = 0.134% of the Sun; Sun / planets = 745.7 -> set 746 tips the seesaw; shares of the planets' mass: Jupiter 71.2%,
# Saturn 21.3%, Neptune 3.8%, Uranus 3.3%, Earth 0.22%; Sun = 333,000 Earths.
# Visual NEW: "seesaw" (playground seesaw drawn by code, 746-square Sun grid, stacked mass bar + lens, crate tower with set counter).
# Theme NEW: gold + violet on deep purple.
TITLE = "It Takes 746 Copies of Every Planet to Outweigh the Sun"
THEME = {"accent": (255, 200, 70), "accent2": (175, 150, 255), "tint": (24, 10, 44)}
BIG = {"num": "746 SETS", "top": "OF ALL 8 PLANETS = 1 SUN"}

BEATS = [
 {"say": "It takes seven hundred forty six copies of every planet to outweigh the Sun.", "vis": {"type": "seesaw", "mode": "hook"}},
 {"say": "Put all eight planets on one end of a seesaw. Mercury, Venus, Earth, Mars, Jupiter, Saturn, Uranus, Neptune. The Sun on the other end. Nothing moves.",
  "vis": {"type": "seesaw", "mode": "load", "head": {"num": "8 PLANETS", "top": "VS ONE STAR"}}},
 {"say": "Together, the planets weigh just zero point one three percent of the Sun.",
  "vis": {"type": "seesaw", "mode": "grid", "head": {"num": "0.13%", "top": "ALL 8 PLANETS VS THE SUN"}}},
 {"say": "And most of that is Jupiter. Seventy one percent. Saturn adds twenty one. Earth? About a fifth of one percent.",
  "vis": {"type": "seesaw", "mode": "share", "head": {"num": "71% JUPITER", "top": "OF ALL THE PLANETS' MASS"}}},
 {"say": "So keep adding full sets. A hundred. Four hundred. Seven hundred. The seesaw only tips at set number seven hundred forty six.",
  "vis": {"type": "seesaw", "mode": "stack", "head": {"num": "KEEP ADDING", "top": "FULL SETS OF PLANETS"}}},
 {"say": "What should we put on the seesaw next? It takes seven hundred forty six copies of every planet to outweigh the Sun.", "vis": {"type": "seesaw", "mode": "tail"}},
]

SOURCES = ["NASA planetary fact sheet (masses, 10^24 kg): Mercury 0.330, Venus 4.87, Earth 5.97, Mars 0.642, Jupiter 1,898, Saturn 568, Uranus 86.8, Neptune 102",
           "NASA Sun fact sheet: mass about 1,988,400 × 10^24 kg (1.99 × 10^30 kg)",
           "Own calculations: all 8 planets = 2,666.6 × 10^24 kg = 0.134% of the Sun; Sun ÷ planets = 745.7, so set 746 tips it; Jupiter = 71% and Saturn = 21% of the planets' mass, Earth 0.22%",
           "Seesaw, crates and planets drawn by code; planet sizes on the seesaw are illustrative, the masses and counts are exact"]
