# EP24 — What If Earth Were as Big as Jupiter? (Cosmic Scale)
# Structure NEW: "the growth chart" — Earth is measured against a door-frame growth chart and stretched to Jupiter's width (×10.97) with
# the SAME rock (Earth's density). Each chapter opens on the chart (growchart) and tests one part of daily life: the ground, your
# weight, the air, leaving, the sky. Then the catch: a rocky Earth that big could never form or stay that way (gas grab + squeeze).
# Keeps EP23's promise (what if Earth were as big as Jupiter?). Promises EP25: the other way, shrink Earth to the size of the Moon.
# Palette: growth-chart wood / pencil graphite / Jupiter ochre / Earth blue / warning red.
# New scenes: growchart, horizonwalk, droptest, airlayer, rocketstack, moonsky, gasgrab, mrcurve.
# Own calculations (Python, simple constant-density model, Earth 5,513 kg/m³, radius 6,371 -> 69,911 km, factor k = 10.973):
#   mass k³ = 1,321 Earth masses = 4.16 Jupiter masses; surface gravity k × 9.8 = 107.5 m/s² ≈ 11 g (4.3 × Jupiter's 24.79 m/s²);
#   escape speed 11.19 × k = 122.7 km/s; low-orbit speed 7.9 × k = 86.7 km/s; ideal rocket mass ratio exp(86.7 / 4.4) = 365 million
#   (Earth: exp(7.9 / 4.4) = 6); 1 tonne to orbit = 365 million t of rocket = 61 Great Pyramids (6 million t).
#   surface 61.4 billion km², land 17.9 billion km² (×120); circumference 439,264 km = 30 years at 40 km/day (Earth 2.7 years);
#   horizon for eyes at 1.7 m: 4.7 km -> 15.4 km; air scale height 8.5 -> 0.77 km, half the air below 5.5 -> 0.5 km;
#   Everest-summit pressure exp(-8.849/0.775) = 1/91,000; mountain limit h ∝ 1/g: 8,849 m -> ~810 m;
#   fall from 1 m: 4.4 -> 14.7 m/s (= an 11 m fall on Earth); 50 cm jump -> 4.6 cm; 75 kg person weighs like 823 kg;
#   Moon at 384,400 km: period 27.32 d / sqrt(1321) = 18.0 h, speed 1.02 -> 37 km/s; fluid Roche limit 2.44 R (5513/3344)^(1/3) = 201,500 km;
#   Earth seen from the Moon 1.9° -> 20.6° = 40 full Moons wide; minimum impact speed 11.2 -> 122.7 km/s = 120 × the energy per kg;
#   1,321 Earth masses = 132 × the ~10 Earth-mass critical core mass for runaway gas capture.
TITLE = "What If Earth Were as Big as Jupiter? You'd Weigh 11 Times More"
WOOD, GRAPH, OCH, EB, WARN = [214, 170, 112], [190, 196, 205], [226, 178, 118], [96, 160, 255], [240, 92, 74]

