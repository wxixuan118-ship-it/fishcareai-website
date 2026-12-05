"""Task 7: tetras and other characins, plus large characin predators."""
from hub_schema import sp

SPECIES = {
    "black-phantom-tetra": sp(
        "Hyphessobrycon megalopterus", "characin", (72, 82), (6.0, 7.5), (2, 15), 20, 1.75, "a group of at least six", "low", "reduced",
        "Black phantom tetra is a peaceful, deep-bodied tetra whose males spar with fins spread wide. It is mostly farm-bred and fairly hardy, but its large dark fins show fin rot and nipping damage early.",
        diseases=[("Damaged dorsal fins", "Males' sail-like fins tear during display sparring and can become infected in poor water.")]),
    "black-skirt-tetra": sp(
        "Gymnocorymbus ternetzi", "characin", (70, 82), (6.0, 8.0), (2, 20), 20, 2.2, "a group of at least six", "moderate", "reduced",
        "Black skirt tetra is hardy and adaptable but nips long-finned tankmates, especially in small groups. Long-finned and dyed or tinted varieties are less robust than the wild-type fish.",
        diseases=[("Fading black color", "The black band fades with age, but sudden fading in a young fish points to stress or poor water.")]),
    "blind-cave-tetra": sp(
        "Astyanax mexicanus", "characin", (68, 77), (6.5, 8.0), (5, 25), 30, 3.5, "a group of at least six", "moderate", "standard",
        "Blind cave tetra has no functional eyes and finds food with its lateral line and sense of taste. It is very hardy and tolerates cooler, harder water than most tetras; injuries from bumping into sharp decor are its typical problem.",
        diseases=[("Decor injuries", "Blind fish bump into rough rock and plastic plants. Smooth decor and open swimming space prevent scrapes that later become infected.")]),
    "cardinal-tetra": sp(
        "Paracheirodon axelrodi", "characin", (75, 82), (4.5, 7.0), (1, 8), 20, 1.25, "a group of at least eight", "none", "reduced",
        "Cardinal tetra is mostly wild-caught from very soft, acidic Rio Negro water, and many losses happen in the first weeks after import. It prefers warmer water than neon tetra and does poorly in hard, alkaline tanks.",
        diseases=[("Post-import losses", "Fish that fade, hide and stop eating within days of purchase. Slow drip acclimation and soft water reduce losses.")]),
    "columbian-tetra": sp(
        "Hyphessobrycon columbianus", "characin", (72, 79), (6.0, 7.5), (4, 15), 30, 2.5, "a group of at least six", "low", "reduced",
        "Columbian tetra is a larger, robust tetra with a blue body and red fins. It is active and can nip slow or long-finned fish, and it does best with plenty of open swimming space.",
        diseases=[("Washed-out red fins", "Faded red in the fins usually points to stress, poor diet or high nitrate.")]),
    "diamond-tetra": sp(
        "Moenkhausia pittieri", "characin", (75, 82), (6.0, 7.5), (4, 12), 30, 2.4, "a group of at least six", "low", "reduced",
        "Diamond tetra gets its sparkle from reflective scales that develop as it matures. It is a calm, hardy tetra, but loss of shimmer and clamped fins are early warning signs of poor water.",
        diseases=[("Loss of shimmer", "Dull scales and pale fins in an adult diamond tetra usually signal stress or poor water before any disease appears.")]),
    "marbled-hatchetfish": sp(
        "Carnegiella strigata", "characin", (75, 82), (5.5, 7.0), (1, 10), 20, 1.4, "a group of at least six", "none", "avoid",
        "Marbled hatchetfish lives just under the surface and is a powerful jumper, so a tight lid is essential. Most are wild-caught, and they are fragile in transport and sensitive to medications.",
        diseases=[("Jumping injuries", "Hatchetfish can leap out of very small gaps. A tight lid prevents most losses.")]),
    "neon-tetra": sp(
        "Paracheirodon innesi", "characin", (70, 79), (6.0, 7.0), (1, 10), 20, 1.5, "a group of at least eight", "low", "reduced",
        "Neon tetra is mostly farm-bred in large numbers, and weak stock is common. It is the best-known host of neon tetra disease, which has no reliable cure, so buy from healthy, active groups only.",
        diseases=[("Neon tetra disease", "Pale patches that spread from the middle of the body, a curved spine and restless swimming. Remove affected fish to protect the group.")]),
    "red-eye-tetra": sp(
        "Moenkhausia sanctaefilomenae", "characin", (72, 80), (6.0, 8.0), (2, 20), 20, 2.75, "a group of at least six", "moderate", "reduced",
        "Red eye tetra is hardy and adaptable, recognized by the red upper half of its eye. A fading eye color is a simple warning sign that something in the water or diet is wrong.",
        diseases=[("Fading red eyes", "Pale eyes in a red eye tetra usually mean stress, illness or poor water.")]),
    "red-phantom-tetra": sp(
        "Hyphessobrycon sweglesi", "characin", (68, 77), (6.0, 7.0), (2, 10), 20, 1.5, "a group of at least six", "low", "reduced",
        "Red phantom tetra prefers cooler water than most tetras and loses color and condition when kept warm for long periods. It is peaceful and does best in soft water with plants.",
        diseases=[("Heat stress", "Pale color and lethargy in a warm community tank. Keep it at the cool end of the tropical range.")]),
    "rummy-nose-tetra": sp(
        "Hemigrammus rhodostomus", "characin", (75, 82), (5.5, 7.0), (2, 10), 20, 2.0, "a group of at least eight", "none", "reduced",
        "Rummy nose tetra is often called a water-quality indicator: its red nose fades quickly when the water is poor or the fish is stressed. It prefers soft, warm water and tight groups.",
        diseases=[("Pale nose", "A faded red nose is often the first sign of ammonia, nitrite or nitrate problems; test the water right away.")]),
    "serpae-tetra": sp(
        "Hyphessobrycon eques", "characin", (72, 79), (5.5, 7.5), (2, 15), 20, 1.75, "a group of at least six", "low", "reduced",
        "Serpae tetra is hardy but well known for nipping fins, especially when kept in small groups. Its own fins also get damaged in squabbles within the group.",
        diseases=[("Fin nipping injuries", "Ragged fins on serpaes and their tankmates. A larger group spreads aggression out.")]),
    "silver-dollar": sp(
        "Metynnis argenteus", "characin", (75, 82), (5.5, 7.5), (2, 15), 75, 6.0, "a group of at least five", "low", "reduced",
        "Silver dollar is a large, plant-eating relative of the piranha that needs a big tank and lots of vegetables. It is skittish, and panicked dashes in a small tank lead to scrapes and jumping injuries.",
        diseases=[("Panic injuries", "Scraped sides and split fins after the fish crash into glass and decor. A larger tank and a tight lid help.")]),
    "spotted-headstander": sp(
        "Chilodus punctatus", "characin", (75, 82), (5.5, 7.0), (1, 10), 40, 3.5, "a small group in a calm tank", "none", "avoid",
        "Spotted headstander swims with its head angled down and needs soft, acidic water. It is sensitive to poor water and medications, and wild-caught fish often carry internal parasites.",
        diseases=[("Wasting in wild fish", "A spotted headstander that grows thin despite eating may need deworming.")]),
    "striped-headstander": sp(
        "Anostomus anostomus", "characin", (72, 82), (5.8, 7.5), (2, 15), 55, 5.5, "a single fish or a group of six or more", "low", "reduced",
        "Striped headstander swims head-down and grazes from rocks and wood. It is aggressive toward its own kind in small groups, so keep one or a large group.",
        diseases=[("Fighting injuries", "Bitten fins and skin in groups of two to four. Keep one fish or six or more.")]),
    "red-bellied-piranha": sp(
        "Pygocentrus nattereri", "predator", (75, 82), (6.0, 7.5), (2, 15), 125, 11.0, "a group of at least five in a large tank", "low", "reduced",
        "Red-bellied piranha is a schooling predator that is more nervous than aggressive in aquariums. It produces a lot of waste, and fighting within the group is common, especially at feeding time.",
        diseases=[("Bite wounds", "Piranhas bite each other at feeding time. Fins and scales regrow in clean water; deep bites need watching for infection.")]),
    "payara": sp(
        "Hydrolycus scomberoides", "predator", (77, 82), (6.0, 7.5), (2, 15), 1000, 24.0, "a single fish in an extremely large tank", "low", "reduced",
        "Payara is a fast, open-water predator with long fangs that grows large and needs a huge tank with strong, clean flow. It is very difficult to keep and often refuses anything but live fish when first imported.",
        tank_text="1,000 US gallons or more (an extremely large tank)", qt=300,
        diseases=[("Jaw and snout injuries", "Payara hit the glass at speed. Damaged jaws and fangs are common and can stop the fish feeding.")]),
}
