# EP29 — What If Earth Were Hollow? (Cosmic Scale)
# Structure NEW: "the blueprint" — we try to BUILD a hollow Earth on a blueprint sheet (SPEC 1-4: shell, weight, inside, strength), then
# INSPECT the real Earth with three tests people actually ran (SPEC 5-7: weighing a mountain, the spin test, the earthquake echo).
# Each spec opens on the blueprint card (blueprint29) with a PASS / FAIL stamp. Twist: hollow-ish worlds do exist (Bennu, ~half empty).
# Keeps EP28's promise (what if Earth were hollow). Promises EP30: what if Earth were a cube?
# Palette: blueprint blue / chalk white / safety orange / iron rust.
# New scenes: blueprint29, shellpull29, shellslider29, drift29, ramprace29, quakerays29, rubble29. Own numbers in calc29.py.
TITLE = "What If Earth Were Hollow? You'd Weigh 250 Grams"
SCENES = [
 # ---------- HOOK ----------
 {"say": "If Earth were hollow, and it could actually hold itself up, you would weigh about as much as a cup of coffee.",
  "vis": {"type": "shellslider29", "mode": "hook", "t0": 15.4, "t1": 15.4}},
 {"say": "And if you climbed down inside, you would weigh nothing at all. Not near the wall, not in the middle. Exactly zero, everywhere.",
  "vis": {"type": "shellpull29", "mode": "inside", "pos": 0.55}},
 {"say": "People have imagined a hollow Earth for centuries. One of them was a serious scientist. So today, let's do it properly. We'll draw the blueprint, test every part with real physics, and then inspect the real Earth, to see how we know what's under our feet.",
  "vis": {"type": "blueprint29", "n": 0}},
 {"say": "What if Earth were hollow?",
  "vis": {"type": "title", "title": "What If Earth\nWere Hollow?", "sub": "COSMIC SCALE", "brand": True, "subcol": (255, 170, 80)}},

 # ---------- SPEC 1: THE SHELL ----------
 {"say": "Spec one. The shell. How thick should the walls be?",
  "vis": {"type": "blueprint29", "n": 1, "t_km": 800, "line": "HALLEY, 1692 · shell ~800 km thick"}},
 {"say": "In sixteen ninety two, Edmond Halley, the astronomer the famous comet is named after, proposed exactly this. Compass needles were drifting over the years, and he wanted to explain why. His answer: an outer shell about eight hundred kilometers thick, two more shells nested inside it, and a core at the very centre, each one with its own magnetic poles, turning at slightly different speeds.",
  "vis": {"type": "blueprint29", "n": 1, "t_km": 800, "halley": True, "line": "outer shell + 2 inner shells + core"}},
 {"say": "It was a clever idea for its time. But we will keep our version simple. One shell of ordinary rock, like granite, with an empty space inside. Our Earth keeps the same size, six thousand three hundred seventy one kilometers to the surface.",
  "vis": {"type": "blueprint29", "n": 1, "t_km": 800, "line": "one granite shell · outer radius 6,371 km"}},

 # ---------- SPEC 2: THE WEIGHT ----------
 {"say": "Spec two. What would you weigh, standing on top?",
  "vis": {"type": "blueprint29", "n": 2, "t_km": 800, "line": "surface gravity = shell mass only"}},
 {"say": "Here is the first surprise. Standing outside a round shell, gravity pulls exactly as if all its mass were squeezed into a dot at the centre. Isaac Newton proved this in the sixteen eighties. The hole doesn't matter at all. Only the amount of rock matters.",
  "vis": {"type": "shellpull29", "mode": "outside", "pos": 0.0}},
 {"say": "And rock is light. Granite is about two point seven times as dense as water. The Earth as a whole is about five point five. So even a solid Earth made entirely of granite would only give you half your weight.",
  "vis": {"type": "compare", "left": ["GRANITE", "2.7 g/cm³", "surface rock"], "right": ["WHOLE EARTH", "5.5 g/cm³", "average"], "cols": [(255, 170, 80), (120, 200, 255)], "strike": False}},
 {"say": "Halley's eight hundred kilometer shell, made of granite, would hold only sixteen percent of Earth's gravity. A seventy kilogram person would weigh about eleven kilos.",
  "vis": {"type": "shellslider29", "t0": 800, "t1": 800, "show": ["g", "weight"]}},
 {"say": "And the thinner the shell, the lighter you get. Watch the scale as the walls shrink.",
  "vis": {"type": "shellslider29", "t0": 800, "t1": 15.4, "show": ["g", "weight"]}},

 # ---------- SPEC 3: THE INSIDE ----------
 {"say": "Spec three. The inside. Old stories put whole cities up there, on the inner surface, with people walking upside down above you. That part fails.",
  "vis": {"type": "blueprint29", "n": 3, "t_km": 800, "line": "inner surface: can you stand on it?", "stamp": "FAIL"}},
 {"say": "Stand anywhere in the hollow and look around. The wall next to you is close, so it pulls hard. But it's only a small patch. The far side is twelve thousand kilometers away, so each piece pulls weakly. But there is much more of it. The two cancel. Exactly. At every single point inside.",
  "vis": {"type": "shellpull29", "mode": "inside", "pos": -0.45, "cones": True}},
 {"say": "This is the same theorem Newton proved, the other half of it. Inside a hollow shell, there is no up and no down. A dropped apple would just hang in the air.",
  "vis": {"type": "shellpull29", "mode": "walk", "pos": 0.0}},
 {"say": "So how would you cross it? Push off the wall gently, at walking speed, and you'd drift in a perfectly straight line. With nothing to pull you, you'd never speed up. To reach the far side, more than eleven thousand kilometers of empty dark, you would need about a hundred and six days.",
  "vis": {"type": "drift29", "mode": "drift"}},
 {"say": "Compare that to the real Earth. Dig a tunnel straight through the centre and jump in, and gravity drags you all the way. A 2015 calculation using Earth's real layers says you'd reach the other side in about thirty eight minutes.",
  "vis": {"type": "drift29", "mode": "tunnel"}},

 # ---------- SPEC 4: THE STRENGTH ----------
 {"say": "Spec four. Can the shell hold itself up? Every part of the shell is pulled toward the centre, so the whole thing squeezes itself, like a stone arch carrying its own weight. And the thicker the shell, the harder it squeezes.",
  "vis": {"type": "blueprint29", "n": 4, "t_km": 800, "line": "self-weight squeezes the shell", "arrows": True}},
 {"say": "Granite can take roughly a hundred to two hundred fifty megapascals before it crumbles. Our rough estimate says a granite shell eight hundred kilometers thick would be squeezed at about seven thousand. Fifty times too much. It would crush itself.",
  "vis": {"type": "shellslider29", "t0": 800, "t1": 800, "show": ["stress"]}},
 {"say": "So let's thin the walls until the rock survives. The squeeze drops as the shell gets thinner. At about fifteen kilometers, the stress finally fits inside what granite can carry.",
  "vis": {"type": "shellslider29", "t0": 800, "t1": 15.4, "show": ["stress", "weight"]}},
 {"say": "So the hollow Earth that stands is a fifteen kilometer eggshell. And on it, you'd weigh about two hundred fifty grams. One cup of coffee. A small jump could send you hundreds of meters up. This is our caveat: a real shell could also buckle, crack, or be melted from inside, so this is the best case.",
  "vis": {"type": "blueprint29", "n": 4, "t_km": 15.4, "line": "granite · 15 km thick · you weigh ~250 g", "stamp": "PASS?"}},
 {"say": "What if we insist on full gravity? Then the shell must weigh as much as the whole Earth. Granite can't do it, even with no hole at all. You'd need solid iron, two thousand one hundred kilometers thick. And that shell would be squeezed at about a hundred thirty billion pascals. Around eight hundred times what granite takes. Even iron would flow like putty.",
  "vis": {"type": "shellslider29", "mode": "iron", "t0": 2109, "t1": 2109, "show": ["stress", "g"]}},

 # ---------- SPEC 5: WEIGH A MOUNTAIN ----------
 {"say": "So we can't build it. But how do we know the real Earth isn't hollow? Nobody has been down there. The deepest hole ever drilled, in Russia, reached about twelve kilometers. Less than a fifth of one percent of the way to the centre.",
  "vis": {"type": "blueprint29", "n": 5, "t_km": 12.262, "line": "deepest hole: 12.3 km · 0.19% of the way", "inspect": True}},
 {"say": "The first real test came in seventeen seventy four, on a Scottish mountain called Schiehallion. A mountain has mass, so it pulls a hanging plumb line slightly sideways. By measuring that tiny tilt on both sides, Nevil Maskelyne compared the pull of the mountain with the pull of the whole Earth.",
  "vis": {"type": "quakerays29", "mode": "plumb"}},
 {"say": "Charles Hutton did the maths. The Earth came out about four and a half times as dense as water. Almost twice as dense as the mountain. The Royal Society calls it the result that ruled out a hollow Earth.",
  "vis": {"type": "bignumber", "from": 1, "to": 4.5, "decimals": 1, "suffix": " g/cm³", "col": (255, 170, 80), "caption": "Schiehallion, 1774: Earth's average density (Hutton's estimate)"}},
 {"say": "Then in seventeen ninety eight, Henry Cavendish weighed the Earth with two lead balls and a twisting wire, inside a closed room. He got five point four five. Today's value is five point five one. Twice as dense as the rocks we stand on. The heavy stuff has to be somewhere below.",
  "vis": {"type": "compare", "left": ["CAVENDISH 1798", "5.45 g/cm³", "torsion balance"], "right": ["TODAY", "5.51 g/cm³", "satellites + gravity"], "cols": [(255, 170, 80), (120, 200, 255)], "strike": False}},

 # ---------- SPEC 6: THE SPIN TEST ----------
 {"say": "Spec six. The spin test. Here's something you can try at home. Roll a solid ball and a hollow ball of the same size down a ramp. The hollow one always loses.",
  "vis": {"type": "ramprace29", "mode": "race"}},
 {"say": "A hollow ball keeps its mass far from the middle, so more of its energy goes into spinning and less into rolling forward. Physicists put a number on it. A hollow shell scores zero point six seven. A ball of even density scores zero point four. The lower the number, the more mass sits near the centre.",
  "vis": {"type": "ramprace29", "mode": "scores"}},
 {"say": "Earth's score can be measured from space, from the slow wobble of its axis and the orbits of satellites. It's zero point three three. Lower than a uniform ball. So Earth isn't hollow. It's the opposite. It's heavier in the middle.",
  "vis": {"type": "ramprace29", "mode": "earth"}},

 # ---------- SPEC 7: THE ECHO ----------
 {"say": "Spec seven. The echo. Every big earthquake rings the whole planet like a bell, and seismometers around the world record the waves.",
  "vis": {"type": "blueprint29", "n": 7, "t_km": 2890, "line": "earthquake waves cross the planet", "inspect": True}},
 {"say": "There are two main kinds. Pressure waves can travel through solid rock and through liquid. Shear waves, the side to side kind, cannot cross a liquid. And there's a whole band of the planet, more than about a hundred and three degrees away from a quake, where shear waves never arrive. Something liquid sits in the way.",
  "vis": {"type": "quakerays29", "mode": "real"}},
 {"say": "That's how Beno Gutenberg found the edge of the core in nineteen fourteen, about two thousand nine hundred kilometers down. And in nineteen thirty six, Inge Lehmann spotted faint waves bouncing off something solid even deeper. The inner core.",
  "vis": {"type": "quakerays29", "mode": "lehmann"}},
 {"say": "A hollow Earth would sound completely different. Waves would race around inside the thin shell and never cross the middle. No core echoes. No inner core. Just silence from the centre.",
  "vis": {"type": "quakerays29", "mode": "hollow"}},
 {"say": "So the inspection is in. The real Earth fails every hollow test. It's packed, and heaviest at its heart, an iron core hotter than five thousand degrees.",
  "vis": {"type": "blueprint29", "n": 8, "line": "real Earth: solid, densest at the centre", "stamp": "NOT HOLLOW"}},

 # ---------- TWIST ----------
 {"say": "But here's the twist. Hollow-ish worlds do exist. They're just small.",
  "vis": {"type": "rubble29", "mode": "outside"}},
 {"say": "The asteroid Bennu, visited by NASA's OSIRIS-REx, has a density of just one point one nine. Its rocks are denser than that. So the space between them, the empty part, is estimated at forty to fifty percent. Bennu is a loose pile of boulders, almost half empty.",
  "vis": {"type": "rubble29", "mode": "cut"}},
 {"say": "Small things can stay loose, because their gravity is too weak to crush the gaps. Big things can't. A planet the size of Earth squeezes itself solid. Gravity doesn't allow a hollow world. It fills them in.",
  "vis": {"type": "bullets", "title": "Why big worlds can't be hollow", "items": ["Small: weak gravity, loose rubble", "Bennu: ~half empty space", "Earth-sized: self-weight crushes gaps", "Result: dense, iron heart"], "col": (255, 170, 80)}},

 # ---------- OUTRO ----------
 {"say": "Next time, we break a different rule. What if Earth were a cube? Where would the oceans go, and which way would down point at the corners? Subscribe so you don't miss it. And tell me in the comments: if the hollow Earth were real, would you take the hundred and six day drift?",
  "vis": {"type": "title", "title": "Next: What If Earth\nWere a Cube?", "sub": "SUBSCRIBE · COSMIC SCALE", "subcol": (255, 170, 80)}},
]