SCENES = [
 # ---------- HOOK ----------
 {"say": "Stretch Earth until it's as wide as Jupiter. Same rock, same oceans, same you. You would weigh eleven times more.",
  "vis": {"type": "growchart", "mode": "hook", "f0": 1, "f1": 10.973, "big": "11×", "sub": "your weight on a Jupiter-sized Earth"}},
 {"say": "Today we take our planet, keep everything exactly as it is, and make it eleven times wider. Then we live on it. We'll walk on it, breathe its air, try to leave it, and look back at it from the Moon. And at the end, we'll find out why nature would never let this planet exist.",
  "vis": {"type": "horizonwalk", "f0": 1, "f1": 10.973, "intro": True}},
 {"say": "Our measuring tool is a simple growth chart, the kind you'd mark on a door frame. Every chapter starts here.",
  "vis": {"type": "title", "title": "What If Earth Were\nas Big as Jupiter?", "sub": "COSMIC SCALE", "brand": True, "subcol": OCH}},

 # ---------- CH1: THE GROUND ----------
 {"say": "Chapter one. The ground. Jupiter is about eleven times wider than Earth. So our new Earth is sixty nine thousand nine hundred kilometers from its center to its surface, instead of six thousand three hundred seventy one.",
  "vis": {"type": "growchart", "n": 1, "title": "The ground", "f0": 1, "f1": 10.973, "rows": ["width", "surface"]}},
 {"say": "Size grows in three directions at once. Eleven times wider means a hundred and twenty times more surface, and one thousand three hundred twenty one times more volume. That's the same number of Earths NASA says would fit inside Jupiter.",
  "vis": {"type": "bars", "title": "Big Earth compared with today", "items": [["width", 11, "#d6aa70"], ["surface", 120, "#60a0ff"], ["volume", 1321, "#e2b276"]], "suffix": "×"}},
 {"say": "All of today's continents, stretched the same way, would cover almost eighteen billion square kilometers. You could give every person alive today an area bigger than two square kilometers. Every country becomes a hundred and twenty times bigger.",
  "vis": {"type": "bignumber", "from": 0, "to": 17.9, "decimals": 1, "suffix": " billion km²", "col": EB, "caption": "land area, if every continent grew with the planet"}},
 {"say": "Stand on a beach and look out to sea. On Earth, with your eyes at about one point seven meters, the horizon is four point seven kilometers away. On big Earth, the ground curves away so slowly that the horizon moves out to fifteen kilometers. The world looks flatter.",
  "vis": {"type": "horizonwalk", "f0": 1, "f1": 10.973}},
 {"say": "And going around it takes a lifetime. Walk forty kilometers a day, and the trip around today's Earth takes under three years. Around big Earth, it takes thirty years. A whole career, just to come home from the other direction.",
  "vis": {"type": "compare", "left": ["EARTH", "40,075 km around", "2.7 years", "walking 40 km a day"], "right": ["BIG EARTH", "439,000 km around", "30 years", "walking 40 km a day"], "cols": [EB, OCH], "strike": False}},

 # ---------- CH2: YOUR WEIGHT ----------
 {"say": "Chapter two. Your weight. Here's where the dream ends. We kept the same rock, so the planet has the same density as today. That means one thousand three hundred twenty one times the mass. More than four Jupiters' worth.",
  "vis": {"type": "growchart", "n": 2, "title": "Your weight", "f0": 10.973, "f1": 10.973, "rows": ["mass", "gravity"]}},
 {"say": "At the same density, surface gravity grows with the width. Eleven times wider, eleven times the pull. A seventy five kilogram adult would feel like they weighed over eight hundred kilograms. That's more than four times the gravity at Jupiter's cloud tops.",
  "vis": {"type": "bignumber", "from": 75, "to": 823, "decimals": 0, "suffix": " kg", "col": WARN, "caption": "how a 75 kg person would feel at 11 g"}},
 {"say": "Drop a phone from one meter. On Earth, it lands in under half a second at four meters per second. On big Earth, it's down in a seventh of a second, hitting at almost fifteen meters per second. Tripping over would be like falling from a three story building.",
  "vis": {"type": "droptest", "mode": "fall"}},
 {"say": "A good jump on Earth lifts you about fifty centimeters. Here, the same legs lift you less than five. You couldn't step over a curb.",
  "vis": {"type": "droptest", "mode": "jump"}},
 {"say": "Could a human survive it at all? Trained fighter pilots, wearing special pressure suits and straining every muscle, can hold about nine g, for seconds. This would be eleven g, every second of your life, with no way to lie down and rest from it. Your heart couldn't push blood up to your brain.",
  "vis": {"type": "compare", "left": ["FIGHTER PILOT", "about 9 g", "for seconds", "with a g-suit"], "right": ["BIG EARTH", "about 11 g", "all the time", "no suit helps"], "cols": [GRAPH, WARN], "strike": False}},

 # ---------- CH3: THE AIR ----------
 {"say": "Chapter three. The air. Gravity doesn't only pull on you. It pulls on every molecule of the atmosphere, and squeezes it down toward the ground.",
  "vis": {"type": "growchart", "n": 3, "title": "The air", "f0": 10.973, "f1": 10.973, "rows": ["gravity", "air"]}},
 {"say": "On Earth, half of all the air sits below about five and a half kilometers. Eleven times the gravity squeezes that layer eleven times thinner. In a simple model, half the air would sit below just five hundred meters.",
  "vis": {"type": "airlayer", "h0": 8.5, "h1": 0.775, "half0": 5.5, "half1": 0.5}},
 {"say": "Now climb Everest. On Earth, its summit has about a third of sea level pressure. Climbers struggle, but they survive. On big Earth, the same summit would stick out into almost nothing: about one ninety thousandth of the pressure at sea level. Close to the vacuum of space.",
  "vis": {"type": "airlayer", "h0": 0.775, "h1": 0.775, "half0": 0.5, "half1": 0.5, "everest": True}},
 {"say": "But Everest couldn't exist there anyway. A mountain is limited by how much weight the rock at its base can hold. Eleven times the gravity means mountains about eleven times shorter. Everest would slump to around eight hundred meters. Big Earth would be a world of low, rounded hills.",
  "vis": {"type": "airlayer", "h0": 0.775, "h1": 0.775, "half0": 0.5, "half1": 0.5, "cap": True}},

 # ---------- CH4: LEAVING ----------
 {"say": "Chapter four. Leaving. To orbit today's Earth, a rocket needs about eight kilometers per second. To orbit big Earth, it needs almost eighty seven. And the fuel for that doesn't grow eleven times. It grows exponentially.",
  "vis": {"type": "growchart", "n": 4, "title": "Leaving", "f0": 10.973, "f1": 10.973, "rows": ["orbit", "escape"]}},
 {"say": "Even a perfect rocket, with the best chemical fuel we have, and no air drag at all, needs about six kilograms of rocket for every kilogram it puts into orbit around Earth. On big Earth, it needs three hundred sixty five million kilograms. For every single kilogram.",
  "vis": {"type": "rocketstack", "show": 2}},
 {"say": "To put one tonne into orbit, you'd need a rocket weighing as much as sixty Great Pyramids of Giza. No rocket like that could ever be built, let alone lift itself off the pad. A 2018 study found that chemical rockets stop working long before this, on planets around ten times Earth's mass. Our planet is over thirteen hundred.",
  "vis": {"type": "rocketstack", "show": 3, "pyramids": True}},
 {"say": "And the traffic goes both ways. Anything falling in from space would hit at no less than one hundred twenty three kilometers per second. Even the slowest possible meteorite would arrive with a hundred and twenty times more energy per kilogram than the slowest one on Earth.",
  "vis": {"type": "bignumber", "from": 11.2, "to": 122.7, "decimals": 1, "suffix": " km/s", "col": WARN, "caption": "the slowest possible impact speed (escape speed)"}},

 # ---------- CH5: THE SKY ----------
 {"say": "Chapter five. The sky. Let's keep the Moon where it is, three hundred eighty four thousand kilometers away. It's still outside the zone where it would be torn apart. But with thirteen hundred times more mass pulling on it, it can't move slowly anymore.",
  "vis": {"type": "growchart", "n": 5, "title": "The sky", "f0": 10.973, "f1": 10.973, "rows": ["moon", "view"]}},
 {"say": "Today the Moon takes twenty seven days to go around us. Around big Earth, at the same distance, it would race around in about eighteen hours. Faster than a day. It would rise in the west and set in the east, overtaking the turning planet.",
  "vis": {"type": "bignumber", "from": 655.7, "to": 18.0, "decimals": 0, "suffix": " hours", "col": GRAPH, "caption": "one lap of the Moon: 27.3 days today, about 18 hours around big Earth"}},
 {"say": "Now fly to the Moon and look back. Today, Earth hangs in the lunar sky about two degrees wide, four times wider than the full Moon looks to us.",
  "vis": {"type": "moonsky", "f0": 1, "f1": 1}},
 {"say": "Big Earth would fill twenty degrees of that sky. Forty full Moons side by side. Hold out your hand at arm's length and spread your fingers. That's how wide it would be.",
  "vis": {"type": "moonsky", "f0": 1, "f1": 10.973}},

 # ---------- CH6: THE CATCH ----------
 {"say": "So that's life on big Earth. Crushing weight, air hugging the ground, no mountains, and no way off. But here's the real twist. A rocky planet this big could never form.",
  "vis": {"type": "growchart", "n": 6, "title": "The catch", "f0": 10.973, "f1": 10.973, "rows": ["mass", "gas"], "stamp": "IMPOSSIBLE?"}},
 {"say": "Planets are built in a disk of gas and dust around a young star. When a rocky core grows to roughly ten times Earth's mass, its gravity becomes strong enough to pull in the surrounding hydrogen and helium. And once that starts, it runs away.",
  "vis": {"type": "gasgrab", "m0": 1, "m1": 10, "phase": 0}},
 {"say": "The gas piles on faster and faster. That's how astronomers think Jupiter and Saturn were born. A rock with thirteen hundred Earth masses would have passed that point a hundred times over. It would not be a big Earth. It would be buried under a giant ball of gas.",
  "vis": {"type": "gasgrab", "m0": 10, "m1": 1321, "phase": 1}},
 {"say": "And there's a second problem. Piling on more rock doesn't make a planet much bigger. Gravity squeezes the inside harder and harder. Models of solid planets show that above a certain mass, the radius stops growing and can even start to shrink.",
  "vis": {"type": "mrcurve", "step": 1}},
 {"say": "The same thing happens to gas. Brown dwarfs, failed stars with up to seventy times Jupiter's mass, are still only about the size of Jupiter. Jupiter is close to the widest a cold ball of matter can be. Adding mass doesn't make it bigger, it makes it denser.",
  "vis": {"type": "mrcurve", "step": 2}},
 {"say": "That's why our big Earth sits alone on this chart, far from every real world. Eleven Earths wide, at Earth's density. Nature has no recipe for it.",
  "vis": {"type": "mrcurve", "step": 3}},

 # ---------- RECAP ----------
 {"say": "So, if Earth were as big as Jupiter: a hundred and twenty times more land, and thirty years to walk around it. Eleven times your weight. Half the air squeezed below five hundred meters, and no mountain taller than a large hill. A rocket of sixty pyramids for every tonne you want to send to space. And a Moon that laps the planet in eighteen hours.",
  "vis": {"type": "bullets", "title": "Life on a Jupiter-sized Earth", "items": ["land · 120 times more", "your weight · 11 times more", "half the air · below 500 m", "1 tonne to orbit · 60 pyramids of rocket", "the Moon · one lap in 18 hours"], "col": OCH, "highlight": 1}},
 {"say": "Our planet is just the right size for us. Big enough to hold on to its air, and small enough to let us leave.",
  "vis": {"type": "growchart", "mode": "hook", "f0": 10.973, "f1": 1, "big": "JUST RIGHT", "sub": "Earth, at its real size"}},

 # ---------- NEXT ----------
 {"say": "Next time, we go the other way. We shrink Earth to the size of the Moon, and see what's left. Subscribe to Cosmic Scale so you don't miss it. And tell me, what's the first thing you would try on a planet with eleven times gravity?",
  "vis": {"type": "title", "title": "Next: what if Earth were\nthe size of the Moon?", "sub": "COSMIC SCALE", "subcol": OCH}},
]

