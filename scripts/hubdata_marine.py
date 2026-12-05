"""Task 4: marine and reef fish hub data."""
from hub_schema import sp

REEF = (1.023, 1.026)
FOWLR = (1.020, 1.025)
PH = (8.1, 8.4)

SPECIES = {
    "arc-eye-hawkfish": sp(
        "Paracirrhites arcatus", "marine", (72, 78), PH, None, 30, 5.0, "a single fish; one hawkfish per tank", "marine", "standard",
        "Arc-eye hawkfish is a perching ambush hunter that sits on rock tips and has no swim bladder, so resting on the rock all day is normal rather than a sign of weakness. It is one of the hardier reef fish but will eat small shrimp and crabs.",
        sg=REEF, diseases=[("Cloudy eye after a fall", "Hawkfish perch high and get knocked off by flow or other fish. A single cloudy eye usually follows an injury and clears with clean water.")]),
    "blue-damselfish": sp(
        "Chrysiptera cyanea", "marine", (72, 80), PH, None, 30, 3.0, "a single fish or one male with several females in a large tank", "marine", "standard",
        "Blue damselfish is tough and often used to cycle tanks, which is exactly why it is so often exposed to ammonia burns and parasites. It becomes territorial with age and injures newer, gentler fish.",
        sg=FOWLR, diseases=[("Fading color", "A blue damsel that turns dark or greyish is usually stressed by bullying, poor water or a new, larger tankmate.")]),
    "chalk-bass": sp(
        "Serranus tortugarum", "marine", (72, 78), PH, None, 30, 3.0, "a small group in a tank of 55 gallons or more", "marine", "standard",
        "Chalk bass is a peaceful Caribbean sea bass that tolerates its own kind and settles quickly when kept in a small group. Most problems come from shipping stress in its first weeks and from bullying by larger, aggressive fish.",
        sg=REEF),
    "coral-beauty": sp(
        "Centropyge bispinosa", "marine", (72, 78), PH, None, 70, 4.0, "a single dwarf angelfish per tank", "marine", "reduced",
        "Coral beauty is a dwarf angelfish that picks at rock all day and may nip large-polyp stony corals and clam mantles. Dwarf angels are known to be sensitive to copper, so many keepers prefer chloroquine phosphate or tank transfer for ich and velvet.",
        sg=REEF, diseases=[("Copper sensitivity", "Coral beauties often stop eating under full copper doses. Hold copper at the low end of the product's therapeutic range and watch appetite every day.")]),
    "firefish-goby": sp(
        "Nemateleotris magnifica", "marine", (72, 80), PH, None, 20, 3.0, "a single fish or a bonded pair", "marine", "reduced",
        "Firefish hovers close to its burrow and darts in at the first sign of danger. It is a notorious jumper, and the most common cause of death is not disease but a missing lid or a gap around equipment.",
        sg=REEF, diseases=[("Hiding and starvation", "A bullied firefish stays in its hole and stops feeding. Keep it with peaceful fish only and target-feed small frozen foods.")]),
    "lawnmower-blenny": sp(
        "Salarias fasciatus", "marine", (72, 80), PH, None, 30, 5.0, "a single fish per tank", "marine", "reduced",
        "Lawnmower blenny grazes hair algae from rock all day and starves in clean, young tanks where there is little to eat. Weight loss over a few weeks is far more common than infectious disease in this species.",
        sg=REEF, diseases=[("Starvation in a clean tank", "A hollow belly and pinched head mean the tank cannot feed it. Offer nori clipped to the rock and algae-based frozen foods.")]),
    "leopard-wrasse": sp(
        "Macropharyngodon meleagris", "marine", (72, 78), PH, None, 75, 6.0, "a single fish or one male with females in a large reef", "marine", "reduced",
        "Leopard wrasse sleeps buried in sand and needs a fine sand bed at least 2 inches deep. Shipping losses are high, and many fish only start eating after several weeks of copepods and small frozen foods; wrasses are generally sensitive to copper.",
        sg=REEF, diseases=[("Failure to feed after shipping", "Leopard wrasses often refuse prepared food for weeks. A mature tank with live copepods gives the best chance of survival.")]),
    "longnose-hawkfish": sp(
        "Oxycirrhites typus", "marine", (72, 78), PH, None, 30, 5.0, "a single fish per tank", "marine", "standard",
        "Longnose hawkfish perches on gorgonians and rock tips and will eat small shrimp. It is usually hardy and accepts frozen foods, but its long snout makes it vulnerable to mouth injuries from jumping or hitting the glass.",
        sg=REEF, diseases=[("Snout injuries", "A scraped or red snout usually comes from jumping or a startled dash into rock; keep the lid closed and the lights off when netting.")]),
    "moorish-idol": sp(
        "Zanclus cornutus", "marine", (75, 80), PH, None, 180, 9.0, "a single fish in a very large, mature tank", "marine", "reduced",
        "Moorish idol is one of the most difficult reef fish to keep. Many specimens refuse food after collection and decline slowly, and only experienced keepers with very large, mature systems succeed with it.",
        sg=REEF, diseases=[("Refusing food", "Most moorish idol losses come from starvation after import. Offer sponge-based foods, mysis and clam on the half shell and buy only fish seen eating.")]),
    "niger-triggerfish": sp(
        "Odonus niger", "marine", (72, 80), PH, None, 125, 10.0, "a single trigger with robust tankmates", "marine", "standard",
        "Niger triggerfish is among the calmer triggers but still grows large, rearranges rock and eats invertebrates. It is generally hardy; most problems come from injuries in crowded tanks and poor water in undersized systems.",
        sg=FOWLR, diseases=[("Overgrown teeth", "Triggerfish teeth grow continuously. Feed hard foods such as shell-on shrimp and clams to keep them worn.")]),
    "orchid-dottyback": sp(
        "Pseudochromis fridmani", "marine", (72, 80), PH, None, 20, 3.0, "a single fish per tank", "marine", "standard",
        "Orchid dottyback is widely available captive-bred and is one of the hardiest small reef fish. Captive-bred fish carry far fewer parasites than wild-caught ones, but it can bully similar-sized, peaceful fish.",
        sg=REEF),
    "pajama-cardinalfish": sp(
        "Sphaeramia nematoptera", "marine", (72, 80), PH, None, 30, 3.5, "a small group in a peaceful tank", "marine", "standard",
        "Pajama cardinalfish is slow-moving and most active at dusk, and it is easily outcompeted at feeding time by faster fish. It is usually hardy once it settles in a quiet, peaceful tank.",
        sg=REEF, diseases=[("Losing out at feeding", "Slow cardinals lose weight in tanks with fast eaters. Feed near their hiding spot and when the lights dim.")]),
    "porcupine-puffer": sp(
        "Diodon holocanthus", "marine", (72, 78), PH, None, 180, 15.0, "a single puffer with robust, non-nipping tankmates", "marine", "avoid",
        "Porcupine puffer has no scales and a beak that grows continuously, so hard-shelled food is essential. It is very sensitive to copper, and it should never be made to inflate by netting it out of the water.",
        sg=FOWLR, diseases=[("Beak overgrowth", "A puffer that struggles to eat may have an overgrown beak. Feed clams, mussels and crab legs in the shell; severe cases need trimming under sedation.")]),
    "purple-firefish": sp(
        "Nemateleotris decora", "marine", (72, 80), PH, None, 20, 3.5, "a single fish or a bonded pair", "marine", "reduced",
        "Purple firefish behaves much like the common firefish: it hovers near a bolt hole and jumps when frightened. It is peaceful and easily bullied, and stress from aggressive tankmates is the usual start of disease.",
        sg=REEF),
    "royal-gramma": sp(
        "Gramma loreto", "marine", (72, 80), PH, None, 30, 3.0, "a single fish; several only in a large tank with many caves", "marine", "standard",
        "Royal gramma is a hardy Caribbean basslet that claims a cave and defends it. It is reef-safe and usually trouble-free; problems almost always follow new, unquarantined additions.",
        sg=REEF),
    "six-line-wrasse": sp(
        "Pseudocheilinus hexataenia", "marine", (72, 80), PH, None, 30, 3.0, "a single fish per tank", "marine", "reduced",
        "Six-line wrasse hunts pests such as flatworms and pyramid snails but can become aggressive toward newer, peaceful fish. Like most wrasses it sleeps in a mucus cocoon or in the rock and is sensitive to copper.",
        sg=REEF),
    "snowflake-moray": sp(
        "Echidna nebulosa", "marine", (72, 80), PH, None, 75, 24.0, "a single eel with fish too large to swallow", "marine", "avoid",
        "Snowflake moray has scaleless skin and is sensitive to copper, so it should never share a copper-treated hospital tank. It is an escape artist that can push through small gaps, and many losses come from eels found outside the tank.",
        sg=FOWLR, diseases=[("Escape and drying out", "Close every gap in the lid, including plumbing holes. An eel found outside the tank should be returned immediately; some recover.")]),
    "spanish-hogfish": sp(
        "Bodianus rufus", "marine", (72, 80), PH, None, 125, 16.0, "a single fish with robust tankmates", "marine", "reduced",
        "Spanish hogfish is a large, active wrasse that eats crustaceans, snails and small fish. It grows quickly and becomes aggressive in tanks that are too small, which leads to injuries for both it and its tankmates.",
        sg=FOWLR),
    "tailspot-blenny": sp(
        "Ecsenius stigmatura", "marine", (72, 80), PH, None, 20, 2.5, "a single fish per tank", "marine", "reduced",
        "Tailspot blenny is a small grazing blenny that perches in rock holes and picks at film algae. It needs a mature tank with plenty of growth and is sensitive to strong medications.",
        sg=REEF),
}
