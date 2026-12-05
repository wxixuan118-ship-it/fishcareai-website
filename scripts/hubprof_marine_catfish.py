"""Per-species care profiles (origin, diet, early signs, tankmate risks, lifespan): marine fish and catfish."""


def P(origin, diet, signs, mates, life, healthy=None, setup=None):
    return {"origin": origin, "diet": diet, "signs": signs, "mates": mates, "life": life, "healthy": healthy, "setup": setup}


PROFILES = {
    # Marine
    "arc-eye-hawkfish": P(
        "Shallow Indo-Pacific reefs, where it perches among branching corals such as Pocillopora and waits for passing prey.",
        "Meaty frozen foods such as mysis, chopped shrimp and krill, two or three times a day; it learns to take pellets.",
        "A hawkfish that stops perching in the open, stays tucked into rock or ignores food it usually grabs at once.",
        "It eats small shrimp, and it can harass gobies, blennies and other bottom-perching fish that compete for the same lookout spots.",
        "Often 5–7 years in a stable tank."),
    "blue-damselfish": P(
        "Shallow lagoons and reef flats across the western Pacific and eastern Indian Ocean.",
        "An omnivore: marine flakes, pellets, mysis and some algae-based food in small amounts several times a day.",
        "Turning darker or grey-blue, hiding in rockwork all day and a torn tail from fights with another damsel.",
        "Territorial from a young age; adding gentle fish after the damsel is settled often leads to chasing and torn fins.",
        "Commonly 6–10 years, longer than many larger reef fish."),
    "chalk-bass": P(
        "Deep Caribbean reef slopes and rubble zones, usually below 30 feet, where it hovers in loose groups.",
        "Small meaty foods: mysis, chopped seafood, quality pellets and frozen copepods.",
        "Drifting alone away from its group, faded pinkish-blue banding and slow reaction at feeding time.",
        "Peaceful with fish of similar size but eats very small shrimp; bullied by dottybacks and large damsels.",
        "About 5–6 years."),
    "coral-beauty": P(
        "Indo-Pacific outer reef slopes, where it picks at rock and rubble among dense cover.",
        "Algae and sponge-based frozen foods, spirulina flakes and mysis; it also grazes film algae on live rock.",
        "Reduced grazing, clamped fins and breathing faster than usual, which often comes before visible velvet or ich.",
        "Can nip large-polyp stony corals and clam mantles, and fights with other dwarf angels unless the tank is very large.",
        "Often 10 years or more with good care."),
    "firefish-goby": P(
        "Indo-Pacific reef slopes over sand and rubble, hovering near a burrow it shares with a mate.",
        "Small frozen foods such as mysis, copepods and enriched brine shrimp, offered in the water column.",
        "Hiding in its burrow all day, missing meals and holding the long dorsal fin down instead of flicking it.",
        "Very easily bullied by dottybacks, damsels and larger wrasses; peaceful with similarly small, calm fish.",
        "About 3–5 years."),
    "lawnmower-blenny": P(
        "Shallow Indo-Pacific reef flats and lagoons, grazing on hair algae among rubble.",
        "Mostly algae. It needs film and hair algae in the tank, supplemented with nori and herbivore frozen food.",
        "A hollow belly, pale color and constant picking at bare rock where nothing grows.",
        "Fights with other blennies and with similar-looking fish; usually leaves unrelated reef fish alone.",
        "Around 4–5 years."),
    "leopard-wrasse": P(
        "Western Pacific reefs and lagoons with sand bottoms, where it buries itself at night.",
        "Small crustaceans and copepods; it needs a mature tank with a large copepod population while it learns to take frozen food.",
        "Not emerging from the sand in the morning, or staying buried for more than a day.",
        "Peaceful, but easily outcompeted by fast eaters; other wrasses of the same genus may fight.",
        "Often 3–5 years in aquariums, though longer with excellent care."),
    "longnose-hawkfish": P(
        "Indo-Pacific outer reefs, perching in large gorgonians and black corals in strong current.",
        "Small meaty foods such as mysis and chopped seafood, offered so it can pick them from the water.",
        "Sitting low in the rock instead of perching high, and ignoring food that drifts past.",
        "Eats small shrimp, and may pester small gobies and blennies.",
        "Around 5 years or more."),
    "moorish-idol": P(
        "Indo-Pacific reefs and lagoons, where adults roam widely and feed on sponges and invertebrates.",
        "Sponge-based frozen foods, mysis, clams and algae; feeding several times a day is usually necessary.",
        "Gradual thinning behind the head and a sunken belly, often before any change in behavior.",
        "Needs calm tankmates; competition with tangs and other grazers at feeding time is a common reason it declines.",
        "Rarely more than a few years in captivity."),
    "niger-triggerfish": P(
        "Indo-Pacific reef slopes, where groups feed on plankton in open water and shelter in holes.",
        "Varied meaty food with shells: krill, shrimp, squid, clams and pellets.",
        "Hiding in its cave for long periods and a dull purple color instead of the usual blue-green.",
        "Calmer than most triggers but still eats crabs, shrimp and snails and may nip slow fish.",
        "Commonly 10 years or more."),
    "orchid-dottyback": P(
        "The Red Sea, where it lives on steep reef walls among holes and crevices.",
        "Meaty frozen foods and pellets; it also hunts bristle worms and small pests.",
        "A pale purple color and long periods spent wedged in rock instead of patrolling.",
        "Can attack small, peaceful fish, especially other dottybacks and newcomers to its territory.",
        "Often 5 years or more; captive-bred fish tend to live longest."),
    "pajama-cardinalfish": P(
        "Calm, sheltered lagoons in the western Pacific, among branching corals.",
        "Mysis, small pellets and frozen plankton, fed when the lights dim.",
        "Missing evening feeds, hiding at the back of the tank and a thinning belly.",
        "Slow and peaceful; easily outcompeted by tangs, wrasses and damsels.",
        "About 5–7 years."),
    "porcupine-puffer": P(
        "Tropical reefs and lagoons worldwide.",
        "Shell-on seafood such as clams, mussels and crab legs to keep the beak worn, plus krill and squid.",
        "Refusing food, lying on the bottom and darkening skin.",
        "Eats crustaceans, snails and small fish; also a target for nippy fish that bite its fins and eyes.",
        "Often 10 years or more."),
    "purple-firefish": P(
        "Deep Indo-Pacific reef slopes, hovering over rubble near a burrow.",
        "Small frozen foods such as mysis and copepods.",
        "Staying hidden, refusing food and dull color.",
        "Bullied easily by more aggressive fish; best with calm species.",
        "About 3–5 years."),
    "royal-gramma": P(
        "Caribbean reefs, living under ledges and inside caves, often upside down.",
        "Small meaty foods such as mysis and pellets.",
        "Staying in its cave during feeding and faded purple and yellow color.",
        "Defends its cave and may chase similar fish; peaceful with others.",
        "Often 5 years or more."),
    "six-line-wrasse": P(
        "Indo-Pacific reefs among branching corals.",
        "Small meaty foods; it also hunts pests in live rock.",
        "Hiding and not coming out to feed, which often follows aggression from other wrasses.",
        "Becomes aggressive to newer and gentler fish.",
        "About 4–6 years."),
    "snowflake-moray": P(
        "Indo-Pacific reef flats and tide pools, often in shallow water.",
        "Crustaceans and seafood: shrimp, crab, squid; feed two or three times a week.",
        "Refusing food for more than a few weeks and pale or blotchy skin.",
        "Eats crustaceans and small fish; keep with fish too large to swallow.",
        "Often 10 years or more."),
    "spanish-hogfish": P(
        "Caribbean and western Atlantic reefs.",
        "Meaty foods with shells: shrimp, krill, clams.",
        "Faded color and hiding, which often follow bullying or poor water.",
        "Eats small crustaceans and fish; can bully newcomers.",
        "10 years or more."),
    "tailspot-blenny": P(
        "Indo-Pacific reefs, perching in holes in rock.",
        "Film algae and small frozen foods.",
        "A sunken belly and staying in its hole.",
        "Peaceful but may fight with other blennies.",
        "About 3–5 years."),
    # Catfish
    "adolfo-cory": P(
        "Blackwater tributaries of the upper Rio Negro in Brazil.",
        "Sinking pellets, frozen bloodworms and daphnia, offered after lights out so faster fish do not take everything.",
        "Rubbing on sand, eroded barbels and staying motionless in a corner.",
        "Easily stressed by large or boisterous fish; ideal with small tetras and dwarf cichlids.",
        "Often 5 years or more."),
    "bronze-cory": P(
        "Widespread across northern South America and Trinidad, in streams with sandy beds.",
        "Sinking pellets and wafers, frozen bloodworms and brine shrimp.",
        "Red belly, constant surface dashes and sitting apart from the group.",
        "Peaceful; avoid large cichlids that eat or bully it.",
        "Often 5–10 years."),
    "panda-cory": P(
        "Cool, clear foothill streams in Peru.",
        "Small sinking foods and frozen bloodworms.",
        "Lethargy in warm water and short barbels.",
        "Peaceful; avoid warm-water species such as discus.",
        "About 5–10 years."),
    "pygmy-cory": P(
        "Small streams in the Madeira River basin in Brazil.",
        "Crushed flakes, micro pellets and baby brine shrimp.",
        "Sitting alone on the bottom instead of schooling in midwater.",
        "Only with very small, peaceful fish; larger fish may eat it.",
        "About 3 years."),
    "salt-and-pepper-cory": P(
        "Streams in Venezuela and Colombia.",
        "Small sinking foods and frozen daphnia.",
        "Thin bellies and staying hidden.",
        "Keep with small, peaceful tankmates.",
        "About 3–5 years."),
    "sterbai-cory": P(
        "The Rio Guaporé in Brazil and Bolivia.",
        "Sinking pellets and frozen foods.",
        "Faded orange fins and red patches between the plates.",
        "Peaceful; one of the best Corydoras for warm discus tanks.",
        "Often 10 years or more."),
    "sterbas-cory": P(
        "The upper Guaporé river system, along the border of Brazil and Bolivia.",
        "Quality sinking pellets, wafers and frozen bloodworms.",
        "Pale pectoral spines and a group that scatters instead of foraging together.",
        "Peaceful; avoid tankmates that eat from the bottom aggressively.",
        "Often 10 years or more."),
    "bristlenose-pleco": P(
        "Rivers of the Amazon basin; aquarium fish are now captive-bred.",
        "Algae wafers, blanched vegetables and driftwood to rasp.",
        "A sunken belly and staying hidden at feeding time.",
        "Peaceful, though males fight over caves.",
        "About 10–12 years."),
    "clown-pleco": P(
        "Rivers in Venezuela and Colombia, among submerged wood.",
        "Driftwood, vegetables and wafers.",
        "A sunken belly and pale color without wood.",
        "Peaceful; males may squabble over caves.",
        "About 10 years or more."),
    "common-pleco": P(
        "Rivers in northern South America.",
        "Algae wafers, vegetables and some protein.",
        "Stunted growth and frayed fins in small tanks.",
        "May suck on slow, flat fish at night.",
        "15 years or more."),
    "leopard-pleco": P(
        "Rivers in the Amazon and Orinoco basins.",
        "Algae wafers, vegetables and some protein.",
        "Sunken belly and frequent air gulps.",
        "Large and peaceful but territorial with other plecos.",
        "15–20 years."),
    "royal-pleco": P(
        "Rivers in Colombia and Venezuela.",
        "Driftwood, vegetables and some prepared foods.",
        "Sunken belly and pale color.",
        "Territorial with other plecos.",
        "10 years or more."),
    "rubber-lip-pleco": P(
        "Cool, fast-flowing streams in the Andes of Colombia and Ecuador.",
        "Algae, biofilm and vegetables.",
        "Fast breathing and lethargy in warm water.",
        "Peaceful with other cool-water fish.",
        "About 10 years."),
    "otocinclus": P(
        "Streams in South America, mostly wild-collected.",
        "Biofilm, soft algae and algae wafers.",
        "A thin belly and listless grazing.",
        "Peaceful; easily outcompeted for food.",
        "About 3–5 years."),
    "twig-catfish": P(
        "Rivers in South America, among submerged branches.",
        "Biofilm, algae and vegetables.",
        "A thin belly and loss of activity.",
        "Only with very peaceful tankmates.",
        "About 10 years."),
    "asian-stone-catfish": P(
        "Cool, clear hill streams in India and Bangladesh.",
        "Small live and frozen foods.",
        "A thin body and hiding more than usual.",
        "Peaceful; keep with small, calm fish.",
        "About 3–5 years."),
    "featherfin-catfish": P(
        "Rivers in West and Central Africa.",
        "Sinking pellets and frozen foods.",
        "Frayed dorsal fin and hiding.",
        "Peaceful with fish too large to eat; nippy fish target its fins.",
        "15 years or more."),
    "striped-raphael-catfish": P(
        "Rivers in South America.",
        "Sinking pellets, frozen foods and snails.",
        "Hiding more than usual and appetite loss.",
        "Peaceful; eats small fish.",
        "15 years or more."),
}
