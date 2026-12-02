# EP21 — How Many Earths Fit Inside the Universe? A Number With 60 Digits
# Structure NEW: "six containers" — one Earth-counter that never resets. Each chapter opens on a mechanical counter card (tally:
# CONTAINER n OF 6, digits, and how long counting one Earth per second would take), then a picture of the container TO SCALE.
# Containers: Jupiter -> the Sun -> Betelgeuse -> Stephenson 2-18 -> TON 618's event horizon -> the Milky Way -> the observable universe.
# Twists: real balls leave gaps (Kepler conjecture, 74%); the Sun holds 1.3 million Earths but weighs 333,000; TON 618 spread over its
# horizon is thinner than air; the universe by volume vs the Earths' worth of matter it actually holds.
# Keeps EP20's promise (how many Earths fit inside the biggest things in the universe, from the Sun to the largest black hole).
# Palette: counter mint / amber / rose on near-black.
# New scenes: tally, packjar, nestzoom.
# Own calculations (Python), volume of Earth 1.08321e12 km³ (NASA):
#   Jupiter 1,431.28e12 km³ -> 1,321 Earths (NASA: more than 1,300); 10.97 Earths across.
#   Sun 1.412e18 km³ -> 1,303,500 Earths; 109 Earths across; with real spheres at most 74.05% -> ~965,000; mass 333,000 Earths.
#   Betelgeuse ~700 R☉ (as in EP05/scale15): 343 million Suns -> 4.47e14 Earths (447 trillion).
#   Stephenson 2-18 ~2,150 R☉ (contested): 9.94e9 Suns -> 1.30e16 Earths (13 quadrillion).
#   TON 618 66e9 M☉ -> Schwarzschild radius 2.953 km × M = 1.949e11 km = 1,303 AU; sphere volume 3.10e34 km³ -> 2.86e22 Earths;
#   mean density inside the horizon 66e9 × 1.989e30 kg / 3.10e43 m³ = 0.0042 kg/m³ (sea-level air ~1.2 kg/m³: ~290 times thinner).
#   Milky Way disc 100,000 ly × 1,000 ly: π(50,000 ly)² × 1,000 ly = 7.85e12 ly³ -> 6.1e39 Earths (2.1e17 TON 618 horizons).
#   Observable universe radius 46.5 billion ly -> 3.29e59 Earths, a 60-digit number (5.4e19 Milky Way discs).
#   Counting 1 per second: Jupiter 22 min, Sun 15 days, Betelgeuse 14 million years, Stephenson 2-18 411 million years,
#   TON 618 9.1e14 years (66,000 × the age of the universe), universe 1.0e52 years.
#   Ordinary matter ~1.5e53 kg -> 2.5e28 Earth masses -> fills 1 slot in ~1.3e31.
TITLE = "How Many Earths Fit Inside the Universe? A Number With 60 Digits"
M, A_, R_ = [120, 240, 200], [255, 190, 80], [255, 110, 150]

