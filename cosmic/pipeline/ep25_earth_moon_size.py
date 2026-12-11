# EP25 — What If Earth Were the Size of the Moon? (Cosmic Scale)
# Structure NEW: "the life-support panel" — Earth is shrunk to the Moon's width (×0.273) with the SAME rock; a control panel with five
# systems (ground, weight, air, heat, Moon) is checked one by one, each lamp ends OK / CHANGED / LEAKING / LOST. Then the real-world test:
# Mars, and the twist: Titan. Keeps EP24's promise (the other way: shrink Earth to the size of the Moon). Promises EP26: what if the Sun
# turned into a black hole?
# Palette: control-panel slate / moss green / leak violet / ember / moon grey.
# New scenes: lifepanel, gasspeed, twinorbit, coolcore.
# Own calculations (Python, calc25.py / sim25.py, constant density 5,513 kg/m³, radius 6,371 -> 1,737.4 km, k = 0.2727):
#   mass k³ = 0.0203 Earths (the real Moon is 0.0123: its rock is lighter), so the Moon = 61% of the new Earth's mass;
#   gravity 0.27 g = 2.67 m/s²; 75 kg person feels like 20 kg; 50 cm jump -> 1.83 m; 1 m fall 0.45 -> 0.87 s;
#   escape speed 11.19 k = 3.05 km/s; surface 37.9 million km² (Asia ~44.5); land at 29% = 11.1 million km²; circumference 10,916 km =
#   273 days at 40 km/day; horizon for eyes at 1.7 m 4.7 -> 2.4 km; mountain limit 8,849 / k = 32 km; same air per m² -> 0.27 bar
#   (Everest summit ~0.33); 6× rule at 1,000 K: H needs 29.9 km/s, He 15.0, H2O 7.1, O 7.5, N2 5.7, O2 5.3, CO2 4.5;
#   surface per tonne of rock ×3.67; barycentre 384,400 × 0.0123 / 0.0326 = 145,000 km; month 27.32 × sqrt(1.0123 / 0.0326) = 152 days;
#   Hill radius (0.0326 Earths) 478,000 km, Moon at 0.80 R_H; prograde stability ~0.5 R_H = 240,000 km; our Hill-problem simulation:
#   8 starting angles: 6 escapes (passes 1.5 million km after 81–173 days), 2 collisions (~249 days).
TITLE = "What If Earth Were the Size of the Moon? You'd Lose the Moon Within a Year"
P = {"GROUND": "ok"}
SCENES = [
 # ---------- HOOK ----------
 {"say": "Shrink Earth to the size of the Moon. You could jump higher than your own head. And the Moon would leave you.",
  "vis": {"type": "lifepanel", "mode": "hook", "f0": 1.0, "f1": 0.2727, "big": "0.27×", "sub": "Earth, shrunk to the Moon's width"}},
 {"say": "Today we keep everything about our planet exactly the same. The same rock, the same oceans, the same air above every square meter. We only change one thing. The width. Then we check, one by one, whether this little world can still keep us alive.",
  "vis": {"type": "horizonwalk", "f0": 1, "f1": 0.2727, "intro": True, "introtxt": "Earth, shrunk to the Moon's width", "introsub": "same rock · same oceans · same air per square meter"}},
 {"say": "Think of it as a control panel with five lights. Ground, weight, air, heat, and the Moon. Every chapter turns on one light.",
  "vis": {"type": "title", "title": "What If Earth Were\nthe Size of the Moon?", "sub": "COSMIC SCALE", "brand": True, "subcol": (186, 130, 255)}},

 # ---------- SYSTEM 1: GROUND ----------
 {"say": "System one. The ground. The Moon is one thousand seven hundred thirty seven kilometers from its center to its surface. Earth today is six thousand three hundred seventy one. So we shrink everything to about twenty seven percent of its width.",
  "vis": {"type": "lifepanel", "n": 1, "title": "The ground", "f0": 1.0, "f1": 0.2727, "status": {}}},
 {"say": "Width shrinks once, but area shrinks twice. The whole surface of our new planet, oceans included, is about thirty eight million square kilometers. That's smaller than Asia alone.",
  "vis": {"type": "bars", "title": "Surface area, million km²", "items": [["today's Earth", 510, "#5aa0ff"], ["Asia", 44.5, "#78dc96"], ["Moon-sized Earth", 37.9, "#ba82ff"]]}},
 {"say": "Keep the same share of land, and every continent together covers about eleven million square kilometers. A little more than Europe. Eight billion people would need to fit in there.",
  "vis": {"type": "bignumber", "from": 149, "to": 11.1, "decimals": 1, "suffix": " million km²", "col": (120, 220, 150), "caption": "all the land on a Moon-sized Earth"}},
 {"say": "The world also feels smaller. With your eyes about one point seven meters above the sea, the horizon moves in from four point seven kilometers to just two point four. The same distance astronauts saw on the Moon.",
  "vis": {"type": "horizonwalk", "f0": 1, "f1": 0.2727}},
 {"say": "And you could walk around it. At forty kilometers a day, a trip around today's Earth takes almost three years. Around the small one, about nine months.",
  "vis": {"type": "compare", "left": ["EARTH", "40,075 km around", "2.7 years", "walking 40 km a day"], "right": ["SMALL EARTH", "10,916 km around", "9 months", "walking 40 km a day"], "cols": [(90, 160, 255), (186, 130, 255)], "strike": False}},

 # ---------- SYSTEM 2: WEIGHT ----------
 {"say": "System two. Your weight. Because we kept Earth's rock, the new planet is denser than the real Moon. It has two percent of Earth's mass, and its surface pull is about twenty seven percent of what you feel now.",
  "vis": {"type": "lifepanel", "n": 2, "title": "Your weight", "f0": 0.2727, "f1": 0.2727, "status": {"GROUND": "odd"}}},
 {"say": "A seventy five kilogram adult would feel like they weighed twenty kilograms. About the weight of a five year old child. That's a lot more than on the real Moon, where you'd feel like twelve.",
  "vis": {"type": "bignumber", "from": 75, "to": 20, "decimals": 0, "suffix": " kg", "col": (120, 220, 150), "caption": "how a 75 kg person would feel at 0.27 g"}},
 {"say": "A good jump that lifts you fifty centimeters today would lift you almost two meters. Taller than most people. A dropped glass would take nearly twice as long to hit the floor, almost a full second from one meter. You'd have time to catch it.",
  "vis": {"type": "compare", "left": ["TODAY", "jump: 50 cm", "drop from 1 m: 0.45 s", "1 g"], "right": ["SMALL EARTH", "jump: 1.8 m", "drop from 1 m: 0.87 s", "0.27 g"], "cols": [(90, 160, 255), (120, 220, 150)], "strike": False}},
 {"say": "Mountains could grow taller, too. The highest a mountain can stand depends on how hard gravity pulls it down. With a quarter of the pull, peaks could in principle reach around thirty kilometers. Mars, with less gravity than Earth, already has a volcano more than twice as tall as Everest.",
  "vis": {"type": "bars", "title": "How tall a mountain can get, km", "items": [["Everest, today", 8.8, "#5aa0ff"], ["Olympus Mons, Mars", 21.9, "#e0644a"], ["limit at 0.27 g", 32.4, "#78dc96"]]}},
 {"say": "So far, life is light and bouncy. The first light on the panel is changed, the second one is fine. Now for the one that matters.",
  "vis": {"type": "lifepanel", "n": 2, "title": "Your weight", "f0": 0.2727, "f1": 0.2727, "status": {"GROUND": "odd", "WEIGHT": "ok"}, "stamp": "LIGHT AND BOUNCY", "stampcol": (120, 220, 150)}},

 # ---------- SYSTEM 3: AIR ----------
 {"say": "System three. The air. We gave every square meter the same air it has today. But the air weighs less on a weaker planet, so it presses down with only about a quarter of the force.",
  "vis": {"type": "lifepanel", "n": 3, "title": "The air", "f0": 0.2727, "f1": 0.2727, "status": {"GROUND": "odd", "WEIGHT": "ok"}}},
 {"say": "That means air pressure at sea level drops to about twenty seven percent of today's. Thinner than the air on top of Mount Everest, where climbers carry bottled oxygen. Every beach on this planet would feel like the roof of the world.",
  "vis": {"type": "bars", "title": "Air pressure, % of sea level today", "items": [["sea level today", 100, "#5aa0ff"], ["top of Everest", 33, "#ffc84b"], ["small Earth's beaches", 27, "#ba82ff"]]}},
 {"say": "Even your kitchen would notice. At that pressure, water boils at about sixty seven degrees Celsius instead of a hundred. Pasta would take forever, and tea would never get really hot.",
  "vis": {"type": "bignumber", "from": 100, "to": 67, "decimals": 0, "suffix": " °C", "col": (255, 200, 90), "caption": "boiling point of water at 27% of today's air pressure"}},
 {"say": "But the real problem isn't thin air. It's leaking air. To leave a planet for good, something has to reach its escape speed. On Earth that's eleven point two kilometers per second. On our small Earth, just three.",
  "vis": {"type": "bignumber", "from": 11.2, "to": 3.05, "decimals": 2, "suffix": " km/s", "col": (186, 130, 255), "caption": "escape speed: what it takes to leave the planet for good"}},
 {"say": "High up, where the air thins into space, it's hot, around a thousand kelvin. There, gas molecules zip around at about one kilometer per second, and a few go much faster. A rule of thumb used by planetary scientists says: to hold a gas for billions of years, your escape speed should be about six times the gas's typical speed.",
  "vis": {"type": "gasspeed", "v0": 11.19, "v1": 11.19, "label": "EARTH", "refs": []}},
 {"say": "Earth passes that test for nitrogen, oxygen and water, and lets only the lightest gases slip away. Now slide the line down to three kilometers per second. Nitrogen fails. Oxygen fails. Water vapor fails. Every gas we breathe would slowly bleed into space.",
  "vis": {"type": "gasspeed", "v0": 11.19, "v1": 3.05, "refs": [["Earth 11.2", 11.19, [90, 160, 255]]]}},
 {"say": "Not overnight. This is a slow leak, over millions to billions of years. But the light on our panel turns from green to red.",
  "vis": {"type": "lifepanel", "n": 3, "title": "The air", "f0": 0.2727, "f1": 0.2727, "status": {"GROUND": "odd", "WEIGHT": "ok", "AIR": "leak"}, "stamp": "SLOW LEAK"}},

 # ---------- SYSTEM 4: HEAT ----------
 {"say": "System four. The heat inside. Earth's core is still hot from its birth, and still warmed by radioactive rock. That heat stirs the liquid iron in the outer core, and the stirring makes our magnetic field.",
  "vis": {"type": "lifepanel", "n": 4, "title": "The heat inside", "f0": 0.2727, "f1": 0.2727, "status": {"GROUND": "odd", "WEIGHT": "ok", "AIR": "leak"}}},
 {"say": "A planet loses heat through its surface. Shrink it, and every tonne of rock sits under almost four times more surface. So a small world cools much faster. Its core freezes, the stirring stops, and the magnetic shield switches off.",
  "vis": {"type": "coolcore", "gyr": 4.5}},
 {"say": "Without that shield, the solar wind hits the upper air directly and strips it away, piece by piece. This isn't a guess. It's what happened to Mars, a planet about half Earth's width. Mars lost its global magnetic field around four billion years ago. NASA's MAVEN spacecraft has measured its air still being stripped away today.",
  "vis": {"type": "gasspeed", "v0": 3.05, "v1": 3.05, "refs": [["Earth 11.2", 11.19, [90, 160, 255]], ["Mars 5.0", 5.03, [224, 100, 74]]], "title": "Mars has a higher escape speed, and it still lost most of its air"}},
 {"say": "Mars today has less than one percent of Earth's air pressure. Our Moon-sized Earth would have a lower escape speed than Mars, and it would cool faster. Two lights are now red.",
  "vis": {"type": "lifepanel", "n": 4, "title": "The heat inside", "f0": 0.2727, "f1": 0.2727, "status": {"GROUND": "odd", "WEIGHT": "ok", "AIR": "leak", "HEAT": "lost"}, "stamp": "SHIELD OFF", "stampcol": (240, 80, 80)}},

 # ---------- SYSTEM 5: THE MOON ----------
 {"say": "System five. The Moon. We didn't shrink the Moon. So now our planet and its Moon are exactly the same width. And because our planet is denser, the Moon weighs sixty one percent as much as we do.",
  "vis": {"type": "lifepanel", "n": 5, "title": "The Moon", "f0": 0.2727, "f1": 0.2727, "status": {"GROUND": "odd", "WEIGHT": "ok", "AIR": "leak", "HEAT": "lost"}}},
 {"say": "That changes the dance. Today, Earth and Moon circle a balance point that sits deep inside Earth. Now that point would be a hundred and forty five thousand kilometers out in empty space. Both worlds would circle it, and a month would last a hundred and fifty two days.",
  "vis": {"type": "twinorbit", "mode": "bary", "ghost": True}},
 {"say": "From the Moon, our Earth would look exactly as big as the full Moon looks to us today. Two twins, staring at each other. But there's a problem. The Sun is still pulling on both of them.",
  "vis": {"type": "twinorbit", "mode": "bary", "title": "From the Moon, Earth looks as wide as our full Moon"}},
 {"say": "A planet can only hold a moon inside its own zone of gravity. For our small Earth, that zone ends about four hundred seventy eight thousand kilometers out. And orbits are only safe in roughly the inner half. The Moon sits at three hundred eighty four thousand. Way out near the edge.",
  "vis": {"type": "twinorbit", "mode": "steal", "phase": 90}},
 {"say": "So we ran a simulation, starting the Moon from eight different points along its orbit. In six of them, the Moon wobbles, swings wider and wider, and within three to six months the Sun pulls it away to circle on its own.",
  "vis": {"type": "twinorbit", "mode": "steal", "phase": 135}},
 {"say": "In the other two, it's worse. The Moon's path gets so twisted that it swings back in and hits the Earth, after about eight months. Either way, the Moon is gone within a year.",
  "vis": {"type": "twinorbit", "mode": "steal", "phase": 0}},
 {"say": "Losing the Moon costs more than a night light. Studies of Earth's spin suggest the Moon helps keep our tilt steady. Without it, the tilt could drift over millions of years, and so could the seasons. The last light goes red.",
  "vis": {"type": "lifepanel", "n": 5, "title": "The Moon", "f0": 0.2727, "f1": 0.2727, "status": {"GROUND": "odd", "WEIGHT": "ok", "AIR": "leak", "HEAT": "lost", "MOON": "lost"}, "stamp": "MOON LOST", "stampcol": (240, 80, 80)}},

 # ---------- TWIST ----------
 {"say": "But here's the twist. Saturn's moon Titan is even smaller than this, with an escape speed of only two point six kilometers per second. And it has a thick atmosphere, with surface pressure about fifty percent higher than Earth's.",
  "vis": {"type": "gasspeed", "v0": 2.64, "v1": 2.64, "label": "TITAN", "tags": False, "refs": [["Earth 11.2", 11.19, [90, 160, 255]]], "title": "Titan should leak. It doesn't."}},
 {"say": "Titan's secret is cold. It sits ten times farther from the Sun than we do, at minus one hundred seventy nine degrees. Cold gas moves slowly, so it doesn't escape easily. A small world can keep its air, but only far from the Sun's heat. Our small Earth would be warm, close to the Sun, and leaking.",
  "vis": {"type": "compare", "left": ["TITAN", "escape: 2.6 km/s", "-179 °C", "thick air"], "right": ["SMALL EARTH", "escape: 3.05 km/s", "warm, near the Sun", "slow leak"], "cols": [(255, 200, 90), (186, 130, 255)], "strike": False}},

 # ---------- RECAP ----------
 {"say": "So, if Earth were the size of the Moon: a planet smaller than Asia. You'd weigh like a child and jump over your own head. The air would be thinner than on Everest, and slowly leaking. The core would freeze, the shield would fail, and within a year, the Moon would be gone.",
  "vis": {"type": "bullets", "title": "Life on a Moon-sized Earth", "items": ["surface · smaller than Asia", "your weight · 27% of today", "air · thinner than Everest, leaking", "core · cools fast, shield off", "the Moon · gone within a year"], "col": (186, 130, 255), "highlight": 4}},
 {"say": "Last time we learned a bigger Earth would crush us. Today, a smaller one would let us float, and slowly let everything go. Our planet's size isn't an accident we can ignore. It's a setting we live inside.",
  "vis": {"type": "lifepanel", "mode": "hook", "f0": 0.2727, "f1": 1.0, "big": "JUST RIGHT", "sub": "Earth, back at its real size", "col": (120, 220, 150)}},

 # ---------- NEXT ----------
 {"say": "Next time: what if the Sun turned into a black hole, right now, with the same mass? Subscribe to Cosmic Scale so you don't miss it. And tell me, what would you do first on a planet where you weigh twenty kilograms?",
  "vis": {"type": "title", "title": "Next: what if the Sun\nturned into a black hole?", "sub": "COSMIC SCALE", "subcol": (186, 130, 255)}},
]

