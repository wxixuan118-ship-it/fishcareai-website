"""Species parameters and group health profiles for the /aquarium-fish-diseases/<species>-diseases/ hubs.

Read by scripts/enrich_disease_hubs.py. Each species entry is one fish; each group profile holds the
physiology, disease and medication notes shared by fish with the same body type and water.
Species live in scripts/hubdata_*.py and are merged into SPECIES at the bottom of this file.

Species fields (build entries with sp())
  sci         scientific name
  group       key in GROUPS
  temp        (min_f, max_f) comfortable range
  ph          (min, max)
  gh          (min_dgh, max_dgh), or None
  sg          (min, max) specific gravity for marine or brackish fish, else None
  tank        minimum tank in US gallons for one adult or a minimum group
  size        adult length in inches
  social      short social-needs phrase
  salt        "none" | "low" | "moderate" | "high" | "marine" | "brackish"
  copper      "avoid" | "reduced" | "standard"
  note        1-3 sentences unique to the species (husbandry or health quirk)
  diseases    extra species-specific problem tuples (title, text), listed first
  no_heat     True when heat must not be used against ich (also settable per group)
  qt          quarantine tank size override in gallons
  tank_text   text override for the minimum-tank row (e.g. ponds)
"""
from __future__ import annotations

SALT_TEXT = {
    "none": "Do not use aquarium salt as a routine treatment for {name}; it adds stress without a clear benefit.",
    "low": "Light doses only for {name}: at most 0.5 g/L (about 1 level teaspoon per 3 US gallons) for up to 10 days, dissolved first and added over 24 hours.",
    "moderate": "{name} usually tolerates 1–2 g/L (roughly 6 to 12 level teaspoons per 10 US gallons) for 10 to 14 days in a hospital tank, raised over two days.",
    "high": "{name} handles up to about 3 g/L (2 level teaspoons per US gallon) in a hospital tank, raised in steps over 48 hours.",
    "marine": "Therapeutic hyposalinity works for {name} outside reef tanks: lower to 1.009–1.010 over two to three days with a calibrated refractometer, hold four to six weeks, then raise by no more than 0.001 per day.",
    "brackish": "Salt is part of normal care for {name}, not a medicine; change specific gravity by no more than 0.002 per week.",
}

COPPER_TEXT = {
    "avoid": "Avoid copper with {name}; the gap between a parasite-killing dose and a toxic one is too narrow. Use a non-copper medication in a hospital tank.",
    "reduced": "Half the label dose at most for {name}, tested daily, with a large water change ready if breathing speeds up.",
    "standard": "{name} tolerates standard therapeutic copper in a hospital tank only, tested daily and never with invertebrates.",
}

