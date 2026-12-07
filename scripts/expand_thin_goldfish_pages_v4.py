"""Final small top-up (Dec 2026) so every page's <article> alone passes 1500 words."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from expand_thin_goldfish_pages import patch_html, patch_json  # noqa: E402

T = 'guides/telescope-goldfish-care/'

PAGES = {
T + 'breeding': dict(json='telescope', slug='breeding', sections=[
 ('egg-eating', 'Why eggs disappear so quickly',
  '<p>Adult goldfish, telescopes included, eat their own eggs and fry readily. Spawning mops left in the main tank for even a few hours often end up nearly empty. Moving eggs on the morning of the spawn is the single biggest factor in how many survive.</p>')],
 faq=[('Do telescope goldfish eat their own eggs?', 'Yes. Adults readily eat eggs and fry, which is why eggs are moved to a separate rearing tank soon after spawning rather than left with the parents.')]),
T + 'feeding': dict(json='telescope', slug='feeding', sections=[
 ('hand-feeding', 'Target feeding a struggling telescope',
  '<p>Some telescopes learn to take food from feeding tongs or a pipette held still near them. Keep tools well away from the eyes, never chase the fish, and stop if it seems stressed.</p>')],
 faq=[('Can I hand-feed a telescope goldfish?', 'Many telescopes learn to take food from tongs or a pipette held still close to them. Keep tools away from the eyes and stop if the fish seems stressed.')]),
T + 'swim-bladder': dict(json='telescope', slug='swim-bladder', sections=[
 ('fasting', 'Short pauses versus prolonged fasting',
  '<p>A pause of a day or so is sometimes suggested when floating clearly follows meals. Longer fasting weakens the fish, hides the real cause and should only happen on professional advice.</p>')],
 faq=[('Should I stop feeding a goldfish with swim bladder problems?', 'A short pause of a day or so is sometimes suggested when signs follow meals, but prolonged fasting weakens fish and can hide the cause. Ask a fish vet before withholding food longer.')]),
T + 'diseases': dict(json='telescope', slug='diseases', sections=[
 ('after-recovery', 'After a fish recovers',
  '<p>Recovery is a good moment to review what went wrong. Look back at your notes: was there a new fish, a missed water change, a filter clean or a temperature swing before the first signs? Fix that link in the chain, keep testing a little more often for a few weeks, and return the fish to the main tank only once it is eating, swimming and breathing normally.</p>')],
 faq=[('How long does fin rot take to heal?', 'Once the cause is fixed, fins usually begin to regrow over several weeks. New growth often looks thin and clear at first. Continued loss after treatment needs another assessment.')]),
T + 'not-eating': dict(json='telescope', slug='not-eating', sections=[
 ('older-telescopes', 'Appetite in older telescopes',
  '<p>Telescopes can live for many years, and older fish often eat more slowly and less eagerly than they did when young. Their vision may also worsen. Give older fish their own feeding spot, offer soft, easy-to-find food and keep companions calm. A gradual, mild slowdown can be normal with age; a sudden drop, weight loss or new physical signs is not, and should be investigated like any other refusal.</p>')],
 faq=[('Should I try a different food if my goldfish will not eat?', 'A softer or smaller food can help if the fish tries but struggles. Change one thing at a time, and test water and look for illness first rather than cycling through many foods.')]),
'guides/goldfish-care/tank-mate-groups': dict(json='goldfish', slug='tank-mate-groups', sections=[
 ('before-buying', 'Questions to ask before buying a companion',
  '<ul>'
  '<li>What is the exact species name, and how large does it grow as an adult?</li>'
  '<li>What temperature range does it need long term, not just to survive?</li>'
  '<li>Does it need a group of its own kind, and is there room for that group?</li>'
  '<li>Is it known to nip fins, rasp skin or chase slower fish?</li>'
  '<li>Where will it go if the pairing does not work?</li>'
  '</ul>'
  '<p>If a shop cannot answer these questions, look up the species before buying rather than relying on a mixed display tank.</p>')],
 faq=[('Can goldfish live with bristlenose plecos?', 'It is not recommended. Bristlenose plecos are smaller than common plecos but still tropical, and plecos have been reported to rasp the skin of slow goldfish. Keep them in separate setups.')]),
}

if __name__ == '__main__':
    by_file = {}
    for rel, cfg in PAGES.items():
        print(rel, patch_html(rel, cfg))
        by_file.setdefault(cfg['json'], []).append(cfg)
    patch_json(by_file)
