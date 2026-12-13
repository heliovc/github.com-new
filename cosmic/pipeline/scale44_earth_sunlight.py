# Scale Short #44 — Earth Catches 1 in 2.2 Billion of the Sun's Light (Cosmic Scale)
# Format: "small vs giant". Earth's cross-section / area of a sphere at 1 AU = R² / (4 d²), R = 6,371 km, d = 149.6 million km
# -> 4.53e-10 = 1 in 2.2 billion. Check: 1,361 W/m² (NASA, total solar irradiance) × π R² = 1.74e17 W (174 petawatts); solar
# luminosity 3.828e26 W (IAU 2015 nominal) -> same 4.53e-10. A 4K screen has 3,840 × 2,160 = 8,294,400 pixels -> 266 screens.
# Humanity's primary energy use: about 592–620 exajoules a year (Energy Institute, Statistical Review of World Energy) -> sunlight
# hitting Earth delivers that in 57–60 minutes.
# Visual NEW: "sunshare" (rays in every direction + 1 AU shell + circled Earth, magnifier, grid of 266 4K screens with one lit pixel,
# clock vs a year of human energy). Theme NEW: solar amber / sky blue on near-black.
TITLE = "Earth Catches 1 in 2.2 Billion of the Sun's Light"
THEME = {"accent": (255, 200, 80), "accent2": (120, 200, 255), "tint": (30, 18, 4)}
BIG = {"num": "1 IN 2.2 BILLION", "top": "SUN RAYS THAT HIT EARTH"}

BEATS = [
 {"say": "Earth catches one in two billion.", "vis": {"type": "sunshare", "mode": "hook"}},
 {"say": "The Sun shines in every direction. From a hundred fifty million kilometers away, Earth is a tiny target. It catches about one ray in two point two billion.",
  "vis": {"type": "sunshare", "mode": "rays", "head": {"num": "150 MILLION KM", "top": "FROM THE SUN TO US"}}},
 {"say": "Picture all of the Sun's light spread over two hundred sixty six four K screens. Earth gets one pixel.",
  "vis": {"type": "sunshare", "mode": "screens", "head": {"num": "266 SCREENS", "top": "EARTH GETS ONE PIXEL"}}},
 {"say": "And that one pixel is still enormous. In about an hour, Earth gets more sunlight than all the energy humanity uses in a whole year.",
  "vis": {"type": "sunshare", "mode": "power", "head": {"num": "≈ 1 HOUR", "top": "= A YEAR OF HUMAN ENERGY"}}},
 {"say": "Where does the rest go? Earth catches one in two billion.", "vis": {"type": "sunshare", "mode": "tail"}},
]

SOURCES = ["NASA: Earth's mean radius is 6,371 km; average distance to the Sun is about 149.6 million km; total solar irradiance is about 1,361 watts per square metre",
           "IAU 2015 nominal solar luminosity: 3.828 × 10^26 watts",
           "Own calculations: Earth's cross-section divided by a sphere at Earth's distance = 6,371² / (4 × 149,600,000²) = 4.5 × 10^-10, about 1 in 2.2 billion; 1,361 W/m² × Earth's cross-section = 174 petawatts, the same fraction of the Sun's output",
           "A 4K screen has 3,840 × 2,160 = 8,294,400 pixels; 2.2 billion / 8.3 million ≈ 266 screens",
           "Energy Institute, Statistical Review of World Energy: world primary energy use is about 600 exajoules a year; 600 × 10^18 J / 1.74 × 10^17 W ≈ 57–60 minutes",
           "Rays, Sun and screens are drawn by code (illustration); Earth is circled because at this scale it would be far smaller than a pixel"]
