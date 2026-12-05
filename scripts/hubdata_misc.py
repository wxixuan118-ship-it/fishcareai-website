"""Task 9: labyrinth fish, livebearers, cyprinids, goldfish/koi, rainbowfish/killifish, puffers, arowana, badis."""
from hub_schema import sp

SPECIES = {
    # Labyrinth fish
    "betta-fish": sp(
        "Betta splendens", "labyrinth", (76, 82), (6.5, 7.5), (2, 15), 5, 2.5, "a single male; never two males together", "moderate", "reduced",
        "Betta fish is often sold in cups and kept in tiny, unheated bowls, which is the root of most betta illness. Long-finned show strains carry heavy fins that tear and rot easily, and a betta kept below about 76°F becomes lethargic and prone to infection.",
        diseases=[("Fin biting and tail rot", "Fins that shorten suddenly with clean, bitten edges are often self-inflicted from stress; ragged, dark edges point to fin rot.")]),
    "betta-imbellis": sp(
        "Betta imbellis", "labyrinth", (75, 80), (6.0, 7.0), (2, 10), 10, 2.0, "a pair or a small group in a planted tank", "low", "reduced",
        "Betta imbellis, the peaceful betta, is a wild betta species from soft, tannin-stained water in Malaysia and Thailand. It is much more tolerant of its own kind than the domestic betta but still sensitive to hard water and poor water quality.",
        diseases=[("Hard water stress", "Dull colors and clamped fins in hard, alkaline water. Leaf litter and soft water help.")]),
    "dwarf-gourami": sp(
        "Trichogaster lalius", "labyrinth", (75, 82), (6.0, 7.5), (4, 12), 10, 3.5, "a single male or a male with females", "low", "standard",
        "Dwarf gourami is badly affected by dwarf gourami iridovirus (DGIV), an untreatable virus common in mass-bred stock. Buy from a seller who quarantines, and isolate any dwarf gourami that loses color, stops eating and develops sores.",
        diseases=[("Dwarf gourami iridovirus", "Loss of color, lethargy, swollen belly and sores, with no response to treatment. There is no cure; remove the fish to protect others.")]),
    "giant-gourami": sp(
        "Osphronemus goramy", "labyrinth", (72, 82), (6.5, 8.0), (4, 20), 250, 24.0, "a single fish in a very large tank", "moderate", "standard",
        "Giant gourami is sold small but grows to 2 feet or more and lives for decades. It is hardy, eats plants and vegetables, and most of its health problems come from being kept in a tank far too small.",
        qt=100, diseases=[("Stunting in small tanks", "A giant gourami kept in a small tank grows poorly and suffers from high nitrate and fin damage.")]),
    "paradise-fish": sp(
        "Macropodus opercularis", "labyrinth", (61, 79), (6.0, 8.0), (5, 20), 20, 3.0, "a single male or a male with females", "moderate", "standard",
        "Paradise fish tolerates cool water and can live without a heater in a warm room. It is hardy but aggressive toward small or long-finned fish and other paradise fish, so injuries are a more common issue than infections.",
        diseases=[("Male fighting injuries", "Two males in one tank fight until one is badly injured.")]),
    "pearl-gourami": sp(
        "Trichopodus leerii", "labyrinth", (77, 82), (6.0, 7.5), (2, 12), 30, 4.5, "a single male with females or a small group", "low", "standard",
        "Pearl gourami is a calm, hardy gourami whose males develop a bright orange throat. It does best in a planted tank with peaceful tankmates and suffers when kept with fin-nippers.",
        diseases=[("Nipped feelers", "Its long ventral feelers are a target for nippy fish; damage can become infected.")]),
    "sparkling-gourami": sp(
        "Trichopsis pumila", "labyrinth", (72, 81), (6.0, 7.5), (2, 12), 10, 1.5, "a small group in a planted tank", "low", "reduced",
        "Sparkling gourami is a tiny croaking gourami that makes audible clicking sounds. It is shy and easily outcompeted, and it is sensitive to medication doses meant for larger fish.",
        diseases=[("Losing out at feeding", "Tiny gouramis get crowded out by faster fish. Feed small foods near plants where they hide.")]),
    "thick-lipped-gourami": sp(
        "Trichogaster labiosa", "labyrinth", (72, 82), (6.0, 7.5), (4, 15), 20, 3.5, "a single male or a male with females", "low", "standard",
        "Thick-lipped gourami is a calm, hardy relative of the dwarf gourami and is generally less affected by disease. It does best in a quiet, planted tank with gentle tankmates.",
        diseases=[("Stress from busy tanks", "Hiding and faded color among active or nippy fish.")]),
    # Livebearers
    "endlers-livebearer": sp(
        "Poecilia wingei", "livebearer", (75, 82), (7.0, 8.0), (10, 25), 10, 1.0, "a group with more females than males", "moderate", "standard",
        "Endler's livebearer is a small, colorful relative of the guppy that breeds very quickly. Overcrowding from uncontrolled breeding is a common cause of poor water and disease.",
        diseases=[("Overcrowding", "Population booms lead to poor water and stress; plan for removing fry.")]),
    "molly": sp(
        "Poecilia sphenops", "livebearer", (75, 82), (7.5, 8.5), (15, 30), 20, 4.0, "a group with more females than males", "high", "standard",
        "Molly prefers hard, alkaline water and tolerates brackish conditions. It is the classic shimmies fish: in soft, acidic or cool water it rocks in place, stops eating and becomes prone to infection.",
        diseases=[("Shimmies", "Rocking in place. Raise hardness and pH and keep the water warm.")]),
    "sailfin-molly": sp(
        "Poecilia latipinna", "livebearer", (75, 82), (7.5, 8.5), (15, 30), 30, 5.0, "a group with more females than males", "high", "standard",
        "Sailfin molly is a large molly whose males carry a tall dorsal fin. It comes from coastal and brackish waters, needs hard water and grows larger than most livebearers, so it needs more space than common mollies.",
        diseases=[("Damaged sailfin", "Torn dorsal fins in crowded tanks or with fin-nippers.")]),
    "platy": sp(
        "Xiphophorus maculatus", "livebearer", (72, 78), (7.0, 8.3), (10, 25), 20, 2.5, "a group with more females than males", "moderate", "standard",
        "Platy is one of the hardiest livebearers and adapts to a wide range of water. It breeds readily, and overcrowding is the usual cause of declining water quality and disease.",
        diseases=[("Overpopulation", "Fry boom raises waste; plan rehoming or separation.")]),
    "swordtail": sp(
        "Xiphophorus hellerii", "livebearer", (72, 79), (7.0, 8.3), (12, 30), 30, 5.5, "a group with more females than males", "moderate", "standard",
        "Swordtail is an active livebearer whose males carry a long, sword-shaped tail extension. Males can be aggressive to each other, and jumping is common, so a lid matters.",
        diseases=[("Damaged sword", "The sword tears in fights and on decor; frayed edges can become infected.")]),
    "pike-livebearer": sp(
        "Belonesox belizanus", "livebearer", (75, 86), (7.0, 8.5), (10, 25), 55, 8.0, "a single fish or a carefully managed group", "moderate", "standard",
        "Pike livebearer is a predatory livebearer that eats other fish and is cannibalistic toward its own young. Live feeder fish bring parasites, so quarantine feeders or train it onto frozen foods.",
        diseases=[("Feeder-fish infections", "Parasites and bacteria from live feeders. Quarantine feeders before use.")]),
    # Cyprinids and relatives
    "bala-shark": sp(
        "Balantiocheilos melanopterus", "cyprinid", (72, 82), (6.5, 7.8), (5, 12), 125, 13.0, "a group of at least five", "moderate", "standard",
        "Bala shark is a fast, skittish schooling fish that grows to over a foot long. It jumps and crashes into glass when startled, and injuries are common in tanks that are too small.",
        diseases=[("Panic injuries", "Scraped snouts and split fins from crashing into glass in small tanks.")]),
    "black-ruby-barb": sp(
        "Pethia nigrofasciata", "cyprinid", (72, 79), (6.0, 7.5), (4, 12), 30, 2.5, "a group of at least six", "moderate", "standard",
        "Black ruby barb males turn deep ruby red in breeding color. It is a calm barb that shows stress quickly through faded color.",
        diseases=[("Faded breeding color", "Males that lose their red usually point to stress or poor diet.")]),
    "blue-danio": sp(
        "Danio kerri", "cyprinid", (72, 79), (6.5, 7.5), (4, 12), 20, 2.0, "a group of at least six", "moderate", "standard",
        "Blue danio is an active, hardy danio that needs open swimming space and good oxygen. It is rarely ill in a well-kept tank; most problems come from jumping and from overfeeding.",
        diseases=[("Jumping", "Danios jump readily. Keep a lid on.")]),
    "checkered-barb": sp(
        "Oliotius oligolepis", "cyprinid", (72, 79), (6.0, 7.5), (4, 12), 20, 2.0, "a group of at least six", "moderate", "standard",
        "Checkered barb is a small, peaceful barb with a checkerboard pattern. It is hardy, and its bold pattern dulls quickly when stressed.",
        diseases=[("Stress fading", "Pale pattern and clamped fins usually mean stress or poor water.")]),
    "cherry-barb": sp(
        "Puntius titteya", "cyprinid", (73, 81), (6.0, 7.5), (4, 15), 20, 2.0, "a group of at least six", "moderate", "standard",
        "Cherry barb is a peaceful, hardy barb whose males turn bright red. It is rarely aggressive, and dull red color in males is often the first sign of stress.",
        diseases=[("Faded red color", "Males lose their red when stressed or poorly fed.")]),
    "chinese-algae-eater": sp(
        "Gyrinocheilus aymonieri", "cyprinid", (68, 80), (6.0, 8.0), (5, 20), 55, 10.0, "a single fish per tank", "moderate", "standard",
        "Chinese algae eater is a suckermouth fish that becomes territorial with age and may latch onto the sides of flat-bodied fish to feed on their slime coat. Those wounds can become infected on its tankmates.",
        diseases=[("Attacks on tankmates", "Round sores on angelfish, discus or gouramis. Remove the algae eater.")]),
    "fireline-devario": sp(
        "Devario sp.", "cyprinid", (72, 79), (6.5, 7.5), (4, 15), 30, 3.0, "a group of at least six", "moderate", "standard",
        "Fireline devario is an active, fast-swimming devario with a bright orange-red stripe. It needs open swimming space and strong oxygenation, and it jumps when startled.",
        diseases=[("Jumping", "Devarios jump readily. Keep a tight lid.")]),
    "gold-barb": sp(
        "Barbodes semifasciolatus", "cyprinid", (64, 75), (6.0, 8.0), (5, 19), 30, 3.0, "a group of at least six", "moderate", "standard",
        "Gold barb tolerates cooler water than most barbs and is hardy. It does well in an unheated room-temperature tank, and warm water shortens its life.",
        diseases=[("Heat stress", "Fast breathing and lethargy in warm tanks. Keep it cool.")]),
    "pearl-danio": sp(
        "Danio albolineatus", "cyprinid", (68, 77), (6.5, 7.5), (5, 12), 20, 2.4, "a group of at least six", "moderate", "standard",
        "Pearl danio is an active, shimmering danio that prefers slightly cooler water. It is hardy, and its main risks are jumping and stress in small groups.",
        diseases=[("Jumping", "Keep a lid on.")]),
    "rainbow-shark": sp(
        "Epalzeorhynchos frenatum", "cyprinid", (72, 79), (6.5, 7.5), (5, 12), 55, 6.0, "a single fish per tank", "moderate", "standard",
        "Rainbow shark is a territorial bottom-dweller that defends a cave and chases other bottom fish. Two in one tank usually fight, causing injuries.",
        diseases=[("Territorial fights", "Torn fins from fights with other rainbow sharks or red-tail sharks.")]),
    "rosy-barb": sp(
        "Pethia conchonius", "cyprinid", (64, 77), (6.0, 8.0), (5, 19), 30, 4.0, "a group of at least six", "moderate", "standard",
        "Rosy barb is a hardy subtropical barb that tolerates cooler water. It can nip slow, long-finned fish, and males lose their rosy color when stressed.",
        diseases=[("Fin nipping", "Torn fins on tankmates in small groups.")]),
    "scissortail-rasbora": sp(
        "Rasbora trilineata", "cyprinid", (72, 79), (6.0, 7.5), (2, 12), 30, 4.0, "a group of at least six", "moderate", "standard",
        "Scissortail rasbora is an active, peaceful schooling fish whose tail flicks like scissors. It needs open swimming space and jumps when startled.",
        diseases=[("Jumping", "Keep a lid on.")]),
    "siamese-algae-eater": sp(
        "Crossocheilus oblongus", "cyprinid", (75, 80), (6.5, 8.0), (5, 20), 30, 6.0, "a single fish or a small group", "moderate", "standard",
        "Siamese algae eater is one of the best algae eaters in planted tanks. It is hardy but jumps, and it needs good oxygen and plenty of grazing surfaces.",
        diseases=[("Jumping", "Keep a lid on.")]),
    "spanner-barb": sp(
        "Barbodes lateristriga", "cyprinid", (72, 79), (6.0, 7.5), (4, 15), 55, 7.0, "a group of at least six", "moderate", "standard",
        "Spanner barb is a larger barb with a distinctive spanner-shaped pattern. It is generally peaceful but grows large and needs a big tank.",
        diseases=[("Crowding stress", "A group kept in a small tank loses color and becomes prone to infection.")]),
    "tiger-barb": sp(
        "Puntigrus tetrazona", "cyprinid", (72, 80), (6.0, 7.5), (4, 12), 30, 3.0, "a group of at least six", "moderate", "standard",
        "Tiger barb is hardy and active but notorious for fin nipping, especially in groups of fewer than six. Nipping injuries on both the barbs and their tankmates are its most common problem.",
        diseases=[("Fin nipping", "Torn fins on long-finned tankmates.")]),
    "tinfoil-barb": sp(
        "Barbonymus schwanenfeldii", "cyprinid", (72, 79), (6.5, 7.5), (4, 12), 150, 13.0, "a group of at least five", "moderate", "standard",
        "Tinfoil barb grows to over a foot and needs a very large tank. It is hardy, but crowding in a small tank leads to stress, injuries and poor water.",
        diseases=[("Outgrowing the tank", "Stunting and poor water in small tanks.")]),
    # Coldwater
    "goldfish": sp(
        "Carassius auratus", "coldwater", (64, 74), (7.0, 8.0), (6, 18), 40, 8.0, "a small group in a large tank", "high", "standard",
        "Goldfish produces a lot of waste and needs far more water than its size suggests. Fancy goldfish with round bodies are especially prone to swim bladder problems, often linked to dry food and cold water.",
        diseases=[("Swim bladder problems in fancy goldfish", "Floating or sinking after meals. Feed soaked or gel food, fast for a day, and keep the water stable.")]),
    "koi": sp(
        "Cyprinus rubrofuscus", "coldwater", (59, 77), (7.0, 8.5), (6, 20), 1000, 28.0, "a group in a large pond", "high", "standard",
        "Koi is a large pond fish that needs a big, well-filtered pond. Koi herpesvirus (KHV) is a serious, notifiable disease in many countries, which is why koi keepers quarantine new fish for six weeks or longer.",
        tank_text="a pond of 1,000 US gallons or more", qt=300,
        diseases=[("Koi herpesvirus (KHV)", "Sunken eyes, gill damage and mass deaths in warm water. There is no cure; contact a vet and quarantine every new koi.")]),
    # Rainbowfish, blue-eyes and killifish
    "american-flagfish": sp(
        "Jordanella floridae", "rainbow-killi", (64, 77), (6.5, 8.0), (6, 20), 20, 2.5, "a single male with females in a planted tank", "moderate", "reduced",
        "American flagfish is a Florida killifish that tolerates cool water and eats algae, including hair algae. Males become territorial and can harass other fish while breeding.",
        diseases=[("Male aggression", "Torn fins on other males and tankmates during breeding.")]),
    "australian-rainbowfish": sp(
        "Melanotaenia splendida australis", "rainbow-killi", (72, 80), (7.0, 8.0), (5, 20), 55, 4.0, "a group of at least six", "moderate", "reduced",
        "Australian rainbowfish is a hardy, active rainbowfish that needs a long tank and good water. It shows full color only in clean, stable water with a group.",
        diseases=[("Faded color", "Dull color often comes before visible illness.")]),
    "forktail-blue-eye": sp(
        "Pseudomugil furcatus", "rainbow-killi", (75, 80), (7.0, 8.0), (5, 15), 10, 2.0, "a group of at least six", "low", "reduced",
        "Forktail blue-eye is a small, bright rainbowfish relative with blue eyes and yellow fins. It is short-lived compared with larger rainbowfish and sensitive to medications.",
        diseases=[("Short lifespan", "Blue-eyes usually live two to three years; older fish decline naturally.")]),
    "forktail-rainbowfish": sp(
        "Pseudomugil furcatus", "rainbow-killi", (75, 80), (7.0, 8.0), (5, 15), 10, 2.0, "a group of at least six", "low", "reduced",
        "Forktail rainbowfish is another name for the forktail blue-eye from Papua New Guinea. Its yellow fins and blue eyes fade quickly when it is stressed.",
        diseases=[("Stress fading", "Fading yellow fins usually mean stress or poor water.")]),
    "gertrudae-rainbowfish": sp(
        "Pseudomugil gertrudae", "rainbow-killi", (75, 82), (6.0, 7.5), (2, 12), 10, 1.5, "a group of at least six", "low", "reduced",
        "Gertrudae rainbowfish, also called spotted blue-eye, is a tiny, delicate fish. It is sensitive to medications and poor water, and it needs soft water and gentle tankmates.",
        diseases=[("Medication sensitivity", "Start at a half dose.")]),
    "rainbow-fish": sp(
        "Melanotaenia spp.", "rainbow-killi", (72, 80), (7.0, 8.0), (5, 20), 55, 4.0, "a group of at least six", "moderate", "reduced",
        "Rainbowfish of the genus Melanotaenia are active schooling fish that need long tanks and clean, hard water. They show their best colors only when healthy and settled.",
        diseases=[("Faded color", "Dull color and clamped fins come before visible illness.")]),
    "steel-blue-killifish": sp(
        "Fundulopanchax gardneri", "rainbow-killi", (70, 77), (6.0, 7.5), (2, 12), 10, 2.5, "a single male with several females", "low", "reduced",
        "Steel blue killifish is a colorful West African killifish that is relatively hardy among killies but prone to velvet. Males fight, and it jumps readily.",
        diseases=[("Velvet", "Killifish are very prone to velvet; check with a flashlight for gold dust.")]),
    "striped-panchax": sp(
        "Aplocheilus lineatus", "rainbow-killi", (72, 80), (6.0, 7.5), (4, 15), 20, 4.0, "a single fish or a pair", "low", "reduced",
        "Striped panchax is a larger killifish that hunts small fish and insects at the surface. It eats tankmates that fit in its mouth and jumps when startled.",
        diseases=[("Jumping", "Keep a tight lid.")]),
    # Puffers
    "dwarf-puffer": sp(
        "Carinotetraodon travancoricus", "puffer", (74, 82), (7.0, 8.0), (5, 15), 10, 1.0, "a single fish, or a group in a heavily planted tank", "low", "avoid",
        "Dwarf puffer, also called pea puffer, is a true freshwater puffer from India and does not need salt. It eats snails and live or frozen food and is often wild-caught with internal parasites.",
        diseases=[("Refusing frozen food", "Pea puffers often refuse anything but live food at first. Snails and live blackworms help.")]),
    "figure-eight-puffer": sp(
        "Dichotomyctere ocellatus", "puffer", (75, 82), (7.5, 8.5), None, 30, 3.0, "a single fish per tank", "brackish", "avoid",
        "Figure eight puffer is a brackish-water puffer that lives longer and healthier in low-end brackish water than in pure freshwater. It needs snails and hard foods for its beak.",
        sg=(1.005, 1.008), diseases=[("Freshwater decline", "Figure eight puffers kept in freshwater for years tend to become sickly; a slightly brackish tank helps.")]),
    # Large predator
    "silver-arowana": sp(
        "Osteoglossum bicirrhosum", "predator", (76, 84), (6.0, 7.5), (2, 12), 250, 36.0, "a single fish in a very large tank", "low", "reduced",
        "Silver arowana grows to around 3 feet and is a powerful jumper that needs a heavy, secure lid. It is prone to drop eye, where one or both eyes turn downward, which is linked to diet and to constantly looking down at food.",
        tank_text="250 US gallons or more, with a long footprint", qt=150,
        diseases=[("Drop eye", "One or both eyes turn downward. It is linked to diet and to looking down at food; feed at the surface and avoid fatty foods.")]),
    # Micropredator
    "badis": sp(
        "Badis badis", "micropredator", (68, 77), (6.0, 7.5), (2, 15), 10, 2.5, "a single male or a male with females", "low", "avoid",
        "Badis is a small, shy fish from India that hunts small live and frozen food and often refuses flakes. Males defend caves and change color with mood, so color is a good stress gauge.",
        diseases=[("Refusing prepared food", "Badis often refuses flakes and pellets; offer frozen or live food.")]),
}
