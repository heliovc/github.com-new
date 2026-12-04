# EP22 — You're Moving 1.3 Million km/h Right Now. You Can't Feel Any of It
# Structure NEW: "relative to what?" — one speedometer, six anchors. Each chapter opens on a dashboard card (speedo: log dial 1 km/h ->
# 10 million km/h, needle to the speed RELATIVE TO the chapter's anchor, odometer of the km travelled since the video started at 370 km/s).
# Anchors: the ground -> Earth's axis -> the Sun -> the neighbour stars -> the centre of the Milky Way -> Andromeda -> the cosmic background.
# Twists: you can't feel speed, only changes in speed (Galileo's ship); the morning side of Earth is the windshield (more meteors after
# midnight); the speeds don't add up (vectors) — the Sun's galactic orbit currently cancels part of the Milky Way's motion; the CMB
# dipole is a "speedometer painted on the sky".
# Keeps EP21's promise (how fast you are moving right now while sitting still).
# Palette: dashboard red / chrome / CMB azure / dawn amber.
# New scenes: speedo, spinmap, cabin, dawnside, helix, dipole.
# Own calculations (Python):
#   Spin: 1,670 km/h × cos(latitude): Quito 1,670; São Paulo 1,531; New York 1,266; London 1,039; Oslo 837; poles 0.
#   Centripetal at the equator: 465.1² / 6.378e6 = 0.034 m/s² = 0.35% of g.
#   Orbit: 29.78 km/s = 107,208 km/h = 2.57 million km per day; centripetal 0.0059 m/s² = 0.06% of g.
#   Galaxy: 230 km/s = 828,000 km/h (NASA StarChild), 230 Myr per lap -> Earth (4.54 Gyr) ~20 laps; 66 Myr = 0.29 lap;
#           centripetal ~2.1e-10 m/s² (R 8.2 kpc) = g / 47 billion.
#   Neighbour stars: ~20 km/s toward the solar apex (Hercules, near Vega) = 72,000 km/h.
#   Andromeda: ~110 km/s closing = 396,000 km/h (NASA/Hubble 2012: about 250,000 mph).
#   CMB: Sun 369.8 km/s = 1,331,280 km/h; ΔT = 2.7255 K × v/c = 3.36 mK; Local Group ~620 km/s = 2.2 million km/h.
#   Earth's speed vs the CMB swings by up to ~30 km/s over a year (29.8 km/s orbit; the dipole lies ~11° from the ecliptic plane).
#   In this 498-s video at 369.8 km/s: 184,000 km = 48% of the way to the Moon.
TITLE = "You're Moving 1.3 Million km/h Right Now. You Can't Feel Any of It"
RD, CH, AZ, AM = [255, 85, 70], [205, 214, 228], [90, 170, 255], [255, 180, 70]

