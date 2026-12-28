# EP30 — Shrink the Universe to Everyday Objects (Cosmic Scale)
# Long version of the week's best family of Shorts (grape 1,016 views, pool ball 1,026, coffee cup 882 ... 14->27/12).
# Structure NEW: "the shrink shelf" — six everyday objects on a wooden shelf; each chapter takes one down and shrinks a piece of the
# universe to match it (SETTING n OF 6), with its own shrink factor. Twist: the universe -> Earth is a GENTLER shrink than the Milky Way ->
# dinner plate (factor line). Ending: galaxies sit ~25 of their own widths apart, stars ~29 million.
# EP29 promised a cube Earth; the weekly guideline (21/12) replaced it with this episode, so EP30 renews the promise for EP31.
# Palette: shelf walnut / felt green / basketball orange / cream, on warm dark.
# New scenes: shelf30, pooltable30, sizeline30, court30, usamap30, plate30, unibus30. Own numbers in calc30.py.
TITLE = "Shrink the Universe to Everyday Objects. Earth Is a Grape, the Sun Is Taller Than You"
SCENES = [
 # ---------- HOOK ----------
 {"say": "Shrink Earth down to a grape, and the Sun becomes a glowing ball taller than you are. Standing two hundred thirty five meters down the street.",
  "vis": {"type": "sizeline30", "mode": "hook"}},
 {"say": "Space numbers are too big to feel. Kilometers, light years, they just bounce off. But the things on your kitchen table? Those you can feel.",
  "vis": {"type": "shelf30", "n": 0}},
 {"say": "So today we take six everyday things off a shelf, and shrink a piece of the universe to match each one. A pool ball, a grape, a basketball, a coffee cup, a dinner plate, and finally, the whole planet Earth. Every one is a different shrink. Watch how far apart everything ends up.",
  "vis": {"type": "shelf30", "n": 0, "intro": True}},
 {"say": "Let's shrink the universe.",
  "vis": {"type": "title", "title": "Shrink the Universe\nto Everyday Objects", "sub": "COSMIC SCALE", "brand": True, "subcol": (255, 150, 60)}},

 # ---------- SETTING 1: POOL BALL ----------
 {"say": "Setting one. A pool ball. Earth shrinks to fifty seven millimeters across. That's two hundred twenty three million times smaller.",
  "vis": {"type": "shelf30", "n": 1}},
 {"say": "So where's the Moon? It's a marble, fifteen and a half millimeters wide. And it isn't touching the ball. It sits one point seven meters away. Put Earth near one end of a pool table, and the Moon lands two thirds of the way down the felt. You could line up thirty pool balls in that gap.",
  "vis": {"type": "pooltable30", "mode": "table"}},
 {"say": "Twelve people have walked on that marble. And in the whole history of our species, nobody has ever travelled farther from Earth than this. The record belongs to Apollo thirteen, swinging around the far side of the Moon. On this table, that's still on the felt.",
  "vis": {"type": "pooltable30", "mode": "apollo"}},
 {"say": "Now look closely at the ball's surface. Mount Everest would be a bump forty micrometers high, thinner than a human hair. From the top of Everest to the bottom of the deepest ocean trench, the whole range is about ninety micrometers.",
  "vis": {"type": "pooltable30", "mode": "edge", "show": ["hair", "everest", "trench"]}},
 {"say": "Official pool balls are allowed to be off by a hundred and twenty seven micrometers. So Earth is smoother than a pool ball. But it isn't rounder. Earth's spin makes it bulge at the equator, and on our ball that bulge is a hundred ninety two micrometers. Earth would fail the tournament check.",
  "vis": {"type": "pooltable30", "mode": "edge", "show": ["everest", "trench", "tol", "bulge"]}},
 {"say": "And the sky? Space officially begins a hundred kilometers up. On the pool ball, that's less than half a millimeter. Thinner than a credit card. The space station orbits less than two millimeters above the felt.",
  "vis": {"type": "pooltable30", "mode": "edge", "show": ["air", "card", "iss"]}},
 {"say": "The Sun, at this scale, is a ball six meters wide, as tall as a two story house. And it sits six hundred seventy meters away.",
  "vis": {"type": "compare", "left": ["EARTH", "57 mm", "a pool ball"], "right": ["THE SUN", "6.24 m", "671 m away"], "cols": [(110, 200, 140), (255, 170, 60)], "strike": False}},

 # ---------- SETTING 2: GRAPE ----------
 {"say": "Setting two. A grape. Earth gets about three times smaller again, two centimeters across.",
  "vis": {"type": "shelf30", "n": 2}},
 {"say": "Now the Moon is about the size of a peppercorn, sixty centimeters away. Roughly the length of your arm.",
  "vis": {"type": "sizeline30", "mode": "moon"}},
 {"say": "Line up the planets on the same counter. Mars is a blueberry. Uranus and Neptune, about eight centimeters each, are oranges. Saturn is a cantaloupe, with rings forty three centimeters across and thousands of times thinner than a hair. And Jupiter, twenty two centimeters, is a small watermelon.",
  "vis": {"type": "sizeline30", "mode": "fruit"}},
 {"say": "And the Sun? Two point one eight meters across. Taller than almost anyone you will ever meet. Every planet on the counter together would not fill a single corner of it.",
  "vis": {"type": "sizeline30", "mode": "sun"}},
 {"say": "Walk from that giant ball to the grape, and it takes under three minutes. Along the way, you pass a pea sized Mercury, a grape sized Venus, and nothing else. Two hundred thirty five meters of empty air.",
  "vis": {"type": "sizeline30", "mode": "walk"}},

 # ---------- SETTING 3: BASKETBALL ----------
 {"say": "Setting three. A basketball. This time we shrink the Sun itself, to twenty four centimeters.",
  "vis": {"type": "shelf30", "n": 3}},
 {"say": "Earth becomes a speck two millimeters wide, about a pinhead. Put the Sun in one hoop of a basketball court. Earth lands twenty five point seven meters away, right under the other hoop.",
  "vis": {"type": "court30", "mode": "court"}},
 {"say": "Even light crawls at this scale. About five centimeters per second. Watch it leave the ball. It needs eight minutes and nineteen seconds to cross the court, exactly the time sunlight takes to reach us.",
  "vis": {"type": "court30", "mode": "light"}},
 {"say": "Now zoom out. Mars circles thirty nine meters out, beyond the far end of the court. Jupiter, about the size of a grape, circles a hundred thirty four meters from the hoop. Neptune is almost eight hundred meters out. And Voyager one, the farthest spacecraft we ever launched, is four and a half kilometers away.",
  "vis": {"type": "court30", "mode": "zoom"}},
 {"say": "And the nearest star, Proxima Centauri? Another ball, a bit smaller than a ping pong ball. Six thousand nine hundred kilometers away. If our Sun sits in New York, the nearest star sits in Rome.",
  "vis": {"type": "bignumber", "from": 25.7, "to": 6900, "decimals": 0, "suffix": " km", "col": (255, 150, 60), "caption": "the nearest star, if the Sun were a basketball · New York → Rome"}},
 {"say": "Everything we have ever launched is still within walking distance of the hoop. Rome is the gap we have never crossed.",
  "vis": {"type": "compare", "left": ["VOYAGER 1", "4.4 km", "49 years of flight"], "right": ["NEAREST STAR", "6,900 km", "New York → Rome"], "cols": [(120, 200, 255), (255, 150, 60)], "strike": False}},

 # ---------- SETTING 4: COFFEE CUP ----------
 {"say": "Setting four. We need a much bigger shrink now. Squeeze the whole Milky Way until it's as wide as the United States, about four thousand five hundred kilometers coast to coast.",
  "vis": {"type": "shelf30", "n": 4}},
 {"say": "Somewhere on that map sits our entire solar system, out to the orbit of Neptune. It's four point three centimeters across. It fits inside a coffee cup.",
  "vis": {"type": "usamap30", "mode": "cup"}},
 {"say": "Inside the cup, the Sun is six micrometers wide, smaller than one of your red blood cells. Earth's whole orbit is a ring one and a half millimeters across.",
  "vis": {"type": "usamap30", "mode": "inside"}},
 {"say": "And Voyager one, our farthest spacecraft, has flown about twelve centimeters from the Sun. Forty nine years of travel, and it hasn't left the kitchen table.",
  "vis": {"type": "usamap30", "mode": "voyager"}},
 {"say": "Where is the cup? Put the centre of the galaxy in the middle of the country. Our cup sits about eleven hundred kilometers away, out in a spiral arm.",
  "vis": {"type": "usamap30", "mode": "map"}},
 {"say": "And the nearest star is a second cup, a hundred ninety meters away. Two cups, a couple of city blocks apart, in a country holding a hundred billion others or more.",
  "vis": {"type": "usamap30", "mode": "block"}},
 {"say": "Meanwhile the Andromeda galaxy, the next country over, would be a hundred twelve thousand kilometers away. Almost a third of the way to the Moon.",
  "vis": {"type": "bignumber", "from": 4500, "to": 112500, "decimals": 0, "suffix": " km", "col": (170, 150, 255), "caption": "Andromeda, if the Milky Way were the USA · 29% of the way to the Moon"}},

 # ---------- SETTING 5: DINNER PLATE ----------
 {"say": "Setting five. Let's squeeze the Milky Way again, this time onto a dinner plate. Twenty six centimeters.",
  "vis": {"type": "shelf30", "n": 5}},
 {"say": "Now the numbers get strange. Our whole solar system is two and a half nanometers wide. And Earth's orbit around the Sun shrinks to eighty two trillionths of a meter. That's smaller than a single hydrogen atom.",
  "vis": {"type": "plate30", "mode": "atom"}},
 {"say": "Every year of your life, Earth runs one lap around a circle that would fit inside one atom of this plate.",
  "vis": {"type": "plate30", "mode": "lap"}},
 {"say": "The nearest star is eleven micrometers away, a sixth the width of a hair. And Andromeda? Another plate, six and a half meters away. Across the dining room.",
  "vis": {"type": "plate30", "mode": "room"}},

 # ---------- SETTING 6: EARTH ----------
 {"say": "Setting six. The last object is the biggest one we have. Earth itself. Now we shrink everything we can see. The observable universe, ninety three billion light years across, becomes twelve thousand seven hundred kilometers.",
  "vis": {"type": "shelf30", "n": 6}},
 {"say": "And here's the surprise. This is a gentler shrink than the dinner plate. About fifty times gentler. Squeezing the entire universe into Earth takes less squeezing than putting our galaxy on a plate. The shrinks on this shelf run from two hundred million times to more than three sextillion.",
  "vis": {"type": "shelf30", "mode": "line"}},
 {"say": "On a universe sized Earth, the Milky Way is a school bus, thirteen point seven meters long. Andromeda is another bus, parked three hundred forty meters down the road. You could walk from one to the other in about four minutes. Light needs two and a half million years.",
  "vis": {"type": "unibus30", "mode": "road"}},
 {"say": "Inside our bus, the Sun and the nearest star are half a millimeter apart. One light year is a seventh of a millimeter. And our entire solar system is a hundred thirty nanometers wide. About the size of a virus.",
  "vis": {"type": "unibus30", "mode": "tiny"}},

 # ---------- WHAT THE SHELF TELLS US ----------
 {"say": "So what do the six objects tell us? Planets sit close together. Galaxies too, compared to their size. Andromeda is only about twenty five Milky Ways away. But stars are absurdly lonely. The Sun and its nearest neighbour sit twenty nine million Sun widths apart.",
  "vis": {"type": "compare", "left": ["GALAXIES", "25 widths", "Milky Way → Andromeda"], "right": ["STARS", "29 million widths", "Sun → Proxima"], "cols": [(170, 150, 255), (255, 150, 60)], "strike": False}},
 {"say": "That's why, when two galaxies collide, their stars almost never hit each other. Two buses can crash. Two basketballs on different continents never meet. And one day, billions of years from now, the Milky Way and Andromeda may do exactly that.",
  "vis": {"type": "bullets", "title": "When galaxies collide", "items": ["Galaxies: close for their size", "Stars: continents apart", "Stars almost never touch", "Milky Way + Andromeda: maybe, in billions of years"], "col": (255, 150, 60)}},
 {"say": "One last scale. Keep Earth as a pool ball, and the observable universe would still be more than four hundred light years across. Even shrunk two hundred million times, light would need four centuries to cross it.",
  "vis": {"type": "bignumber", "from": 0, "to": 417, "decimals": 0, "suffix": " light-years", "col": (110, 200, 140), "caption": "the observable universe, if Earth were a pool ball"}},

 # ---------- OUTRO ----------
 {"say": "Next time, we break the rule we promised. What if Earth were a cube? Where would the oceans go, and which way would down point at the corners? Subscribe so you don't miss it. And tell me in the comments: what everyday object should we shrink the universe into next?",
  "vis": {"type": "title", "title": "Next: What If Earth\nWere a Cube?", "sub": "SUBSCRIBE · COSMIC SCALE", "subcol": (255, 150, 60)}},
]