SOURCES = ["NASA NSSDC Jupiter and Earth fact sheets: Jupiter volumetric mean radius 69,911 km, Earth 6,371 km; Jupiter volume 1,321 Earths; Jupiter mass 317.83 Earths; Earth mean density 5,513 kg/m³; Jupiter gravity 24.79 m/s²; Earth escape speed 11.19 km/s; Earth surface 510 million km², land 149 million km²",
           "NASA: more than 1,300 Earths could fit inside Jupiter",
           "Own calculations (Python, same density as Earth, radius times 10.97): mass 1,321 Earths = 4.16 Jupiters; surface gravity 107.5 m/s², about 11 g; escape speed 122.7 km/s; orbital speed at the surface 86.7 km/s; land area 17.9 billion km²; circumference 439,000 km = 30 years at 40 km per day; horizon for eyes at 1.7 m 4.7 km on Earth vs 15.4 km; fall from 1 m 4.4 vs 14.7 m/s; jump 50 cm vs 4.6 cm",
           "Atmosphere: about half of Earth's air lies below 5.5 km (the 500 hPa level, NOAA); simple isothermal model with scale height 8.5 km, divided by 10.97 = 0.77 km; Everest summit pressure about one third of sea level on Earth, about 1/91,000 in the model",
           "Mountain height and gravity: maximum mountain height scales as 1 / surface gravity (Weisskopf, Science 1975; the height-gravity relation, arXiv 1511.04297); 8,849 m / 10.97 = about 810 m",
           "FAA Civil Aerospace Medical Institute, acceleration in aviation: a trained, fit pilot with a g-suit and straining maneuver can tolerate up to about 9 g",
           "Rocket equation with an ideal single rocket, exhaust speed 4.4 km/s (hydrogen-oxygen engine), no drag or gravity losses: mass ratio 6 for Earth, 365 million for big Earth; Great Pyramid of Giza about 6 million tonnes",
           "Hippke (2019), International Journal of Astrobiology, 'Spaceflight from Super-Earths is difficult': chemical rockets remain plausible up to about 10 Earth masses",
           "Moon: mean distance 384,400 km, sidereal period 27.32 days; period around big Earth 27.32 days / square root of 1,321 = 18 hours; fluid Roche limit 2.44 × 69,911 km × (5,513 / 3,344)^(1/3) = 201,500 km; Earth from the Moon 1.9 degrees wide today, 20.6 degrees for big Earth (full Moon 0.52 degrees)",
           "Core accretion: runaway gas accretion typically starts once a core reaches about 10 Earth masses (Pollack et al. 1996; reviews e.g. 'Making the Solar System', 2022)",
           "Seager, Kuchner, Hier-Majumder and Militzer (2007), ApJ 669, 1279, 'Mass-Radius Relationships for Solid Exoplanets': at high mass the radius of a solid planet stops growing and can decrease",
           "NASA: brown dwarfs can be up to about 70 times more massive than Jupiter yet are only slightly larger than Jupiter; Saturn 95.2 Earth masses and 9.14 Earth radii; Neptune 17.1 and 3.86; Uranus 14.5 and 3.98",
           "Mass-radius chart: planet points from NASA fact sheets; the rock trend and the brown-dwarf band are drawn as illustrations"]
