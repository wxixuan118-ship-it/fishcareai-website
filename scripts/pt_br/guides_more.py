"""Collects the guide modules and resolves {name} placeholders to /pt-br/ paths."""
import re
import guides_b1, guides_b2, guides_b3, guides_b4, guides_b5
from guides import PAGES as BASE
G = "/pt-br/guides/"
LINKS = {**guides_b1.LINKS,
 "palhaco": G + "clownfish-care-guide/",
 "oscar": G + "oscar-fish-care/", "oscartam": G + "oscar-fish-care/size-growth/", "oscarfood": G + "oscar-fish-care/food/",
 "oscartipos": G + "oscar-fish-care/types/", "oscardoenca": G + "oscar-fish-care/diseases/",
 "band": G + "angelfish-care/", "bandfood": G + "what-do-angelfish-eat/",
 "espada": G + "swordtail-fish-care-and-breeding/", "molly": G + "molly-fish-care/",
 "disco": G + "discus-fish-care-requirements/", "discoini": G + "discus-fish-care/beginners/",
 "discomates": G + "discus-fish-care/tank-mates/", "discorep": G + "discus-fish-care/breeding/",
 "bettahub": G + "betta-fish-care/", "bettafood": G + "betta-fish-care/feeding/", "bettatemp": G + "betta-fish-care/temperature/",
 "bettavida": G + "how-long-do-betta-fish-live/", "bettasexo": G + "betta-fish-care/male-vs-female/",
 "montar": G + "how-to-set-up-a-fish-tank/", "amonia": G + "how-to-lower-ammonia-in-aquarium/",
 "peteca": G + "black-beard-algae/", "podridao": G + "fin-rot-treatment/", "guppy": G + "guppy-fish-care/",
 "koihub": G + "koi-fish-care/", "koilago": G + "koi-fish-care/pond-setup/"}
NEW = guides_b1.PAGES + guides_b2.PAGES + guides_b3.PAGES + guides_b4.PAGES + guides_b5.PAGES
for p in NEW:
    p["body"] = re.sub(r"\{(\w+)\}", lambda m: LINKS[m[1]], p["body"])
PAGES = BASE + NEW
# Hub sections, in display order: (title, [paths]). Every page must appear exactly once.
def _g(*names): return [p["path"] for p in NEW if p["group"] in names]
SECTIONS = [
 ("Montar e manter o aquário", ["/tools/aquarium-size-calculator/", "/guides/how-to-cycle-a-fish-tank/", "/guides/cloudy-aquarium-water/", "/guides/ich-treatment/"] + _g("basico")),
 ("Betta", _g("betta")[1:] + ["/guides/betta-fish-care/tank-mates/"] + _g("betta")[:1]),
 ("Kinguio e carpa koi", _g("kinguio", "lago")),
 ("Oscar (apaiari)", _g("oscar")),
 ("Acará-bandeira e acará-disco", _g("bandeira", "disco")),
 ("Vivíparos e aquário marinho", _g("viviparos", "marinho")),
]
