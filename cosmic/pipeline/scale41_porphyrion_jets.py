# Scale Short #41 — This Black Hole's Jets Are 140 Milky Ways Long (Cosmic Scale)
# Format: "small vs giant" (our whole galaxy vs one black hole's jets). Caltech news / Oei et al., Nature (2024): Porphyrion, the largest
# known pair of black-hole jets, spans about 23 million light-years, "the equivalent of lining up 140 Milky Way galaxies back to back";
# seen when the universe was about 6.3 billion years old (LOFAR radio + Keck). NASA: Andromeda is about 2.5 million ly away
# -> 23 / 2.5 = 9.2. USGS: Earth is about 4.54 billion years old -> it formed when the universe was ~9.3 billion years old (13.8 − 4.54).
# Visual NEW: "jets" (numpy radio jets + lobes, 140-galaxy strip, log zoom, Andromeda gaps, cosmic timeline). Theme NEW: radio magenta / cyan on deep navy.
TITLE = "This Black Hole's Jets Are 140 Milky Ways Long"
THEME = {"accent": (255, 120, 230), "accent2": (120, 235, 255), "tint": (10, 12, 44)}
BIG = {"num": "140 MILKY WAYS", "top": "ONE BLACK HOLE'S JETS"}

BEATS = [
 {"say": "One jet. 140 galaxies long.", "vis": {"type": "jets", "mode": "hook"}},
 {"say": "Start with our whole galaxy, the Milky Way. Now line them up along these jets. Ten. Fifty. A hundred and forty, back to back.",
  "vis": {"type": "jets", "mode": "zoom", "head": {"num": "23 MILLION LY", "top": "TIP TO TIP"}}},
 {"say": "Andromeda, our big neighbor, is two and a half million light-years away. These jets would cover that gap more than nine times.",
  "vis": {"type": "jets", "mode": "andromeda", "head": {"num": "9×", "top": "THE GAP TO ANDROMEDA"}}},
 {"say": "It's called Porphyrion. The light we see left it when the universe was six point three billion years old. Before Earth even existed.",
  "vis": {"type": "jets", "mode": "light", "head": {"num": "PORPHYRION", "top": "FOUND IN 2024"}}},
 {"say": "What should we line up next? One jet. 140 galaxies long.", "vis": {"type": "jets", "mode": "tail"}},
]

SOURCES = ["Caltech (2024) and Oei et al., Nature (2024): Porphyrion, the largest known pair of black-hole jets, spans about 23 million light-years, the equivalent of 140 Milky Way galaxies back to back; it is seen as it was when the universe was about 6.3 billion years old (LOFAR radio telescopes, Keck Observatory)",
           "NASA: the Andromeda galaxy is about 2.5 million light-years away; the universe is about 13.8 billion years old",
           "USGS: Earth is about 4.54 billion years old",
           "Own calculations: 23 / 2.5 = 9.2 Milky Way–Andromeda gaps; Earth formed when the universe was about 9.3 billion years old (13.8 − 4.54), after the light left",
           "Jets, lobes and galaxies are drawn by code (illustration); the 140-galaxy strip is to scale with the jets"]