GROUPS: dict[str, dict] = {
    "catfish-armored": {
        "why": (
            "{name} spends most of its time on the substrate, sifting through it with sensitive barbels. "
            "That lifestyle makes the substrate the main health risk: food that rots between the grains, sharp gravel "
            "and a layer of waste that builds up where the filter does not reach. Barbels worn down to stubs are an "
            "early sign of a dirty or abrasive bottom, long before the fish looks ill. Corydoras also gulp air "
            "from the surface and absorb it in the gut, so a quick dart to the surface is normal; constant surface "
            "trips, on the other hand, point to low oxygen or rising nitrite."
        ),
        "problems": [
            ("Barbel erosion", "Short, red or missing barbels usually come from bacteria on a dirty, sharp or compacted substrate. Clean the bottom, switch to smooth sand and the barbels often regrow within weeks."),
            ("Bacterial infections and red sores", "Red patches on the belly, fins or between the armor plates often follow ammonia exposure or injury. Correct water quality first; an antibiotic is needed only when sores spread or ulcers open."),
            ("Ich and other skin parasites", "White grains show up first on the fins and are easy to miss on spotted fish. Watch for flashing against the sand and clamped fins."),
            ("Bloating and gut problems", "Overfeeding sinking wafers and frozen food leads to swelling and stringy waste. Feed small portions that are gone within a few minutes."),
            ("Stress after transport", "Newly bought fish often arrive with damaged barbels and fins. A calm quarantine tank with soft sand cuts losses in the first two weeks."),
        ],
        "medication": (
            "Bony plates cover the body, but the skin between them and the gills are thin and absorb chemicals fast. "
            "Most aquarists dose Corydoras at half strength with formalin, malachite green and organophosphate "
            "medications, and raise the temperature only a few degrees for ich because several species prefer cooler "
            "water and all of them need oxygen-rich water."
        ),
        "quarantine": "Use bare-bottom or fine-sand quarantine so you can see the barbels and siphon waste daily.",
    },
    "pleco": {
        "why": (
            "{name} is a suckermouth catfish (family Loricariidae) that rasps food from wood, rock and glass. Its main "
            "health risks are low oxygen, a diet that does not match its gut, and nitrate that builds up from the large "
            "amount of waste plecos produce. Most plecos are active at night, so a sick fish can go unnoticed until it "
            "stops coming out at feeding time. Check the belly when it clings to the glass: a sunken, hollow belly is the "
            "most reliable early warning that a pleco is not getting enough to eat."
        ),
        "problems": [
            ("Sunken belly and slow starvation", "Algae alone rarely feeds a pleco. Offer sinking wafers, blanched vegetables and, for wood-eating species, driftwood to rasp, and feed after lights out."),
            ("Low oxygen", "Plecos come from moving water. Gasping, fast gill movement and resting high on the glass at night point to poor circulation or too little surface movement."),
            ("Bacterial infections after injury", "Odontodes and fin spines catch in nets and decor, and the wounds can become infected. Catch plecos with a container, not a mesh net."),
            ("Ich and skin parasites", "Spots are hard to see on dark or patterned plecos; watch for clamped fins, rubbing and a sudden change in hiding behavior."),
            ("Nitrate-related lethargy", "High nitrate builds up quickly under a large pleco. Pale color, lethargy and frayed fins often improve with bigger, more frequent water changes."),
        ],
        "medication": (
            "Plecos are covered with bony plates, yet they are sensitive to copper and to full doses of malachite green, "
            "formalin and some dewormers. Most keepers use half doses, keep strong aeration while medicating and move the "
            "pleco out of a tank that is being treated with a product not labelled safe for catfish."
        ),
        "quarantine": "Give a cave and a piece of driftwood in quarantine, and feed after lights out so you can confirm the fish is eating.",
    },
    "catfish-naked": {
        "why": (
            "{name} has no true scales. Its body is covered by thick, mucus-rich skin, in some species reinforced by bony "
            "plates along the side, and that skin absorbs dissolved chemicals such as ammonia, chlorine and medicine faster "
            "than the skin of scaled fish. These catfish are mostly nocturnal and hide during the day, so check them with a "
            "dim light after dark, when appetite and breathing are easiest to judge."
        ),
        "problems": [
            ("Ich", "White spots stand out clearly on smooth catfish skin, and these fish often show ich before others in the tank."),
            ("Chemical skin burns", "Ammonia spikes, untreated tap water and overdosed medications cause red, inflamed or peeling skin. Test and change water before adding anything else."),
            ("Spine and net injuries", "Serrated pectoral and dorsal spines catch in nets and tangle in netting; torn skin around them can become infected."),
            ("Bacterial infections", "Red patches, frayed fins and white film on the skin follow injuries and poor water quality."),
            ("Bloat from overfeeding", "Nocturnal catfish are often fed at night on top of daytime feeding. Watch for a swollen belly and cut back."),
        ],
        "medication": (
            "Scaleless catfish are known to be sensitive to copper, malachite green, formalin and potassium permanganate. "
            "Start at half the label dose, or choose medications that list catfish as safe, and keep an air stone running."
        ),
        "quarantine": "Catch these catfish with a container rather than a mesh net, because the serrated spines catch in netting and tear the skin.",
    },
    "loach": {
        "why": (
            "{name} is a loach with tiny, deeply embedded scales, so in practice it reacts to medication like a scaleless "
            "fish. Loaches are social, and a lone or bullied loach stops eating and stays stressed long before any disease "
            "shows. They are also often the first fish in a tank to catch ich, which makes them a useful early warning for "
            "the rest of the community."
        ),
        "problems": [
            ("Ich", "Loaches are among the most ich-prone aquarium fish. Count spots on the fins every day during the first weeks after purchase."),
            ("Wasting and internal parasites", "Wild-caught loaches can carry intestinal worms. A thinning body behind the head while the fish still eats points to parasites rather than hunger."),
            ("Barbel and skin damage", "Sharp gravel and a dirty substrate wear the barbels and scratch the belly. Smooth sand is safer."),
            ("Stress from a small group", "Loaches kept singly or in pairs hide, lose color and stop feeding. A proper group is part of disease prevention."),
            ("Bacterial infections after shipping", "Red patches and frayed fins in the first weeks usually follow transport stress and need clean, stable water first."),
        ],
        "medication": (
            "Most loach keepers dose malachite green, formalin and copper products at half strength. Loaches often rest on "
            "their sides or lie still in odd positions; that alone is normal, but combined with fast breathing or refusing "
            "food it is a warning sign."
        ),
        "quarantine": "Quarantine loaches as a group so they settle and feed, and give each fish a tube or cave.",
    },
    "hillstream": {
        "no_heat": True,
        "why": (
            "{name} is a hillstream loach adapted to cool, fast, oxygen-rich streams. Its gills are tuned to water that is "
            "close to fully saturated with oxygen, so warm or still water is the most common cause of decline. It grazes "
            "biofilm from rocks all day; in a new or very clean tank it can starve slowly while still looking active."
        ),
        "problems": [
            ("Oxygen stress in warm water", "Fast gill movement and gathering at the outflow mean the tank is too warm or too still. Add flow and cool the room before anything else."),
            ("Slow starvation", "A thin, pinched belly is the warning sign. Keep algae-covered stones and add biofilm foods and blanched vegetables."),
            ("Ich", "Spots are easy to see on the flat, patterned body. Treat at half dose; heat is not an option for this fish."),
            ("Ammonia burns", "Hillstream loaches have little tolerance for ammonia or nitrite. Add them only to a mature, fully cycled tank."),
            ("Skin abrasion", "Sharp rock edges and gravel can scratch the flat underside that the fish uses to grip."),
        ],
        "medication": (
            "Treat hillstream loaches like scaleless fish: use half doses of most medications, never copper, and keep heavy "
            "aeration, because many medicines reduce oxygen. Do not raise the temperature to treat ich."
        ),
        "quarantine": "Run the quarantine tank with a powerhead or air stones for strong flow and a few smooth, algae-covered stones.",
    },
    "knife-eel": {
        "why": (
            "{name} is a long-bodied, mostly nocturnal fish that relies on smell or an electric sense more than sight. "
            "These fish can live well over a decade, and their health problems are usually slow ones: weight loss from "
            "losing out at feeding time, injuries from escape attempts and skin damage from rough decor or poor water. "
            "Because they hide during the day, feed after lights out and watch them eat at least twice a week."
        ),
        "problems": [
            ("Escape injuries", "Long-bodied fish slip through tiny gaps in a lid. Dried skin, scrapes and missing fin edges often follow an escape."),
            ("Weight loss", "Fast tankmates eat first. A thinning body and a sharper, visible spine mean the fish needs to be fed separately or at night."),
            ("Bacterial skin infections", "Red patches and frayed fin edges follow scrapes on rough rock or exposure to high nitrate."),
            ("Ich", "Spots are hard to see on dark fish; rubbing, rapid breathing and appetite loss come first."),
            ("Internal parasites", "Wild-caught fish may carry worms. Weight loss despite good feeding is the main sign."),
        ],
        "medication": (
            "Long-bodied nocturnal fish are generally sensitive to copper and strong dyes. Use half doses, keep a tight lid "
            "on the hospital tank and give the fish a tube to hide in."
        ),
        "quarantine": "A hospital tank for these fish needs a secure, gap-free lid and a PVC tube or cave.",
    },
    "characin": {
        "why": (
            "{name} is a schooling characin. Schooling fish are healthiest in groups: kept in a group of fewer than six, "
            "they spend more time stressed and hiding, and long-term stress is what lets parasites and bacteria take hold. "
            "Some tetras are farm-raised in hard water while others are wild-caught from very soft water, so a mismatch "
            "between the water they grew up in and your tap water causes many early losses."
        ),
        "problems": [
            ("Ich", "White grains on the fins and body, flashing and clamped fins. Small characins can decline quickly, so start treatment early."),
            ("Columnaris", "White or grey patches on the back, mouth or fins that spread fast in warm water. Lower the temperature slightly and treat promptly."),
            ("Neon tetra disease (Pleistophora)", "Pale, whitish patches under the skin, a bent spine and restless swimming at night. There is no reliable cure; remove affected fish to protect the rest."),
            ("Fin damage", "Torn fins from nipping or fast tankmates can become infected in poor water."),
            ("Wasting", "A fish that grows thin while eating may have mycobacteriosis or internal parasites; isolate it and consider a vet diagnosis."),
        ],
        "medication": (
            "Most tetras tolerate standard doses of common ich and antibacterial medications, but small species and "
            "wild-caught fish from soft water react badly to copper and strong dyes, so a half dose is the safer start. "
            "Medicines work faster in warm water, but oxygen falls: add an air stone."
        ),
        "quarantine": "Watch especially for pale patches in the body color and for fish that drift away from the school.",
    },
    "predator": {
        "why": (
            "{name} is a large predator. Its health depends mostly on very clean water, a tank big enough for its adult "
            "size and a varied diet. Typical problems in captivity are jumping injuries, diet-related disease from feeder "
            "fish or a single food, and water that degrades fast, because predators produce a lot of waste. Feeder fish are "
            "the most common way parasites and bacteria enter a predator tank."
        ),
        "problems": [
            ("Jumping and collision injuries", "Large predators startle and jump. Scraped snouts, split fins and damaged eyes usually trace back to an open or light lid."),
            ("Infections from feeder fish", "Live feeders bring ich, flukes and bacteria. Switching to frozen or prepared foods removes the biggest disease risk."),
            ("Fin rot and bacterial infections", "High nitrate and dissolved waste wear down fins and skin. Larger and more frequent water changes are the first treatment."),
            ("Ich", "Spots, rubbing and fast breathing. Large fish are hard to move, so treatment often has to happen in the display tank."),
            ("Nutritional problems", "A single food, especially feeder goldfish, leads to deficiencies and fatty liver over time."),
        ],
        "medication": (
            "Large predators are hard to move, so treatment often happens in the display tank. Calculate doses on the "
            "actual water volume, not the tank's nominal size, remove activated carbon and keep the lid secure while the "
            "fish is stressed."
        ),
        "quarantine": "Never use live feeder fish that have not been quarantined themselves; frozen and prepared foods carry far less risk.",
    },
    "cichlid-rift": {
        "why": (
            "{name} comes from one of the African Rift Lakes, where the water is hard, alkaline and extremely stable. Most "
            "health problems in captivity come from water that is too soft or too acidic, nitrate left to build up, and "
            "aggression in a tank without enough rockwork. Many of these cichlids also have long guts suited to a "
            "plant-rich diet, and a protein-heavy diet is a recognized trigger for bloat."
        ),
        "problems": [
            ("Malawi bloat", "A swollen belly, fast breathing, loss of appetite and white stringy feces. Act within a day or two; delayed treatment is often fatal."),
            ("Aggression injuries", "Torn fins, missing scales and a fish hiding near the surface. Wounds become infected quickly when nitrate is high."),
            ("Hole in the head and lateral line erosion", "Small pits on the head and along the side, linked to high nitrate, poor diet and activated carbon."),
            ("Ich", "Spots and flashing usually appear after new fish are added without quarantine."),
            ("Stress from pH swings", "A drop in pH or hardness causes dark color, hiding and appetite loss in fish adapted to very stable water."),
        ],
        "medication": (
            "Most Rift Lake cichlids tolerate standard doses of common medications, but water chemistry matters: at high pH "
            "any ammonia released by a disrupted filter is far more toxic. For bloat, metronidazole in a hospital tank and a "
            "short fast are the usual first steps; a fish vet can confirm the cause."
        ),
        "quarantine": "Keep the quarantine tank at the same high pH and hardness as the display, and add a few rocks so the new fish can hide.",
    },
    "cichlid-american": {
        "why": (
            "{name} is a New World or West African cichlid. These fish are intelligent, territorial and long-lived, and their "
            "health is closely tied to nitrate levels and aggression. The best-known problem, hole in the head, is linked to "
            "high nitrate, a poor diet and activated carbon, and it usually starts quietly in a tank that looks fine. Breeding "
            "pairs also become very aggressive, and wounds from tankmates often become infected."
        ),
        "problems": [
            ("Hole in the head (HITH / HLLE)", "Small pits on the head and along the lateral line. Lower nitrate, improve the diet and remove carbon; advanced cases may need metronidazole."),
            ("Intestinal flagellates (Hexamita)", "White, stringy feces, appetite loss and a darker color. Metronidazole is the usual treatment."),
            ("Aggression and breeding injuries", "Torn fins, split lips and missing scales. Separate injured fish before wounds become infected."),
            ("Ich", "Spots and flashing after new arrivals. Most species tolerate a gradual temperature rise."),
            ("Fin rot and bacterial infections", "Ragged fin edges and red streaks in fish kept in high nitrate or crowded tanks."),
        ],
        "medication": (
            "Most American cichlids tolerate standard doses of common medications, and metronidazole is the usual choice for "
            "intestinal flagellates. Dwarf species from soft, acidic water are more sensitive and do better at half doses."
        ),
        "quarantine": "Feed quarantined cichlids a varied diet and check their feces daily: white, stringy feces is an early sign of intestinal parasites.",
    },
    "labyrinth": {
        "why": (
            "{name} is a labyrinth fish: it breathes air from the surface through a special organ above the gills. That "
            "lets it cope with low oxygen, but it also needs warm, humid air above the water, and a cold draft over an open "
            "tank can trigger illness. Long fins tear easily and are prone to fin rot, and intensive breeding of some "
            "species has made certain strains more vulnerable to disease."
        ),
        "problems": [
            ("Fin rot", "Ragged, shrinking fins with dark or white edges. Clean water is the first treatment; antibiotics only if it spreads."),
            ("Velvet", "A fine gold or rust-colored dust visible under a flashlight, clamped fins and lethargy."),
            ("Ich", "White grains on the fins and body. Labyrinth fish tolerate a gradual temperature rise well."),
            ("Constipation and swim bladder problems", "Floating, sinking or swimming on one side after overfeeding dry food. Fast for a day or two and feed less."),
            ("Dropsy", "Swollen body and raised scales. It is a sign of organ failure, usually after a long period of poor water."),
        ],
        "medication": (
            "Most labyrinth fish tolerate standard doses of common medications. Lower the water level if the fish is weak so "
            "it does not have to swim far to breathe, and cover the tank to keep the air above it warm."
        ),
        "quarantine": "Keep a tight lid on the quarantine tank: the warm, humid air layer above the water matters for labyrinth fish.",
    },
    "livebearer": {
        "why": (
            "{name} is a livebearer that gives birth to free-swimming young. Pregnancy and constant breeding take a toll, and "
            "stressed females are more likely to drop fry early or develop infections. Most livebearers prefer harder, more "
            "alkaline water than many community fish, and soft, acidic water is a common cause of the shimmies, where a fish "
            "rocks in place, and of poor health in general."
        ),
        "problems": [
            ("Shimmies", "Rocking side to side in one spot, usually from soft water, low temperature or poor water quality."),
            ("Columnaris", "White, cottony patches on the mouth, back or fins that spread fast. Mass-bred livebearers are often affected."),
            ("Camallanus worms", "Red, thread-like worms protruding from the vent. A dewormer such as levamisole or fenbendazole is the usual treatment."),
            ("Ich and fin rot", "Common after shipping or in crowded tanks; most livebearers tolerate both salt and standard medications."),
            ("Birthing problems", "Females that are chased constantly or kept too cold may struggle to give birth. Provide plants and hiding places."),
        ],
        "medication": (
            "Most livebearers tolerate standard doses of common medications and short salt courses. Treat the whole tank for "
            "worms, because eggs and larvae stay in the substrate."
        ),
        "quarantine": "Check the vent daily for red worms, and keep two or three females for every male.",
    },
    "cyprinid": {
        "why": (
            "{name} is an active, fast-swimming member of the carp and minnow family and its relatives. These fish need "
            "plenty of oxygen and have big appetites. Most of their health problems come from crowding, low oxygen, groups "
            "that are too small, which turns into fin nipping and stress, and the overfeeding that busy, always-hungry fish "
            "encourage."
        ),
        "problems": [
            ("Ich", "White grains on the fins and body. Active fish flash against decor before the spots are obvious."),
            ("Fin rot and torn fins", "Ragged fins from nipping or crowding that become infected in poor water."),
            ("Columnaris", "Grey-white patches on the mouth or back, often after a temperature swing or shipping."),
            ("Bloating and swim bladder problems", "Floating or sinking after heavy feeding. Fast for a day and feed smaller amounts."),
            ("Jumping injuries", "Startled fish leap; missing scales and split fins are a common result of an open tank."),
        ],
        "medication": (
            "Most of these fish tolerate standard doses of common medications and short salt courses. Add aeration during "
            "treatment, because fast swimmers use a lot of oxygen."
        ),
        "quarantine": "Keep a lid on the quarantine tank: active fish jump when they are stressed.",
    },
    "coldwater": {
        "why": (
            "{name} is a coldwater fish that produces a lot of waste. Most of its health problems come from too little water "
            "and filtration for its size, and from temperature: its immune system slows sharply below about 50°F (10°C), "
            "when parasites and bacteria can get ahead of it."
        ),
        "problems": [
            ("Ich", "White grains on the fins and body; common after new fish are added or after a cold snap."),
            ("Flukes", "Rubbing, flashing, clamped fins and red or cloudy skin. Praziquantel is the usual treatment."),
            ("Bacterial ulcers", "Red, open sores on the body, usually from Aeromonas, following poor water quality or injury."),
            ("Swim bladder problems", "Floating or sinking, especially in round-bodied strains after dry food or cold water."),
            ("Ammonia stress", "Gasping at the surface and red gills in an undersized or overstocked tank or pond."),
        ],
        "medication": (
            "These fish tolerate salt and most common medications at standard doses. Treat on the real water volume, because "
            "underdosing a pond or large tank is a common reason treatment fails, and remember that medicines act more slowly "
            "in cold water."
        ),
        "quarantine": "Quarantine at the warm end of the normal range so hidden diseases show up during quarantine rather than in the main tank.",
    },
    "rainbow-killi": {
        "why": (
            "{name} is a rainbowfish, blue-eye or killifish: a surface or mid-water fish with bright colors that fade quickly "
            "when it is stressed or unwell. Color is therefore one of the best early warning signs. Many of these species "
            "come from clean, well-oxygenated streams, lakes and swamps and react poorly to built-up nitrate and dissolved waste."
        ),
        "problems": [
            ("Ich", "Spots show clearly on the fins of these slim fish; treat early."),
            ("Velvet", "A fine gold dust, clamped fins and fast breathing. Killifish are especially prone to it."),
            ("Columnaris", "White or grey patches on the mouth and back, often after shipping."),
            ("Fading color", "Dull color and clamped fins are often the first sign of stress or poor water, days before any visible disease."),
            ("Jumping", "Almost all of these fish jump. A tight lid prevents injuries and losses."),
        ],
        "medication": (
            "Most of these fish tolerate standard doses, but small species such as blue-eyes and killifish are often "
            "sensitive, so start at a half dose. Keep the lid closed during treatment."
        ),
        "quarantine": "Keep a tight lid and a few floating plants in quarantine so the fish settle and show their normal colors.",
    },
    "puffer": {
        "why": (
            "{name} is a puffer: it has no scales, a beak of continuously growing teeth and a strong appetite. Scaleless skin "
            "makes puffers sensitive to ammonia and medications, and the beak overgrows if the diet lacks hard-shelled food "
            "such as snails. Wild-caught puffers very often arrive with internal parasites."
        ),
        "problems": [
            ("Internal parasites", "Thinning behind the head, a hollow belly and white or stringy feces despite eating. Deworming is routine for new puffers."),
            ("Beak overgrowth", "Difficulty eating and a visibly long beak. Feed snails and shelled food; overgrown teeth may need trimming."),
            ("Ich", "Spots are very visible on puffer skin. Treat without copper and at reduced doses."),
            ("Bacterial skin infections", "Dark patches, red skin and fin damage after ammonia exposure."),
            ("Bloating", "Overfeeding rich foods causes swelling; puffers will eat far more than they need."),
        ],
        "medication": (
            "Use half doses of most medications on puffers and never copper. Praziquantel and a dewormer are often given "
            "during quarantine. Keep the hospital tank lid tight and the water spotless."
        ),
        "quarantine": "Deworm during quarantine with praziquantel, repeating the course if needed, and offer snails to check the beak and appetite.",
    },
    "micropredator": {
        "why": (
            "{name} is a small, shy micropredator that hunts live and frozen food. Most of its health problems come from not "
            "eating rather than from infection: in a busy tank with fast tankmates it can starve slowly. It shows stress "
            "through color, and washed-out colors and constant hiding are the first warning signs."
        ),
        "problems": [
            ("Slow starvation", "A thin body and a hollow belly. Feed live or frozen food close to where the fish hides."),
            ("Internal parasites", "Live foods collected from ponds can carry parasites; use cultured or frozen food."),
            ("Ich", "Spots show clearly on the fins. Treat at a reduced dose."),
            ("Bacterial infections", "Fin and skin damage that becomes infected in poor water."),
            ("Fighting injuries", "Males fight in small tanks. Torn fins and a male that stays dark and hidden need more space or separation."),
        ],
        "medication": "Small micropredators are sensitive to medications: start at a half dose and avoid copper.",
        "quarantine": "Offer cultured live or frozen foods such as daphnia, brine shrimp or bloodworms in quarantine and confirm the fish eats.",
    },
    "marine": {
        "why": (
            "{name} lives in water that is far more stable than most freshwater habitats, so it reacts quickly to swings in "
            "salinity, temperature and oxygen. Many marine aquarium fish are still wild-caught, and the journey from reef "
            "to store exposes them to stress, crowding and the parasites of every other fish in the chain. That is why "
            "most marine disease problems show up in the first four to six weeks after purchase."
        ),
        "problems": [
            ("Marine ich (Cryptocaryon irritans)", "Salt-grain white spots, fast breathing and scratching. It needs copper, therapeutic hyposalinity or the tank transfer method, and the display must stay fishless for about 76 days to break the cycle."),
            ("Marine velvet (Amyloodinium)", "A fine gold or grey dust, very fast breathing and hanging near the surface. Velvet can kill within one to two days; treat at the first sign."),
            ("Brooklynella and Uronema", "Thick mucus, peeling skin and red patches. Both are fast-moving and often follow shipping stress. A formalin bath is the usual first response."),
            ("Flukes", "Cloudy eyes, rubbing and pale skin. A freshwater dip with matched temperature and pH often shows the flukes dropping off."),
            ("Head and lateral line erosion", "Pitting around the face and along the lateral line, linked to poor diet, stray voltage and activated carbon dust. It usually improves after the cause is removed."),
        ],
        "medication": (
            "Copper, hyposalinity and formalin are effective marine treatments, but none of them belong in a reef display: "
            "corals, shrimp, snails and the live rock biofilm are killed or damaged. Treat fish in a separate hospital tank "
            "and match its temperature and salinity to the display before moving them."
        ),
        "quarantine": "Quarantine every new marine fish for four to six weeks; a copper or tank-transfer protocol is the standard method for catching ich and velvet.",
    },
}


