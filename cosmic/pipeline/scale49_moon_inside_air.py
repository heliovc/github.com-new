# Scale Short #49 — The Moon Orbits INSIDE Earth's Atmosphere (Cosmic Scale)
# Format: "X inside Y". ESA/NASA SOHO (SWAN data 1996–98, Baliukin et al. 2019, JGR Space Physics): Earth's geocorona, the outermost
# hydrogen layer of the atmosphere, reaches about 630,000 km, ~50 Earth diameters; about 0.2 hydrogen atoms per cm³ at the Moon's distance.
# NASA: Moon mean distance 384,400 km -> 630,000 / 384,400 = 1.64× (own calc); 630,000 / 12,742 = 49 Earth diameters.
# Air at sea level: about 2.5 × 10^19 molecules per cm³ (Loschmidt constant, 2.69e19 at 0 °C). Kármán line 100 km (FAI); ISS ~400 km.
# Apollo 16 (April 1972): George Carruthers' far-ultraviolet camera took the first images of the geocorona from the lunar surface.
# Visual NEW: "geocorona" (full-frame hydrogen glow with log falloff, 630,000 km dashed edge, Moon orbit inside; limb cross-section to
# scale with Kármán line and ISS; log zoom from a 6,000 km view to the whole halo; 1 cm³ cubes sea level vs Moon; Apollo 16 camera).
# Theme NEW: ultraviolet violet / sky cyan on deep indigo.
TITLE = "The Moon Orbits INSIDE Earth's Atmosphere"
THEME = {"accent": (205, 160, 255), "accent2": (130, 225, 255), "tint": (22, 10, 44)}
BIG = {"num": "630,000 KM", "top": "HOW FAR EARTH'S AIR REACHES"}

BEATS = [
 {"say": "The Moon orbits inside Earth's atmosphere.", "vis": {"type": "geocorona", "mode": "hook"}},
 {"say": "The air you breathe is a thin skin. Space officially starts at a hundred kilometers. But a faint cloud of hydrogen keeps going.",
  "vis": {"type": "geocorona", "mode": "thin", "head": {"num": "100 KM", "top": "WHERE SPACE OFFICIALLY STARTS"}}},
 {"say": "Data from the SOHO spacecraft showed how far. Six hundred thirty thousand kilometers. Fifty Earths across, and well past the Moon.",
  "vis": {"type": "geocorona", "mode": "zoom", "head": {"num": "630,000 KM", "top": "EARTH'S OUTERMOST AIR"}}},
 {"say": "It's incredibly thin. At sea level, one cubic centimeter holds twenty five billion billion molecules. Out by the Moon? About one atom in every five.",
  "vis": {"type": "geocorona", "mode": "density", "head": {"num": "0.2", "top": "ATOMS PER CM³ AT THE MOON"}}},
 {"say": "Apollo sixteen astronauts photographed this glow from the Moon in 1972. They were standing inside it.",
  "vis": {"type": "geocorona", "mode": "apollo", "head": {"num": "1972", "top": "PHOTOGRAPHED FROM THE MOON"}}},
 {"say": "So has anyone ever really left Earth's air? The Moon orbits inside Earth's atmosphere.", "vis": {"type": "geocorona", "mode": "tail"}},
]

SOURCES = ["ESA / NASA SOHO (SWAN instrument, observations from 1996–1998; Baliukin et al. 2019, Journal of Geophysical Research: Space Physics): the geocorona, the outermost hydrogen layer of Earth's atmosphere, extends to about 630,000 km, about 50 times Earth's diameter",
           "ESA/SOHO: at the Moon's distance the geocorona holds only about 0.2 hydrogen atoms per cubic centimetre",
           "NASA: the Moon's mean distance is 384,400 km; Earth's mean diameter is 12,742 km; Own calculations: 630,000 / 384,400 = 1.6 times the Moon's distance",
           "Loschmidt constant: air at sea level holds about 2.5 × 10^19 molecules per cubic centimetre",
           "FAI: the Kármán line at 100 km is the internationally used boundary of space; the International Space Station orbits at about 400 km",
           "NASA / ESA: Apollo 16 astronauts took the first images of the geocorona from the Moon's surface in 1972 with George Carruthers' far-ultraviolet camera",
           "Earth, Moon, glow and camera are drawn by code; the glow is drawn far brighter than it really is; distances are to scale"]