SCENES = [
 # ---------- HOOK ----------
 {"say": "One Earth. Now, how many of these would it take to fill the whole universe we can see? The answer is a number with sixty digits. And on the way there, we'll meet a black hole that is thinner than the air you're breathing.",
  "vis": {"type": "nestzoom", "z0": 9000, "z1": 6e23, "speed": 0.55, "big": "60 DIGITS", "top": "Earths that fit inside the observable universe", "col": M}},
 {"say": "Today we count Earths. Six containers, each one bigger than the last, and one counter that never resets. We'll start with a planet, and finish with the edge of everything we can see.",
  "vis": {"type": "title", "title": "How Many Earths\nFit Inside?", "sub": "COSMIC SCALE", "brand": True, "subcol": M}},
 {"say": "Two rules. We count by volume, as if every Earth could be poured in like liquid, with no gaps. Earth's volume is about one point zero eight trillion cubic kilometers. And we keep a stopwatch: how long would it take you to count them, one Earth per second, without ever stopping?",
  "vis": {"type": "compare", "left": ["THE RULER", "count by volume", "1 Earth = 1.08 trillion km³", "no gaps, like a liquid"], "right": ["THE STOPWATCH", "1 Earth per second", "no sleep, no breaks", "never reset"], "cols": [M, A_], "strike": False}},

 # ---------- 1 JUPITER ----------
 {"say": "Container one. The biggest planet we have. Jupiter.",
  "vis": {"type": "tally", "n": 1, "count": 1321, "c0": 1, "title": "JUPITER", "sub": "the largest planet", "col": A_}},
 {"say": "Line Earths up across Jupiter's middle and you get eleven. Only eleven. That sounds small. But volume grows with the cube of the width. Eleven times eleven times eleven.",
  "vis": {"type": "packjar", "mode": "line", "body": "jupiter", "k": 10.97, "title": "Jupiter", "across_txt": "11", "lines": ["11 × 11 × 11 ≈ 1,331"], "sub": "NASA: Jupiter is 11 times wider than Earth", "col": A_}},
 {"say": "So Jupiter swallows about one thousand three hundred twenty one Earths. NASA rounds it to more than thirteen hundred. Saturn, the runner up, holds about seven hundred sixty four. Counting Jupiter's Earths, one per second, takes twenty two minutes. Easy. Enjoy it, because that's the last easy number today.",
  "vis": {"type": "packjar", "mode": "fill", "body": "jupiter", "k": 10.97, "count": 1321, "title": "Jupiter", "lines": ["counting time: 22 minutes"], "sub": "own calculation from NASA volumes", "col": A_}},

 # ---------- 2 THE SUN ----------
 {"say": "Container two. Our Sun. A hundred and nine Earths across. Cube that, and the counter jumps to about one point three million.",
  "vis": {"type": "tally", "n": 2, "count": 1303533, "c0": 1321, "title": "THE SUN", "sub": "109 Earths across", "col": A_}},
 {"say": "Watch them pour in. One point three million Earths. Counting one per second, you'd need fifteen days. Fifteen days and nights without sleeping, just to fill one ordinary star.",
  "vis": {"type": "packjar", "mode": "fill", "body": "sun", "k": 109.2, "count": 1303533, "title": "The Sun", "lines": ["counting time: 15 days", "nonstop"], "sub": "NASA Sun fact sheet volume ÷ Earth's", "col": A_}},
 {"say": "And our first container now fits inside the second, almost a thousand times over. By volume, the Sun could hold about nine hundred eighty six Jupiters. Earth, next to both, is a speck you have to circle to find.",
  "vis": {"type": "nestzoom", "z0": 2.2e4, "z1": 8e5, "speed": 0.8, "focus": "earth", "focus_txt": "Earth", "caption": "Earth, Jupiter and the Sun, to scale"}},
 {"say": "But here's the first catch. Earths are balls, not liquid. Pack real balls together and gaps are unavoidable. In sixteen eleven, Johannes Kepler guessed that the best possible packing fills about seventy four percent of the space. It took until nineteen ninety eight for Thomas Hales to prove it, and until twenty seventeen for a computer to check every step of that proof.",
  "vis": {"type": "packjar", "mode": "gaps", "k": 1, "big": "74%", "title": "Balls leave gaps", "lines": ["guessed: Kepler, 1611", "proved: Hales, 1998", "checked by computer: 2017"], "sub": "the Kepler conjecture · Forum of Mathematics, Pi (2017)", "col": R_}},
 {"say": "So if the Earths stayed solid, the Sun would hold at most about nine hundred sixty five thousand. And there's a second twist. By weight, the Sun equals only three hundred thirty three thousand Earths. It's huge, but it's made of light, fluffy gas.",
  "vis": {"type": "compare", "left": ["BY VOLUME", "1.3 million Earths", "as a liquid", "no gaps"], "right": ["REAL LIFE", "~965,000 solid Earths", "74% packing at best", "weight: 333,000 Earths"], "cols": [A_, R_], "strike": False}},

 # ---------- 3 BETELGEUSE ----------
 {"say": "Container three. Betelgeuse, the red shoulder of Orion. You can see it tonight without a telescope. It's around seven hundred times wider than the Sun. Its light takes about five hundred fifty years to reach us.",
  "vis": {"type": "tally", "n": 3, "count": 4.47e14, "c0": 1303533, "title": "BETELGEUSE", "sub": "about 700 Suns wide", "col": R_}},
 {"say": "Seven hundred cubed is three hundred forty three million. That's how many Suns fit inside it. In Earths, about four hundred forty seven trillion. And our stopwatch? Put it where the Sun is, and its surface would swallow Mercury, Venus, Earth and Mars, and reach into the asteroid belt. And our stopwatch? Counting one per second, you'd still be going after fourteen million years.",
  "vis": {"type": "nestzoom", "z0": 3e5, "z1": 5.5e8, "speed": 0.8, "focus": "sun", "focus_txt": "the Sun", "caption": "the Sun and Betelgeuse, to scale"}},
 {"say": "Start counting fourteen million years ago, long before the first humans walked the Earth, and you would only be finishing about now.",
  "vis": {"type": "bignumber", "from": 0, "to": 14, "decimals": 0, "suffix": " million years", "col": R_, "caption": "to count the Earths inside Betelgeuse, one per second"}},

 # ---------- 4 STEPHENSON 2-18 ----------
 {"say": "Container four. Stephenson two eighteen, one of the largest stars ever measured, almost nineteen thousand light years away. Some estimates make it two thousand one hundred fifty times wider than the Sun. That estimate is debated. But if it holds, put it in the Sun's place and its surface would reach past Saturn's orbit.",
  "vis": {"type": "tally", "n": 4, "count": 1.3e16, "c0": 4.47e14, "title": "STEPHENSON 2-18", "sub": "about 2,150 Suns wide (contested)", "col": R_}},
 {"say": "Inside it, about ten billion Suns. Or thirteen quadrillion Earths. A thirteen with fifteen zeros. Counting time, four hundred and eleven million years. Longer than there have been dinosaurs, flowers, or trees with seeds.",
  "vis": {"type": "nestzoom", "z0": 6e8, "z1": 1.8e9, "speed": 0.7, "focus": "sun", "focus_txt": "the Sun (a speck)", "caption": "Betelgeuse inside Stephenson 2-18"}},

 # ---------- 5 TON 618 ----------
 {"say": "And now, the biggest container in this video that isn't made of empty space. A black hole. TON six one eight, a quasar about ten billion light years away, estimated at sixty six billion times the mass of the Sun.",
  "vis": {"type": "tally", "n": 5, "count": 2.86e22, "c0": 1.3e16, "title": "TON 618", "sub": "a black hole of about 66 billion Suns", "col": M}},
 {"say": "A black hole's size is set by its event horizon, the point of no return. For TON six one eight, by our calculation, that horizon is about thirteen hundred times the Earth Sun distance across its radius. Our entire solar system, out to Neptune, is a small dot in the middle. Even light, the fastest thing there is, would need about fifteen days to cross it from one side to the other.",
  "vis": {"type": "nestzoom", "z0": 6e9, "z1": 2.6e11, "speed": 0.75, "focus": "nep", "focus_txt": "our solar system", "caption": "Neptune's orbit inside TON 618's event horizon"}},
 {"say": "Fill that sphere with Earths, and the counter reads about twenty nine sextillion. A twenty nine with twenty one zeros. Counting time? Nine hundred trillion years. Sixty six thousand times the age of the universe.",
  "vis": {"type": "bignumber", "from": 1, "to": 66000, "decimals": 0, "suffix": "×", "col": M, "caption": "the age of the universe, just to count the Earths inside TON 618"}},
 {"say": "Now the strangest part. Spread TON six one eight's mass over the volume inside its horizon, and the average density comes out around four grams per cubic meter. The air around you is about twelve hundred grams per cubic meter. So on average, this monster is roughly three hundred times thinner than air.",
  "vis": {"type": "compare", "left": ["AIR AT SEA LEVEL", "about 1,200 g per m³", "what you breathe", ""], "right": ["TON 618 (AVERAGE)", "about 4 g per m³", "~300 times thinner", "than air"], "cols": [[238, 242, 250], M], "strike": False}},
 {"say": "That's not a trick. A black hole's width grows in step with its mass, but its volume grows with the cube. So the bigger a black hole gets, the lower its average density. Of course, it isn't a gas you could fly through. Cross that horizon, and there is no way back.",
  "vis": {"type": "bullets", "title": "Why giant black holes are 'thin'", "items": ["width grows with mass (× 2)", "volume grows with width cubed (× 8)", "density = mass ÷ volume (÷ 4)", "the inside is not ordinary space"], "col": M, "highlight": 2}},

 # ---------- 6 THE MILKY WAY ----------
 {"say": "Container six. Our home galaxy, the Milky Way. A disc about a hundred thousand light years across and, in most places, about a thousand light years thick. NASA estimates it holds between one hundred and four hundred billion stars, and the Sun is just one of them, about halfway out from the center.",
  "vis": {"type": "tally", "n": 6, "count": 6.1e39, "c0": 2.86e22, "title": "THE MILKY WAY", "sub": "a disc 100,000 light-years wide", "col": A_}},
 {"say": "Pour Earths into that disc, and you'd need about six followed by thirty nine zeros. Or, put another way, about two hundred thousand trillion TON six one eights, stacked side by side. The black hole that broke our stopwatch is a grain of dust here. And the stopwatch itself now reads about ten to the thirty two years. Numbers like that stop meaning anything, which is exactly why we keep the picture on screen.",
  "vis": {"type": "nestzoom", "z0": 3e11, "z1": 6e17, "speed": 0.8, "focus": "ton", "focus_txt": "TON 618's horizon", "caption": "from TON 618 out to the Milky Way, to scale"}},

 # ---------- FINAL: THE OBSERVABLE UNIVERSE ----------
 {"say": "And the last container. Everything we can see. The observable universe stretches about forty six and a half billion light years in every direction.",
  "vis": {"type": "nestzoom", "z0": 6e17, "z1": 6e23, "speed": 0.85, "focus": "mw", "focus_txt": "the Milky Way"}},
 {"say": "Fill it with Earths, and the counter finally stops at about three hundred twenty nine octodecillion. Three point three times ten to the fifty nine. Sixty digits. That's the number from the start. Three hundred twenty nine, followed by fifty seven zeros.",
  "vis": {"type": "tally", "n": 6, "count": 3.29e59, "c0": 6.1e39, "title": "THE OBSERVABLE UNIVERSE", "sub": "46.5 billion light-years in every direction", "col": M}},
 {"say": "Counting them, one per second, would take about ten to the fifty two years. By then, according to current models, every star in the universe will have burned out long before you finish.",
  "vis": {"type": "bignumber", "from": 0, "to": 60, "decimals": 0, "suffix": " digits", "col": M, "caption": "Earths inside the observable universe: about 3.3 × 10⁵⁹"}},
 {"say": "And remember, this is only the part we can see. The observable universe ends where light hasn't had time to reach us yet. Beyond that edge, there's almost certainly more universe, and it may never end. If it doesn't, our counter has no last digit at all.",
  "vis": {"type": "nestzoom", "z0": 2e23, "z1": 1.2e24, "speed": 0.8, "only": ["ou", "mw"], "caption": "the observable universe: only the part we can see"}},

 # ---------- TWIST: HOW MUCH IS ACTUALLY THERE ----------
 {"say": "Here's the twist. How much stuff is really out there? All the ordinary matter in the observable universe, every star, planet, and gas cloud, is estimated at around ten to the fifty three kilograms. That's about twenty five thousand trillion trillion Earths of mass.",
  "vis": {"type": "compare", "left": ["ROOM FOR", "3.3 × 10⁵⁹ Earths", "by volume", ""], "right": ["MATTER FOR", "~2.5 × 10²⁸ Earths", "all the ordinary matter", "(estimate)"], "cols": [M, A_], "strike": False}},
 {"say": "So if you squeezed all of it into Earth sized balls and placed them in our sixty digit grid, you'd fill roughly one slot in every ten million trillion trillion. The universe isn't full. It's almost perfectly empty. All the stars and galaxies we see are just a sprinkle of dust in a vast dark room. And that's the real lesson of counting Earths. Size isn't the surprising part. Emptiness is.",
  "vis": {"type": "bignumber", "from": 9.9, "to": 1.3, "decimals": 1, "prefix": "1 in ", "suffix": " × 10³¹", "col": R_, "caption": "Earth-sized slots of the universe that matter would fill"}},

 # ---------- RECAP ----------
 {"say": "So, our counter. Jupiter, thirteen hundred Earths. The Sun, one point three million. Betelgeuse, four hundred forty seven trillion. A giant black hole, twenty nine sextillion, thinner than air. The universe, a number with sixty digits, almost all of it empty.",
  "vis": {"type": "bullets", "title": "The Earth counter", "items": ["Jupiter · 1,321", "The Sun · 1.3 million", "Betelgeuse · 447 trillion", "TON 618 · 2.9 × 10²²", "The universe · 3.3 × 10⁵⁹"], "col": M, "highlight": 4}},

 # ---------- NEXT ----------
 {"say": "Next time, we'll measure how fast you are moving right now, while sitting still. Spinning, orbiting, and falling through the galaxy. Subscribe to Cosmic Scale so you don't miss it. And tell me in the comments, which container should we fill with Earths next?",
  "vis": {"type": "title", "title": "Next: how fast are you\nmoving right now?", "sub": "COSMIC SCALE", "subcol": M}},
]

