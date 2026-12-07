# EP23 — The Closest Planet to Earth Isn't Venus. It's Mercury
# Structure NEW: "three rulers" — one question (which planet is closest to Earth?) judged by three different rulers, each a chapter that
# opens on a tape-measure card with a podium (rulecard): 1) closest it ever gets, 2) average distance, 3) share of time spent closest.
# Between rulers: a live top-down orbit view (liveorbit), the solar system on a town map at 1 AU = 1 km (townmap), a 6-year distance
# chart (distplot) and the averaging argument drawn as spokes (ringavg). Twists: on average the Sun beats every planet; Mercury is also,
# on average, the closest planet to Neptune. Keeps EP22's promise (which planet is really closest; the answer isn't Venus).
# Palette: measuring-tape yellow / Venus cream / Mercury grey / Mars red on a warm dark.
# New scenes: rulecard, liveorbit, distplot, townmap, ringavg.
# Own calculations (Python, calc23.py): JPL mean orbital elements (J2000), positions every day for 10,000 years:
#   average distance from Earth: Mercury 1.039 AU = 155M km; Venus 1.136 AU = 170M km; Mars 1.701 AU = 254M km; the Sun 1.000 AU = 149.6M km
#   (circular coplanar check: 1.038 / 1.136 / 1.693 AU).
#   closest planet to Earth, share of days: Mercury 46.8%, Venus 36.8%, Mars 16.4%. Venus is farther than the Sun 61.8% of the time.
#   average distance from Neptune: Mercury 30.0709 AU, Venus 30.0742 (0.0033 AU = ~0.5 million km more), Earth 30.0782, Mars 30.0889.
#   synodic periods: Mercury 116 days, Venus 584, Mars 780. Venus at 38.2M km = 2.1 light-minutes = 99 Earth-Moon distances.
#   Town map, 1 AU = 1 km: Sun 9.3 m; Earth 8.5 cm; Venus 8.1 cm; Mars 4.5 cm; Mercury 3.3 cm; Venus 255 m (closest) to 1,745 m (farthest);
#   Mercury 517 m to 1,483 m; Neptune's orbit 30 km.
TITLE = "The Closest Planet to Earth Isn't Venus. It's Mercury"
TY, VE, ME, MA, SU = [255, 205, 60], [240, 205, 120], [190, 180, 168], [235, 110, 80], [255, 190, 70]