SOURCES = [
 "Edmond Halley (1692), Philosophical Transactions: hollow Earth with an outer shell ~500 miles (800 km) thick, two inner shells and a core, to explain changing compass variation (Royal Society blog 'Magnetic Halley')",
 "Isaac Newton, Principia (1687): shell theorem — outside a spherical shell gravity acts as if the mass were at the centre; inside it the net pull is zero",
 "NASA NSSDC Earth Fact Sheet: mean radius 6,371 km, mass 5.972 × 10^24 kg, mean density 5,514 kg/m³, moment of inertia factor 0.3308",
 "Granite density ~2.7 g/cm³; uniaxial compressive strength of fresh granite roughly 100–250 MPa (rock-mechanics test data)",
 "Own calculations (calc29.py): granite shell 800 km → 16% of Earth's gravity, ~7,000 MPa mean membrane stress; 15.4 km → 0.36% (70 kg weighs ~250 g), ~150 MPa; iron shell (7.87 g/cm³) with Earth's mass → 2,109 km thick, ~128 GPa; cavity crossing at 5 km/h ≈ 106 days. Simple estimates (no buckling, no heat)",
 "Klotz (2015), American Journal of Physics 83, 231: falling through a tunnel along Earth's diameter takes ~38 min with the PREM density model (42 min for uniform density)",
 "Kola Superdeep Borehole: 12,262 m deep",
 "Schiehallion experiment (1774), Maskelyne; Hutton's estimate of Earth's mean density ≈ 4.5 g/cm³",
 "Cavendish (1798), Philosophical Transactions: Earth's density 5.448 times water; modern value 5.51",
 "Moment of inertia factor: uniform sphere 0.4, thin hollow shell 2/3, Earth ≈ 0.331",
 "IRIS / USGS: S waves don't arrive beyond ~103° from an earthquake (liquid outer core); Gutenberg (1914): core boundary ~2,900 km deep; Lehmann (1936): solid inner core",
 "Lauretta et al. (2019) / OSIRIS-REx: Bennu bulk density 1,190 kg/m³, macroporosity ~40–50%, a rubble pile",
]