SCENES = [
 # ---------- HOOK ----------
 {"say": "Sit still. Don't move a muscle. You are still doing one point three million kilometers an hour.",
  "vis": {"type": "speedo", "mode": "hook", "kmh": 1331000, "anchor": "the cosmic background", "col": AZ, "big": "1,331,000 KM/H"}},
 {"say": "That's not a figure of speech. It's measured, to within a fraction of a percent. And by the end of this video, you'll have traveled almost half the distance to the Moon, without leaving your seat.",
  "vis": {"type": "helix", "mode": "hook", "col": AZ}},
 {"say": "But there's a catch. A speed only means something if you say what it's measured against. So today we build one speedometer, and we keep changing what it compares you to. Six anchors. Six speeds. And one final number that isn't the sum of them.",
  "vis": {"type": "title", "title": "How Fast Are You\nMoving Right Now?", "sub": "COSMIC SCALE", "brand": True, "subcol": RD}},

 # ---------- 0: THE GROUND ----------
 {"say": "Anchor zero. The floor under your chair. Against the floor, your speed is exactly zero. That's the only speed you ever feel, and it's the least true one.",
  "vis": {"type": "speedo", "n": 0, "kmh": 0, "anchor": "the floor under you", "col": CH, "note": "the only speed you can feel"}},
 {"say": "Here's why you feel nothing. In sixteen thirty two, Galileo described a cabin below deck on a smoothly sailing ship. Butterflies fly, water drips straight into a bottle, and nothing tells you the ship is moving. Today we have a better cabin. A jet at nine hundred kilometers an hour, and coffee that still pours straight into the cup.",
  "vis": {"type": "cabin", "kmh": 900, "col": AM}},
 {"say": "Your body can't sense speed. It senses changes in speed: braking, turning, bumps. A steady speed, in a straight line, feels exactly like standing still. Keep that rule in mind, because every speed in this video breaks your intuition in the same way.",
  "vis": {"type": "compare", "left": ["YOU CAN FEEL", "speeding up", "slowing down", "turning, bumping"], "right": ["YOU CAN'T FEEL", "steady speed", "in a straight line", "however fast"], "cols": [AM, CH], "strike": False}},

 # ---------- 1: EARTH'S AXIS ----------
 {"say": "Anchor one. Earth's axis. Earth turns once in about twenty three hours and fifty six minutes, and it drags you along.",
  "vis": {"type": "speedo", "n": 1, "kmh": 1670, "anchor": "Earth's axis", "col": AM, "note": "at the equator"}},
 {"say": "How fast depends on where you live. On the equator, in Quito, it's sixteen hundred seventy kilometers an hour. São Paulo, about fifteen hundred thirty. New York, twelve hundred sixty six. London, around a thousand. And if you stood on the North Pole, you'd just turn in place, once a day, at zero.",
  "vis": {"type": "spinmap", "col": AM}},
 {"say": "For comparison, the International Space Station circles the planet at about twenty seven thousand six hundred kilometers an hour. Sixteen times faster than the equator spins. And the astronauts on board don't feel that speed either. They float because they are falling around Earth, all the time, and missing it.",
  "vis": {"type": "bignumber", "from": 1670, "to": 27600, "decimals": 0, "suffix": " km/h", "col": AM, "caption": "the space station: about 16 times faster than the equator"}},
 {"say": "That spin is a turn, so in principle you could feel it. But it's gentle. At the equator it pulls on you with about a third of one percent of gravity. That's why a scale in Quito reads very slightly lighter than one in Oslo. Not enough to notice. Plenty to measure.",
  "vis": {"type": "bignumber", "from": 0, "to": 0.35, "decimals": 2, "suffix": "% of g", "col": AM, "caption": "the outward tug of Earth's spin at the equator"}},

 # ---------- 2: THE SUN ----------
 {"say": "Anchor two. The Sun. Earth circles it at almost thirty kilometers every second. That's one hundred seven thousand kilometers an hour. Every day, two and a half million kilometers of orbit go by.",
  "vis": {"type": "speedo", "n": 2, "kmh": 107200, "anchor": "the Sun", "col": AM, "note": "2.57 million km every day"}},
 {"say": "And you can actually notice this one. Picture Earth from above. The half facing the direction of travel is the windshield. And the windshield is the side where it's morning.",
  "vis": {"type": "dawnside", "mode": "plain", "col": AM}},
 {"say": "That's why meteor watchers stay up past midnight. In the evening, you're on the back of the planet, and only meteors fast enough to catch up with Earth reach you. After midnight, you turn onto the front, and you plow into them head on. More meteors, and faster ones, peaking just before dawn.",
  "vis": {"type": "dawnside", "mode": "meteors", "col": AM}},
 {"say": "The pull that keeps Earth curving around the Sun is tiny for you, about six hundredths of a percent of gravity. And you fall together with the whole planet, so even that cancels out. You are in free fall around the Sun, right now, and you'll stay in it all your life.",
  "vis": {"type": "bignumber", "from": 0, "to": 0.06, "decimals": 2, "suffix": "% of g", "col": AM, "caption": "the curve of Earth's orbit, as felt by you"}},

 # ---------- 3: THE NEIGHBOURS ----------
 {"say": "Anchor three. The stars around us. Compared with our neighbors, the Sun drifts at about twenty kilometers per second, toward the constellation Hercules, close to the bright star Vega. Seventy two thousand kilometers an hour.",
  "vis": {"type": "speedo", "n": 3, "kmh": 72000, "anchor": "the nearby stars", "col": CH, "note": "toward Hercules, near Vega"}},
 {"say": "Wait. That's slower than anchor two. The speedometer just went down. And that's the first clue to today's twist. Speeds don't stack like coins. Each anchor is a different question, with a different answer.",
  "vis": {"type": "bullets", "title": "The speedometer so far", "items": ["the floor · 0 km/h", "Earth's axis · up to 1,670 km/h", "the Sun · 107,000 km/h", "nearby stars · 72,000 km/h"], "col": CH, "highlight": 3}},

 # ---------- 4: THE GALAXY ----------
 {"say": "Anchor four. The center of the Milky Way. The Sun, carrying every planet with it, orbits the galaxy at around two hundred thirty kilometers per second. Eight hundred twenty eight thousand kilometers an hour, according to NASA.",
  "vis": {"type": "speedo", "n": 4, "kmh": 828000, "anchor": "the Milky Way's centre", "col": RD, "note": "one lap: about 230 million years"}},
 {"say": "So Earth's path isn't a circle. It's a long corkscrew. Earth loops around the Sun while the Sun rushes forward, and the loops are tilted, because the planets orbit at a steep angle to the galaxy's disc. This picture is stretched so you can see the loops. In reality, each loop is about a hundredth of the distance the Sun covers in that same year.",
  "vis": {"type": "helix", "mode": "full", "col": RD}},
 {"say": "Even at that speed, one lap around the galaxy takes about two hundred thirty million years. The last time the Sun was at this point in its orbit, the very first dinosaurs were appearing. Since the asteroid that ended them, we've covered less than a third of a lap. Earth itself has done about twenty laps in its whole life.",
  "vis": {"type": "compare", "left": ["ONE LAP AGO", "~230 million years", "the first dinosaurs", ""], "right": ["SINCE IMPACT", "66 million years", "less than 1/3 of a lap", "Earth's total: ~20 laps"], "cols": [RD, AM], "strike": False}},
 {"say": "And can you feel this turn? The pull of the galaxy curving our path is about forty seven billion times weaker than Earth's gravity. Nothing on Earth can feel it directly. Astronomers had to measure it from the motion of distant objects.",
  "vis": {"type": "bignumber", "from": 1, "to": 47, "decimals": 0, "suffix": " billion ×", "col": RD, "caption": "weaker than Earth's gravity: the galaxy's pull bending our path"}},

 # ---------- 5: ANDROMEDA ----------
 {"say": "Anchor five. Andromeda, the nearest big galaxy, two and a half million light years away. Andromeda and the Milky Way are closing in on each other at about a hundred and ten kilometers per second. Close to four hundred thousand kilometers an hour.",
  "vis": {"type": "speedo", "n": 5, "kmh": 396000, "anchor": "the Andromeda galaxy", "col": AZ, "note": "closing in"}},
 {"say": "And that makes Andromeda unusual. Almost every other galaxy in the sky is moving away from us, carried by the expansion of space. Andromeda is close enough that gravity wins. It's one of the few big galaxies whose light arrives slightly shifted toward blue.",
  "vis": {"type": "compare", "left": ["ANDROMEDA", "coming closer", "~110 km/s", "light shifted to blue"], "right": ["MOST GALAXIES", "moving away", "space is expanding", "light shifted to red"], "cols": [AZ, RD], "strike": False}},
 {"say": "For years, a head on collision in about four or five billion years looked almost certain. In twenty twenty five, a team using Hubble and Gaia data ran thousands of simulations, and found roughly a fifty fifty chance of a merger in the next ten billion years. The speed is well measured. The sideways drift is not, and that's what decides the ending.",
  "vis": {"type": "compare", "left": ["WELL MEASURED", "closing speed", "about 110 km/s", ""], "right": ["UNCERTAIN", "sideways drift", "merger in 10 billion years:", "about 50-50"], "cols": [AZ, RD], "strike": False}},

 # ---------- 6: THE COSMIC BACKGROUND ----------
 {"say": "And the last anchor. The oldest light in the universe, the cosmic microwave background. It fills every direction of the sky, and it gives us something close to a universal reference. Against it, the Sun moves at three hundred seventy kilometers per second.",
  "vis": {"type": "speedo", "n": 6, "kmh": 1331000, "anchor": "the cosmic background", "col": AZ, "note": "369.8 km every second"}},
 {"say": "That glow was released about three hundred eighty thousand years after the Big Bang, when the universe was a hot fog at roughly three thousand degrees. Space has stretched it ever since. Today it's just two point seven degrees above absolute zero, almost exactly the same in every direction. Almost.",
  "vis": {"type": "bignumber", "from": 3000, "to": 2.7, "decimals": 1, "suffix": " K", "col": AZ, "caption": "the oldest light: about 3,000 K when released, 2.7 K today"}},
 {"say": "Here's how we know. When you move through that glow, the sky ahead looks slightly warmer, and the sky behind slightly cooler. The difference is just three thousandths of a degree. But satellites like Planck measured it precisely. It's a speedometer painted on the sky.",
  "vis": {"type": "dipole", "mode": "sky", "col": AZ}},
 {"say": "Three hundred seventy kilometers per second. One point three million kilometers an hour. By the time this video ends, that's about one hundred eighty thousand kilometers. Nearly half of the way to the Moon.",
  "vis": {"type": "bignumber", "from": 0, "to": 184000, "decimals": 0, "suffix": " km", "col": AZ, "caption": "travelled during this 8.3-minute video, at 370 km every second"}},

 # ---------- TWIST: THEY DON'T ADD ----------
 {"say": "Now the twist. Add up everything so far, and you'd get more than one point three million. But speeds have directions. Earth's orbit pushes us with that flow for half the year, and against it for the other half. So our speed through the cosmic background swings by up to about thirty kilometers per second, every year.",
  "vis": {"type": "dipole", "mode": "annual", "col": AZ}},
 {"say": "And here's the strangest part. The Milky Way and its neighbors, the Local Group, move against that background even faster, at about six hundred twenty kilometers per second. Over two million kilometers an hour. But right now, the Sun's orbit around the galaxy points partly backwards. Our galactic lap is cancelling some of the galaxy's own motion.",
  "vis": {"type": "compare", "left": ["LOCAL GROUP", "about 620 km/s", "2.2 million km/h", "vs the cosmic background"], "right": ["THE SUN", "about 370 km/s", "1.3 million km/h", "our lap subtracts"], "cols": [RD, AZ], "strike": False}},

 # ---------- RECAP ----------
 {"say": "So, what's your speed? Zero, against your chair. Up to sixteen hundred seventy, against Earth's axis. A hundred seven thousand, against the Sun. Eight hundred twenty eight thousand, around the galaxy. And one point three million, against the oldest light there is. All of them true, at the same time.",
  "vis": {"type": "bullets", "title": "Your speed, right now", "items": ["vs your chair · 0", "vs Earth's axis · up to 1,670 km/h", "vs the Sun · 107,000 km/h", "vs the galaxy's centre · 828,000 km/h", "vs the cosmic background · 1.3 million km/h"], "col": AZ, "highlight": 4}},
 {"say": "And you feel none of it, because all of it is smooth. The universe is a very well built cabin.",
  "vis": {"type": "speedo", "mode": "hook", "kmh": 1331000, "anchor": "the cosmic background", "col": AZ, "big": "AND YOU FEEL NOTHING"}},

 # ---------- NEXT ----------
 {"say": "Next time, we'll put the Sun's whole family to scale, on a map you could actually walk, and find out which planet is really the closest to Earth. The answer isn't Venus. Subscribe to Cosmic Scale so you don't miss it. And tell me, which speed surprised you the most?",
  "vis": {"type": "title", "title": "Next: which planet is\nreally closest to Earth?", "sub": "COSMIC SCALE", "subcol": RD}},
]

