# EP26 — What If the Sun Turned Into a Black Hole? (Cosmic Scale)
# Structure NEW: "the blackout clock" — at T = 0 the Sun is swapped for a black hole of EXACTLY the same mass. A mission clock runs on a
# log time ring (1 second -> 10 million years); each chapter opens on the clock card (blackclock) at one moment: T+0, T+8 min 20 s,
# T+8 hours, T+1 week, T+1 year, T+1 million years. Then "the view" (what the black hole looks like from Earth) and "the catch".
# Keeps EP25's promise (what if the Sun turned into a black hole, same mass). Promises EP27: what if Earth never had a Moon?
# Palette: horizon black / ultraviolet / sodium amber / frost cyan.
# New scenes: blackclock, squeeze26, lightsout, frostmap, einsteinring.
# Own calculations (calc26.py; G = 6.674e-11, c = 2.998e8, Sun 1.989e30 kg, 1 AU = 1.496e11 m):
#   Schwarzschild radius 2.95 km -> 5.9 km wide; the Sun's radius 695,700 km is 235,000 times larger; sunlight takes 499 s = 8 min 19 s;
#   Earth's orbital speed 29.8 km/s (unchanged); last light seen from Mars ~17 min, Jupiter ~78 min, Saturn ~2.5 h, Neptune ~8.2 h
#   (front reaches the planet + reflected light back to Earth, closest configuration); the Moon goes dark 1.3 s after Earth's daylight;
#   Einstein ring for a far star behind it, lens at 1 AU: radius 41" (ring 82" across); the horizon itself spans 0.008";
#   the Sun's limb bends light 1.75" (Eddington 1919); Hawking temperature 6.2e-8 K, evaporation ~2e67 years;
#   geothermal heat 47 TW -> 0.092 W/m² -> equilibrium 36 K = −237 °C; last solar wind (400 km/s) reaches 94 AU in ~1.1 years, 121 AU ~1.4;
#   tidal stretch across 2 m: at 1,000 km from the centre 54 g; at the horizon 2 billion g.
TITLE = "What If the Sun Turned Into a Black Hole? Earth Wouldn't Move an Inch"
SCENES = [
 # ---------- HOOK ----------
 {"say": "Right now, the Sun turns into a black hole. Same mass, just five point nine kilometers wide. And for eight minutes, nobody on Earth notices.",
  "vis": {"type": "squeeze26", "mode": "hook"}},
 {"say": "Today we start a stopwatch at the moment of the switch, and we watch what happens to Earth, minute by minute, then year by year. The answer is not what most people expect. Earth doesn't get sucked in. Something much quieter happens.",
  "vis": {"type": "blackclock", "mode": "intro", "t": 0}},
 {"say": "What if the Sun turned into a black hole?",
  "vis": {"type": "title", "title": "What If the Sun Turned\nInto a Black Hole?", "sub": "COSMIC SCALE", "brand": True, "subcol": (176, 120, 255)}},

 # ---------- T + 0 ----------
 {"say": "Zero seconds. The switch. To become a black hole, the Sun has to fit inside a sphere just under three kilometers in radius. Its real radius is almost seven hundred thousand kilometers. So we squeeze it two hundred thirty five thousand times.",
  "vis": {"type": "blackclock", "t": 0, "label": "THE SWITCH", "note": "same mass · 5.9 km wide"}},
 {"say": "Watch the width. One point four million kilometers, then the width of Jupiter, the width of Earth, the width of a city. It stops at five point nine kilometers. A space you could walk across in about an hour and a quarter.",
  "vis": {"type": "squeeze26", "mode": "shrink"}},
 {"say": "Here's the first surprise. Nothing about its pull changes. Gravity depends on mass and distance, and we kept both. Earth is still a hundred fifty million kilometers away, still pulled by the same two times ten to the thirty kilograms.",
  "vis": {"type": "squeeze26", "mode": "orbit"}},
 {"say": "NASA puts it simply. If the Sun were replaced by a black hole of the same mass, Earth's orbit would not change. We'd keep circling at almost thirty kilometers per second. A year would still be three hundred sixty five days.",
  "vis": {"type": "compare", "left": ["THE SUN", "1,392,700 km wide", "pull on Earth: 100%", "year: 365.25 days"], "right": ["BLACK HOLE SUN", "5.9 km wide", "pull on Earth: 100%", "year: 365.25 days"], "cols": [(255, 190, 80), (176, 120, 255)], "strike": False}},
 {"say": "The other planets don't notice either. Mercury still races around the black hole every eighty eight days. Jupiter still takes twelve years. Neptune, a hundred sixty five. The whole solar system keeps ticking as if nothing happened, because, for gravity, nothing did.",
  "vis": {"type": "bullets", "title": "Orbits after the switch: unchanged", "items": ["Mercury · 88 days", "Earth · 365 days", "Jupiter · 11.9 years", "Neptune · 165 years"], "col": (176, 120, 255), "highlight": 1}},
 {"say": "A black hole isn't a vacuum cleaner. It only swallows things that come very close, or that lose their speed and fall straight in. To fall into this one, Earth would have to stop dead in its orbit.",
  "vis": {"type": "squeeze26", "mode": "orbit", "fall": True}},

 # ---------- T + 8 MIN 20 S ----------
 {"say": "Eight minutes and nineteen seconds. That's how long light takes to cross from the Sun to us. The last sunlight the Sun ever made is still on its way. For eight minutes, the sky looks perfectly normal.",
  "vis": {"type": "blackclock", "t": 499, "label": "LIGHTS OUT", "note": "the last sunlight arrives"}},
 {"say": "And what about gravity? Changes in gravity also travel at the speed of light. In twenty seventeen, gravitational waves from two colliding neutron stars arrived together with the light, after a hundred thirty million years. They matched to within one part in a thousand trillion.",
  "vis": {"type": "bignumber", "from": 0, "to": 1.7, "decimals": 1, "suffix": " seconds", "col": (176, 120, 255), "caption": "gap between gravity and light after 130 million years (GW170817)"}},
 {"say": "But since the mass didn't change, there's no gravity news to deliver. At eight minutes and nineteen seconds, the last light arrives, and the day side of Earth goes dark. One point three seconds later, so does the Moon.",
  "vis": {"type": "lightsout", "mode": "inner"}},

 # ---------- T + 8 HOURS ----------
 {"say": "Then the planets go out, one by one. They shine with reflected sunlight, and that light needs time to come back to us. Mars fades after about seventeen minutes. Jupiter, after about an hour and twenty minutes. Saturn, after two and a half hours.",
  "vis": {"type": "blackclock", "t": 29520, "label": "PLANETS FADE", "note": "reflected light needs time to come back"}},
 {"say": "Neptune is the last. The darkness takes four hours to reach it, and its final glow takes four more hours to reach us. Eight hours after the switch, every planet in our sky is gone. Only the stars remain.",
  "vis": {"type": "lightsout", "mode": "outer"}},

 # ---------- T + 1 WEEK ----------
 {"say": "One week. Now we feel it. Without sunlight, Earth loses heat to space every second, day and night. Within days, most of the planet drops below freezing.",
  "vis": {"type": "blackclock", "t": 604800, "label": "THE BIG CHILL", "note": "Earth keeps radiating heat, nothing comes in"}},
 {"say": "And the nights are the darkest anyone has ever seen. No moonlight, no planets, no zodiacal glow. Only starlight, and our own lights, for as long as the power lasts. The average temperature of the planet slides from fifteen degrees toward the bottom of the thermometer.",
  "vis": {"type": "bignumber", "from": 15, "to": -18, "decimals": 0, "suffix": " °C", "col": (140, 220, 255), "caption": "average surface temperature, one week after the switch (estimate)"}},
 {"say": "Caltech planetary scientist David Stevenson has estimated that within a week, the average surface temperature would fall below minus eighteen degrees Celsius. Plants stop making food the moment the light goes out. Small plants die within weeks. Big trees, with stored sugar, could hang on for years.",
  "vis": {"type": "frostmap", "upto": 1}},

 # ---------- T + 1 YEAR ----------
 {"say": "One year. The same estimate puts the average surface near minus seventy three degrees. Colder than almost anywhere on Earth today. The oceans freeze from the top down.",
  "vis": {"type": "blackclock", "t": 3.156e7, "label": "FROZEN SEAS", "note": "surface near −73 °C (estimate)"}},
 {"say": "But here's a strange gift. Ice floats, and ice insulates. A crust of ice on the ocean acts like a lid, and the water beneath it stays liquid for a very long time. Down at the sea floor, hot springs called hydrothermal vents keep running on Earth's own heat. Life there never needed the Sun's light in the first place.",
  "vis": {"type": "frostmap", "upto": 2}},
 {"say": "Something else ends around the same time. The Sun's wind, the stream of particles that blows a bubble around our solar system, stops. Its last gusts drift outward at about four hundred kilometers per second, and after about a year and a half they pass the edge of the bubble. Slowly, it deflates.",
  "vis": {"type": "bignumber", "from": 0, "to": 1.4, "decimals": 1, "suffix": " years", "col": (120, 210, 255), "caption": "for the last solar wind to reach the edge of the Sun's bubble (own estimate)"}},

 # ---------- T + 1 MILLION YEARS ----------
 {"say": "One million years. Earth's only heat now comes from inside, from its hot core and its radioactive rock. That heat leaks out at about forty seven terawatts. Spread over the whole planet, it's less than a tenth of a watt per square meter.",
  "vis": {"type": "blackclock", "t": 3.156e13, "label": "DEEP FREEZE", "note": "only Earth's inner heat is left"}},
 {"say": "A planet that warm can only glow at a temperature of about thirty six kelvin. That's minus two hundred thirty seven degrees Celsius. Stevenson's estimate lands in the same place. The air itself freezes and falls as snow. Nitrogen and oxygen pile up on the ground in layers of ice.",
  "vis": {"type": "frostmap", "upto": 3}},

 # ---------- THE VIEW ----------
 {"say": "So what would we see in the sky? Where the Sun used to be, almost nothing. A ball five point nine kilometers wide, seen from a hundred fifty million kilometers, covers less than a hundredth of an arcsecond. No telescope on Earth could see it directly.",
  "vis": {"type": "einsteinring", "mode": "empty"}},
 {"say": "But it would bend the light of every star behind it. Our real Sun already bends starlight a tiny bit. That's how Arthur Eddington tested Einstein's theory, during the eclipse of nineteen nineteen.",
  "vis": {"type": "einsteinring", "mode": "drift"}},
 {"say": "Astronomers use this exact effect today. When a dark object drifts in front of a distant star, the star briefly brightens. It's called microlensing. In twenty twenty two, it revealed the first black hole found drifting alone through our galaxy, with no companion star at all.",
  "vis": {"type": "einsteinring", "mode": "drift"}},
 {"say": "Squeezed into a black hole, the bending gets much stronger near it. Whenever a star lined up exactly behind it, the star would stretch into a perfect ring, about eighty arcseconds across. Roughly twice the size Jupiter looks in our sky. A glowing circle around nothing.",
  "vis": {"type": "einsteinring", "mode": "ring"}},
 {"say": "And the black hole itself? Stephen Hawking showed that black holes should glow very faintly. A black hole with the Sun's mass would have a temperature of about sixty billionths of a kelvin. Far colder than the two point seven kelvin glow left over from the Big Bang.",
  "vis": {"type": "compare", "left": ["BIG BANG GLOW", "2.725 K", "fills all of space", "warmer"], "right": ["BLACK HOLE SUN", "0.00000006 K", "Hawking glow", "colder"], "cols": [(255, 200, 75), (176, 120, 255)], "strike": False}},
 {"say": "So instead of fading away, it would soak up more energy than it gives off. Even in an empty universe, it would take around ten to the sixty seven years to evaporate. It would be the coldest, quietest object in the solar system.",
  "vis": {"type": "bignumber", "from": 0, "to": 67, "decimals": 0, "suffix": " zeros", "col": (176, 120, 255), "caption": "years to evaporate: a 1 followed by 67 zeros (own calculation)"}},

 # ---------- THE CATCH ----------
 {"say": "Could you visit? Fly to where the Sun's surface used to be, and you'd feel exactly the same pull as there today. Twenty eight times Earth's gravity. Keep going, and at a thousand kilometers from the center, the stretch between your head and your feet would already reach fifty four g.",
  "vis": {"type": "squeeze26", "mode": "approach"}},
 {"say": "Now the catch. The Sun can never do this. It's far too light. Stars normally need to be about twenty times heavier than the Sun to collapse into a black hole when they die.",
  "vis": {"type": "blackclock", "mode": "catch", "t": 0, "label": "THE CATCH", "note": "the Sun is far too light"}},
 {"say": "In about five billion years, our Sun will swell into a red giant, then shrink into a white dwarf. A glowing ember about the size of Earth, still pulling with most of its mass. Still not a black hole.",
  "vis": {"type": "squeeze26", "mode": "dwarf"}},

 # ---------- RECAP ----------
 {"say": "So here's the stopwatch. At zero seconds, the Sun becomes a five kilometer black hole and Earth doesn't move an inch. At eight minutes, the lights go out. At eight hours, the planets vanish. After a week, below freezing. After a year, frozen seas with liquid water beneath. After a million years, snow made of air.",
  "vis": {"type": "bullets", "title": "The blackout clock", "items": ["0 s · same orbit · 8 min · lights out", "8 hours · every planet fades", "1 week · below freezing", "1 year · frozen seas", "1 million years · air turns to snow"], "col": (176, 120, 255), "highlight": 0}},
 {"say": "The scariest thing about a black hole Sun isn't the black hole. It's the missing light. Gravity kept us in place. Sunlight is what kept us alive.",
  "vis": {"type": "lightsout", "mode": "inner", "reverse": True}},

 # ---------- NEXT ----------
 {"say": "Next time: what if Earth never had a Moon at all? Subscribe to Cosmic Scale so you don't miss it. And tell me in the comments: what would you do in the eight minutes before the lights go out?",
  "vis": {"type": "title", "title": "Next: what if Earth\nnever had a Moon?", "sub": "COSMIC SCALE", "subcol": (176, 120, 255)}},
]

