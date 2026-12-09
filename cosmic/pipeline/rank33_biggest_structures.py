# Ranking #33 — Top 5 Biggest Things in the Universe (Cosmic Scale)
# Ranked by reported length/width. Laniakea supercluster (our home): 160 Mpc = ~520 million light-years across (Tully et al., Nature 2014).
# Sloan Great Wall: 1.37–1.38 billion light-years long (Gott, Jurić et al. 2003/2005, SDSS). Giant Arc: ~1 Gpc = 3.3 billion light-years,
# 9.2 billion light-years away (Lopez et al., MNRAS 2022). Huge-LQG: 73 quasars, ~4 billion light-years (Clowes et al., MNRAS 2013; its
# reality is disputed). Hercules–Corona Borealis Great Wall: ~10 billion light-years, found through gamma-ray bursts (Horváth, Hakkila &
# Bagoly 2014; disputed, e.g. Christian 2020 MNRAS). Cosmological-principle scale ~370 Mpc ≈ 1.2 billion light-years (Yadav et al. 2010).
# Observable universe ~93 billion light-years across (NASA).
# Visual NEW: "web" (code-drawn cosmic web + traced structure + linear Gly ruler with the "too big" line). Theme NEW: magenta / mint on violet.
TITLE = "Top 5 Biggest Things in the Universe"
THEME = {"accent": (255, 95, 200), "accent2": (120, 255, 205), "star_col": (220, 170, 255), "tint": (40, 10, 60),
         "bar": "TOP 5 BIGGEST THINGS IN THE UNIVERSE", "hook": "web", "outro": "web",
         "outro_note": "4 of the 5 break the \"too big\" line"}

HOOK = {"say": "This thing is ten billion light-years long.",
        "big": "10 BILLION", "top": "light-years long", "sub": "and it may be too big to exist"}

ITEMS = [
 {"rank": 5, "name": "Laniakea", "short": "Laniakea", "tag": "the supercluster we live in", "num": 520, "suffix": " million", "unit": "light-years across",
  "source": "Tully et al., Nature 2014", "vis": {"type": "web", "kind": "basin", "col": (120, 255, 205), "gly": 0.52,
  "note": "100,000 galaxies flowing to one point"},
  "say": "Number five. Laniakea, the supercluster we live in. Five hundred twenty million light-years across, and our Milky Way is one of about a hundred thousand galaxies in it."},
 {"rank": 4, "name": "Sloan Great Wall", "short": "Sloan", "tag": "a wall of galaxies", "num": 1.37, "dec": 2, "suffix": " billion", "unit": "light-years long",
  "source": "Gott, Jurić et al. 2003 (Sloan survey)", "vis": {"type": "web", "kind": "wall", "col": (255, 200, 110), "gly": 1.37,
  "note": "found in 2003 by the Sloan sky survey"},
  "say": "Number four. The Sloan Great Wall. A sheet of galaxies one point three seven billion light-years long. Light needs more than a billion years just to cross it."},
 {"rank": 3, "name": "The Giant Arc", "short": "Arc", "tag": "a smile in the sky", "num": 3.3, "dec": 1, "suffix": " billion", "unit": "light-years across",
  "source": "Lopez et al., MNRAS 2022", "vis": {"type": "web", "kind": "arc", "col": (255, 140, 90), "gly": 3.3,
  "note": "spotted by a PhD student in 2021"},
  "say": "Number three. The Giant Arc. A thin curve of galaxies three point three billion light-years wide, nine billion light-years away. A student found it in twenty twenty one."},
 {"rank": 2, "name": "Huge-LQG", "short": "Huge-LQG", "tag": "73 quasars in one group", "num": 4, "suffix": " billion", "unit": "light-years across",
  "source": "Clowes et al., MNRAS 2013 (disputed)", "vis": {"type": "web", "kind": "quasars", "col": (120, 170, 255), "gly": 4.0,
  "note": "some say it's just a chance pattern"},
  "say": "Number two. The Huge Large Quasar Group. Seventy three blazing quasars, about four billion light-years across. Some astronomers think it's just a chance pattern."},
 {"rank": 1, "name": "Her–CrB Great Wall", "short": "Her–CrB", "tag": "found by gamma-ray bursts", "num": 10, "suffix": " billion", "unit": "light-years long",
  "source": "Horváth, Hakkila & Bagoly 2014 (disputed)", "vis": {"type": "web", "kind": "grb", "col": (255, 95, 200), "gly": 10.0,
  "note": "more than 10% of the visible universe"},
  "say": "And number one. The Hercules Corona Borealis Great Wall. Traced by gamma ray bursts, about ten billion light-years long. Theory says nothing should be much bigger than about one billion."},
]

OUTRO = {"say": "Four of these five break that limit. Which one do you think is real? Subscribe to Cosmic Scale."}

SOURCES = ["Tully, Courtois, Hoffman & Pomarède, Nature (2014): the Laniakea supercluster is about 160 megaparsecs (520 million light-years) across and holds about 100,000 galaxies",
           "Gott, Jurić et al. (2003, 2005), Sloan Digital Sky Survey: the Sloan Great Wall is about 1.37 billion light-years long",
           "Lopez, Clowes & Williger, MNRAS (2022): the Giant Arc spans about 1 gigaparsec (3.3 billion light-years), about 9.2 billion light-years away",
           "Clowes et al., MNRAS (2013): the Huge Large Quasar Group (Huge-LQG) of 73 quasars is about 4 billion light-years across; later studies dispute it",
           "Horváth, Hakkila & Bagoly (2014): the Hercules-Corona Borealis Great Wall, traced by gamma-ray bursts, is about 10 billion light-years long; disputed, e.g. Christian, MNRAS (2020)",
           "Yadav et al. (2010): the universe should look uniform above about 370 megaparsecs (about 1.2 billion light-years); NASA: the observable universe is about 93 billion light-years across"]
