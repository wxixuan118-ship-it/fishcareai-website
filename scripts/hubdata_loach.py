"""Task 6: loaches, hillstream loaches, knifefish, rope fish and bichir hub data."""
from hub_schema import sp

SPECIES = {
    "dwarf-chain-loach": sp(
        "Ambastaia sidthimunki", "loach", (77, 82), (6.5, 7.5), (4, 12), 30, 2.2, "a group of at least six", "none", "reduced",
        "Dwarf chain loach is a small, active loach that swims in midwater as well as on the bottom and is listed as endangered in the wild. Almost all fish in the trade are now farm-bred; they are still prone to ich in the first weeks after purchase.",
        diseases=[("Snail-free hunger", "Dwarf chain loaches readily eat small snails, but in a tank without them they need sinking foods and frozen bloodworms to keep weight.")]),
    "horseface-loach": sp(
        "Acantopsis dialuzona", "loach", (75, 82), (6.0, 7.5), (2, 12), 55, 8.0, "a single fish or a small group", "none", "reduced",
        "Horseface loach spends much of the day buried in sand with only its eyes showing. A deep bed of soft sand is essential; on gravel it scratches its skin and loses its barbels quickly.",
        diseases=[("Skin abrasion on gravel", "Red, scraped patches on the head and belly in a gravel tank. Switch to fine, rounded sand.")]),
    "pakistani-loach": sp(
        "Botia almorhae", "loach", (75, 81), (6.5, 7.5), (4, 12), 55, 4.5, "a group of at least five", "none", "reduced",
        "Pakistani loach, also called yo-yo loach, is an active, noisy loach that clicks and squabbles within its group. Kept in a group that is too small it turns its aggression on tankmates and becomes stressed itself.",
        diseases=[("Group stress", "A pakistani loach kept alone or in pairs hides, loses its pattern and nips other fish.")]),
    "skunk-loach": sp(
        "Yasuhikotakia morleti", "loach", (75, 82), (6.5, 7.5), (4, 12), 30, 4.0, "a group of five or more, or a single fish with robust tankmates", "none", "reduced",
        "Skunk loach is one of the more aggressive small loaches and can harass slow or long-finned fish. Injuries are common on both the loach and its tankmates in crowded tanks without enough caves.",
        diseases=[("Fighting injuries", "Torn fins and bitten skin from squabbles. More caves and a larger group spread aggression out.")]),
    "panda-loach": sp(
        "Yaoshanicus arcus", "hillstream", (68, 75), (6.5, 7.5), (4, 12), 20, 1.5, "a small group in a mature, high-flow tank", "none", "avoid",
        "Panda loach is a tiny hillstream loach from cool, fast streams in southern China. It is delicate in the first weeks after import and needs a mature tank with plenty of biofilm, strong flow and cool water.",
        diseases=[("Loss after import", "New panda loaches often die in the first two weeks. Add them only to a mature tank with grown-in biofilm.")]),
    "reticulated-hillstream-loach": sp(
        "Sewellia lineolata", "hillstream", (68, 75), (6.5, 7.5), (4, 12), 30, 2.5, "a small group with plenty of rocks", "none", "avoid",
        "Reticulated hillstream loach grazes algae and biofilm from rocks in fast, cool water. Its flattened body grips surfaces in strong current, and it struggles in the warm, still tanks typical of community setups.",
        diseases=[("Warm-water decline", "Pale color and fast breathing in summer usually mean the tank is too warm. Add flow and keep it under 75°F.")]),
    "black-ghost-knifefish": sp(
        "Apteronotus albifrons", "knife-eel", (75, 82), (6.0, 8.0), (2, 15), 125, 18.0, "a single fish per tank", "none", "avoid",
        "Black ghost knifefish senses its surroundings with a weak electric field and is very sensitive to poor water and medications. It needs a long tank with a tube to hide in and should be fed after dark.",
        diseases=[("Medication sensitivity", "Black ghosts are known to react badly to many treatments. Use half doses and keep the lights low during treatment.")]),
    "rope-fish": sp(
        "Erpetoichthys calabaricus", "knife-eel", (75, 82), (6.5, 7.5), (4, 15), 75, 15.0, "a small group of its own kind", "low", "reduced",
        "Rope fish is an ancient air-breathing fish related to bichirs. It needs access to the surface to breathe and a tight lid, because it escapes through very small gaps and can survive out of water only briefly.",
        diseases=[("Escape and dehydration", "Rope fish often escape through filter cutouts. Dry, scraped skin needs clean water and close watching for infection.")]),
    "senegal-bichir": sp(
        "Polypterus senegalus", "knife-eel", (77, 82), (6.5, 7.5), (4, 15), 75, 12.0, "a single fish or a group with no fish small enough to eat", "low", "reduced",
        "Senegal bichir is a primitive, air-breathing fish that can live 15 years or more. It has thick, bony scales and lungs, so it rises to gulp air regularly; a bichir that cannot reach the surface can drown.",
        diseases=[("Surface access", "Bichirs must reach the surface to breathe. A crowded surface or a water level too close to the lid can be dangerous.")]),
}
