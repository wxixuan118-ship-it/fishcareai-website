"""Task 5: Corydoras, plecos, otocinclus and scaleless catfish hub data."""
from hub_schema import sp

SPECIES = {
    # Corydoras
    "adolfo-cory": sp(
        "Corydoras adolfoi", "catfish-armored", (72, 79), (5.5, 7.0), (2, 12), 20, 2.0, "a group of at least six of its own species", "low", "avoid",
        "Adolfo cory comes from soft, acidic blackwater tributaries of the upper Rio Negro, and most aquarium stock is still wild-caught. It handles hard, alkaline tap water poorly, which often shows up as lethargy and clamped fins rather than a visible infection."),
    "bronze-cory": sp(
        "Corydoras aeneus", "catfish-armored", (72, 79), (6.0, 8.0), (2, 25), 20, 2.75, "a group of at least six", "low", "avoid",
        "Bronze cory is mass-bred and adapts to a wide range of water, which makes it one of the hardiest Corydoras. Its main weak point is the substrate: sharp gravel and rotting food erode the barbels quickly.",
        diseases=[("Red belly and fins", "Bronze corys flush red on the belly when ammonia or nitrite rises. Test the water before suspecting an infection.")]),
    "panda-cory": sp(
        "Corydoras panda", "catfish-armored", (68, 77), (6.0, 7.5), (2, 12), 20, 2.0, "a group of at least six", "low", "avoid",
        "Panda cory comes from cool, clear Andean foothill streams in Peru and does not like warm water. Kept above about 78°F for long periods it becomes lethargic and more prone to infection, so it is a poor match for discus or warm-water tanks.",
        diseases=[("Heat stress", "Pandas that rest motionless and breathe fast in warm summer tanks need cooler water and more surface movement.")]),
    "pygmy-cory": sp(
        "Corydoras pygmaeus", "catfish-armored", (72, 79), (6.0, 7.5), (2, 12), 10, 1.0, "a group of at least eight", "low", "avoid",
        "Pygmy cory is a tiny Corydoras that schools in open midwater rather than staying on the bottom. Its small body makes it very sensitive to medication overdoses, and it can be sucked into unguarded filter intakes.",
        diseases=[("Filter intake injuries", "Cover intakes with a sponge prefilter; trapped pygmy corys show torn fins and scraped skin.")]),
    "salt-and-pepper-cory": sp(
        "Corydoras habrosus", "catfish-armored", (72, 79), (6.0, 7.5), (2, 12), 10, 1.4, "a group of at least eight", "low", "avoid",
        "Salt and pepper cory is one of the dwarf Corydoras and comes from Venezuelan and Colombian streams. Its small size means the same medication dose hits it harder than larger corys, so measure carefully.",
        diseases=[("Losing out at feeding", "Dwarf corys get crowded out by larger bottom feeders. Drop small sinking food near their resting spot after lights out.")]),
    "sterbai-cory": sp(
        "Corydoras sterbai", "catfish-armored", (75, 82), (6.0, 7.6), (2, 15), 20, 2.6, "a group of at least six", "low", "avoid",
        "Sterbai cory tolerates warmer water than most Corydoras, which is why it is the usual choice for discus and ram tanks. It still needs clean sand and dislikes nitrate building up in a warm, heavily fed tank.",
        diseases=[("Warm-tank bacterial infections", "In warm discus tanks bacteria multiply quickly; red sores between the armor plates need fast water changes.")]),
    "sterbas-cory": sp(
        "Corydoras sterbai", "catfish-armored", (75, 82), (6.0, 7.6), (2, 15), 20, 2.6, "a group of at least six", "low", "avoid",
        "Sterba's cory is another common name for Corydoras sterbai, recognized by its orange pectoral fin spines and white-spotted dark body. Faded orange on the fins is one of the first signs that it is stressed or poorly fed.",
        diseases=[("Pale orange fins", "Orange pectoral spines that turn pale suggest poor diet or water. Vary the food with frozen bloodworms and quality sinking pellets.")]),
    # Plecos and relatives
    "bristlenose-pleco": sp(
        "Ancistrus sp.", "pleco", (72, 80), (6.5, 7.5), (2, 20), 30, 5.0, "a single male, or a pair in a larger tank", "low", "reduced",
        "Bristlenose pleco stays small and is captive-bred in large numbers, which makes it one of the easiest plecos to keep. It needs driftwood in the tank for fiber and as a surface to rasp.",
        diseases=[("Damaged bristles", "Males' bristles break in fights and on rough decor; they regrow if water stays clean.")]),
    "clown-pleco": sp(
        "Panaqolus maccus", "pleco", (73, 82), (6.5, 7.5), (2, 15), 20, 3.5, "a single fish or several in a tank with many caves", "low", "reduced",
        "Clown pleco is a wood-eating pleco: much of its diet is rasped driftwood, and it produces large amounts of fine wood waste. Without driftwood to chew it slowly loses condition, even if it eats wafers.",
        diseases=[("Malnutrition without wood", "A clown pleco with no driftwood develops a sunken belly within weeks. Always keep soft driftwood in the tank.")]),
    "common-pleco": sp(
        "Hypostomus plecostomus", "pleco", (72, 82), (6.5, 7.5), (4, 20), 150, 18.0, "a single fish per tank", "low", "reduced",
        "Common pleco is sold small but grows to 18 inches or more and produces huge amounts of waste. Most health problems come from being kept in a tank far too small for its adult size.",
        diseases=[("Outgrowing the tank", "Stunted growth, high nitrate and frayed fins all follow keeping an adult common pleco in a small tank.")]),
    "leopard-pleco": sp(
        "Pterygoplichthys gibbiceps", "pleco", (73, 82), (6.5, 7.5), (4, 20), 125, 18.0, "a single fish per tank", "low", "reduced",
        "Leopard pleco, also sold as sailfin pleco, grows to about 18 inches and needs a very large tank with strong filtration. It can survive short periods of low oxygen by gulping air, which sometimes hides poor water conditions.",
        diseases=[("Gulping air", "Occasional air gulps are normal for this species; frequent trips mean the water is low in oxygen or dirty.")]),
    "royal-pleco": sp(
        "Panaque nigrolineatus", "pleco", (72, 80), (6.5, 7.5), (2, 15), 125, 17.0, "a single fish per tank", "low", "reduced",
        "Royal pleco is a large wood-eating pleco with strong teeth that eats driftwood, vegetables and some prepared food. It is territorial with other plecos and needs a big, well-filtered tank with plenty of wood.",
        diseases=[("Wood deficiency", "Without driftwood the royal pleco's diet is incomplete. A sunken belly and pale color often follow.")]),
    "rubber-lip-pleco": sp(
        "Chaetostoma sp.", "pleco", (68, 75), (6.5, 7.8), (4, 15), 30, 5.0, "a single fish or a small group with many hiding spots", "low", "reduced",
        "Rubber lip pleco comes from cool, fast, oxygen-rich Andean streams. It suffers in warm, still tanks, and summer heat is one of the most common causes of decline.",
        no_heat=True, diseases=[("Heat stress", "Fast breathing and resting near the outflow in a warm tank. Increase flow and lower the temperature.")]),
    "otocinclus": sp(
        "Otocinclus spp.", "pleco", (72, 79), (6.0, 7.5), (2, 15), 20, 1.5, "a group of at least six", "none", "avoid",
        "Otocinclus are almost all wild-caught and often arrive half-starved after export. They need a mature tank with plenty of soft algae and biofilm, and many die in the first weeks from hunger rather than disease.",
        diseases=[("Post-import starvation", "A thin otocinclus with a hollow belly needs biofilm, blanched zucchini and algae wafers immediately.")]),
    "twig-catfish": sp(
        "Farlowella vittata", "pleco", (75, 80), (6.0, 7.5), (2, 15), 30, 8.0, "a single fish or a pair in a calm tank", "none", "avoid",
        "Twig catfish is a slow, stick-shaped grazer that needs a mature tank with algae and biofilm and peaceful tankmates. It is very sensitive to nitrate and medications, and to competition for food.",
        diseases=[("Slow starvation", "Twig catfish starve in tanks with active grazers. Watch the belly and feed algae wafers after dark.")]),
    # Scaleless and thorny catfish
    "asian-stone-catfish": sp(
        "Hara jerdoni", "catfish-naked", (64, 75), (6.5, 7.5), (4, 15), 10, 1.2, "a small group in a quiet tank", "none", "avoid",
        "Asian stone catfish is a tiny, camouflaged catfish from cool hill streams in India and Bangladesh. It eats mostly small live and frozen food and can starve in a community tank where faster fish take everything.",
        no_heat=True, diseases=[("Starvation in community tanks", "A thin stone catfish needs frozen bloodworms or daphnia placed near its hiding spot after dark.")]),
    "featherfin-catfish": sp(
        "Synodontis eupterus", "catfish-naked", (72, 79), (6.5, 7.5), (4, 15), 75, 8.0, "a single fish or a small group with several caves", "low", "reduced",
        "Featherfin catfish is a large-finned Synodontis from Africa that becomes more active after dark. It can live 15 years or more, and its tall dorsal fin is often nipped by tankmates.",
        diseases=[("Nipped dorsal fin", "The tall dorsal fin is a target for nippy fish; frayed edges can become infected in poor water.")]),
    "striped-raphael-catfish": sp(
        "Platydoras armatulus", "catfish-naked", (75, 81), (5.8, 7.5), (2, 20), 55, 8.0, "a single fish or a small group", "low", "reduced",
        "Striped raphael catfish is a thorny catfish with sharp spines and bony plates along its sides. It can make croaking sounds and lock its spines, which makes it easy to tangle in a net and difficult to remove.",
        diseases=[("Net tangling", "Never catch a raphael with a mesh net; use a container. Torn skin from tangling can become infected.")]),
}