SCENES = [
 # ---------- HOOK ----------
 {"say": "Which planet is closest to Earth? Venus, right? On average, it's Mercury.",
  "vis": {"type": "liveorbit", "mode": "hook", "big": "NOT VENUS.", "sub": "the closest planet, on average, is Mercury", "show": ["Mercury", "Venus"], "speed": 40, "d0": 300, "col": VE}},
 {"say": "That's not a trick question, and it's not a rounding error. Over thousands of years of orbits, Mercury sits closer to us than Venus does. And there's something that beats both of them on average. It's not a planet at all.",
  "vis": {"type": "distplot", "names": ["Mercury", "Venus"], "years": 4, "title": "Mercury and Venus: distance from Earth", "draw": 0.7}},
 {"say": "The trouble is the word closest. It hides three different questions. So today we bring three rulers, and we let each one pick a winner.",
  "vis": {"type": "title", "title": "Which Planet Is\nReally Closest?", "sub": "COSMIC SCALE", "brand": True, "subcol": TY}},

 # ---------- RULER 1: CLOSEST EVER ----------
 {"say": "Ruler number one. The closest a planet ever gets. This is the ruler the textbooks use, and it gives a clear answer.",
  "vis": {"type": "rulecard", "n": 1, "title": "Closest\nit ever gets", "sub": "minimum distance from Earth", "col": TY,
          "rows": [["Venus", "38.2M km", 38.2], ["Mars", "54.6M km", 54.6], ["Mercury", "77.3M km", 77.3]], "win": 0, "note": "NASA planetary fact sheets"}},
 {"say": "Venus wins easily. At its nearest, it comes within thirty eight point two million kilometers. That's about a hundred times farther than the Moon, but no other planet ever comes that close. Its light takes just over two minutes to reach us.",
  "vis": {"type": "bignumber", "from": 0, "to": 38.2, "decimals": 1, "suffix": "M km", "col": VE, "caption": "Venus at its closest: about 100 times the distance to the Moon"}},
 {"say": "Second place goes to Mars, which can come within about fifty five million kilometers. In August two thousand three, it came closer than at any time in nearly sixty thousand years. Mercury is a distant third. It never gets nearer than about seventy seven million kilometers.",
  "vis": {"type": "compare", "left": ["MARS, 2003", "55.76 million km", "closest in ~60,000 years", "next closer pass: 2287"], "right": ["MERCURY", "never nearer than", "77.3 million km", "a distant third"], "cols": [MA, ME], "strike": False}},
 {"say": "Why Venus? Because its orbit is the nearest track to ours. Venus circles the Sun at about seventy two percent of Earth's distance, so when both planets line up on the same side, the gap between the two tracks is only about forty million kilometers. Mars's track is farther out, and Mercury's is far inside.",
  "vis": {"type": "liveorbit", "show": ["Mercury", "Venus", "Mars"], "speed": 6, "d0": -40, "caption": "Venus's orbit is the nearest track to ours"}},
 {"say": "So by ruler one, Venus is the champion. But watch what happens after a close pass. Venus and Earth race around the Sun at different speeds, and Venus pulls ahead.",
  "vis": {"type": "liveorbit", "show": ["Venus"], "speed": 90, "d0": 0, "caption": "after the close pass, Venus swings away"}},
 {"say": "About nine and a half months later, it's on the far side of the Sun. Now it's two hundred sixty one million kilometers away. That's not only farther than Mercury ever gets. It's farther than the Sun itself, by a wide margin.",
  "vis": {"type": "liveorbit", "show": ["Venus", "Sun"], "speed": 30, "d0": 250, "caption": "Venus behind the Sun: up to 261 million km"}},

 # ---------- THE MAP ----------
 {"say": "To feel these distances, let's shrink the solar system onto a town map. One astronomical unit, the distance from Earth to the Sun, becomes one kilometer.",
  "vis": {"type": "townmap", "planet": "Venus", "speed": 4, "d0": 0, "half": 1650,
          "facts": ["the Sun: a ball 9.3 m wide", "Earth: 8.5 cm, about an orange", "Venus: 8.1 cm", "Mars: 4.5 cm, a golf ball", "Mercury: 3.3 cm, a walnut"]}},
 {"say": "On this map, the Sun is a glowing ball about nine meters wide, in the middle of town. Earth is the size of an orange, one kilometer away. Venus, almost the same size, circles at seven hundred twenty three meters.",
  "vis": {"type": "townmap", "planet": "Venus", "speed": 6, "d0": 10, "half": 1650,
          "facts": ["Mercury's track: 387 m", "Venus's track: 723 m", "Earth's track: 1 km", "Mars's track: 1.52 km"]}},
 {"say": "When Venus passes us, the walk from our orange to Venus is less than three hundred meters. Three or four minutes on foot. But keep walking with the orbits, and Venus slips around to the far side of the Sun. Now the walk is about one point seven kilometers. More than twenty minutes.",
  "vis": {"type": "townmap", "planet": "Venus", "speed": 70, "d0": 0, "half": 1650,
          "facts": ["Venus at its closest: ~255 m", "Venus at its farthest: ~1.7 km", "walking at 5 km/h"]}},
 {"say": "Mercury's track is small, only three hundred eighty seven meters from the Sun. So it never comes very close to us. But it also never wanders very far. On this map, it always stays between about half a kilometer and one and a half kilometers from Earth.",
  "vis": {"type": "townmap", "planet": "Mercury", "speed": 25, "d0": 0, "half": 1650,
          "facts": ["Mercury, nearest: ~520 m", "Mercury, farthest: ~1.5 km", "small track, small swings"]}},
 {"say": "And just to finish the map: Jupiter would circle five kilometers out, Saturn almost ten, and Neptune thirty kilometers from the middle of town. A good day's hike, for a world that would be the size of a beach ball.",
  "vis": {"type": "townmap", "mode": "far", "z0": 1700, "z1": 33000,
          "facts": ["Jupiter's track: 5.2 km", "Saturn's track: 9.5 km", "Uranus's track: 19.2 km", "Neptune's track: 30.1 km", "Neptune itself: 33 cm"]}},

 # ---------- RULER 2: AVERAGE ----------
 {"say": "Ruler number two. The average distance. Not the best day, not the worst day, but every day added up and divided.",
  "vis": {"type": "rulecard", "n": 2, "title": "Average\ndistance", "sub": "every day for 10,000 years", "col": TY,
          "rows": [["Mercury", "155M km", 155], ["Venus", "170M km", 170], ["Mars", "254M km", 254]], "win": 0, "note": "our simulation, JPL orbital elements"}},
 {"say": "In twenty nineteen, three researchers wrote a short article in the magazine Physics Today with a surprising claim. They tracked the planets for ten thousand years, and on average, Mercury came out closest. We checked it ourselves, with the orbits NASA's Jet Propulsion Laboratory publishes, one position every day for ten thousand years.",
  "vis": {"type": "distplot", "names": ["Mercury", "Venus", "Mars"], "years": 6, "title": "Distance from Earth over 6 years", "draw": 0.75}},
 {"say": "Here's the result. Mars averages two hundred fifty four million kilometers. Venus, one hundred seventy million. And Mercury, one hundred fifty five million. Mercury wins ruler two by fifteen million kilometers.",
  "vis": {"type": "distplot", "mode": "avg", "names": ["Mercury", "Venus", "Mars"], "years": 6, "draw": 0.3, "title": "The averages, 10,000 years of orbits",
          "avgs": [["Mercury 155", 1.039], ["Venus 170", 1.136], ["Mars 254", 1.701]]}},
 {"say": "Look at the shapes of those curves. Venus swings hard: very close, then very far, and it spends a long time on the far side. Mercury barely swings at all. It never comes close, but it never runs away either. The steady one beats the swinging one.",
  "vis": {"type": "compare", "left": ["VENUS", "38 to 261 million km", "big swings", "long stays far away"], "right": ["MERCURY", "77 to 222 million km", "small swings", "never runs far"], "cols": [VE, ME], "strike": False}},
 {"say": "You can see why with a simple drawing. Take every position of Venus on its orbit, and draw a line from Earth to each one. The lines on the near side are short. The lines on the far side are long. Average them all, and you get more than the distance to the Sun.",
  "vis": {"type": "ringavg", "planet": "Venus", "r": 0.723, "caption": "the far side wins: the average is longer than the Sun's distance"}},
 {"say": "Now do the same with Mercury. Its orbit is a small loop hugging the Sun. Its near side and far side are both close to the Sun's distance, so its average lands just above it. The smaller the loop, the closer the average gets to the Sun itself.",
  "vis": {"type": "ringavg", "planet": "Mercury", "r": 0.387, "caption": "a smaller loop hugs the Sun, so its average does too"}},

 # ---------- RULER 3: TIME ----------
 {"say": "Ruler number three. Pick a random moment. Which planet is closest to us right then? Count the days each one holds the title.",
  "vis": {"type": "rulecard", "n": 3, "title": "Time spent\nclosest", "sub": "share of days as Earth's nearest planet", "col": TY,
          "rows": [["Mercury", "47%", 47], ["Venus", "37%", 37], ["Mars", "16%", 16]], "win": 0, "note": "our simulation, 10,000 years"}},
 {"say": "Here's a few years of that contest. The colored strip under the chart shows who is closest each day. Venus grabs long spells when it's on our side of the Sun. But it gives the title away for months at a time, and Mercury keeps sneaking back in.",
  "vis": {"type": "distplot", "mode": "closest", "names": ["Mercury", "Venus", "Mars"], "years": 6, "draw": 0.3, "title": "Who is closest, day by day",
          "shares": ["47%", "37%", "16%"]}},
 {"say": "Why does Mercury keep coming back? Because it's fast. It laps the Sun every eighty eight days, and it catches up with Earth every hundred and sixteen. Venus needs five hundred eighty four days for the same cycle. So when Venus is stuck on the far side of the Sun for months, Mercury keeps swinging past, again and again.",
  "vis": {"type": "liveorbit", "show": ["Mercury", "Venus", "Mars"], "speed": 55, "d0": 200, "caption": "Mercury catches up with Earth every 116 days. Venus: every 584"}},
 {"say": "Over ten thousand years, Mercury is Earth's closest planet on about forty seven percent of all days. Venus, about thirty seven percent. And Mars, the planet we send robots to, takes the title about sixteen percent of the time.",
  "vis": {"type": "bullets", "title": "Earth's nearest planet, share of days", "items": ["Mercury · about 47%", "Venus · about 37%", "Mars · about 16%"], "col": ME, "highlight": 0}},
 {"say": "So the score is two rulers to one. Venus has the record for the closest pass. Mercury wins the average, and the most time. The honest answer to which planet is closest is: it depends what you mean. But if you mean usually, it's Mercury.",
  "vis": {"type": "compare", "left": ["VENUS WINS", "the closest pass", "38.2 million km", ""], "right": ["MERCURY WINS", "the average distance", "the most days closest", "2 rulers out of 3"], "cols": [VE, ME], "strike": False}},

 # ---------- TWIST 1: THE SUN ----------
 {"say": "And Mars? It loses on every ruler except one thing: it's the only one of the three we could ever stand on. Its orbit is outside ours, so when it's on the far side of the Sun, it's four hundred million kilometers away. That's why missions to Mars launch only every twenty six months, when the planets line up.",
  "vis": {"type": "liveorbit", "show": ["Mars"], "speed": 70, "d0": 0, "caption": "Mars: 55 to 401 million km from Earth"}},
 {"say": "Now the first twist. Remember the thing that beats every planet on average? Put the Sun on the same chart. It doesn't swing at all. It's always about one hundred fifty million kilometers away.",
  "vis": {"type": "distplot", "mode": "avg", "sun": True, "names": ["Mercury", "Venus", "Mars"], "years": 6, "draw": 0.25, "title": "Add the Sun",
          "avgs": [["Mercury 155", 1.039], ["Venus 170", 1.136], ["Mars 254", 1.701]]}},
 {"say": "And that's lower than every planet's average. Venus, the famous neighbor, is farther away than the Sun about sixty two percent of the time. This isn't a fluke of our numbers. For any planet on a loop around the Sun, the average distance to us can never be less than the distance to the Sun. Our drawing of the spokes is the proof.",
  "vis": {"type": "liveorbit", "show": ["Venus", "Mercury", "Sun"], "speed": 45, "d0": 120, "caption": "on average, the Sun is closer than any planet"}},

 {"say": "So Venus keeps one title, and it's a fair one. It's Earth's twin in size, about ninety five percent of our diameter, and it makes the closest passes of any planet. But a neighbor who spends most of the year on the other side of the Sun isn't really next door. On most days, it's farther away than the Sun.",
  "vis": {"type": "compare", "left": ["VENUS KEEPS", "Earth's twin in size", "95% of our diameter", "the closest passes"], "right": ["VENUS LOSES", "most of its time", "behind the Sun", "farther than the Sun: 62%"], "cols": [VE, MA], "strike": False}},

 # ---------- TWIST 2: NEPTUNE ----------
 {"say": "The second twist. The same logic works from anywhere. Stand on Neptune, four and a half billion kilometers out. Which planet is your closest neighbor on average? Not Uranus, its next-door orbit. It's Mercury again.",
  "vis": {"type": "bars", "title": "Average distance from Neptune (million km)", "items": [["Mercury", 4498.5, "#bdb4a8"], ["Venus", 4499.0, "#f0cd78"], ["Earth", 4499.6, "#5aa0ff"], ["Uranus", 4959.6, "#96d7e1"]], "suffix": ""}},
 {"say": "Mercury beats Venus there by only about half a million kilometers, a tiny margin at that distance. But it wins. On average, Mercury is the closest planet to every other planet in the solar system. That's the claim from the Physics Today article, and our simulation agrees.",
  "vis": {"type": "bignumber", "from": 0, "to": 0.5, "decimals": 1, "suffix": "M km", "col": ME, "caption": "Mercury's winning margin over Venus, as seen from Neptune"}},
 {"say": "The smallest, fastest planet, the one that's hardest to spot in the sky, turns out to be everybody's nearest neighbor. Not because it ever comes close, but because it never goes far.",
  "vis": {"type": "liveorbit", "mode": "hook", "big": "EVERYONE'S NEIGHBOR", "sub": "Mercury: never close, never far", "show": ["Mercury"], "speed": 30, "d0": 40, "col": ME}},

 # ---------- RECAP ----------
 {"say": "So, which planet is closest to Earth? By the closest pass, Venus, at thirty eight million kilometers. By the average, Mercury, at one hundred fifty five million. By time, Mercury again, almost half of all days. And by the average, the Sun beats them all.",
  "vis": {"type": "bullets", "title": "The verdicts", "items": ["closest pass · Venus, 38.2M km", "average distance · Mercury, 155M km", "most days closest · Mercury, ~47%", "beats every planet on average · the Sun"], "col": TY, "highlight": 1}},

 # ---------- NEXT ----------
 {"say": "Next time, we make Earth bigger. Much bigger. What if our planet were as big as Jupiter? Subscribe to Cosmic Scale so you don't miss it. And tell me, before today, which planet would you have said was closest?",
  "vis": {"type": "title", "title": "Next: what if Earth were\nas big as Jupiter?", "sub": "COSMIC SCALE", "subcol": TY}},
]