SOURCES = [
 "World Pool-Billiard Association equipment specifications: balls 2¼ in (57.15 mm) across, tolerance ±0.005 in (0.127 mm)",
 "NASA Earth and Moon fact sheets: Earth mean diameter 12,742 km (equatorial 12,756 km, polar 12,714 km); Moon 3,474.8 km; mean distance 384,400 km",
 "NASA: 12 people walked on the Moon (Apollo 11–17); Guinness World Records: Apollo 13 crew reached 400,171 km from Earth, the farthest humans have travelled",
 "Mount Everest 8,849 m; Challenger Deep about 10,935 m; Kármán line 100 km (FAI); the ISS orbits about 400 km up (NASA)",
 "NASA planetary fact sheets: diameters Sun 1,391,400 km; Jupiter 139,820 km (equatorial 142,984); Saturn 116,460; Uranus 50,724; Neptune 49,244; Venus 12,104; Mars 6,779; Mercury 4,879; distances from the Sun 57.9 (Mercury), 108.2 (Venus), 149.6 (Earth), 227.9 (Mars), 778.5 (Jupiter), 1,433.5 (Saturn), 2,872.5 (Uranus), 4,495.1 (Neptune) million km",
 "Size-7 basketball about 23.9 cm across; NBA court 94 ft (28.65 m), rims 5.25 ft (1.6 m) from each baseline",
 "NASA/JPL: Voyager 1 is about 173 AU away (late 2026), launched in 1977; Proxima Centauri is 4.2465 light-years away (Gaia), radius about 0.154 of the Sun's",
 "NASA: the Milky Way is about 100,000 light-years across with 100 billion or more stars; the Sun is about 26,000 light-years from the centre; Andromeda is about 2.5 million light-years away",
 "Observable universe: about 93 billion light-years across; a hydrogen atom is about 0.1 nm across; a red blood cell about 7.5 µm; a school bus up to 45 ft (13.7 m, US National School Transportation Specifications)",
 "NASA Saturn fact sheet: the main rings reach about 136,775 km from the centre (outer A ring) and are typically about 10 m thick",
 "Sawala et al. (2025), Nature Astronomy: the Milky Way and Andromeda have roughly even odds of merging within the next 10 billion years",
 "Own calculations (calc30.py): pool-ball Earth (1:223 million) Moon 15.6 mm at 1.72 m, Apollo 13 record 1.79 m, Everest 40 µm, Everest-to-trench 89 µm, equatorial bulge 192 µm, Kármán line 0.45 mm, ISS 1.8 mm, Sun 6.24 m at 671 m, observable universe 417 light-years; grape Earth 2 cm (1:637 million) Sun 2.18 m at 235 m, Moon 5.4 mm at 60 cm, Jupiter 21.9 cm, Saturn 18.3 cm with rings 43 cm across; basketball Sun (1:5.8 billion) Earth 2.2 mm at 25.7 m, light 5.1 cm/s, Mars at 39 m, Jupiter at 134 m, Neptune 772 m, Voyager 1 4.4 km, Proxima 6,900 km (New York to Rome ~6,890 km); USA Milky Way (1:2.1×10^14) Neptune's orbit 4.3 cm, Sun 6.6 µm, Earth's orbit 1.4 mm, Voyager 1 12 cm, Proxima 191 m, Andromeda 112,500 km; plate Milky Way 26 cm (1:3.6×10^21) Earth's orbit 82 pm, Neptune's orbit 2.5 nm, Proxima 11 µm, Andromeda 6.5 m; universe-sized Earth (1:6.9×10^19) Milky Way 13.7 m, Andromeda 343 m (about 4 minutes' walk at 5 km/h), Proxima 0.58 mm, 1 light-year 0.14 mm, solar system 0.13 µm; star spacing 29 million Sun diameters, galaxy spacing 25 Milky Way diameters",
]
