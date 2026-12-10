# Scale Short #38 — This Moon Is Wider Than Mercury (Cosmic Scale)
# Format: "small vs giant" / "X inside Y". NASA: Ganymede is 5,268 km across, the largest moon, bigger than Mercury (4,879 km);
# Titan 5,150 km; Callisto 4,821 km. NASA NSSDC masses: Ganymede 1.4819e23 kg, Mercury 3.3011e23 kg -> Mercury 2.23× heavier (own calc);
# densities 1.94 vs 5.43 g/cm³. NASA: Mercury's metallic core is ~2,020 km in radius, ~85% of the planet's radius. NASA/Hubble (2015):
# Ganymede has a salty ocean under its icy crust. Own calc: 4,879 - 4,821 = 58 km.
# Visual NEW: "moonplanet" (overlay, same-scale row with Mercury line, beam balance, cutaways). Theme NEW: amber / aqua on slate.
TITLE = "This Moon Is Wider Than Mercury. Mercury Is Twice as Heavy"
THEME = {"accent": (255, 190, 90), "accent2": (110, 235, 225), "tint": (18, 26, 36)}
BIG = {"num": "5,268 KM", "top": "A MOON WIDER THAN A PLANET"}

BEATS = [
 {"say": "This moon is wider than a planet.", "vis": {"type": "moonplanet", "mode": "hook"}},
 {"say": "Ganymede, Jupiter's biggest moon, is five thousand two hundred sixty eight kilometers wide. Mercury is four thousand eight hundred seventy nine.",
  "vis": {"type": "moonplanet", "mode": "row", "reveal": 3, "line": True, "head": {"num": "+389 KM", "top": "WIDER THAN MERCURY"}}},
 {"say": "Saturn's moon Titan beats Mercury too. Callisto misses by just fifty eight kilometers.",
  "vis": {"type": "moonplanet", "mode": "row", "reveal": 4, "from": 3, "line": True, "miss": True, "head": {"num": "2 MOONS", "top": "BEAT A PLANET"}}},
 {"say": "But put them on a scale, and Mercury is more than twice as heavy.",
  "vis": {"type": "moonplanet", "mode": "weigh", "head": {"num": "2.2×", "top": "MERCURY IS HEAVIER"}}},
 {"say": "Mercury is mostly iron, its core fills eighty five percent of its width. Ganymede is half ice, with a salty ocean hidden under the crust.",
  "vis": {"type": "moonplanet", "mode": "cut", "head": {"num": "IRON vs ICE", "top": "WHAT'S INSIDE"}}},
 {"say": "So which one is really bigger? Tell me below. This moon is wider than a planet.", "vis": {"type": "moonplanet", "mode": "tail"}},
]

SOURCES = ["NASA: Ganymede is 5,268 km across, the largest moon in the solar system and bigger than Mercury; Titan is about 5,150 km across; Callisto about 4,821 km",
           "NASA NSSDC fact sheets: Mercury is 4,879 km across, mass 3.30 × 10^23 kg, density 5.43 g/cm³; Ganymede mass 1.48 × 10^23 kg, density 1.94 g/cm³",
           "NASA: Mercury's metallic core has a radius of about 2,020 km, about 85% of the planet's radius; NASA/Hubble (2015): Ganymede has a salty ocean beneath its icy crust",
           "Own calculations: Mercury is 2.2 times Ganymede's mass; Ganymede is 389 km wider; Callisto is 58 km narrower than Mercury",
           "Moons and planets are drawn by code at true relative size; cutaways are simplified"]
