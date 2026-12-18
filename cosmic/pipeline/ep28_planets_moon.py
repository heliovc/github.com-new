# EP28 — What If Planets Replaced Our Moon? (Cosmic Scale)
# Structure NEW: "the audition" — one empty spot 384,400 km from Earth, seven candidates (lightest to heaviest). Each opens on the
# spotlight + scorecard card (candcard: sky width / brightness / tidal pull × the Moon, month length), then the sky view over a dusk
# harbour at TRUE angular size (skyswap) and the "who circles whom?" balance-point view (balance28). Twist: our Moon is the biggest moon
# for its planet. Keeps EP27's promise (what if other planets replaced our Moon). Promises EP29: what if Earth were hollow?
# Palette: stage magenta / spotlight cream / scoreboard green / dusk violet.
# New scenes: candcard, skyswap, balance28. Own calculations in calc28.py (NASA NSSDC fact-sheet masses, diameters, geometric albedos).
TITLE = "What If Planets Replaced Our Moon? Jupiter Would Be 41 Moons Wide"
SCENES = [
 # ---------- HOOK ----------
 {"say": "Tonight the Moon is a small white coin in the sky. Swap it for Jupiter, at exactly the same distance, and it would be forty one Moons wide.",
  "vis": {"type": "skyswap", "mode": "hook", "name": "Jupiter", "big": "41 MOONS WIDE"}},
 {"say": "So let's hold an audition. One empty spot, three hundred eighty four thousand kilometers from Earth. Seven planets try out for it, from the lightest to the heaviest. To keep it fair, every candidate gets the same orbit and the same sunlight. Only the planet changes. For each one we check four things: how wide it looks, how bright it shines, how hard it pulls on our oceans, and how long a month would last.",
  "vis": {"type": "candcard", "n": 0}},
 {"say": "What if the planets replaced our Moon?",
  "vis": {"type": "title", "title": "What If Planets\nReplaced Our Moon?", "sub": "COSMIC SCALE", "brand": True, "subcol": (255, 236, 200)}},

 # ---------- 1. MERCURY ----------
 {"say": "Candidate one. Mercury. The smallest planet, and only about forty percent wider than the Moon.",
  "vis": {"type": "candcard", "n": 1, "name": "Mercury"}},
 {"say": "In our sky, it would look only a little bigger. One point four Moons wide. It's grey and cratered too, and a bit more reflective, so a full Mercury would shine about twice as bright as a full Moon. Plenty of people might not notice the swap for weeks.",
  "vis": {"type": "skyswap", "name": "Mercury"}},
 {"say": "But here's the first surprise. The Moon doesn't really orbit Earth's centre. Earth and Moon both circle a balance point, about forty seven hundred kilometers from Earth's centre. That's still inside our planet, so Earth just wobbles.",
  "vis": {"type": "balance28", "name": "Moon"}},
 {"say": "Mercury weighs four and a half Moons. With Mercury up there, the balance point jumps to twenty thousand kilometers from Earth's centre. Outside the planet. Earth would swing around an empty point in space, once a month.",
  "vis": {"type": "balance28", "name": "Mercury"}},
 {"say": "Tides grow with the mass of whatever is pulling. At the same distance, Mercury would pull on the oceans four and a half times harder than the Moon does.",
  "vis": {"type": "bignumber", "from": 1, "to": 4.5, "decimals": 1, "suffix": "×", "col": (120, 240, 160), "caption": "Mercury's tidal pull vs the Moon's, same distance (own calculation, NASA masses)"}},

 # ---------- 2. MARS ----------
 {"say": "Candidate two. Mars. Twice as wide as the Moon, and almost nine times as heavy.",
  "vis": {"type": "candcard", "n": 2, "name": "Mars"}},
 {"say": "This one you would notice. A rust colored disc two Moons wide, five times brighter at full. And it's big enough that with your bare eyes you could see its white polar caps, and the dark line of Valles Marineris, a canyon about four thousand kilometers long. And every few years, a dust storm can wrap the whole planet, so the disc would sometimes fade to a flat orange for weeks.",
  "vis": {"type": "skyswap", "name": "Mars", "note": "polar caps and the Valles Marineris streak: own estimate of what the eye could resolve"}},
 {"say": "Strangely, the month barely changes. Twenty six days instead of twenty seven. The length of a month depends on the total mass of the pair, and Earth still makes up almost all of it.",
  "vis": {"type": "compare", "left": ["OUR MOON", "0.52° wide", "27.3-day month", "tides 1×"], "right": ["MARS", "1.0° wide", "26.1-day month", "tides 8.7×"], "cols": [(200, 205, 220), (230, 110, 70)], "strike": False}},

 # ---------- 3. VENUS ----------
 {"say": "Candidate three. Venus. Almost Earth's twin in size and in mass.",
  "vis": {"type": "candcard", "n": 3, "name": "Venus"}},
 {"say": "Venus is wrapped in bright clouds that bounce back most of the sunlight hitting them. Put it here, and a full Venus would be about seventy times brighter than a full Moon. Around ten lux. Roughly the light of a lit street at night, coming from the sky itself. And its crescent phases would be stunning: a thin bright bow three and a half Moons wide.",
  "vis": {"type": "skyswap", "name": "Venus"}},
 {"say": "Now the balance point moves a long way out. About a hundred seventy thousand kilometers from Earth, almost halfway. This isn't a planet and its moon anymore. It's a double planet. Two worlds circling an empty spot in space, every twenty days.",
  "vis": {"type": "balance28", "name": "Venus"}},
 {"say": "And the tides. Venus would pull sixty six times harder than the Moon. Low coastlines would flood and drain on a scale we have never seen, twice a day, and the brake on Earth's spin would be far stronger.",
  "vis": {"type": "bignumber", "from": 1, "to": 66, "decimals": 0, "suffix": "×", "col": (120, 240, 160), "caption": "Venus' tidal pull vs the Moon's, same distance (own calculation)"}},

 # ---------- 4. URANUS & NEPTUNE ----------
 {"say": "Candidates four and five. The ice giants, Uranus and Neptune. Each one is about four times wider than Earth. And this is where the audition breaks a rule.",
  "vis": {"type": "candcard", "n": 4, "name": "Uranus"}},
 {"say": "Uranus would fill seven and a half degrees of sky. Fifteen Moons across. A pale blue green ball, shining with about eight hundred times the light of the full Moon. Its thirteen known rings are thin and dark, so you would hardly see them.",
  "vis": {"type": "skyswap", "name": "Uranus"}},
 {"say": "Neptune is almost the same size, but a deeper blue, with dark storms and bright white clouds drifting across it.",
  "vis": {"type": "skyswap", "name": "Neptune"}},
 {"say": "Now look at the balance point. Neptune is seventeen times heavier than Earth, so the point the two of them circle sits inside Neptune. Earth would no longer be in charge. We would be the moon. And our month would shrink to six and a half days.",
  "vis": {"type": "balance28", "name": "Neptune", "stamp": "WE'RE THE MOON"}},
 {"say": "Here's a strange coincidence. Neptune's biggest moon, Triton, really does orbit at about three hundred fifty five thousand kilometers. Almost exactly the Moon's distance from us.",
  "vis": {"type": "candcard", "n": 5, "name": "Neptune"}},

 # ---------- 5. SATURN ----------
 {"say": "Candidate six. Saturn. Ninety five times Earth's mass.",
  "vis": {"type": "candcard", "n": 6, "name": "Saturn"}},
 {"say": "The planet alone would be eighteen degrees wide. But the bright rings reach out about a hundred forty thousand kilometers. From here they would span about forty two degrees of sky. Hold out your fist at arm's length. That's ten degrees. The rings would be four fists wide.",
  "vis": {"type": "skyswap", "name": "Saturn", "tilt": 14, "label": "SATURN · rings ~42° across · 80× the Moon"}},
 {"say": "Unless Earth orbited in the same plane as the rings, the way Saturn's big moons do. Then all that width would shrink to a razor thin line, because the main rings are typically only about ten meters thick.",
  "vis": {"type": "skyswap", "name": "Saturn", "tilt": 0, "label": "SATURN · the rings seen edge-on"}},
 {"say": "And one of Saturn's real moons, Dione, already orbits at three hundred seventy seven thousand kilometers. Swap us in, and Earth would circle Saturn every two point eight days, feeling a tidal pull seventy seven hundred times the Moon's.",
  "vis": {"type": "bignumber", "from": 1, "to": 7736, "decimals": 0, "suffix": "×", "col": (226, 204, 150), "caption": "Saturn's tidal pull vs the Moon's, same distance (own calculation)"}},

 # ---------- 6. JUPITER ----------
 {"say": "And the final candidate. Jupiter. Three hundred eighteen times the mass of Earth.",
  "vis": {"type": "candcard", "n": 7, "name": "Jupiter"}},
 {"say": "Twenty one degrees wide. Forty one Moons across. Its cloud belts plain to see, rising over the harbor. At full phase it would reflect more than seven thousand times the light of the full Moon. A night brighter than most offices.",
  "vis": {"type": "skyswap", "name": "Jupiter", "rise": True}},
 {"say": "Even its famous storm would be huge. The Great Red Spot is about sixteen thousand kilometers wide, wider than Earth. From here, that one storm would look about three degrees across. Six full Moons, side by side, inside a single cloud.",
  "vis": {"type": "skyswap", "name": "Jupiter", "label": "GREAT RED SPOT · ~3° wide · about 6 Moons"}},
 {"say": "The balance point now sits just twelve hundred kilometers from Jupiter's centre. Earth would orbit Jupiter every thirty seven hours. Closer than Io, Jupiter's innermost big moon, which circles at four hundred twenty two thousand kilometers.",
  "vis": {"type": "balance28", "name": "Jupiter", "stamp": "WE'RE JUPITER'S MOON"}},
 {"say": "Jupiter would be so wide in our sky that the Sun would slip behind it on every single orbit. A total eclipse of about two hours, every thirty seven hours.",
  "vis": {"type": "skyswap", "mode": "eclipse", "name": "Jupiter"}},
 {"say": "The tidal pull: about twenty six thousand times the Moon's. This is where the sky show ends.",
  "vis": {"type": "bignumber", "from": 1, "to": 25837, "decimals": 0, "suffix": "×", "col": (255, 150, 90), "caption": "Jupiter's tidal pull vs the Moon's, same distance (own calculation)"}},
 {"say": "Io shows what tides like that do. Jupiter flexes Io's solid ground up and down by as much as a hundred meters, and the heat makes it the most volcanic world we know.",
  "vis": {"type": "bullets", "title": "What Jupiter does to Io", "items": ["ground flexes up to 100 m", "hundreds of active volcanoes", "the most volcanic world known", "and Earth would orbit even closer"], "col": (255, 150, 90), "highlight": 2}},
 {"say": "Earth would also sit inside Jupiter's radiation belts, the most intense around any planet. Our thick air and magnetic field would shield the ground, but satellites and astronauts in orbit would be in serious trouble.",
  "vis": {"type": "bullets", "title": "Inside Jupiter's radiation belts", "items": ["the most intense belts of any planet", "our air still shields the ground", "satellites take a beating", "astronauts in orbit at risk"], "col": (255, 200, 90), "highlight": 0}},
 {"say": "Earth's spin would be braked hard. A rough textbook estimate says Jupiter would lock one face of Earth toward itself within a few decades. The spin energy turned into heat: about seven times what it takes to boil every ocean.",
  "vis": {"type": "bignumber", "from": 0, "to": 7, "decimals": 0, "suffix": "× the oceans", "col": (255, 120, 90), "caption": "heat released while Jupiter brakes Earth's spin (own rough estimate)"}},
 {"say": "After that, half of Earth would see Jupiter hanging in the same spot forever. The other half would never see it at all.",
  "vis": {"type": "compare", "left": ["NEAR SIDE", "Jupiter never sets", "37-hour day", "eclipses every day"], "right": ["FAR SIDE", "Jupiter never rises", "37-hour day", "a starry night"], "cols": [(255, 150, 90), (120, 90, 170)], "strike": False}},

 # ---------- THE LINEUP + TWIST ----------
 {"say": "So here's the whole cast, each at its true size in our sky. And next to them, our Moon looks like the weakest candidate of all.",
  "vis": {"type": "skyswap", "mode": "lineup", "name": "Moon"}},
 {"say": "But here's the twist. Compare each moon to its own planet, and ours is a giant. The Moon is twenty seven percent of Earth's width. No other planet has a moon that big for its size. Jupiter's biggest moon, Ganymede, is under four percent of Jupiter. Only Pluto's moon Charon is bigger for its size, and Pluto is no longer counted as a planet.",
  "vis": {"type": "candcard", "mode": "twist"}},
 {"say": "And that size is just right. Big enough to raise real tides and steady our tilt. Small enough that the balance point stays inside Earth, and our planet stays in charge. Most scientists think it formed from a giant collision, which is why it's so big for a planet our size.",
  "vis": {"type": "balance28", "name": "Moon", "title": "THE ONE WE GOT"}},

 # ---------- RECAP ----------
 {"say": "So here are the results. Mercury, a slightly bigger Moon. Mars, a red disc with visible canyons. Venus, a double planet. Uranus and Neptune, we'd become the moon. Saturn, rings four fists wide. Jupiter, forty one Moons across, and oceans that would boil.",
  "vis": {"type": "bullets", "title": "The audition: results", "items": ["Mercury · 1.4 Moons wide", "Mars · 2 Moons, canyons by eye", "Venus · a double planet", "Uranus / Neptune · we'd be the moon", "Saturn & Jupiter · 18° to 21° wide"], "col": (230, 80, 170), "highlight": 3}},

 # ---------- NEXT ----------
 {"say": "Next time: what if Earth were hollow? Subscribe to Cosmic Scale so you don't miss it. And tell me in the comments: which planet would you want hanging in our sky?",
  "vis": {"type": "title", "title": "Next: what if\nEarth were hollow?", "sub": "COSMIC SCALE", "subcol": (255, 236, 200)}},
]

