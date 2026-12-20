#!/usr/bin/env python3
"""Build the generic symptom treatment guides: pop-eye, cloudy eye, black spot disease.

Why: GSC showed generic queries ("fish with popped out eyes", "cloudy eye fish",
"black spot disease fish") landing on random species pages at positions 45-75,
because the site had no species-neutral page for them. These guides mirror
/guides/fin-rot-treatment/ (same CSS, nav, footer and recheck-reminder box),
whose head and chrome are reused from that file so the four stay in step.

Edit the GUIDES dict and re-run:  python3 scripts/build-eye-spot-guides.py
"""
from __future__ import annotations

import html
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://www.fishcareai.com"
DATE = "2026-12-04"
DATE_NICE = "December 4, 2026"

TEMPLATE = (ROOT / "guides" / "fin-rot-treatment" / "index.html").read_text(encoding="utf-8")


def between(text: str, start: str, end: str, include_start: bool = True) -> str:
    i = text.index(start)
    j = text.index(end, i)
    return text[i if include_start else i + len(start): j]


# Shared chrome from the fin rot guide.
STYLES = between(TEMPLATE, "<style>:root", '<script defer src="/assets/site-compliance.js')
SCRIPTS_HEAD = between(TEMPLATE, '<script defer src="/assets/site-compliance.js', "<style id=\"mobile-fit\">")
MOBILE_AND_REM = between(TEMPLATE, '<style id="mobile-fit">', "</head>")
NAV = between(TEMPLATE, '<nav class="nb fishcare-global-nav"', "\n\n<main>")
FOOTER = between(TEMPLATE, '<footer class="ft">', "\n\n<script>")
REM_SCRIPT = TEMPLATE[TEMPLATE.index("<script>\n(function(){\n  var box=document.getElementById('rem-box')"):TEMPLATE.index("</body>")]

CLUSTER = [
    ("/guides/ich-treatment/", "⚪ Ich Treatment"),
    ("/guides/fin-rot-treatment/", "🐟 Fin Rot Treatment"),
    ("/guides/pop-eye-treatment/", "👁️ Pop-Eye Treatment"),
    ("/guides/cloudy-eye-treatment/", "🌫️ Cloudy Eye Treatment"),
    ("/guides/black-spot-disease/", "⚫ Black Spot Disease"),
    ("/guides/saltwater-ich-treatment/", "🩺 Saltwater Ich Treatment"),
    ("/tools/aquarium-log/", "📓 Aquarium Log"),
    ("/fish-health/", "🔎 Fish Health Library"),
]

MERCK_BACT = ("https://www.merckvetmanual.com/exotic-and-laboratory-animals/aquarium-fish/bacterial-diseases-of-fish",
              "Merck Veterinary Manual: Bacterial Diseases of Fish")
MERCK_PARA = ("https://www.merckvetmanual.com/exotic-and-laboratory-animals/aquarium-fish/parasitic-diseases-of-fish",
              "Merck Veterinary Manual: Parasitic Diseases of Fish")
UF_FA084 = ("https://ask.ifas.ufl.edu/publication/FA084",
            "UF/IFAS Extension FA084: Use of Antibiotics in Ornamental Fish Aquaculture")


