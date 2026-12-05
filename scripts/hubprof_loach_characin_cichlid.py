"""Per-species care profiles: loaches, knifefish and bichirs, characins, cichlids."""


def P(origin, diet, signs, mates, life):
    return {"origin": origin, "diet": diet, "signs": signs, "mates": mates, "life": life}


PROFILES = {
    # Loaches, knifefish, eels, bichir
    "dwarf-chain-loach": P(
        "Clear, flowing rivers of the Mae Klong basin in western Thailand and neighboring Myanmar, over gravel and pebbles. Wild populations are now rare, so nearly every fish sold is farm-bred.",
        "Small sinking pellets, frozen bloodworms, daphnia and brine shrimp, plus any small snails in the tank. Feed twice a day in small portions so the group eats together rather than one fish taking everything.",
        "A group that scatters and hides instead of swimming together in midwater, a faded chain pattern and a fish that stays pressed into a corner. Clamped fins in the first week usually come before ich.",
        "Peaceful and too small to bother most fish. It is outcompeted by large loaches and boisterous barbs, and it will finish off pest snails along with any ornamental snails you want to keep.",
        "Often 5–8 years in a mature tank."),
    "horseface-loach": P(
        "Sandy-bottomed rivers and streams across Thailand, Malaysia and Indonesia, where it buries itself in fine sand with only the eyes showing.",
        "It sifts sand for small invertebrates. Offer sinking pellets, frozen bloodworms and daphnia scattered over sand so it can forage naturally, and feed some after lights out.",
        "Staying on top of the sand all day instead of burying, red scrapes on the snout and a thinning body. A buried loach that does not come up to feed for two days also needs checking.",
        "Very peaceful. It cannot compete with aggressive bottom fish such as large cichlids and some botiid loaches, and sharp gravel substrates are a bigger risk to it than any tankmate.",
        "10 years or more with good care."),
    "pakistani-loach": P(
        "Rivers of northern India, Pakistan and Nepal, often in moving water over gravel. It is sold as yo-yo loach because the dark markings can spell out the word.",
        "An omnivore that hunts snails, worms and insect larvae. Feed sinking pellets, frozen bloodworms and snails; it enjoys digging through the substrate for leftovers.",
        "Stopping its usual clicking and chasing, hiding all day and pale markings. Loss of weight behind the head despite eating points to internal parasites.",
        "Generally good in community tanks when kept in a group of five or more; fewer fish turn their squabbles on slow or long-finned tankmates and on shrimp.",
        "Often 10–15 years."),
    "skunk-loach": P(
        "Rivers and streams of the Mekong and Chao Phraya basins in Thailand, Laos and Cambodia.",
        "Sinking pellets, frozen bloodworms, brine shrimp and snails; it digs actively for food and will eat snails readily.",
        "Hiding in a cave and refusing food, chewed fins or a faded yellowish body. In small groups the weakest fish is often bitten repeatedly.",
        "One of the more aggressive botiid loaches; it harasses slow fish, long-finned species and other bottom-dwellers. Give it many caves and robust tankmates.",
        "Often 8–10 years."),
    "panda-loach": P(
        "Cool, fast-flowing hill streams in Guangdong and Guangxi in southern China, among rocks covered in algae and biofilm.",
        "It grazes biofilm and algae from rocks. Offer algae-covered stones, biofilm foods, Repashy-style gel food and blanched vegetables, and expect to feed small amounts often.",
        "A pinched belly visible from below the glass, color fading from black-and-white to grey and fish gathering only in the strongest current.",
        "Only with peaceful, cool-water fish such as small danios and other hillstream loaches; fast eaters strip the rocks before it can graze.",
        "About 5 years or more in a stable tank."),
    "reticulated-hillstream-loach": P(
        "Fast mountain streams in Vietnam and Laos, where it clings to smooth rocks in strong current.",
        "Algae and biofilm grazed from rock; supplement with algae wafers, gel foods and blanched spinach or zucchini placed in the current.",
        "Resting on the substrate instead of clinging to rock or glass, a thin, concave belly and fast breathing.",
        "Peaceful with cool-water species. Males spar over territory, but the fights are rarely damaging.",
        "8–10 years in a cool, well-oxygenated tank."),
    "black-ghost-knifefish": P(
        "Rivers of the Amazon basin and other South American drainages, sheltering in root tangles and crevices by day.",
        "Live or frozen bloodworms, blackworms, brine shrimp and chopped seafood, fed after lights out. It learns to eat sinking pellets with time.",
        "Staying in its tube during feeding, a visibly thinner tail and pale patches on the black skin.",
        "Peaceful with fish too large to eat, but eats small fish and shrimp at night and fights with other knifefish.",
        "10–15 years in a large tank."),
    "rope-fish": P(
        "Slow-moving, vegetated waters of coastal West Africa, especially Nigeria and Cameroon.",
        "Bloodworms, blackworms, shrimp and other meaty foods offered after dark; it hunts mostly by smell.",
        "A ropefish that rises to breathe very often, lies exposed in the open or shows dry, wrinkled skin after an escape.",
        "Peaceful with fish too large to swallow; it eats small fish and shrimp.",
        "Often 15–20 years."),
    "senegal-bichir": P(
        "Rivers, lakes and floodplains of West and Central Africa, including the Nile and Niger basins.",
        "Meaty sinking foods such as pellets, bloodworms, shrimp and fish fillet; it hunts by smell rather than sight.",
        "Not rising to breathe, lying motionless outside its usual shelter and refusing food for more than a week.",
        "It eats any fish small enough to fit into its mouth; keep it with robust, larger tankmates.",
        "15 years or more."),
    # Characins
    "black-phantom-tetra": P(
        "Shallow, slow-moving waters of the Guaporé and Paraguay basins in Brazil and Bolivia.",
        "Small flakes, micro pellets, frozen bloodworms and daphnia; varied food helps males keep their dark fins and females their red tints.",
        "Males stop displaying to each other, the dark shoulder spot fades and fins stay clamped.",
        "Peaceful with other small community fish; long-finned tankmates are rarely nipped.",
        "About 5 years."),
    "black-skirt-tetra": P(
        "The Paraguay and Guaporé river basins of South America.",
        "Flakes, small pellets and frozen foods; it eats almost anything.",
        "Faded black band, nipped fins and fish hanging apart from the group.",
        "Nips long-finned fish such as bettas and angelfish, especially in small groups.",
        "About 5 years."),
    "blind-cave-tetra": P(
        "Caves in the Sierra de El Abra region of northeastern Mexico; sighted forms of the same species live in surface rivers.",
        "Flakes, pellets and frozen foods; it finds food by taste and the lateral line.",
        "Bumping into decor more than usual or scraped snouts.",
        "Generally peaceful but can nip slow fish.",
        "About 10 years."),
    "cardinal-tetra": P(
        "Blackwater tributaries of the Rio Negro and Orinoco basins, mostly wild-caught for the trade.",
        "Small flakes, micro pellets and frozen foods.",
        "Faded red, pale blue stripe and hiding fish.",
        "Peaceful; ideal with discus and other soft-water fish.",
        "About 5 years."),
    "columbian-tetra": P(
        "Rivers in Colombia.",
        "Flakes, small pellets and frozen foods.",
        "Faded red fins and lethargy.",
        "Can nip long-finned fish.",
        "About 5 years."),
    "diamond-tetra": P(
        "Lake Valencia and nearby streams in Venezuela.",
        "Flakes, pellets and frozen foods.",
        "Loss of shimmer and clamped fins.",
        "Peaceful community fish.",
        "About 5 years."),
    "marbled-hatchetfish": P(
        "Rivers of the Amazon basin, close to the surface.",
        "Floating foods and small insects.",
        "Staying low in the tank and refusing floating food.",
        "Peaceful; easily outcompeted by fast fish.",
        "About 5 years."),
    "neon-tetra": P(
        "Rivers of the upper Amazon basin; farm-bred in large numbers.",
        "Small flakes, micro pellets and frozen foods.",
        "Faded blue and red stripes and pale patches in the body.",
        "Peaceful; eaten by angelfish and larger fish.",
        "About 5 years."),
    "red-eye-tetra": P(
        "Rivers in Paraguay, Brazil and Bolivia.",
        "Flakes, pellets and frozen foods.",
        "Faded red eyes and clamped fins.",
        "Peaceful but can nip long-finned fish.",
        "About 5 years."),
    "red-phantom-tetra": P(
        "Rivers in Colombia.",
        "Small flakes and frozen foods.",
        "Faded red color.",
        "Peaceful community fish.",
        "About 5 years."),
    "rummy-nose-tetra": P(
        "Rivers of the Amazon basin.",
        "Small flakes and frozen foods.",
        "Faded red nose.",
        "Peaceful; ideal with discus.",
        "About 5 years."),
    "serpae-tetra": P(
        "Rivers of the Amazon and Paraguay basins.",
        "Flakes, pellets and frozen foods.",
        "Ragged fins and faded red.",
        "Nips fins of slow fish.",
        "About 5 years."),
    "silver-dollar": P(
        "Rivers of South America.",
        "Mostly plant foods: vegetables, spirulina flakes and pellets.",
        "Panicked swimming and scrapes.",
        "Eats aquarium plants.",
        "About 10 years."),
    "spotted-headstander": P(
        "Rivers of the Amazon basin.",
        "Small foods and vegetables.",
        "Thinning body despite eating.",
        "Peaceful.",
        "About 5–10 years."),
    "striped-headstander": P(
        "Rivers of the Amazon and Orinoco basins.",
        "Vegetables, algae and frozen foods.",
        "Fighting injuries and hiding.",
        "Aggressive to its own kind.",
        "About 10 years."),
    "red-bellied-piranha": P(
        "Rivers of the Amazon, Paraná and other South American basins.",
        "Fish fillet, shrimp and pellets.",
        "Bite wounds and fish hiding apart from the group.",
        "Only with its own kind.",
        "10–15 years."),
    "payara": P(
        "Rivers of the Amazon and Orinoco basins.",
        "Whole fish and other meaty foods.",
        "Jaw injuries and refusing food.",
        "Only with very large fish.",
        "10 years or more."),
    # Cichlids
    "blue-dolphin-cichlid": P(
        "Shallow sandy areas along the shores of Lake Malawi.",
        "Sinking pellets and frozen foods.",
        "Hiding and faded blue color.",
        "Peaceful; bullied by aggressive mbuna.",
        "10 years or more."),
    "electric-yellow-cichlid": P(
        "Rocky shores of Lake Malawi.",
        "Plant-based pellets with some protein.",
        "Faded yellow and swollen belly.",
        "Mild-mannered for an mbuna.",
        "About 10 years."),
    "frontosa-cichlid": P(
        "Deep rocky areas of Lake Tanganyika.",
        "Pellets, shrimp and other meaty foods.",
        "Fast breathing near the surface.",
        "Eats small fish; calm with similar-sized fish.",
        "20 years or more."),
    "julidochromis": P(
        "Rocky shores of Lake Tanganyika.",
        "Small pellets and frozen foods.",
        "Fighting injuries and hiding.",
        "Territorial around caves.",
        "About 8–10 years."),
    "leleupi-cichlid": P(
        "Rocky shores of Lake Tanganyika.",
        "Small pellets and frozen foods.",
        "Faded orange color.",
        "Territorial with other cave-dwellers.",
        "About 8 years."),
    "red-empress-cichlid": P(
        "Rocky shores of Lake Malawi.",
        "Pellets and frozen foods.",
        "Dull color in males.",
        "Calm compared with mbuna.",
        "About 10 years."),
    "tropheus-cichlid": P(
        "Rocky shores of Lake Tanganyika.",
        "Spirulina-based foods.",
        "Swelling and appetite loss.",
        "Very aggressive in small groups.",
        "About 10 years."),
    "blood-parrot-cichlid": P(
        "A man-made hybrid bred in Asia; it has no wild range.",
        "Small, soft pellets and frozen foods.",
        "Feeding difficulty and faded color.",
        "Peaceful for a cichlid.",
        "10–15 years."),
    "checkerboard-cichlid": P(
        "Blackwater rivers of the Rio Negro and Orinoco basins.",
        "Small frozen foods and micro pellets.",
        "Pale color and hiding.",
        "Peaceful; ideal with small tetras.",
        "About 5 years."),
    "chocolate-cichlid": P(
        "Rivers of the Amazon basin.",
        "Pellets, vegetables and frozen foods.",
        "Head pits and dull color.",
        "Calm for a large cichlid.",
        "15 years or more."),
    "eartheater-cichlid": P(
        "Rivers of the Amazon basin.",
        "Sinking pellets and frozen foods.",
        "White feces and head pits.",
        "Peaceful for its size.",
        "10 years or more."),
    "firemouth-cichlid": P(
        "Rivers of the Yucatán Peninsula in Mexico, Belize and Guatemala.",
        "Pellets and frozen foods.",
        "Faded red throat.",
        "Territorial while breeding.",
        "10–15 years."),
    "flowerhorn-cichlid": P(
        "A man-made hybrid bred in Malaysia and Taiwan; it has no wild range.",
        "Quality pellets and frozen foods.",
        "Head pits and dull color.",
        "Very aggressive; kept alone.",
        "10–12 years."),
    "kribensis": P(
        "Rivers of Nigeria and Cameroon.",
        "Pellets and frozen foods.",
        "Faded color and hiding.",
        "Territorial while breeding.",
        "About 5 years."),
    "laetacara-araguaiae": P(
        "The Araguaia River basin in Brazil.",
        "Small pellets and frozen foods.",
        "Dark blotches and hiding.",
        "Peaceful dwarf cichlid.",
        "About 5 years."),
    "red-terror-cichlid": P(
        "Rivers of Ecuador and Peru.",
        "Pellets and meaty foods.",
        "Bite wounds.",
        "Very aggressive.",
        "15 years or more."),
    "severum-cichlid": P(
        "Rivers of the Amazon basin.",
        "Pellets and vegetables.",
        "White feces and head pits.",
        "Calm for a cichlid.",
        "10 years or more."),
    "texas-cichlid": P(
        "Rivers of Texas and northeastern Mexico.",
        "Pellets, vegetables and frozen foods.",
        "Hiding and dull color.",
        "Aggressive.",
        "10–13 years."),
}