from hub_schema import sp  # noqa: E402,F401  (re-exported)

SPECIES: dict[str, dict] = {}
PROFILES: dict[str, dict] = {}


def _load() -> None:
    import importlib
    import pkgutil
    from pathlib import Path
    here = Path(__file__).resolve().parent
    for mod in sorted(m.name for m in pkgutil.iter_modules([str(here)]) if m.name.startswith("hubdata_")):
        SPECIES.update(importlib.import_module(mod).SPECIES)
    for mod in sorted(m.name for m in pkgutil.iter_modules([str(here)]) if m.name.startswith("hubprof_")):
        PROFILES.update(importlib.import_module(mod).PROFILES)
    for mod in sorted(m.name for m in pkgutil.iter_modules([str(here)]) if m.name.startswith("hubext_")):
        for slug, (healthy, setup) in importlib.import_module(mod).EXTRA.items():
            PROFILES[slug] = {**PROFILES[slug], "healthy": healthy, "setup": setup}
    for mod in sorted(m.name for m in pkgutil.iter_modules([str(here)]) if m.name.startswith("hubmistake_")):
        for slug, text in importlib.import_module(mod).MISTAKE.items():
            PROFILES[slug] = {**PROFILES[slug], "mistake": text}
    for mod in sorted(m.name for m in pkgutil.iter_modules([str(here)]) if m.name.startswith("hubfirst_")):
        for slug, (first, breeding) in importlib.import_module(mod).FIRST.items():
            PROFILES[slug] = {**PROFILES[slug], "first": first, "breeding": breeding}


_load()
