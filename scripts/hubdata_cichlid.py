"""Task 8: Rift Lake cichlids and American / West African cichlids."""
from hub_schema import sp

MALAWI_PH = (7.6, 8.6)
TANG_PH = (7.8, 9.0)

SPECIES = {
    # Rift Lake
    "blue-dolphin-cichlid": sp(
        "Cyrtocara moorii", "cichlid-rift", (76, 82), MALAWI_PH, (6, 15), 75, 9.0, "one male with several females", "moderate", "standard",
        "Blue dolphin cichlid is a calm Malawi cichlid that sifts sand for food and develops a large forehead hump with age. It is slow-growing and peaceful, so it gets bullied by aggressive mbuna, which leads to stress and injuries.",
        diseases=[("Bullying by mbuna", "Torn fins and hiding when kept with aggressive rock-dwelling cichlids. Choose calmer tankmates.")]),
    "electric-yellow-cichlid": sp(
        "Labidochromis caeruleus", "cichlid-rift", (75, 82), MALAWI_PH, (6, 15), 55, 4.0, "a group with more females than males among other mbuna", "moderate", "standard",
        "Electric yellow cichlid is one of the gentler mbuna and eats more small invertebrates than most of its relatives, but it still needs a mostly plant-based diet. Its bright yellow fades quickly with stress, poor diet or bullying.",
        diseases=[("Dull yellow color", "Faded yellow usually means stress, a poor diet or bullying; a sudden change can also precede bloat.")]),
    "frontosa-cichlid": sp(
        "Cyphotilapia frontosa", "cichlid-rift", (75, 80), TANG_PH, (10, 20), 180, 13.0, "a colony with one male and several females in a large tank", "moderate", "standard",
        "Frontosa is a large, slow-growing Lake Tanganyika cichlid that can live more than 20 years. It is sensitive to sudden changes in water chemistry and to low oxygen, and it is easily stressed by fast, aggressive tankmates.",
        diseases=[("Low oxygen in deep tanks", "Fast breathing near the surface in a large, warm tank. Increase surface movement and keep the temperature stable.")]),
    "julidochromis": sp(
        "Julidochromis regani", "cichlid-rift", (75, 80), TANG_PH, (10, 20), 30, 4.5, "a bonded pair with plenty of rocky caves", "moderate", "standard",
        "Julidochromis is a Lake Tanganyika rock-dweller that lives in pairs in rocky crevices and swims along rock surfaces, often upside down. Breeding pairs defend their caves fiercely, and fights with other cave-dwellers are a common source of injury.",
        diseases=[("Cave fighting", "Bitten fins and split lips in tanks without enough rocky crevices for each pair.")]),
    "leleupi-cichlid": sp(
        "Neolamprologus leleupi", "cichlid-rift", (75, 81), TANG_PH, (10, 20), 30, 4.0, "a single fish or a bonded pair", "moderate", "standard",
        "Leleupi is a small, bright orange Lake Tanganyika cichlid that lives among rocks. Its color depends heavily on diet and stress: color-enhancing foods and stable water keep it bright, while a pale leleupi is usually stressed.",
        diseases=[("Faded orange color", "A washed-out leleupi needs better diet, more hiding places or more stable water.")]),
    "red-empress-cichlid": sp(
        "Protomelas taeniolatus", "cichlid-rift", (76, 82), MALAWI_PH, (6, 15), 75, 6.0, "one male with several females", "moderate", "standard",
        "Red empress is a Malawi haplochromine cichlid whose males show bright red, blue and yellow. Males color up fully only when they are dominant and settled, so a dull male often signals stress or bullying.",
        diseases=[("Dominance stress", "Subordinate males stay dull and hide; they are often the first to develop infections or bloat.")]),
    "tropheus-cichlid": sp(
        "Tropheus moorii", "cichlid-rift", (76, 81), TANG_PH, (10, 20), 75, 5.0, "a large group of 12 or more", "moderate", "standard",
        "Tropheus is an algae grazer from Lake Tanganyika with a long gut that needs a low-protein, vegetable-based diet. It is especially prone to bloat when fed protein-rich foods, and it is very aggressive in small groups.",
        diseases=[("Bloat from rich food", "Tropheus bloat follows protein-heavy foods, stress and overcrowding. Feed spirulina-based food sparingly and act quickly on any swelling.")]),
    # American and West African
    "blood-parrot-cichlid": sp(
        "", "cichlid-american", (76, 80), (6.5, 7.5), (4, 15), 55, 8.0, "a small group with other peaceful, robust fish", "moderate", "standard",
        "Blood parrot cichlid is a man-made hybrid with a small, fixed mouth that cannot close fully, so it struggles with large or hard food. Many are dyed or tattooed, which is stressful and can make them more vulnerable to infection.",
        diseases=[("Feeding difficulty", "Its small mouth limits what it can eat. Feed small, soft pellets and watch that every fish gets enough.")]),
    "checkerboard-cichlid": sp(
        "Dicrossus filamentosus", "cichlid-american", (77, 84), (4.5, 6.5), (1, 6), 30, 3.5, "a pair or one male with several females", "none", "reduced",
        "Checkerboard cichlid is a soft-water dwarf cichlid from the Rio Negro and Orinoco basins. It does poorly in hard or alkaline water and is sensitive to nitrate and medications.",
        diseases=[("Hard water stress", "Pale color, hiding and refusing food in hard, alkaline water. Use soft water and dim lighting.")]),
    "chocolate-cichlid": sp(
        "Hypselecara temporalis", "cichlid-american", (77, 84), (5.5, 7.0), (2, 12), 75, 12.0, "a pair in a large tank", "low", "standard",
        "Chocolate cichlid is a large, relatively calm South American cichlid. It is prone to hole in the head when nitrate builds up, and it needs soft, slightly acidic water to show its best colors.",
        diseases=[("Head pitting", "Small pits on the head that grow slowly. Lower nitrate and vary the diet.")]),
    "eartheater-cichlid": sp(
        "Geophagus altifrons", "cichlid-american", (79, 86), (5.5, 7.5), (2, 12), 75, 10.0, "a group of five or more in a large tank", "low", "standard",
        "Eartheater cichlids sift mouthfuls of sand for food and need a fine sand bed. They are sensitive to nitrate and prone to intestinal flagellates and hole in the head, so frequent water changes matter.",
        diseases=[("Damaged gill rakers", "Sharp gravel damages the gills and mouth during sand-sifting. Use only fine, smooth sand.")]),
    "firemouth-cichlid": sp(
        "Thorichthys meeki", "cichlid-american", (75, 86), (6.5, 8.0), (8, 15), 30, 6.0, "a pair or a single fish with similar-sized tankmates", "moderate", "standard",
        "Firemouth cichlid flares its red throat to threaten rivals instead of fighting outright. It is hardy, but breeding pairs become territorial and injuries rise in tanks without clear boundaries.",
        diseases=[("Breeding aggression", "Torn fins on tankmates during spawning. Rocks and wood that break up lines of sight reduce fights.")]),
    "flowerhorn-cichlid": sp(
        "", "cichlid-american", (80, 86), (7.0, 8.0), (6, 20), 75, 14.0, "a single fish per tank", "moderate", "standard",
        "Flowerhorn cichlid is a hybrid bred for its large forehead hump. It is very aggressive, usually kept alone, and prone to hole in the head when nitrate rises or the diet is poor.",
        diseases=[("Head hump problems", "Pitting or lesions on the hump are usually hole in the head; lower nitrate and remove carbon.")]),
    "kribensis": sp(
        "Pelvicachromis pulcher", "cichlid-american", (75, 80), (6.0, 7.5), (2, 12), 30, 4.0, "a pair", "low", "standard",
        "Kribensis is a West African dwarf cichlid that breeds readily in aquariums. Pairs become very protective of their caves and fry, and injuries to tankmates are common during breeding.",
        diseases=[("Fry-guarding aggression", "Tankmates with torn fins during breeding. Provide plenty of caves and space.")]),
    "laetacara-araguaiae": sp(
        "Laetacara araguaiae", "cichlid-american", (75, 82), (6.0, 7.5), (2, 12), 30, 3.0, "a pair", "low", "reduced",
        "Laetacara araguaiae is a peaceful South American dwarf cichlid from the Araguaia River basin in Brazil. It is sensitive to nitrate and does best in soft water with plenty of plants and cover.",
        diseases=[("Stress coloration", "Dark blotches and hiding usually mean stress or poor water.")]),
    "red-terror-cichlid": sp(
        "Mesoheros festae", "cichlid-american", (75, 80), (6.5, 8.0), (6, 15), 125, 15.0, "a single fish or a pair in a very large tank", "moderate", "standard",
        "Red terror cichlid is one of the most aggressive large cichlids. Females show the brightest colors, and fights between a pair or with tankmates are a common source of serious injury.",
        diseases=[("Serious bite wounds", "Deep bites from a mate can become infected; a divider may be needed.")]),
    "severum-cichlid": sp(
        "Heros severus", "cichlid-american", (77, 84), (6.0, 7.5), (2, 15), 55, 8.0, "a single fish or a pair", "low", "standard",
        "Severum is a relatively calm South American cichlid that eats a lot of plant matter. It is prone to hole in the head and intestinal flagellates when nitrate is high or the diet lacks vegetables.",
        diseases=[("Intestinal flagellates", "White, stringy feces and appetite loss. Metronidazole is the usual treatment.")]),
    "texas-cichlid": sp(
        "Herichthys cyanoguttatus", "cichlid-american", (68, 82), (6.5, 8.0), (8, 20), 75, 11.0, "a single fish or a pair", "moderate", "standard",
        "Texas cichlid is the only cichlid native to the United States and tolerates a wide range of temperatures. It is aggressive and digs constantly, so injuries and stressed tankmates are its typical problems.",
        diseases=[("Digging stress", "Uprooted decor and stressed tankmates. Anchor rocks and keep it with robust fish.")]),
}