SOURCES = ["NASA NSSDC Moon and Earth fact sheets: Moon volumetric mean radius 1,737.4 km, Earth 6,371 km; Moon mass 0.0123 Earths, density 3,344 kg/m³; Earth density 5,513 kg/m³; Earth escape speed 11.19 km/s; Earth surface 510 million km², land 149 million km²; Moon mean distance 384,400 km, sidereal month 27.32 days",
           "Own calculations (Python, same density as Earth, radius times 0.2727): mass 0.0203 Earths; gravity 0.27 g (2.67 m/s²); escape speed 3.05 km/s; surface 37.9 million km²; land 11.1 million km²; circumference 10,916 km = about 9 months at 40 km per day; horizon for eyes at 1.7 m 4.7 km on Earth vs 2.4 km; 75 kg feels like 20 kg; 50 cm jump becomes 1.8 m; fall from 1 m 0.45 s vs 0.87 s",
           "Asia about 44.5 million km²; Europe about 10.2 million km²",
           "Mountain height and gravity: maximum mountain height scales as 1 / surface gravity (Weisskopf, Science 1975); 8,849 m / 0.273 = about 32 km; Olympus Mons about 21.9 km above the Mars datum (NASA/USGS MOLA)",
           "Air pressure: same air mass per square meter at 0.273 g gives 27% of today's sea-level pressure; Everest summit about one third of sea-level pressure; water boils at about 67 °C at 0.27 bar (Antoine equation for water, own calculation)",
           "Atmospheric escape rule of thumb: a gas is kept for billions of years if the escape speed is at least about 6 times the gas's typical (rms) molecular speed; own calculation at an upper-atmosphere temperature of 1,000 K: hydrogen 29.9, helium 15.0, oxygen atoms 7.5, water vapor 7.1, nitrogen 5.7, oxygen 5.3, carbon dioxide 4.5 km/s",
           "NASA MAVEN: Mars lost its global magnetic field about 4 billion years ago and the solar wind is still stripping its upper atmosphere; Mars surface pressure is less than 1% of Earth's; Mars escape speed 5.03 km/s (NASA fact sheet)",
           "Surface per tonne of rock grows as 1 / radius: 1 / 0.2727 = 3.7 times more; core cooling shown as an illustration",
           "Moon and Earth balance point: 384,400 km × 0.0123 / (0.0203 + 0.0123) = 145,000 km; month = 27.32 days × square root of (1.0123 / 0.0326) = 152 days; today's balance point about 4,670 km from Earth's center (NASA)",
           "Hill sphere of the new Earth-Moon pair: 1 AU × (0.0326 Earth masses / 3 Sun masses)^(1/3) = 478,000 km; prograde orbits are stable out to roughly half the Hill radius (Hamilton & Burns 1991); our own Hill-problem simulation (Sun + small Earth + Moon, circular start at 384,400 km from 8 points along the orbit): in 6 runs the Moon passes 1.5 million km after 81 to 173 days; in 2 runs it hits the Earth after about 249 days",
           "Laskar, Joutel & Robutel (1993), Nature 361, 615: the Moon stabilizes Earth's tilt; without it the tilt could vary chaotically over millions of years",
           "Titan: escape speed about 2.64 km/s; surface pressure about 1.5 bar, about 50% higher than Earth's (Voyager 1, NASA); surface temperature about −179 °C; about 9.5 AU from the Sun",
           "Gas speed chart, cooling chart and orbit drawing: illustrations built from the numbers above; the orbit simulation is simplified (Hill approximation)"]
