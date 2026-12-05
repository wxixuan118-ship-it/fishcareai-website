"""Example stocking plans per marine compatibility hub: list of (tank, fish list, note)."""

STOCKING = {
    "blue-tang": [
        ("180-gallon reef, 6 feet long", "1 blue tang, a pair of captive-bred percula clownfish, 1 royal gramma, 1 watchman goby with a pistol shrimp, 3 pajama cardinalfish", "Add the clownfish, gramma and goby first, then the tang once the tank has been stable for several months."),
        ("240-gallon reef or larger", "1 blue tang and 1 yellow tang added on the same day, 1 coral beauty, a pair of clownfish, 1 foxface rabbitfish, a small group of cardinalfish", "Plenty of rock with open swimming lanes reduces tang aggression."),
    ],
    "yellow-tang": [
        ("100–125-gallon reef", "1 yellow tang, a pair of clownfish, 1 royal gramma, 1 watchman goby, 1 firefish", "Add the small fish first, then the tang."),
        ("180-gallon reef or larger", "1 yellow tang and 1 blue tang added together, 1 dwarf angel, a pair of clownfish, a small group of cardinalfish", "Feed nori twice a day to reduce competition between the herbivores."),
    ],
    "coral-beauty": [
        ("75-gallon reef", "1 coral beauty, a pair of clownfish, 1 royal gramma, 1 watchman goby, 3 pajama cardinalfish", "Add the coral beauty after the smaller fish have claimed their caves, and watch your LPS corals closely for the first months."),
        ("125-gallon or larger reef", "1 coral beauty, 1 yellow tang, a pair of clownfish, 1 foxface rabbitfish, 1 firefish, 1 watchman goby", "Plenty of caves keeps the angel, gramma-type fish and gobies from competing for the same holes."),
        ("Fish-only tank with live rock", "1 coral beauty with peaceful tangs, a rabbitfish and clownfish", "Without corals, the risk of nipping disappears and the angel can graze freely."),
    ],
    "flame-angelfish": [
        ("75-gallon reef", "1 flame angel, a pair of clownfish, 1 royal gramma, 1 watchman goby, 3 pajama cardinalfish", "Introduce the flame angel after the clownfish and goby, and keep an eye on large-polyp stony corals."),
        ("125-gallon or larger reef", "1 flame angel, 1 yellow tang, 1 foxface rabbitfish, a pair of clownfish, 1 watchman goby", "If you want a second dwarf angel, only add it at the same time as the flame angel and in a tank this size or larger."),
        ("Fish-only tank with live rock", "1 flame angel with a tang, a rabbitfish and hardy clownfish", "Without corals, the angel's grazing is no risk."),
    ],
    "foxface-rabbitfish": [
        ("100–125-gallon reef", "1 foxface rabbitfish, a pair of clownfish, 1 royal gramma, 1 watchman goby, 3 pajama cardinalfish", "The foxface can be added at almost any stage because it is so peaceful."),
        ("180-gallon reef or larger", "1 foxface rabbitfish, 1 yellow tang or blue tang, 1 dwarf angel, a pair of clownfish, a small group of cardinalfish", "Offer nori on two clips so the herbivores do not compete for one feeding spot."),
        ("Fish-only tank with a lionfish", "1 foxface rabbitfish with 1 lionfish and large tangs in 180 gallons or more", "Only an adult foxface, too large to swallow, should share a tank with a lionfish."),
    ],
    "lionfish": [
        ("120–180-gallon fish-only tank", "1 lionfish with an adult foxface rabbitfish and an adult yellow tang", "Add the tankmates first so they are already too large to eat."),
        ("180-gallon or larger fish-only tank", "1 lionfish, 1 large tang, 1 foxface rabbitfish and a large angelfish", "Avoid triggers and puffers, which nip the lionfish's long fins."),
        ("Species tank", "1 lionfish alone, or two of similar size in a large tank", "A species tank removes the risk to tankmates entirely and makes training onto frozen food easier."),
    ],
    "firefish-goby": [
        ("20–30-gallon nano reef", "1 firefish or a bonded pair, a pair of captive-bred clownfish, 1 watchman goby", "Add the firefish first and keep the lid fully covered."),
        ("75-gallon reef", "1 firefish, a pair of clownfish, 1 royal gramma, 3 pajama cardinalfish, 1 watchman goby with a pistol shrimp", "Plenty of rubble and small holes give each fish its own retreat."),
        ("125-gallon or larger reef", "1 firefish, 1 yellow tang, 1 dwarf angel, a pair of clownfish, 1 royal gramma", "Add the firefish before the tang and angel so it claims its burrow first."),
    ],
    "watchman-goby": [
        ("20–30-gallon nano reef", "1 watchman goby with a pistol shrimp, a pair of clownfish, 1 firefish", "A deep sand bed under a flat rock gives the pair a burrow."),
        ("75-gallon reef", "1 watchman goby, a pair of clownfish, 1 royal gramma, 3 pajama cardinalfish", "Avoid other sand-dwelling gobies and jawfish."),
        ("125-gallon or larger reef", "1 watchman goby, 1 yellow tang, 1 dwarf angel, a pair of clownfish, 1 foxface rabbitfish", "Add the goby before larger fish."),
    ],
    "pajama-cardinalfish": [
        ("30–40-gallon reef", "3 pajama cardinalfish, a pair of clownfish, 1 watchman goby", "Branching coral or rock gives the cardinals a place to hover."),
        ("75-gallon reef", "3–5 pajama cardinalfish, a pair of clownfish, 1 royal gramma, 1 firefish, 1 watchman goby", "Feed when the lights dim so the cardinals get their share."),
        ("125-gallon or larger reef", "5 pajama cardinalfish, 1 yellow tang, 1 dwarf angel, a pair of clownfish, 1 foxface rabbitfish", "Target-feed the cardinals away from the tang."),
    ],
    "percula-clownfish": [
        ("20–30-gallon nano reef", "A pair of captive-bred percula clownfish, 1 firefish, 1 watchman goby", "A bubble-tip anemone is optional and best added to a mature tank."),
        ("75-gallon reef", "A pair of perculas, 1 royal gramma, 3 pajama cardinalfish, 1 watchman goby", "Keep only one pair of clownfish."),
        ("125-gallon or larger reef", "A pair of perculas, 1 yellow tang, 1 dwarf angel, 1 foxface rabbitfish, 1 royal gramma", "Add the clownfish before larger fish."),
    ],
    "royal-gramma": [
        ("30-gallon reef", "1 royal gramma, a pair of clownfish, 1 watchman goby", "Plenty of caves keep the gramma settled."),
        ("75-gallon reef", "1 royal gramma, a pair of clownfish, 3 pajama cardinalfish, 1 firefish, 1 watchman goby", "Avoid dottybacks."),
        ("125-gallon or larger reef", "1 royal gramma, 1 yellow tang, 1 dwarf angel, a pair of clownfish, 1 foxface rabbitfish", "Add the gramma before larger fish."),
    ],
}
