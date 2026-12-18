# Scale Short #51 — The Sun Loses a Great Pyramid Every 1.4 Seconds (Cosmic Scale)
# Format: "small vs giant". IAU 2015 nominal solar luminosity 3.828 × 10^26 W; mass turned into energy each second m = L / c² = 4.26 × 10^9 kg
# (OpenStax Astronomy 2e, ch. 16.2: the Sun converts about 4 million tons of matter into energy every second). Great Pyramid of Giza:
# about 5.9 million tonnes (common estimate, ~2.3 million blocks). Own calc: 5.9e9 / 4.26e9 = 1.39 s per pyramid; 62,372 pyramids per
# day; at today's rate over 4.6 billion years = 6.2 × 10^26 kg = 104 Earth masses = 0.031% of the Sun (the young Sun was dimmer, so
# the true total is somewhat less; solar wind not included). Sun = 333,000 Earth masses (NASA).
# Visual NEW: "pyramids". Theme NEW: desert sand / solar gold on dusk brown.
TITLE = "The Sun Loses a Great Pyramid Every 1.4 Seconds"
THEME = {"accent": (255, 200, 90), "accent2": (255, 150, 110), "tint": (40, 22, 10)}
BIG = {"num": "4,260,000 TONNES", "top": "THE SUN LOSES EVERY SECOND"}

BEATS = [
 {"say": "Every second, the Sun loses this.", "vis": {"type": "pyramids", "mode": "hook"}},
 {"say": "Four point two six million tonnes of mass, turned into pure light by fusion in its core. That's Einstein's E equals m c squared.",
  "vis": {"type": "pyramids", "mode": "emc", "head": {"num": "4.26 MILLION T", "top": "TURNED INTO LIGHT EACH SECOND"}}},
 {"say": "The Great Pyramid of Giza weighs about six million tonnes. So the Sun burns through one every one point four seconds.",
  "vis": {"type": "pyramids", "mode": "clock", "head": {"num": "1.4 SECONDS", "top": "PER GREAT PYRAMID"}}},
 {"say": "In one day, that's sixty two thousand pyramids.",
  "vis": {"type": "pyramids", "mode": "day", "head": {"num": "62,000", "top": "PYRAMIDS A DAY"}}},
 {"say": "At this rate, over four and a half billion years, the Sun has lost about a hundred Earths of mass. Sounds huge. It's three hundredths of one percent.",
  "vis": {"type": "pyramids", "mode": "earths", "head": {"num": "0.03%", "top": "OF THE SUN, IN 4.6 BILLION YEARS"}}},
 {"say": "What should we weigh against the Sun next? Every second, the Sun loses this.", "vis": {"type": "pyramids", "mode": "tail"}},
]

SOURCES = ["IAU 2015 Resolution B3: nominal solar luminosity 3.828 × 10^26 W; own calculation m = L / c² = about 4.26 million tonnes per second",
           "OpenStax Astronomy 2e, section 16.2 (Mass, Energy, and the Theory of Relativity): the Sun converts about 4 million tons of matter into energy every second",
           "Great Pyramid of Giza: about 5.9 million tonnes (common estimate from its volume and roughly 2.3 million blocks)",
           "Own calculations: 5.9 million / 4.26 million = 1.39 s per pyramid; 86,400 s / 1.39 s = about 62,000 pyramids per day; 4.26e9 kg/s × 4.6 billion years = 6.2 × 10^26 kg = about 104 Earth masses = 0.031% of the Sun's 1.989 × 10^30 kg (at today's rate; the young Sun was dimmer; solar wind not included)",
           "NASA Sun fact sheet: the Sun's mass is about 333,000 Earths",
           "Sun, pyramids, desert and Earths are drawn by code (illustration, not to scale)"]