SOURCES = ["NASA NSSDC planetary fact sheets: masses, equatorial and mean diameters and geometric albedos of the Moon (3,474.8 km, 7.346 × 10^22 kg, albedo 0.12), Mercury, Venus, Mars, Jupiter, Saturn, Uranus and Neptune; the Moon's mean distance is 384,400 km and its sidereal month 27.3 days",
           "Own calculations (calc28.py), each planet placed at 384,400 km centre to centre: angular width = 2·asin(radius / distance) (Moon 0.52°, Mercury 0.73°, Mars 1.01°, Venus 1.80°, Uranus 7.6°, Neptune 7.4°, Saturn 18.0°, Jupiter 21.4° = 41 Moons); brightness at full phase vs the full Moon = (diameter ratio)² × (albedo ratio): Mercury 2.3, Mars 5.4, Venus 70, Neptune 740, Uranus 870, Saturn 4,700, Jupiter 7,300",
           "Own calculations: tidal pull at equal distance scales with mass: Mercury 4.5, Mars 8.7, Venus 66, Uranus 1,182, Neptune 1,394, Saturn 7,736, Jupiter 25,837 times the Moon's; month = 2π·sqrt(d³ / G(M_earth + M_planet)): Venus 20.4 days, Neptune 6.4, Uranus 7.0, Saturn 2.8, Jupiter 1.54 days (37 hours)",
           "Own calculations: balance point (barycentre) distance from Earth's centre = 384,400 × m / (M_earth + m): Moon 4,671 km (inside Earth, radius 6,371 km), Mercury 20,135 km, Mars 37,300 km, Venus 172,600 km; from the planet's centre: Neptune 21,200 km (radius 24,764), Uranus 24,700 km (radius 25,559), Saturn 4,000 km, Jupiter 1,206 km",
           "Typical illuminance: full Moon about 0.1 to 0.25 lux, so a full Venus would give roughly 7 to 17 lux and a full Jupiter roughly 700 to 1,800 lux (own estimate; reference tables)",
           "NASA: Valles Marineris is more than 4,000 km long and up to 200 km wide; at the Moon's distance that is about 36 × 1.8 arcminutes, near the naked eye's ~1 arcminute limit (own estimate)",
           "NASA / JPL: Triton orbits Neptune at about 354,800 km; Dione orbits Saturn at about 377,400 km; Io orbits Jupiter at about 421,700 km; Saturn's main rings extend to about 136,800 km (A ring) / 140,200 km (F ring) from Saturn's centre and are typically about 10 metres thick",
           "Own estimate: Jupiter's angular radius from Earth would be 10.7°, larger than the Moon's 5.1° orbital tilt, so the Sun would pass behind it every orbit; eclipse ~ Jupiter's diameter / Earth's 18.1 km/s orbital speed ≈ 2.2 hours",
           "NASA (Juno): Jupiter has the most intense radiation belts of any planet; NASA: Uranus has 13 known rings, narrow and dark; NASA: Mars dust storms can grow to cover the planet every few Mars years; Pluto's moon Charon is about half Pluto's width",
           "NASA (2017, Juno): the Great Red Spot is about 16,350 km wide; seen from 384,400 km (about 313,000 km from Jupiter's near side) it would span about 3 degrees (own calculation)",
           "NASA: Jupiter's tides flex Io's surface up and down by as much as 100 m (330 feet); Io is the most volcanically active world in the Solar System",
           "Own rough estimate (Gladman et al. 1996 tidal-locking formula, Earth Q 12 to 100, k2 0.3): Jupiter at 384,400 km would lock Earth's spin within about 3 to 30 years; heat released ½·I·(ω − n)² ≈ 2.6 × 10^28 J, about 7 times the energy needed to heat and boil all of Earth's oceans (1.4 × 10^21 kg)",
           "NASA: Ganymede is 5,268 km wide (3.7% of Jupiter's width); the Moon is 27% of Earth's width (largest moon-to-planet ratio among the planets); 'a fist at arm's length covers about 10 degrees' is a common sky-measuring rule",
           "Skies, planets, harbour, stage and diagrams are code-drawn illustrations; angular sizes in the sky scenes are to scale (30 pixels per degree)"]