SOURCES = ["Galileo Galilei (1632), Dialogue Concerning the Two Chief World Systems: the ship's cabin thought experiment",
           "NASA Earth Fact Sheet: sidereal rotation period 23.9345 hours, equatorial radius 6,378 km, mean orbital velocity 29.78 km/s",
           "Earth's rotation speed: about 1,670 km/h at the equator, multiplied by the cosine of the latitude elsewhere",
           "NRAO / OpenStax Astronomy: more meteors are seen after midnight because the observer is then on the leading side of Earth's orbital motion",
           "Schönrich, Binney and Dehnen (2010) and standard solar-apex values: the Sun moves about 20 km/s relative to nearby stars, toward Hercules near Vega",
           "NASA StarChild: the solar system moves around the Milky Way at about 828,000 km/h and one orbit takes about 230 million years",
           "NASA: the International Space Station orbits at about 7.66 km/s (about 27,600 km/h)",
           "NASA / ESA Planck: the cosmic microwave background was released about 380,000 years after the Big Bang at about 3,000 K and is now 2.7255 K",
           "NASA / Hubble (2012): Andromeda approaches the Milky Way at about 250,000 mph (about 110 km/s); distance about 2.5 million light-years",
           "Sawala et al. (2025), Nature Astronomy: about a 50 percent chance of a Milky Way-Andromeda merger in the next 10 billion years",
           "Planck Collaboration (2014, 2020): the Sun moves about 369.8 km/s relative to the cosmic microwave background; dipole about 3.36 mK on 2.7255 K",
           "Kogut et al. (1993) and later reviews: the Local Group moves about 620 km/s relative to the cosmic microwave background",
           "Own calculations (Python): São Paulo 1,531 km/h, New York 1,266, London 1,039, Oslo 837; spin tug at the equator 0.034 m/s² = 0.35 percent of g; orbit 107,208 km/h, 2.57 million km per day, tug 0.06 percent of g; galaxy 230 km/s at 8.2 kiloparsecs = about 2.1 × 10^-10 m/s², 47 billion times weaker than g; Earth's 4.54 billion years = about 20 galactic laps, 66 million years = 0.29 lap; 369.8 km/s = 1,331,280 km/h; 8.3 minutes (498 s) = 184,000 km = 48 percent of the Earth-Moon distance; Andromeda 110 km/s = 396,000 km/h; Local Group 620 km/s = 2.2 million km/h; Earth's speed against the background swings by up to about 30 km/s over a year"]
