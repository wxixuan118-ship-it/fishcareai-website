"""Per-species care profiles: labyrinth fish, livebearers and coldwater fish."""
from hubprof_marine_catfish import P

PROFILES = {
    "betta-fish": P(
        "Shallow, warm rice paddies, ditches and slow marshes of Thailand and neighboring countries. The long-finned fish sold today are the result of centuries of selective breeding for fighting and later for show.",
        "A carnivore: quality betta pellets, frozen bloodworms, brine shrimp and daphnia. Two or three pellets twice a day is enough; one fasting day a week helps prevent constipation.",
        "Fins held closed, losing interest in food, resting on the bottom or on leaves for long periods, and a pale or dark stress pattern. Bubble nest building stopping suddenly can also mean a change in health.",
        "Male bettas fight each other and flare at bright, long-finned fish such as fancy guppies. Fin-nipping tetras and barbs shred betta fins; calm, small tankmates or a tank of its own are safest.",
        "Usually 3–5 years."),
    "betta-imbellis": P(
        "Peat swamps and slow, leaf-filled streams of southern Thailand, Malaysia and Sumatra, in very soft, tea-colored water.",
        "Small live and frozen foods such as daphnia, mosquito larvae and brine shrimp, plus small betta pellets once it learns to accept them.",
        "Males losing their blue-green and red edging, clamped fins and refusing food in hard or alkaline water.",
        "Much less aggressive than domestic bettas; several can share a planted tank. Avoid boisterous fish and fin nippers.",
        "About 3–5 years."),
    "dwarf-gourami": P(
        "Slow, heavily vegetated streams, rice paddies and lakes in India, Bangladesh and Pakistan. Huge numbers are farmed in Southeast Asia for the aquarium trade.",
        "Flakes, small pellets, frozen bloodworms and brine shrimp, with some spirulina-based food.",
        "Faded color, staying near the surface or the bottom, sores on the body and a swollen belly; these can signal dwarf gourami iridovirus.",
        "Males fight with each other and with similar-looking gouramis. Fin-nipping barbs and tetras damage its feelers.",
        "About 4 years, often less in mass-bred fish."),
    "giant-gourami": P(
        "Rivers, swamps and lakes of Southeast Asia; widely farmed as a food fish.",
        "An omnivore that eats more plants with age: vegetables, fruit, pellets and greens.",
        "Stunted growth, frayed fins and dull color in a tank that is too small.",
        "Peaceful with fish too large to swallow but grows very large and eats plants.",
        "20 years or more."),
    "paradise-fish": P(
        "Rice paddies, ponds and slow streams of eastern China, Taiwan, Korea and Vietnam.",
        "Flakes, pellets, frozen bloodworms and brine shrimp.",
        "Faded stripes, torn fins from fights and a male hiding at the surface.",
        "Aggressive toward small and long-finned fish and toward other males.",
        "8–10 years."),
    "pearl-gourami": P(
        "Swamps and slow, acidic rivers of Thailand, Malaysia, Sumatra and Borneo.",
        "Flakes, pellets, frozen foods and some vegetable matter.",
        "Faded pearl pattern, a male losing its orange throat and nipped feelers.",
        "Peaceful; avoid fin nippers.",
        "About 5–8 years."),
    "sparkling-gourami": P(
        "Slow, vegetated waters and rice paddies of the Mekong basin in Thailand, Cambodia, Laos and Vietnam.",
        "Small flakes, micro pellets and small frozen foods.",
        "Faded sparkle and losing weight.",
        "Peaceful; easily outcompeted.",
        "About 4–5 years."),
    "thick-lipped-gourami": P(
        "Slow, vegetated waters of India, Bangladesh and Myanmar.",
        "Flakes, pellets and frozen foods.",
        "Hiding and faded color.",
        "Peaceful.",
        "About 5 years."),
    "endlers-livebearer": P(
        "Coastal lagoons and streams around Laguna de Patos and Cumaná in Venezuela.",
        "Small flakes, micro pellets, baby brine shrimp and some vegetable foods.",
        "Faded color in males, clamped fins and red worms from the vent.",
        "Peaceful; crosses with guppies if kept together.",
        "About 2–3 years."),
    "molly": P(
        "Coastal rivers, estuaries and brackish lagoons from Mexico to Colombia; aquarium strains are heavily domesticated.",
        "Plenty of plant matter: spirulina flakes, algae and vegetables, plus small amounts of protein.",
        "Rocking in place (shimmies), clamped fins and white patches on the mouth.",
        "Peaceful; can nip slow fish occasionally.",
        "About 3–5 years."),
    "sailfin-molly": P(
        "Coastal fresh, brackish and salt waters from the Carolinas to the Yucatán.",
        "Algae, spirulina flakes and vegetables with some protein.",
        "Shimmies, clamped sail and white mouth patches.",
        "Peaceful; males can chase females constantly.",
        "About 3–5 years."),
    "platy": P(
        "Rivers and streams of southern Mexico and Central America.",
        "Flakes, pellets and some vegetable matter.",
        "Clamped fins and white patches.",
        "Peaceful community fish.",
        "About 3 years."),
    "swordtail": P(
        "Rivers and streams of Mexico and Central America.",
        "Flakes, pellets and vegetable matter.",
        "Torn swords and clamped fins.",
        "Males fight with each other.",
        "About 3–5 years."),
    "pike-livebearer": P(
        "Freshwater and brackish swamps of Mexico and Central America; introduced in Florida.",
        "Live fish in the wild; frozen foods in captivity.",
        "Thin body and refusing food.",
        "Eats any fish it can swallow.",
        "About 3 years."),
    "goldfish": P(
        "Descended from wild Prussian carp domesticated in China more than a thousand years ago.",
        "Sinking pellets or gel food for fancy goldfish, plus vegetables such as peas.",
        "Clamped fins, sitting on the bottom and gasping at the surface.",
        "Best with other goldfish; tropical fish need different water.",
        "10–15 years, sometimes much longer."),
    "koi": P(
        "Developed in Japan from Amur carp over the last 200 years.",
        "Koi pellets adjusted to water temperature; stop feeding below about 50°F.",
        "Sitting at the bottom, flashing and red patches.",
        "Best with other koi and pond fish.",
        "25–35 years or more."),
}
