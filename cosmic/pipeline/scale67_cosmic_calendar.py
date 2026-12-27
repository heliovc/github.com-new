# Scale Short #67 — Squeeze the Universe Into One Year. Humans Show Up at 11:48 PM on Dec 31 (Cosmic Scale)
# Format: everyday object (a wall calendar + a clock) for deep TIME, posted in New Year's week. Carl Sagan's Cosmic Calendar,
# recalculated: Planck 2018 age 13.787 billion years over a 365-day year -> 1 day = 37.8 million years, 1 second = 437 years.
# Sun/Earth 4.6 Gyr -> Sep 1; first dinosaurs ~230 Myr -> Dec 25 ~22:00; Chicxulub 66 Myr -> Dec 30 ~06:00; Homo sapiens ~300,000 yr
# (Jebel Irhoud, Nature 2017) -> Dec 31 23:48:34; Great Pyramid ~4,570 yr -> −10.4 s; year 1 AD -> −4.6 s; telescope 1609 -> −0.95 s;
# Moon landing 1969 -> −0.13 s; an 80-year life -> 0.18 s (a blink lasts ~0.1–0.4 s).
# Visual NEW: "cosmiccal" (wall calendar, December page with a dinosaur and the impact in the cells, last-hour clock, last-second bar,
# blinking eye). Theme NEW: firework magenta / mint on deep violet.
TITLE = "Squeeze the Universe Into One Year. Humans Show Up at 11:48 PM on Dec 31"
THEME = {"accent": (255, 80, 170), "accent2": (120, 240, 200), "tint": (30, 10, 50)}
BIG = {"num": "11:48 PM", "top": "DEC 31: HUMANS ARRIVE"}

BEATS = [
 {"say": "Squeeze the whole universe into one year. Humans show up at eleven forty eight, on New Year's Eve.", "vis": {"type": "cosmiccal", "mode": "hook"}},
 {"say": "January first, midnight: the Big Bang. Each day is almost thirty eight million years. The Sun and Earth don't form until September.",
  "vis": {"type": "cosmiccal", "mode": "year", "head": {"num": "1 DAY = 38M YRS", "top": "THE UNIVERSE AS ONE YEAR"}}},
 {"say": "Dinosaurs show up on Christmas Day. The asteroid wipes them out on the morning of December thirtieth.",
  "vis": {"type": "cosmiccal", "mode": "dec", "head": {"num": "DEC 25", "top": "DINOSAURS ARRIVE"}}},
 {"say": "Our species arrives at eleven forty eight PM. The pyramids? Ten seconds before midnight.",
  "vis": {"type": "cosmiccal", "mode": "clock", "head": {"num": "−10 SECONDS", "top": "THE PYRAMIDS"}}},
 {"say": "Every telescope ever built fits in the last second. And your whole life? Less than a fifth of a second. About one blink.",
  "vis": {"type": "cosmiccal", "mode": "life", "head": {"num": "0.18 SECONDS", "top": "AN 80-YEAR LIFE"}}},
 {"say": "What happens at the stroke of midnight? Squeeze the whole universe into one year, and humans show up at eleven forty eight.",
  "vis": {"type": "cosmiccal", "mode": "tail"}},
]

SOURCES = ["Planck Collaboration (2018): the universe is 13.787 billion years old",
           "Carl Sagan, The Dragons of Eden (1977) and Cosmos: the Cosmic Calendar idea (recalculated here with today's numbers)",
           "NASA: the Sun and Earth formed about 4.6 billion years ago",
           "Natural History Museum London / USGS: the first dinosaurs appeared about 230 million years ago; the Chicxulub impact was 66 million years ago",
           "Hublin et al. (2017), Nature: Homo sapiens fossils from Jebel Irhoud, Morocco, about 300,000 years old",
           "Own calculations (365-day year): 1 day = 37.8 million years, 1 second = 437 years; Sun Sep 1; dinosaurs Dec 25; impact Dec 30 ~6 AM; humans 11:48:34 PM; Great Pyramid (~4,570 years) 10.4 s; year 1 AD 4.6 s; first telescope (1609) 0.95 s; Moon landing 0.13 s; an 80-year life 0.18 s"]
