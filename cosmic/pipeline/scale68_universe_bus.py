# Scale Short #68 — Shrink the Universe to the Size of Earth. Our Galaxy Is a School Bus (Cosmic Scale)
# Format: shrink the biggest thing to an everyday size. Observable universe ~93 billion ly across -> Earth 12,742 km: 1 ly = 0.137 mm.
# Milky Way ~100,000 ly (NASA) -> 13.7 m = the longest US school bus, 45 ft (National School Transportation Specifications);
# Andromeda 2.5 million ly (NASA) -> 343 m (3.3 pitches of 105 m); Proxima Centauri 4.25 ly -> 0.58 mm (a grain of sand);
# Solar System to Neptune (60 AU across = 0.00095 ly) -> 0.13 µm (most viruses are ~0.02–0.3 µm; flu ~0.1 µm).
# Visual NEW: "unibus" (school bus drawn by code under a tilted spiral galaxy of the same length, cosmic-web sphere collapsing into
# Earth, top-down street with 2 buses 343 m apart, lenses: sand grain on a mm ruler, virus beside the Solar System).
# Theme NEW: school-bus yellow / sky blue on night street navy.
TITLE = "Shrink the Universe to the Size of Earth. Our Galaxy Is a School Bus"
THEME = {"accent": (255, 196, 30), "accent2": (110, 190, 255), "tint": (8, 16, 34)}
BIG = {"num": "13.7 METERS", "top": "IF THE UNIVERSE WERE EARTH"}

BEATS = [
 {"say": "Shrink the whole universe to the size of Earth. Our galaxy becomes a school bus.", "vis": {"type": "unibus", "mode": "hook"}},
 {"say": "The universe we can see is about ninety three billion light years across. Squeeze it down to one planet.",
  "vis": {"type": "unibus", "mode": "shrink", "head": {"num": "93 BILLION LY", "top": "→ 12,742 KM"}}},
 {"say": "Now one light year is a seventh of a millimeter. The Milky Way, a hundred thousand light years wide, is thirteen point seven meters. The longest school bus.",
  "vis": {"type": "unibus", "mode": "bus", "head": {"num": "1 LY = 0.14 MM", "top": "THE MILKY WAY = A BUS"}}},
 {"say": "Andromeda, our big neighbor, is another bus parked three hundred forty meters down the road.",
  "vis": {"type": "unibus", "mode": "road", "head": {"num": "343 METERS", "top": "TO ANDROMEDA"}}},
 {"say": "Inside our bus, the Sun and the nearest star sit half a millimeter apart. And the entire solar system? The size of a virus.",
  "vis": {"type": "unibus", "mode": "tiny", "head": {"num": "0.13 µm", "top": "THE WHOLE SOLAR SYSTEM"}}},
 {"say": "What should we shrink next? Make the universe the size of Earth, and our galaxy is a school bus.",
  "vis": {"type": "unibus", "mode": "tail"}},
]

SOURCES = ["NASA / Wikipedia (observable universe): about 93 billion light-years across; Earth is 12,742 km wide",
           "NASA: the Milky Way is about 100,000 light-years across; the Andromeda galaxy is about 2.5 million light-years away",
           "National School Transportation Specifications (US): school buses can be up to 45 ft (13.7 m) long",
           "Proxima Centauri is 4.25 light-years away; Neptune orbits 30 AU from the Sun (NASA)",
           "Own calculations: 1 light-year = 0.137 mm; Milky Way 13.7 m; Andromeda 343 m; nearest star 0.58 mm; Solar System to Neptune 0.13 µm (a virus is ~0.1 µm)"]