SOURCES = ["Stockman, Monroe and Cordner (2019), Physics Today, 'Venus is not Earth's closest neighbor': on average, Mercury is the closest planet to Earth and to every other planet",
           "NASA NSSDC planetary fact sheets: distance from Earth, Venus 38.2 to 261.0 million km, Mars 54.6 to 401.3 million km, Mercury 77.3 to 221.9 million km",
           "NASA / ESA: on 27 August 2003 Mars came within 55.76 million km of Earth, the closest in nearly 60,000 years; the next closer pass is in 2287",
           "JPL (Standish), Keplerian elements for the approximate positions of the major planets, J2000 mean elements",
           "IAU: 1 astronomical unit = 149,597,870.7 km; Earth-Moon mean distance about 384,400 km",
           "Own calculations (Python): planets placed by JPL mean orbital elements, one position per day for 10,000 years; average distance from Earth Mercury 1.039 AU (155 million km), Venus 1.136 AU (170 million km), Mars 1.701 AU (254 million km), the Sun 1.000 AU; closest planet on 46.8 percent of days Mercury, 36.8 percent Venus, 16.4 percent Mars; Venus farther than the Sun 61.8 percent of the time; average distance from Neptune Mercury 30.0709 AU, Venus 30.0742 AU (about 0.5 million km more), Earth 30.0782 AU, Uranus 33.15 AU; Venus synodic period 584 days; 38.2 million km = 2.1 light-minutes = 99 Earth-Moon distances; town map at 1 AU = 1 km: Sun 9.3 m, Earth 8.5 cm, Venus 8.1 cm, Mars 4.5 cm, Mercury 3.3 cm, Neptune 33 cm and 30 km out"]