SOURCES = ["NASA Planetary Fact Sheets: Earth volume 1.08321 trillion km³, mean diameter 12,742 km; Jupiter volume 1,431.28 trillion km³; Sun volume about 1.412 × 10^18 km³, mass about 333,000 Earths",
           "NASA, What is Jupiter?: more than 1,300 Earths would fit inside Jupiter",
           "Kepler (1611), The Six-Cornered Snowflake; Hales (2005), Annals of Mathematics; Hales et al. (2017), A formal proof of the Kepler conjecture, Forum of Mathematics, Pi: the densest packing of equal spheres fills about 74.05 percent of space",
           "NOIRLab / Gemini North (2025): Betelgeuse is about 700 times the radius of the Sun",
           "Stephenson 2-18: estimated radius about 2,150 solar radii (Davies et al. 2012 parameters), distance about 19,000 light-years; the estimate is considered uncertain",
           "TON 618: black hole mass estimated at about 66 billion solar masses (Shemmer et al. 2004); light travel distance about 10.8 billion light-years",
           "Schwarzschild radius = 2GM/c², about 2.95 km per solar mass",
           "NASA / ESA Gaia: the Milky Way's disc is about 100,000 light-years across and about 1,000 light-years thick in most places",
           "Planck 2018 cosmology: the observable universe is about 46.5 billion light-years in radius and the universe is about 13.8 billion years old",
           "Ordinary (baryonic) matter in the observable universe: commonly estimated at about 1.5 × 10^53 kg",
           "Own calculations (Python): Jupiter 1,321 Earths (10.97 across); Sun 1,303,500 Earths (109 across), at most about 965,000 as solid spheres (74.05 percent); Betelgeuse 700³ = 343 million Suns = 4.47 × 10^14 Earths; Stephenson 2-18 2,150³ = 9.9 billion Suns = 1.3 × 10^16 Earths; TON 618 horizon radius 1.95 × 10^11 km (1,303 AU), 2.86 × 10^22 Earths, mean density about 0.0042 kg/m³ (air about 1.2 kg/m³); Milky Way disc 7.85 × 10^12 cubic light-years = 6.1 × 10^39 Earths = 2.1 × 10^17 TON 618 horizons; observable universe 3.29 × 10^59 Earths (60 digits); counting one per second: 22 minutes, 15 days, 14 million years, 411 million years, 9.1 × 10^14 years (66,000 times the age of the universe), 1.0 × 10^52 years; ordinary matter 2.5 × 10^28 Earth masses fills about 1 slot in 1.3 × 10^31"]
