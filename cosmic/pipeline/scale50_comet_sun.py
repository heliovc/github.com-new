# Scale Short #50 — This Comet Got Bigger Than the Sun. Its Core Is 3.4 km (Cosmic Scale)
# Format: "small vs giant". NASA/Hubble: 17P/Holmes' nucleus is about 3.4 km across. University of Hawaii Institute for Astronomy
# (Stevenson, Kleyna, Lacerda) and NASA APOD (21 Nov 2007): on 9 Nov 2007 the coma was about 1.4 million km wide; NASA: the Sun is
# 1,391,400 km wide. Outburst 23–24 Oct 2007: from about magnitude 17 to about 2–3 in roughly 42 hours (Stevenson & Jewitt 2012),
# about a million times brighter; visible to the naked eye in Perseus. Own calc: 1.4e6 / 3.4 = 412,000× -> 1 mm grain = 412 m cloud;
# 1.4e6 / 12,742 = 110 Earths across. Football pitch ~105 × 68 m (FIFA).
# Visual NEW: "comabloom" (Sun vs coma at the same scale with the core circled; sky in Perseus with the comet brightening and a
# brightness counter; coma swelling past the Sun's dashed outline with a to-scale row of Earths; grain of sand vs four pitches;
# code-drawn nucleus with jets and a walker). Theme NEW: comet mint / solar amber on dark teal.
TITLE = "This Comet Got Bigger Than the Sun. Its Core Is Only 3.4 km"
THEME = {"accent": (170, 255, 180), "accent2": (255, 205, 110), "tint": (6, 30, 30)}
BIG = {"num": "1.4 MILLION KM", "top": "ONE COMET'S CLOUD, NOV 2007"}

BEATS = [
 {"say": "This comet got bigger than the Sun.", "vis": {"type": "comabloom", "mode": "hook"}},
 {"say": "October 2007. Comet Holmes suddenly blew out dust and gas. In under two days, it got about a million times brighter. You could see it with your own eyes.",
  "vis": {"type": "comabloom", "mode": "burst", "head": {"num": "×1,000,000", "top": "BRIGHTER IN UNDER 2 DAYS"}}},
 {"say": "Then the cloud kept swelling. By November ninth, it was one point four million kilometers wide. A hundred ten Earths. Wider than the Sun.",
  "vis": {"type": "comabloom", "mode": "grow", "head": {"num": "1.4 MILLION KM", "top": "WIDE, 9 NOV 2007"}}},
 {"say": "And the solid core making all of it? Three point four kilometers. You could walk across it in under an hour.",
  "vis": {"type": "comabloom", "mode": "core", "head": {"num": "3.4 KM", "top": "THE SOLID CORE"}}},
 {"say": "Shrink that core to a grain of sand, and its cloud would be four hundred meters wide.",
  "vis": {"type": "comabloom", "mode": "grain", "head": {"num": "412,000×", "top": "WIDER THAN ITS CORE"}}},
 {"say": "What should we compare next? This comet got bigger than the Sun.", "vis": {"type": "comabloom", "mode": "tail"}},
]

SOURCES = ["NASA / Hubble: the nucleus of comet 17P/Holmes is estimated at about 3.4 km across",
           "University of Hawaii Institute for Astronomy (R. Stevenson, J. Kleyna, P. Lacerda) and NASA Astronomy Picture of the Day (21 November 2007): on 9 November 2007 the comet's coma was about 1.4 million km wide, slightly wider than the Sun",
           "NASA Sun fact sheet: the Sun is 1,391,400 km wide; Earth 12,742 km",
           "Stevenson & Jewitt (2012) and others: in the October 2007 outburst Holmes brightened from about magnitude 17 to about magnitude 2–3 in roughly 42 hours, roughly a million times brighter, visible to the naked eye in Perseus",
           "Own calculations: 1.4 million / 3.4 km = about 412,000 times wider than its core, so a 1 mm grain would make a 412 m cloud; 1.4 million / 12,742 = 110 Earths across; walking 3.4 km at 4.5 km/h takes about 45 minutes",
           "Sun, comet, sky, pitches and walker are drawn by code (illustration); the Sun, coma and Earths are drawn to the same scale; the coma's mass was tiny"]