GUIDES = [
    # ───────────────────────────────── Pop-eye ─────────────────────────────────
    {
        "slug": "pop-eye-treatment",
        "short": "Pop-Eye Treatment",
        "title": "Pop-Eye in Fish: Causes, Treatment and Recovery Time",
        "h1": "Pop-Eye in Fish: Why the Eye Bulges and How to Treat It",
        "desc": "Fish with bulging or popped out eyes? One eye usually means injury, both eyes mean water or infection. Day-by-day pop-eye treatment and recovery times.",
        "image": "/assets/encyclopedia/real/goldfish-wikimedia-real.jpg",
        "meta": "👁️ One eye or both? &nbsp;|&nbsp; 🧪 Test the water first &nbsp;|&nbsp; 📸 Photo on day 0, recheck day 3 and day 7",
        "intro": (
            "<p><strong>Pop-eye</strong> (exophthalmia) is when one or both eyes bulge out of the head because fluid or gas has built up behind them. "
            "It is a sign, not a disease on its own, and the single most useful question is <strong>how many eyes are affected</strong>. "
            "One bulging eye is usually an injury and often heals with clean water. Both eyes bulging usually points to poor water or an infection inside the fish, "
            "which needs more care. The Merck Veterinary Manual lists exophthalmos among the signs of several bacterial diseases of fish.</p>"
        ),
        "urgent": (
            "<strong>Treat it as urgent if:</strong> both eyes bulge and the belly is swollen or the scales stick out like a pine cone (dropsy), "
            "the eye is bleeding, cloudy and bulging at the same time, the fish stops eating, or more than one fish is affected. "
            "These point to an infection or a water problem in the whole tank. Test the water now and move the fish to a hospital tank."
        ),
        "sections": [
            ("signs", "Is It Pop-Eye, or Is the Fish Meant to Look Like That?", """
    <ul>
      <li><strong>Pop-eye:</strong> the eye is pushed further out than it was last week, often with a cloudy or bloodshot look, sometimes with a clear swelling around it. It started recently.</li>
      <li><strong>Bred bulging eyes:</strong> telescope goldfish, black moors, celestial eye and bubble eye goldfish are bred to have large, protruding eyes. Both eyes match, they are clear, and they have always looked like that. That is normal.</li>
      <li><strong>Gas bubbles:</strong> small bubbles visible in or behind the eye can mean gas supersaturation, for example after a large change with cold tap water under pressure or a leaking pump intake.</li>
    </ul>
    <div class="table-wrap"><table class="ptbl">
      <tr><th>What you see</th><th>Most likely cause</th><th>What to do first</th></tr>
      <tr><td>One eye bulges, the other is normal</td><td>Injury: a net, sharp decor, a fight or a jump</td><td>Check the tank for sharp edges and bullies. Keep the water clean; most heal on their own.</td></tr>
      <tr><td>Both eyes bulge</td><td>Poor water quality or a bacterial infection inside the fish</td><td>Test ammonia, nitrite and nitrate today. Hospital tank if other signs follow.</td></tr>
      <tr><td>Bulging eyes plus swollen belly or raised scales</td><td>Body-wide infection or organ failure (dropsy)</td><td>Hospital tank, antibacterial treatment, contact a fish vet if you can.</td></tr>
      <tr><td>Bulging and cloudy eye</td><td>Infection, or injury that became infected</td><td>Clean water for 3 days; start antibacterial treatment if it gets worse. See the <a href="/guides/cloudy-eye-treatment/">cloudy eye guide</a>.</td></tr>
    </table></div>
"""),
            ("schedule", "Day-by-Day Pop-Eye Treatment Plan", """
    <p>Take a clear photo of the fish's head from the front and the side on day 0. Bulging changes slowly, so compare with the photo, not your memory. Green rows are the points where you decide what to do next.</p>
    <div class="table-wrap"><table class="ptbl day-tbl">
      <tr><th>Day</th><th>What to do</th><th>What to expect</th></tr>
      <tr><td>Day 0</td><td>Test ammonia, nitrite, nitrate and pH. Photograph the eye. Change 30–50% of the water with dechlorinated water at the same temperature. Look for the cause: sharp decor, a bully, a recent jump or net, crowding.</td><td>The eye bulges; it may look cloudy or bloodshot.</td></tr>
      <tr><td>Days 1–2</td><td>Change 25–50% of the water daily if ammonia or nitrite reads above 0, otherwise every other day. Feed lightly. Dim the lights and remove sharp decor.</td><td>No visible change yet. That is normal.</td></tr>
      <tr class="chk"><td>Day 3 · recheck</td><td>Compare with the photo. If the swelling is bigger, the other eye has started, or the belly is swelling, move the fish to a hospital tank and start antibacterial treatment.</td><td>Injury cases look the same as day 0, or slightly better.</td></tr>
      <tr><td>Days 4–6</td><td>Keep up the water changes. In the hospital tank, many keepers add Epsom salt (magnesium sulfate) to help the fish shed fluid, commonly about 1 tablespoon per 5 gallons. It supports recovery; it does not cure an infection.</td><td>A single injured eye starts to go down.</td></tr>
      <tr class="chk"><td>Day 7 · recheck</td><td>Has the swelling gone down? If one eye is clearly improving, keep going with clean water. If both eyes are still bulging after a week of clean water, start or continue an antibacterial course.</td><td>Mild injury cases are visibly smaller.</td></tr>
      <tr class="chk"><td>Day 14 · stop check</td><td>Finish any medicine course. Lower the Epsom salt with your normal water changes. Stop extra changes once the eye has not grown for a week.</td><td>The eye keeps shrinking over the next weeks.</td></tr>
    </table></div>
"""),
            ("antibiotics", "When Pop-Eye Needs Antibiotics", """
    <p>A single bulging eye after an injury rarely needs medicine. Antibacterial treatment makes sense when:</p>
    <ul>
      <li>both eyes bulge and clean water has not helped within a week,</li>
      <li>the eye is bleeding, has a white or grey film, or keeps getting bigger after day 3,</li>
      <li>there is a swollen belly, raised scales, red streaks or sores, or</li>
      <li>several fish in the tank are affected.</li>
    </ul>
    <p>Treat in a hospital tank, pick one antibiotic and finish the full course on the label. UF/IFAS advises against putting antibiotics in a tank with a biological filter, because they can kill the bacteria that process ammonia. If pop-eye keeps coming back in the same tank, ask a fish vet for a diagnosis: Merck notes that chronic infections such as mycobacteriosis can show up as bulging eyes alongside weight loss and sores, and those need a different plan.</p>
"""),
            ("healing", "How Long Pop-Eye Takes to Heal", """
    <div class="table-wrap"><table class="ptbl">
      <tr><th>Case</th><th>Swelling stops growing</th><th>Eye back to normal</th></tr>
      <tr><td>One eye, after an injury</td><td>Within a few days of clean water</td><td>2 to 4 weeks</td></tr>
      <tr><td>Both eyes, water problem</td><td>About a week once the water is fixed</td><td>3 to 6 weeks</td></tr>
      <tr><td>Infection, with other signs</td><td>Needs antibacterial treatment</td><td>Weeks to months; the eye may stay cloudy or be lost</td></tr>
    </table></div>
    <p>These are typical ranges from keepers' experience, not measured figures. A badly damaged eye can rupture or be lost. Fish adapt well to one eye: feed it where it can see the food and keep fast, pushy tank mates away while it adjusts.</p>
"""),
            ("stop", "When to Stop Treating Pop-Eye", """
    <ul>
      <li>Any medicine course is finished, exactly as the label says.</li>
      <li>The eye has not grown for at least a week, compared with your photos.</li>
      <li>The fish is eating and swimming normally.</li>
      <li>Ammonia and nitrite read 0 and nitrate is under 40 ppm.</li>
    </ul>
    <p>Then find what caused it. A single injury needs the sharp decor or bully gone. Pop-eye in both eyes, or in several fish, points to the tank: check stocking with the <a href="/tools/fish-tank-stocking-calculator/">aquarium stocking calculator</a> and track a week of results in the <a href="/tools/aquarium-log/">aquarium log</a>.</p>
"""),
        ],
        "faq": [
            ("Can pop-eye heal on its own?", "Pop-eye in one eye from an injury often heals on its own in 2 to 4 weeks if the water is clean. Pop-eye in both eyes usually means a water problem or an infection, which does not go away until that cause is fixed."),
            ("Is pop-eye contagious?", "Pop-eye itself is not, but the infection or water problem behind it can affect other fish. If more than one fish has bulging eyes, treat the whole tank's water and move the sick fish to a hospital tank."),
            ("Does Epsom salt cure pop-eye?", "No. Many keepers use Epsom salt in a hospital tank to help the fish shed fluid, commonly about 1 tablespoon per 5 gallons, but it does not treat an infection. Clean water does most of the work, and antibiotics are needed when an infection is the cause."),
            ("Why does my goldfish have bulging eyes?", "Telescope goldfish, black moors, celestial eye and bubble eye goldfish are bred with large, protruding eyes, and that is normal. If a goldfish's eyes have started bulging recently, or one eye bulges more than the other, it is pop-eye."),
            ("Can a fish lose an eye from pop-eye?", "Yes, in severe or late cases the eye can rupture or be lost. Most fish adapt well to one eye if they can still find food and are not bullied."),
            ("How do I prevent pop-eye?", "Keep ammonia and nitrite at 0 with regular water changes, avoid overcrowding, remove sharp decor and use a soft net or a cup to move fish."),
        ],
        "reminder": {
            "lead": "Pick the day you started. Day 3 and day 7 are when you compare the eye with your first photo and decide whether clean water is enough.",
            "checks": [
                {"day": 3, "text": "Compare the eye with your day-0 photo. Bigger, both eyes, or a swollen belly? Move to a hospital tank and start antibacterial treatment."},
                {"day": 7, "text": "Has the swelling gone down? One eye improving: keep the water clean. Both eyes still bulging after a week: start or continue an antibacterial course."},
                {"day": 14, "text": "Eye not growing for a week? Finish any medicine course, lower Epsom salt with normal water changes and go back to your weekly routine."},
            ],
        },
        "method": (
            "The link between bulging eyes and bacterial or parasitic disease comes from the Merck Veterinary Manual; the antibiotic rules (hospital tank, full course, no bath antibiotics in a tank with a biological filter) come from University of Florida publication FA084. "
            "The one-eye versus both-eyes rule, the Epsom salt dose, the day-by-day plan and the healing times are common aquarium practice and our summary, not figures from those sources. "
            "FishCare AI did not test these treatments, and this page is not veterinary advice."
        ),
        "refs": [MERCK_BACT, MERCK_PARA, UF_FA084],
        "related": [("/guides/cloudy-eye-treatment/", "Cloudy Eye Treatment"), ("/guides/fin-rot-treatment/", "Fin Rot Treatment"),
                    ("/tools/aquarium-log/", "Aquarium Log"), ("/tools/water-parameter-checker/", "Water Parameter Checker"),
                    ("/tools/fish-treatment-planner/", "Fish Treatment Planner"), ("/tools/fish-symptom-checker/", "Fish Symptom Checker")],
        "listing": ("Goldfish, a fish often seen with pop-eye", "Pop-Eye Treatment", "One eye or both, Epsom salt, antibiotics and recovery time."),
        "listing_img": "/assets/encyclopedia/real/goldfish-wikimedia-real.jpg",
    },
    # ─────────────────────────────── Cloudy eye ────────────────────────────────
    {
        "slug": "cloudy-eye-treatment",
        "short": "Cloudy Eye Treatment",
        "title": "Cloudy Eye in Fish: Causes, Treatment and When It Clears",
        "h1": "Cloudy Eye in Fish: What Causes It and How to Clear It",
        "desc": "Fish with cloudy eyes? Usually the water, sometimes an injury or infection. How to tell cloudy eye from cataracts, a day-by-day treatment plan and when it clears.",
        "image": "/assets/encyclopedia/real/oscar-fish-wikimedia-real.jpg",
        "meta": "🌫️ Film on the surface or white pupil? &nbsp;|&nbsp; 🧪 Water first &nbsp;|&nbsp; 📸 Photo on day 0, recheck day 3 and day 7",
        "intro": (
            "<p><strong>Cloudy eye</strong> in fish is a grey or white haze over the eye. In aquariums the most common cause is the water: ammonia, nitrite, a pH swing or dirty water irritates the clear outer layer of the eye, and it turns milky. "
            "That kind of cloudiness usually clears within a week or two once the water is fixed. Cloudiness from an injury or an infection takes longer, and a white pupil that looks solid, rather than a film over the surface, may be a cataract, which usually doesn't clear.</p>"
        ),
        "urgent": (
            "<strong>Treat it as urgent if:</strong> the eye is also bulging, bleeding or covered in white fuzz, the fish stops eating, "
            "or several fish have cloudy eyes at once. Several fish at once almost always means a water problem: test ammonia and nitrite now."
        ),
        "sections": [
            ("signs", "Cloudy Eye or Cataract?", """
    <div class="table-wrap"><table class="ptbl">
      <tr><th>What you see</th><th>Most likely cause</th><th>Clears?</th></tr>
      <tr><td>Grey or milky film over the whole eye, both eyes</td><td>Water quality: ammonia, nitrite, high nitrate or a pH swing</td><td>Usually, within 1–2 weeks of clean water</td></tr>
      <tr><td>Film over one eye only</td><td>Injury from a net, decor, a fight or a jump</td><td>Usually, in 1–3 weeks</td></tr>
      <tr><td>Cloudy eye that is also bulging or red</td><td>Bacterial infection, often after an injury</td><td>Often, with treatment. See the <a href="/guides/pop-eye-treatment/">pop-eye guide</a></td></tr>
      <tr><td>White fluffy tufts on the eye</td><td>Fungus or columnaris on damaged tissue</td><td>Needs treatment</td></tr>
      <tr><td>The pupil itself is white and solid, the surface is clear</td><td>Cataract: old age, diet, or eye flukes in pond and wild fish</td><td>Usually not; most fish cope well</td></tr>
    </table></div>
    <p>Look at the eye from the side with a torch. If the haze sits on the surface and you can still make out the pupil underneath, it is the cornea and it is usually reversible. If the surface is clear and the white is inside, it is the lens.</p>
"""),
            ("schedule", "Day-by-Day Cloudy Eye Treatment Plan", """
    <p>Take a clear photo of the eye on day 0 in the same light you will use for every recheck. Green rows are the points where you decide what happens next.</p>
    <div class="table-wrap"><table class="ptbl day-tbl">
      <tr><th>Day</th><th>What to do</th><th>What to expect</th></tr>
      <tr><td>Day 0</td><td>Test ammonia, nitrite, nitrate and pH. Photograph the eye. Change 30–50% of the water with dechlorinated water at the same temperature and pH. Remove sharp decor and check for bullies.</td><td>The eye has a grey or white film.</td></tr>
      <tr><td>Days 1–2</td><td>Change 25–50% of the water daily if ammonia or nitrite reads above 0, otherwise every other day. Keep the pH steady: change water in smaller amounts if your tap water's pH is very different. Feed lightly.</td><td>No visible change yet.</td></tr>
      <tr class="chk"><td>Day 3 · recheck</td><td>Compare with the photo. Thicker, fuzzy, bulging or red? Move the fish to a hospital tank and start antibacterial treatment.</td><td>Water-related cloudiness looks the same or slightly thinner.</td></tr>
      <tr><td>Days 4–6</td><td>Keep the water clean and stable. If you started medicine, follow the label exactly, in a hospital tank.</td><td>The edge of the eye starts to clear first.</td></tr>
      <tr class="chk"><td>Day 7 · recheck</td><td>Is the film thinner? Keep going with clean water. Unchanged after a week of good water: start an antibacterial course or ask a fish vet.</td><td>Many water-related cases are clearly better.</td></tr>
      <tr class="chk"><td>Day 14 · stop check</td><td>Finish any medicine course. Go back to your weekly routine once the eye has been clearing for a week. A solid white pupil that has not changed is probably a cataract.</td><td>The eye keeps clearing over the next week or two.</td></tr>
    </table></div>
"""),
            ("antibiotics", "When Cloudy Eye Needs Medicine", """
    <p>Most cloudy eyes need clean water, not medicine. Antibacterial treatment makes sense when:</p>
    <ul>
      <li>the cloudiness gets thicker after 3 days of clean water, or has not improved after a week,</li>
      <li>the eye is also bulging, bleeding or has white fuzz,</li>
      <li>there are sores, red streaks or fin rot on the same fish, or</li>
      <li>several fish are affected and the water tests clean.</li>
    </ul>
    <p>Treat in a hospital tank and finish the full course. UF/IFAS advises against antibiotics in a tank with a biological filter, because they can harm the bacteria that process ammonia. Don't switch between medicines every few days: if one full course has not helped, ask a fish vet.</p>
    <p>Pond fish and wild-caught fish can get cataracts from eye flukes, a parasite that reaches the eye as a larva. Merck lists praziquantel as the usual treatment for flukes in ornamental fish, but the cloudy lens they leave behind does not usually clear.</p>
"""),
            ("healing", "How Long Cloudy Eye Takes to Clear", """
    <div class="table-wrap"><table class="ptbl">
      <tr><th>Cause</th><th>Stops getting worse</th><th>Clears</th></tr>
      <tr><td>Water quality</td><td>Within a few days of clean water</td><td>1 to 2 weeks</td></tr>
      <tr><td>Injury, one eye</td><td>Within a few days</td><td>1 to 3 weeks; a small scar can stay</td></tr>
      <tr><td>Infection</td><td>Needs antibacterial treatment</td><td>2 to 4 weeks after treatment starts</td></tr>
      <tr><td>Cataract</td><td>Varies</td><td>Usually doesn't clear</td></tr>
    </table></div>
    <p>These are typical ranges from keepers' experience, not measured figures. Fish with one cloudy eye or a cataract usually eat and live normally; feed them where they can see the food.</p>
"""),
            ("stop", "When to Stop Treating Cloudy Eye", """
    <ul>
      <li>Any medicine course is finished, exactly as the label says.</li>
      <li>The eye has been getting clearer for at least a week, compared with your photos.</li>
      <li>Ammonia and nitrite read 0, nitrate is under 40 ppm and the pH has been steady.</li>
    </ul>
    <p>Cloudy eyes that keep coming back point to the water. The <a href="/tools/water-parameter-checker/">water parameter checker</a> shows which readings need action, and the <a href="/tools/aquarium-log/">aquarium log</a> helps you spot pH swings between water changes.</p>
"""),
        ],
        "faq": [
            ("Will cloudy eye go away on its own?", "Cloudy eye caused by poor water usually clears on its own within 1 to 2 weeks once the water is fixed. It does not clear while the water stays poor, and cloudiness from an infection may need treatment."),
            ("Is cloudy eye contagious?", "The cloudiness itself is not, but its cause can affect the whole tank. When several fish have cloudy eyes at once, the water is almost always the reason."),
            ("What is the difference between cloudy eye and a cataract?", "Cloudy eye is a film on the clear outer surface of the eye and usually clears. A cataract is a white, solid-looking lens inside the eye, behind a clear surface, and usually does not clear."),
            ("Can aquarium salt help cloudy eye?", "Salt can support fish that tolerate it, but it does not fix the cause. Clean, stable water is the treatment for most cases, and medicine is for the ones that keep getting worse."),
            ("Why does my betta have a cloudy eye?", "Small unheated or unfiltered tanks build up ammonia fast, and bettas also injure their eyes on decor or by jumping. A heated, filtered tank of at least 5 gallons with weekly water changes prevents most cases."),
            ("Can a fish go blind from cloudy eye?", "Most fish recover their sight once the cloudiness clears. Untreated infections and cataracts can leave a fish partly or fully blind in that eye, and most fish adapt well."),
        ],
        "reminder": {
            "lead": "Pick the day you started. Day 3 and day 7 are when you compare the eye with your first photo and decide whether clean water is enough.",
            "checks": [
                {"day": 3, "text": "Compare the eye with your day-0 photo. Thicker, fuzzy, bulging or red? Move to a hospital tank and start antibacterial treatment."},
                {"day": 7, "text": "Is the film thinner? Keep the water clean. No change after a week of good water? Start an antibacterial course or ask a fish vet."},
                {"day": 14, "text": "Eye clearing for a week? Finish any medicine course and go back to your weekly routine. A solid white pupil that has not changed is probably a cataract."},
            ],
        },
        "method": (
            "The antibiotic rules (hospital tank, full course, no bath antibiotics in a tank with a biological filter) come from University of Florida publication FA084; flukes and praziquantel come from the Merck Veterinary Manual. "
            "The cornea versus lens check, the day-by-day plan and the clearing times are common aquarium practice and our summary, not figures from those sources. "
            "FishCare AI did not test these treatments, and this page is not veterinary advice."
        ),
        "refs": [MERCK_BACT, MERCK_PARA, UF_FA084],
        "related": [("/guides/pop-eye-treatment/", "Pop-Eye Treatment"), ("/guides/fin-rot-treatment/", "Fin Rot Treatment"),
                    ("/tools/aquarium-log/", "Aquarium Log"), ("/tools/water-parameter-checker/", "Water Parameter Checker"),
                    ("/tools/fish-treatment-planner/", "Fish Treatment Planner"), ("/tools/fish-symptom-checker/", "Fish Symptom Checker")],
        "listing": ("Oscar fish, a species prone to cloudy eye", "Cloudy Eye Treatment", "Water, injury or cataract, and when it clears."),
        "listing_img": "/assets/encyclopedia/real/oscar-fish-wikimedia-real.jpg",
    },
    # ───────────────────────────── Black spot disease ──────────────────────────
    {
        "slug": "black-spot-disease",
        "short": "Black Spot Disease",
        "title": "Black Spot Disease in Fish: Causes and When to Treat",
        "h1": "Black Spots on Fish: Black Spot Disease, Ammonia Burns or Natural Color?",
        "desc": "Black spots on fish can be a harmless fluke larva, healing ammonia burns, natural color change or marine black ich. How to tell them apart and when to treat.",
        "image": "/assets/encyclopedia/real/goldfish-wikimedia-real.jpg",
        "meta": "⚫ Four common causes &nbsp;|&nbsp; 🧪 Test ammonia first &nbsp;|&nbsp; 📸 Photo on day 0, recheck day 7 and day 14",
        "intro": (
            "<p><strong>Black spots on fish</strong> have four common causes, and only some of them need treatment. "
            "<strong>Black spot disease</strong> proper is caused by the larvae of a fluke (a flatworm) that burrow into the skin; the fish walls each one off in a tiny cyst full of black pigment. "
            "It is common in pond and wild-caught fish and usually harmless, because the fluke needs a snail and a fish-eating bird to complete its life cycle, so it can't spread from fish to fish in an aquarium. "
            "In aquariums, black patches are just as often <strong>healing ammonia burns</strong> or <strong>natural color change</strong>. On saltwater fish, especially tangs, tiny black dots can be <strong>black ich</strong>, which does spread.</p>"
        ),
        "urgent": (
            "<strong>Act today if:</strong> the black patches appeared after the fish was gasping, hiding or the water was cloudy (test ammonia and nitrite now), "
            "a saltwater fish has many tiny black dots and is scratching against rocks, or the spots are raised, bleeding or growing fast."
        ),
        "sections": [
            ("signs", "What Are the Black Spots on My Fish?", """
    <div class="table-wrap"><table class="ptbl">
      <tr><th>What you see</th><th>Most likely cause</th><th>Needs treatment?</th></tr>
      <tr><td>Pinhead-sized raised black dots, scattered over the body and fins, on a pond or wild-caught fish</td><td>Black spot disease: encysted fluke larvae</td><td>Usually not. It can't spread in an aquarium.</td></tr>
      <tr><td>Flat black or dark smudges, often on goldfish or koi, after a water problem</td><td>Healing ammonia burns</td><td>Fix the water; the patches fade as the skin heals</td></tr>
      <tr><td>Dark patches that spread slowly on a healthy, active fish</td><td>Natural color change: goldfish, marble bettas, platies, mollies and others</td><td>No</td></tr>
      <tr><td>Tiny black dots on a saltwater fish (often a tang) that is scratching</td><td>Black ich: a small flatworm, <em>Paravortex</em></td><td>Yes: quarantine and treat</td></tr>
      <tr><td>Dark edges on fins that are getting shorter</td><td>Fin rot</td><td>Yes: see the <a href="/guides/fin-rot-treatment/">fin rot treatment plan</a></td></tr>
    </table></div>
"""),
            ("disease", "Black Spot Disease: The Fluke Larva", """
    <p>The fluke behind black spot disease has a three-host life cycle. Adults live in fish-eating birds; their eggs hatch in water and infect snails; the snails release larvae that burrow into fish skin and form cysts. The Merck Veterinary Manual notes that fish are usually an intermediate host for these flukes, and that the encysted larva is the stage normally seen on fish.</p>
    <ul>
      <li><strong>It stops in your tank.</strong> Without the bird, the cycle can't finish, so the spots won't multiply or move to other fish.</li>
      <li><strong>It is usually harmless.</strong> A few spots rarely bother the fish. Very heavy infections, especially on the gills, can stress small fish.</li>
      <li><strong>The spots last months.</strong> The cysts fade slowly as the larvae die, often over several months.</li>
      <li><strong>Ponds are different.</strong> In an outdoor pond with snails and visiting herons or kingfishers, the cycle can continue. Reducing snails and keeping birds off breaks it.</li>
    </ul>
    <p>Treatment is optional. Praziquantel is the usual medicine for flukes in ornamental fish according to Merck; it can kill the larvae, but the black pigment can stay for a while afterwards.</p>
"""),
            ("schedule", "Day-by-Day Plan for Black Spots", """
    <p>Most black spots are slow, so the plan is mostly about ruling out the urgent causes and then watching. Photograph the spots on day 0 from the same side each time.</p>
    <div class="table-wrap"><table class="ptbl day-tbl">
      <tr><th>Day</th><th>What to do</th><th>What to expect</th></tr>
      <tr><td>Day 0</td><td>Test ammonia, nitrite and nitrate. Photograph the spots. If ammonia or nitrite is above 0, change 30–50% of the water now. On a saltwater fish with tiny moving dots, quarantine it.</td><td>Spots look the same as yesterday.</td></tr>
      <tr><td>Days 1–6</td><td>Keep ammonia and nitrite at 0 with water changes. Watch for scratching, clamped fins or loss of appetite.</td><td>No change, which is normal for all four causes.</td></tr>
      <tr class="chk"><td>Day 7 · recheck</td><td>Compare with the photo. Spreading fast or raised and bleeding: treat or ask a fish vet. Fading at the edges after a water problem: healing ammonia burns.</td><td>Ammonia burns start to fade; fluke spots and natural color stay the same.</td></tr>
      <tr class="chk"><td>Day 14 · recheck</td><td>Stable spots on a healthy, active fish that is eating well need no treatment. Keep the water clean and recheck in a month.</td><td>Natural color can keep changing slowly for months.</td></tr>
    </table></div>
"""),
            ("other", "Ammonia Burns, Natural Color and Black Ich", """
    <h3>Healing ammonia burns</h3>
    <p>Goldfish and koi often develop black smudges after an ammonia spike, especially in new tanks or after a filter crash. The black is the skin healing, not a new disease. Fix the water first, keep it clean, and the patches usually fade over a few weeks. If you see this after a cycle problem, the <a href="/guides/new-tank-syndrome/">new tank syndrome guide</a> covers what to do day by day.</p>
    <h3>Natural color change</h3>
    <p>Many fish change color as they grow. Goldfish can gain or lose black, marble bettas change pattern throughout their lives, and platies and mollies often develop black speckles. If the fish is eating, active and the spots are flat and smooth, it is almost certainly color.</p>
    <h3>Black ich on saltwater fish</h3>
    <p>Black ich is not ich. It is a tiny flatworm, <em>Paravortex</em>, that mostly affects tangs and surgeonfish. Fish scratch against rocks and may breathe faster. Quarantine the fish; treatments used in practice are a freshwater dip followed by praziquantel in quarantine. Unlike freshwater black spot disease it does spread between fish in the same tank.</p>
"""),
            ("stop", "When You Can Stop Worrying", """
    <ul>
      <li>The spots have not spread for two weeks, compared with your photos.</li>
      <li>The fish is eating, active and not scratching.</li>
      <li>Ammonia and nitrite read 0 and nitrate is under 40 ppm.</li>
    </ul>
    <p>Track a few weeks of test results in the free <a href="/tools/aquarium-log/">aquarium log</a>. If the black patches came after a water problem, that log is also how you will see whether it happens again.</p>
"""),
        ],
        "faq": [
            ("Is black spot disease contagious to other fish?", "Not in an aquarium. The fluke that causes it needs a snail and a fish-eating bird to complete its life cycle, so the spots can't spread from fish to fish in a tank. In outdoor ponds with snails and visiting birds, new fish can be infected."),
            ("Do I need to treat black spot disease?", "Usually not. A few spots rarely harm the fish and fade over months. Praziquantel can be used for heavy infections, but the black pigment can stay for a while afterwards."),
            ("Why is my goldfish getting black spots?", "Most often either natural color change, which is common in young goldfish, or healing ammonia burns after a water problem. Test ammonia and nitrite: if either was high recently, the black patches are likely healing skin and will fade."),
            ("Are black spots on a betta normal?", "Often, yes. Marble bettas change color and pattern throughout their lives. Spots that are flat and smooth on an active, eating betta are almost always color. Dark, shrinking fin edges are different and can be fin rot."),
            ("What is black ich?", "Black ich is a small flatworm, Paravortex, that mainly affects saltwater tangs. It looks like tiny black dots and makes fish scratch against rocks. It is not related to freshwater black spot disease and it does spread, so quarantine affected fish."),
            ("Can humans get black spot disease from fish?", "The black spot fluke completes its life cycle in birds, not in people, and it isn't considered a risk to people who keep fish. Wash your hands after working in the tank as you would anyway."),
        ],
        "reminder": {
            "lead": "Pick the day you noticed the spots. Day 7 and day 14 are when you compare with your first photo and decide whether they need treatment.",
            "checks": [
                {"day": 7, "text": "Compare the spots with your day-0 photo. Spreading fast, raised or bleeding? Treat or ask a fish vet. Fading at the edges after a water problem? Healing ammonia burns."},
                {"day": 14, "text": "Spots stable on a healthy, eating fish? No treatment needed. Keep ammonia and nitrite at 0 and recheck in a month."},
            ],
        },
        "method": (
            "Fluke life cycles, fish as intermediate hosts and praziquantel as the usual treatment come from the Merck Veterinary Manual's chapter on parasitic diseases of fish. "
            "The three-host life cycle of the black spot fluke, ammonia burns, natural color change and black ich are well-established aquarium knowledge; the day-by-day plan is our practical summary. "
            "FishCare AI did not test these treatments, and this page is not veterinary advice."
        ),
        "refs": [MERCK_PARA, MERCK_BACT],
        "related": [("/guides/ich-treatment/", "Ich Treatment"), ("/guides/saltwater-ich-treatment/", "Saltwater Ich Treatment"),
                    ("/guides/fin-rot-treatment/", "Fin Rot Treatment"), ("/guides/new-tank-syndrome/", "New Tank Syndrome"),
                    ("/tools/aquarium-log/", "Aquarium Log"), ("/tools/fish-symptom-checker/", "Fish Symptom Checker")],
        "listing": ("Goldfish, a fish that often shows black patches", "Black Spot Disease", "Fluke larva, ammonia burns, natural color or black ich."),
        "listing_img": "/assets/encyclopedia/real/goldfish-wikimedia-real.jpg",
    },
]


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def render(g: dict) -> str:
    url = f"{SITE}/guides/{g['slug']}/"
    img = SITE + g["image"]
    breadcrumb = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Guides", "item": SITE + "/guides/"},
        {"@type": "ListItem", "position": 3, "name": g["short"], "item": url}]}
    article = {"@context": "https://schema.org", "@type": "Article", "headline": g["title"], "description": g["desc"],
               "datePublished": DATE, "dateModified": DATE,
               "author": {"@type": "Organization", "name": "FishCare AI editorial team", "url": SITE + "/editorial-policy/"},
               "publisher": {"@type": "Organization", "name": "FishCare AI", "logo": {"@type": "ImageObject", "url": SITE + "/assets/fishcare-logo.svg"}},
               "image": img, "mainEntityOfPage": url}
    faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in g["faq"]]}

    cfg = {"slug": g["slug"], "title": g["short"], "url": url, "checks": g["reminder"]["checks"]}
    rem = f"""<div class="rem-box" id="rem-box" data-cfg="{esc(json.dumps(cfg, ensure_ascii=False))}">
  <h3>⏰ Set your recheck reminders</h3>
  <p>{g['reminder']['lead']}</p>
  <div class="rem-row"><div><label for="rem-start">Started on</label><input type="date" id="rem-start"></div><button type="button" id="rem-ics">Add to my calendar (.ics)</button></div>
  <ul class="rem-list" id="rem-list"></ul>
  <div class="rem-app"><p>Not sure what you are looking at? Take a photo in the FishCare AI app for iPhone, iPad and Android: the health check reads the symptoms, tells you how urgent it is and schedules follow-up check-ins every 12 to 48 hours depending on how the fish is doing. You can also log a medicine plan with a reminder for every dose. Reminders and the full plan need a FishCare Plus subscription.</p>
  <a href="/app/?utm_source=web&amp;utm_medium={g['slug']}-reminder">See the app</a></div>
</div>
"""
    body_sections = []
    for i, (sid, h2, inner) in enumerate(g["sections"]):
        body_sections.append(f'    <h2 id="{sid}">{h2}</h2>{inner.rstrip()}\n')
        if sid == "schedule":
            body_sections.append("\n" + rem)
    faq_html = "".join(f"    <h3>{esc(q)}</h3>\n    <p>{esc(a)}</p>\n" for q, a in g["faq"])
    refs = "".join(f'      <li><a href="{u}" target="_blank" rel="noopener">{esc(t)}</a></li>\n' for u, t in g["refs"])
    related = "".join(f'<a href="{h}">{esc(t)}</a>' for h, t in g["related"])
    here = f"/guides/{g['slug']}/"
    cluster = "".join('      <a href="%s"%s>%s</a>\n' % (h, ' class="cur"' if h == here else "", t) for h, t in CLUSTER)
    toc_items = [(sid, h2) for sid, h2, _ in g["sections"]] + [("faq", "FAQ")]
    toc = "".join(f'      <a href="{here}#{sid}">{h2}</a>\n' for sid, h2 in toc_items)

    return f"""<!DOCTYPE html>
<html lang="en" data-content-page="true" data-cms-sync="off">
<head>
<meta charset="utf-8"/>
<link href="/favicon.svg" rel="icon" type="image/svg+xml"/>
<meta name="viewport" content="width=device-width,initial-scale=1"/>
<title>{esc(g['title'])}</title>
<meta name="description" content="{esc(g['desc'])}"/>
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1"/>
<link rel="canonical" href="{url}"/>
<meta property="og:type" content="article"/>
<meta property="og:site_name" content="FishCare AI"/>
<meta property="og:title" content="{esc(g['title'])}"/>
<meta property="og:description" content="{esc(g['desc'])}"/>
<meta property="og:url" content="{url}"/>
<meta property="og:image" content="{img}"/>
<meta name="twitter:card" content="summary_large_image"/>
<script type="application/ld+json">{json.dumps(breadcrumb, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(article, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(faq, ensure_ascii=False)}</script>
{STYLES}{SCRIPTS_HEAD}{MOBILE_AND_REM}</head>
<body>
{NAV}

<main>
<section class="guide-hero">
  <div class="con">
    <div class="breadcrumb">
      <a href="/">Home</a><span>/</span>
      <a href="/guides/">Guides</a><span>/</span>
      <span style="color:rgba(255,255,255,.9)">{esc(g['short'])}</span>
    </div>
    <div class="tag" style="background:rgba(255,255,255,.18);color:rgba(255,255,255,.92)">🩺 Fish Health</div>
    <h1>{esc(g['h1'])}</h1>
    <div class="guide-meta">{g['meta']}</div>
  </div>
</section>

<div class="artlay">
  <article class="artc">
    <p class="page-meta">Updated {DATE_NICE} · FishCare AI editorial team</p>
    {g['intro']}

    <div class="callout callout-warn">{g['urgent']}</div>

{''.join(body_sections)}
    <h2 id="faq">{esc(g['short'])} FAQ</h2>
{faq_html}
    <h2 id="method">How We Checked This Guide</h2>
    <p>{g['method']}</p>

    <h2 id="references">References</h2>
    <ul class="refs">
{refs}    </ul>

    <h2 id="related">Related Guides and Tools</h2>
    <div class="guide-links">{related}</div>
  </article>

  <aside class="sidebar">
    <div class="cluster-nav">
      <p class="sb-h">Fish Health</p>
{cluster}    </div>
    <div class="toc">
      <p class="sb-h">On this page</p>
{toc}    </div>
  </aside>
</div>
</main>

{FOOTER}

{REM_SCRIPT}</body>
</html>
"""


def main() -> None:
    for g in GUIDES:
        out = ROOT / "guides" / g["slug"] / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(render(g), encoding="utf-8")
        print("wrote", out.relative_to(ROOT))


if __name__ == "__main__":
    main()
