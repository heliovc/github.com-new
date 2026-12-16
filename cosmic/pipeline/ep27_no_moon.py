# EP27 — What If Earth Never Had a Moon? (Cosmic Scale)
# Structure NEW: "the twin test" — two Earths run side by side (left = ours, right = the same planet with no Moon ever). Each chapter
# opens on the split card (splitearth) and flips one switch: the night, the tides, the day, the tilt, the sky, the journey. A tally of
# differences grows; the twist ("would we even be here?") comes after chapter 6.
# Keeps EP26's promise (what if Earth never had a Moon). Promises EP28: what if other planets replaced our Moon?
# Palette: moonlight silver / tide teal / dusk violet / clock amber.
# New scenes: splitearth, nightlux, tidepier, dayspin, tiltwander.
# Own calculations (calc27.py): solar tide-raising force / lunar = (M_sun / M_moon) × (d_moon / d_sun)^3 = 0.46; spring tide 1.46, neap 0.54,
#   Sun-only 0.46 (32% of a spring tide); full Moon ~0.1 lux vs clear moonless sky ~0.002 lux -> ~50×; 21.9 h day -> 400 days per year;
#   Moon diameter 27% of Earth's, mass 1.23%.
TITLE = "What If Earth Never Had a Moon? A Day Wouldn't Last 24 Hours"
SCENES = [
 # ---------- HOOK ----------
 {"say": "Erase the Moon. Not destroy it. Erase it from history, as if it never formed. The first thing you'd notice is the night. But the biggest change is hiding on your clock.",
  "vis": {"type": "splitearth", "mode": "hook"}},
 {"say": "So let's run a test. Two Earths, side by side. On the left, ours. On the right, the same planet, same Sun, same orbit, but no Moon, ever. In each chapter we flip one switch and count what changes.",
  "vis": {"type": "splitearth", "n": 0, "label": "THE TWIN TEST", "note": "same Sun · same orbit · one Moon missing"}},
 {"say": "What if Earth never had a Moon?",
  "vis": {"type": "title", "title": "What If Earth\nNever Had a Moon?", "sub": "COSMIC SCALE", "brand": True, "subcol": (190, 205, 235)}},

 # ---------- 1. THE NIGHT ----------
 {"say": "Difference number one. The night. The Moon makes no light of its own. It's a dark grey rock, about as reflective as old asphalt, and still it's by far the brightest thing in our night sky.",
  "vis": {"type": "splitearth", "n": 1, "label": "THE NIGHT", "note": "the brightest thing in the night sky, gone"}},
 {"say": "Under a full Moon, a clear night gets around a tenth of a lux. Enough to walk without a flashlight and see your own shadow. On the moonless Earth, the best you get is starlight and the faint glow of the upper air. About two thousandths of a lux.",
  "vis": {"type": "nightlux", "mode": "full"}},
 {"say": "That's roughly fifty times darker than a full Moon night. Every night of the year.",
  "vis": {"type": "bignumber", "from": 1, "to": 50, "decimals": 0, "suffix": "× darker", "col": (190, 205, 235), "caption": "clear sky with no Moon vs a full Moon night (own estimate from typical lux values)"}},
 {"say": "Here's the strange part. You've already lived on the moonless Earth. Once a month, at new Moon, our sky looks exactly like the right side. The difference is that our darkness ends after a few nights. Theirs never does.",
  "vis": {"type": "nightlux", "mode": "new"}},
 {"say": "And life noticed. On the Great Barrier Reef, corals release their eggs together on a few nights a year, timed by the Moon. Lab experiments found that without moonlight, the corals lose that rhythm. In South Africa, some dung beetles steer by polarized moonlight to roll their dung balls in straight lines.",
  "vis": {"type": "compare", "left": ["WITH A MOON", "coral spawn in sync", "beetles steer by moonlight", "a monthly calendar"], "right": ["NO MOON", "no lunar cue", "starlight only", "no month at all"], "cols": [(200, 215, 240), (150, 120, 255)], "strike": False}},
 {"say": "Even our calendars come from it. The word month comes from the Moon. On the right side, nobody would ever invent one.",
  "vis": {"type": "nightlux", "mode": "full", "calm": True}},
 {"say": "Farmers would lose something too. Around the start of autumn, the full Moon rises soon after sunset several evenings in a row. People called it the harvest Moon, because it gave them extra hours of light to bring in the crops. On the right side, the work stops at dusk.",
  "vis": {"type": "nightlux", "mode": "harvest"}},

 # ---------- 2. THE TIDES ----------
 {"say": "Difference number two. The tides. Most people think the Moon makes the tides. That's mostly true, but the Sun makes tides too.",
  "vis": {"type": "splitearth", "n": 2, "label": "THE TIDES", "note": "the Sun still pulls on the oceans"}},
 {"say": "The Sun is twenty seven million times heavier than the Moon, but almost four hundred times farther away, and tidal pull drops with the cube of distance. Do the math and the Sun's tidal pull comes out at forty six percent of the Moon's.",
  "vis": {"type": "bignumber", "from": 0, "to": 46, "decimals": 0, "suffix": "%", "col": (90, 220, 210), "caption": "the Sun's tidal pull compared to the Moon's (own calculation; NOAA: about half)"}},
 {"say": "So the moonless Earth still has tides. Two a day, just like ours. But they're smaller, and they never change. No big spring tides when the Sun and Moon line up. No weak neap tides in between. The same small swing, every single day.",
  "vis": {"type": "tidepier", "mode": "month"}},
 {"say": "Compared to our spring tides, those Sun-only tides are about a third as high. And the strip of shore that floods and drains every day shrinks with them. That strip is home to crabs, mussels, starfish and seaweed that live half in water, half in air.",
  "vis": {"type": "tidepier", "mode": "shore"}},
 {"say": "Tides also stir the deep ocean. Friction from the tides turns about three point seven terawatts of energy into heat and motion, and close to a terawatt of that mixes the deep sea, helping drive slow currents that carry heat around the planet. With only the Sun's smaller tides, that stirring would shrink to a fraction.",
  "vis": {"type": "bignumber", "from": 0, "to": 3.7, "decimals": 1, "suffix": " TW", "col": (90, 220, 210), "caption": "energy lost by Earth's tides today, mostly from the Moon's (Munk & Wunsch 1998)"}},

 # ---------- 3. THE DAY ----------
 {"say": "Difference number three. The day. And this is the one hiding on your clock. Earth's tides don't sit right under the Moon. Earth spins faster than the Moon orbits, so the bulge of water is dragged slightly ahead.",
  "vis": {"type": "splitearth", "n": 3, "label": "THE DAY", "note": "the Moon is a brake on Earth's spin"}},
 {"say": "The Moon pulls back on that bulge, like a hand on a spinning wheel. Earth slows down, and the Moon gets pushed into a bigger orbit. Today it drifts away by about three point eight centimeters a year. Laser echoes from mirrors left by Apollo astronauts measure it.",
  "vis": {"type": "dayspin", "mode": "brake"}},
 {"say": "The brake is tiny. Tides alone add about two milliseconds to the day every century. But give it hundreds of millions of years.",
  "vis": {"type": "bignumber", "from": 0, "to": 2.3, "decimals": 1, "suffix": " ms", "col": (255, 190, 90), "caption": "added to the day per century by tidal braking (Stephenson et al. 2016)"}},
 {"say": "Six hundred twenty million years ago, layers of tidal mud in South Australia recorded a day of just twenty one point nine hours. About four hundred days in a year. A 2023 study even suggests that for about a billion years, the day stayed stuck near nineteen and a half hours.",
  "vis": {"type": "dayspin", "mode": "history"}},
 {"say": "On the moonless Earth, the Sun's weaker tides would still brake the planet, but far more gently. So its day today would almost certainly be shorter than twenty four hours. How much shorter depends on how fast Earth spun at the start, and nobody knows that number.",
  "vis": {"type": "dayspin", "mode": "twin"}},
 {"say": "A faster spin changes the weather too. Computer models of faster rotating planets show more bands of wind, packed narrower. Think of Jupiter's stripes. Storms would form and move differently, with stronger winds.",
  "vis": {"type": "compare", "left": ["OUR EARTH", "24-hour day", "3 wind belts per hemisphere", "Moon brakes the spin"], "right": ["NO MOON", "shorter day", "more, narrower belts", "only the Sun brakes it"], "cols": [(255, 190, 90), (150, 120, 255)], "strike": False}},

 # ---------- 4. THE TILT ----------
 {"say": "Difference number four. The tilt. Earth's axis leans about twenty three and a half degrees. That's why we have seasons. And the Moon helps hold that lean steady.",
  "vis": {"type": "splitearth", "n": 4, "label": "THE TILT", "note": "the lean that makes the seasons"}},
 {"say": "Our tilt wobbles, but only a little. Between about twenty two and twenty four and a half degrees, back and forth every forty one thousand years. Even that small rocking helps pace the ice ages.",
  "vis": {"type": "tiltwander", "mode": "ours"}},
 {"say": "Now look at Mars. It has no big Moon, just two tiny ones. In only the last ten million years, its tilt has swung between about fifteen and forty five degrees. When it leans far over, ice from its poles moves toward its middle.",
  "vis": {"type": "tiltwander", "mode": "mars"}},
 {"say": "In 1993, a team led by Jacques Laskar calculated that a moonless Earth could wander chaotically, anywhere from almost zero to eighty five degrees. Seasons that come and go over millions of years. Poles that sometimes face the Sun.",
  "vis": {"type": "tiltwander", "mode": "moonless"}},
 {"say": "Picture the extreme. Tip Earth over until its axis points almost at the Sun. Then half the planet gets months of sunlight without a single sunset, while the other half sits in months of darkness. Half a year later, they swap. Even the tropics would get a polar winter.",
  "vis": {"type": "compare", "left": ["TILT 23°", "mild seasons", "polar night only near the poles", "tropics stay warm"], "right": ["TILT 85°", "extreme seasons", "long nights almost everywhere", "tropics get winter"], "cols": [(90, 220, 210), (255, 120, 110)], "strike": False}},
 {"say": "But in 2011, a team led by Jack Lissauer ran longer simulations and found the wandering is much slower than feared. Over hundreds of millions of years, the tilt would usually stay within a band of tens of degrees. So the moonless Earth is less stable, but not hopeless.",
  "vis": {"type": "tiltwander", "mode": "debate"}},

 # ---------- 5. THE SKY ----------
 {"say": "Difference number five. The sky. The Moon is about four hundred times smaller than the Sun, and about four hundred times closer. So from Earth, they look almost exactly the same size. That's why we get total solar eclipses.",
  "vis": {"type": "splitearth", "n": 5, "label": "THE SKY", "note": "no eclipses of any kind"}},
 {"say": "On the moonless Earth, there would never be one. No total eclipses, no partial ones, no blood red Moon. And eclipses taught us real science.",
  "vis": {"type": "nightlux", "mode": "eclipse"}},
 {"say": "During the eclipse of 1868, astronomers spotted a bright yellow line in the light of the Sun's edge. It belonged to an element nobody had found on Earth. It was named after the Sun: helium. And in 1919, an eclipse let Arthur Eddington test Einstein's theory of gravity.",
  "vis": {"type": "bullets", "title": "What eclipses gave us", "items": ["1868 · helium, found in sunlight", "1919 · light bent by the Sun", "the Sun's corona, seen by eye", "timing records going back millennia"], "col": (255, 200, 90), "highlight": 0}},

 # ---------- 6. THE JOURNEY ----------
 {"say": "Difference number six. The journey. The Moon was our first step off the planet. Twelve people have walked on it. They brought back three hundred eighty two kilograms of rock and dust.",
  "vis": {"type": "splitearth", "n": 6, "label": "THE JOURNEY", "note": "no first stepping stone"}},
 {"say": "Those rocks dated the giant impact that probably made the Moon, about four and a half billion years ago. Without a Moon, there would be no nearby world to practise on. The first trip beyond Earth orbit would have to go all the way to Mars or Venus.",
  "vis": {"type": "bignumber", "from": 0, "to": 382, "decimals": 0, "suffix": " kg", "col": (200, 215, 240), "caption": "of Moon rock and dust brought back by Apollo, 1969 to 1972 (NASA)"}},

 # ---------- THE TWIST ----------
 {"say": "Now the twist. For the Moon to never exist, the collision that probably made it would also have to never happen. A body about the size of Mars hit the young Earth, and the debris formed the Moon.",
  "vis": {"type": "theia", "caption": "giant-impact hypothesis · illustration"}},
 {"say": "That impact melted Earth, mixed its insides, and may have changed its spin and tilt from day one. So a moonless Earth isn't just our planet minus a rock in the sky. It's a different planet with a different history. Whether life would still appear there is an open question.",
  "vis": {"type": "splitearth", "mode": "twist", "n": 6, "label": "THE TWIST", "note": "a different collision, a different planet"}},

 # ---------- RECAP ----------
 {"say": "So here's the tally. Nights fifty times darker. Tides a third as high, and always the same. A day shorter than twenty four hours. A tilt that wanders. No eclipses, ever. And no first step into space.",
  "vis": {"type": "bullets", "title": "The twin test: 6 differences", "items": ["nights ~50× darker", "tides ~⅓ as high, never changing", "a shorter day", "a wandering tilt", "no eclipses · no Moon landing"], "col": (190, 205, 235), "highlight": 2}},
 {"say": "We tend to think of the Moon as decoration. It isn't. It sets the length of your day, the height of the sea, and the steadiness of the seasons.",
  "vis": {"type": "splitearth", "mode": "outro", "n": 6, "label": "6 OF 6", "note": "every switch flipped"}},

 # ---------- NEXT ----------
 {"say": "Next time: what if other planets took the Moon's place in our sky? Subscribe to Cosmic Scale so you don't miss it. And tell me in the comments: which difference would you miss the most?",
  "vis": {"type": "title", "title": "Next: what if planets\nreplaced our Moon?", "sub": "COSMIC SCALE", "subcol": (190, 205, 235)}},
]