SOURCES = ["NASA: if the Sun were replaced by a black hole of the same mass, Earth's orbit would not change; typical stellar black holes are 3 to 10 or more times the Sun's mass",
           "NASA Sun fact sheet: mass 1.989 × 10^30 kg, volumetric mean radius 695,700 km; Earth's mean distance 149.6 million km",
           "Own calculations (Python): Schwarzschild radius 2 G M / c² = 2.95 km, 5.9 km wide; 695,700 / 2.95 = about 235,000 times smaller; sunlight travel time 499 s = 8 min 19 s; Earth's orbital speed 29.8 km/s; the Moon goes dark 1.28 s after Earth's day side",
           "Own calculations: last reflected light from each planet reaches Earth after (its distance from the Sun + its closest distance to Earth) / c: Mars about 17 minutes, Jupiter about 78 minutes, Saturn about 2.5 hours, Neptune about 8.2 hours",
           "LIGO/Virgo/Fermi/INTEGRAL (2017), GW170817 and GRB 170817A: gamma rays arrived 1.7 s after the gravitational waves from about 130 million light-years; the speeds of gravity and light agree to about one part in 10^15",
           "Popular Science (2013), citing Caltech planetary scientist David Stevenson: within a week the average surface temperature would drop below 0 °F (−18 °C), within a year to about −100 °F (−73 °C), and eventually settle near −400 °F (about −240 °C); oceans freeze from the top and the ice insulates the water below",
           "Earth's internal heat flow about 47 terawatts (Davies & Davies 2010); own calculation: 0.092 W/m² radiated as a black body gives about 36 K = −237 °C; nitrogen freezes at 63 K and oxygen at 54 K",
           "Solar wind about 400 km/s; termination shock about 94 AU, heliopause about 121 AU (NASA Voyager); own calculation: 1.1 and 1.4 years",
           "Einstein ring for a lens of one solar mass at 1 AU and a far source: radius = square root of (2 × Schwarzschild radius / 1 AU) = 41 arcseconds, 82 arcseconds across; the horizon itself spans 0.008 arcseconds; light grazing the Sun is bent 1.75 arcseconds (Dyson, Eddington & Davidson 1920, eclipse of 29 May 1919); Jupiter appears about 30 to 50 arcseconds wide",
           "Sahu et al. (2022, Hubble) and Lam et al. (2022): OGLE-2011-BLG-0462, the first isolated stellar black hole found by gravitational microlensing", "Hawking (1974): black hole temperature ħ c³ / (8 π G M k) = 6.2 × 10^-8 K for one solar mass; evaporation time about 2 × 10^67 years (own calculation); cosmic microwave background 2.725 K (NASA COBE/FIRAS)",
           "Own calculations: a straight fall from 1 AU into one solar mass takes about 65 days; gravity at the Sun's former surface 28 times Earth's; tidal stretch across 2 m at 1,000 km from the centre about 54 g",
           "NASA: the Sun will become a red giant in about 5 billion years and then a white dwarf; stars of roughly 20 or more solar masses can leave black holes",
           "Clock, orbits, lensing and temperature drawings are code-drawn illustrations from the numbers above; the lensed star field is simulated with the point-lens equation"]