SOURCES = ["NASA Moon fact sheet: diameter 3,474.8 km (27% of Earth's), mass 7.342 × 10^22 kg (1.2% of Earth's), mean distance 384,400 km; the Moon's surface reflects about as much light as worn asphalt (albedo about 0.12)",
           "Typical illuminance values: full Moon on a clear night about 0.05 to 0.3 lux; clear moonless sky with airglow about 0.002 lux (reference tables; Kyba, Mohar & Posch 2017, (How bright is moonlight?), discuss the spread of published values); own estimate: about 50 times darker",
           "Kaniewska et al. (2015, eLife): moonlight is an important cue for the synchronised mass spawning of Acropora corals; Babcock et al. (1986): Great Barrier Reef mass spawning after full Moon in late spring",
           "Dacke et al. (2003, Nature): dung beetles orient to the pattern of polarized moonlight",
           "NOAA Ocean Service: the Sun's tide-generating force is about half the Moon's; own calculation (M_sun / M_moon) × (d_moon / d_sun)³ = 0.46; spring tides 1.46, neap tides 0.54, Sun-only tides 0.46 of the Moon's tide (about a third of a spring tide)",
           "NASA Goddard: lunar laser ranging to retroreflectors left by Apollo shows the Moon receding about 3.8 cm per year",
           "Stephenson, Morrison & Hohenkerk (2016, Proc. Royal Society A): tidal braking alone lengthens the day by about 2.3 ms per century (observed about 1.8 ms per century)",
           "Williams (2000, Reviews of Geophysics): tidal rhythmites in South Australia, about 620 million years old, give a day of 21.9 ± 0.4 hours and about 400 days per year",
           "Murray and colleagues (2023, Science Advances; University of Toronto): the day may have stayed near 19.5 hours from about 2 to 0.6 billion years ago",
           "Kaspi & Showman (2015, Astrophysical Journal): faster-rotating terrestrial planets develop more, narrower jet streams in climate models",
           "Munk & Wunsch (1998, Deep-Sea Research): tides dissipate about 3.7 TW, about 1 TW of it in the deep ocean, where it helps drive mixing", "Harvest Moon: the full Moon nearest the autumn equinox rises only about 30 minutes later on successive evenings (vs about 50 minutes on average)", "Earth's obliquity varies between about 22.1° and 24.5° with a period of about 41,000 years (NASA; Milankovitch cycles)",
           "Laskar et al. (2004, Icarus): Mars' obliquity varied between about 15° and 45° over the last 10 million years",
           "Laskar, Joutel & Robutel (1993, Nature): without the Moon, Earth's obliquity could vary chaotically from near 0° to about 85°",
           "Lissauer, Barnes & Chambers (2011/2012, Icarus): a moonless Earth's obliquity varies much more slowly and within a narrower range than previously thought",
           "Total solar eclipse of 18 August 1868: Janssen and Lockyer observe the yellow D3 line later attributed to helium; eclipse of 29 May 1919 (Dyson, Eddington & Davidson 1920)",
           "NASA: 12 astronauts walked on the Moon (Apollo 11 to 17, 1969 to 1972) and brought back 382 kg (842 pounds) of lunar samples; giant-impact hypothesis: a Mars-sized body (Theia) about 4.5 billion years ago",
           "Split-screen Earths, night landscapes, tide gauges, clocks and tilt charts are code-drawn illustrations; the moonless tilt path is illustrative, not a simulation"]
