(() => {
  const path = window.location.pathname.replace(/\/$/, '');
  const recommendations = {
    // /tools/tank-size-calculator was merged into /tools/aquarium-size-calculator
    // and now 301s there, so it no longer needs its own entry.
    '/tools/aquarium-size-calculator': {
      targets: ['#vol-result'],
      eyebrow: 'Related tool',
      title: 'Check which fish fit this aquarium',
      description: 'Use your tank volume as the starting point, then compare compatible species.',
      href: '/tools/fish-compatibility-checker/',
      button: 'Fish Compatibility Checker →'
    },
    '/tools/fish-compatibility-checker': {
      targets: ['#compat-results'],
      eyebrow: 'Related tool',
      title: 'Confirm your tank has enough water volume',
      description: 'Calculate usable gallons before finalising a fish combination.',
      href: '/tools/aquarium-size-calculator/',
      button: 'Aquarium Volume Calculator →'
    },
    '/tools/fish-feeding-calculator': {
      targets: ['#feeding-result'],
      eyebrow: 'Related tool',
      title: 'Keep feeding from affecting water quality',
      description: 'Check the readings that can change when a tank is overfed.',
      href: '/tools/water-parameter-checker/',
      button: 'Water Parameter Checker →'
    },
    '/tools/betta-fish-water-parameters': {
      targets: ['#betta-result'],
      eyebrow: 'Related tool',
      title: 'Compare against general community ranges',
      description: 'Score the same readings against a mixed community tank instead of a betta.',
      href: '/tools/water-parameter-checker/',
      button: 'Water Parameter Checker →'
    },
    '/tools/water-parameter-checker': {
      targets: ['#calc-result'],
      eyebrow: 'Related tool',
      title: 'Match equipment to your aquarium',
      description: 'Use your tank size to plan filtration, heating and circulation.',
      href: '/tools/aquarium-equipment-calculator/',
      button: 'Equipment Calculator →'
    },
    '/tools/aquarium-equipment-calculator': {
      targets: ['#equip-result'],
      eyebrow: 'Related tool',
      title: 'Check the water your equipment needs to protect',
      description: 'Review the core readings after setting up filtration and heating.',
      href: '/tools/water-parameter-checker/',
      button: 'Water Parameter Checker →'
    },
    // Koi pond cluster. Each tool hands off to the one whose answer it needs
    // next, so the six pages form a loop rather than all pointing at the hub.
    '/tools/koi-pond-calculator': {
      targets: ['#pond-result'],
      eyebrow: 'Related tool',
      title: 'Turn that volume into a stocking limit',
      description: 'See how many koi the pond supports once the fish reach adult size.',
      href: '/tools/koi-pond-stocking-calculator/',
      button: 'Koi Stocking Calculator \u2192'
    },
    '/tools/koi-pond-stocking-calculator': {
      targets: ['#stock-result'],
      eyebrow: 'Related tool',
      title: 'Work out what that stocking level eats',
      description: 'Daily food weight for these fish, set by the water temperature.',
      href: '/tools/koi-feeding-calculator/',
      button: 'Koi Feeding Calculator \u2192'
    },
    '/tools/koi-pond-pump-calculator': {
      targets: ['#pump-result'],
      eyebrow: 'Related tool',
      title: 'Check the pond volume behind that flow rate',
      description: 'Turnover is only as accurate as the gallon figure it is based on.',
      href: '/tools/koi-pond-calculator/',
      button: 'Koi Pond Calculator \u2192'
    },
    '/tools/koi-pond-liner-calculator': {
      targets: ['#liner-result'],
      eyebrow: 'Related tool',
      title: 'How much water will that pond hold?',
      description: 'The same length, width and depth converted into gallons and litres.',
      href: '/tools/koi-pond-calculator/',
      button: 'Koi Pond Calculator \u2192'
    },
    '/tools/koi-pond-salt-calculator': {
      targets: ['#salt-result'],
      eyebrow: 'Related tool',
      title: 'Check the readings before you treat',
      description: 'Ammonia, nitrite, nitrate and pH often explain what salt cannot fix.',
      href: '/tools/water-parameter-checker/',
      button: 'Water Parameter Checker \u2192'
    },
    '/tools/koi-feeding-calculator': {
      targets: ['#feed-result'],
      eyebrow: 'Related tool',
      title: 'Is the pond carrying too many fish?',
      description: 'Feeding problems and stocking problems usually turn out to be the same one.',
      href: '/tools/koi-pond-stocking-calculator/',
      button: 'Koi Stocking Calculator \u2192'
    },
    '/tools/fish-tank-stocking-calculator': {
      targets: ['#stock-result'],
      eyebrow: 'Related tool',
      title: 'Check these fish get along',
      description: 'Stocking level is one limit. Temperament, temperature and pH are the others.',
      href: '/tools/fish-compatibility-checker/',
      button: 'Fish Compatibility Checker →'
    },
    '/tools/aquarium-substrate-calculator': {
      targets: ['#sub-result'],
      eyebrow: 'Related tool',
      title: 'Check the water volume behind that footprint',
      description: 'Turn the same length and width into usable gallons and litres.',
      href: '/tools/aquarium-size-calculator/',
      button: 'Aquarium Volume Calculator →'
    },
    '/tools/aquarium-planner': {
      targets: ['#tank-result'],
      eyebrow: 'Related tool',
      title: 'Calculate your aquarium’s usable water',
      description: 'Turn the recommended tank size into real gallons, litres and water weight.',
      href: '/tools/aquarium-size-calculator/',
      button: 'Aquarium Volume Calculator →'
    }
  };

  // ── Result-driven "next steps" card ────────────────────────────────────
  // Reads the gallons the calculator just produced and points to the
  // matching /tank-sizes/ guide plus the tools that need that volume next.
  // The same links exist statically in the page's #tank-size-guides block
  // (scripts/add_calc_tank_links.py); this card only puts the relevant one
  // in front of the user at the moment they have a number.
  const SIZE_PAGES = [5, 10, 20, 29, 40, 50, 55, 100];
  const COLDWATER = /^\/calculators\/(goldfish|koi-fish)-tank-size$/;
  const sizeTargets = {
    '/calculators/angelfish-tank-size': '#result', '/calculators/betta-fish-tank-size': '#result',
    '/calculators/discus-fish-tank-size': '#result', '/calculators/goldfish-tank-size': '#result',
    '/calculators/guppy-tank-size': '#result', '/calculators/koi-fish-tank-size': '#result',
    '/calculators/molly-fish-tank-size': '#result', '/calculators/oscar-fish-tank-size': '#result',
    '/calculators/swordtail-fish-tank-size': '#result', '/calculators/zebra-danio-tank-size': '#result',
    '/calculators/grouper-fish-tank-size': '#gr-result', '/calculators/rainbow-fish-tank-size': '#rf-result',
    '/calculators/tang-fish-tank-size': '#tg-result',
    '/tools/aquarium-size-calculator': '#vol-result', '/tools/aquarium-heater-calculator': '#h-out',
    '/tools/aquarium-weight-calculator': '#w-out', '/tools/aquarium-equipment-calculator': '#equip-result'
  };
  // Tools whose result does not restate the volume: read it from the input.
  const volInputs = {
    '/tools/aquarium-heater-calculator': ['#h-vol', '#h-vol-unit'],
    '/tools/aquarium-weight-calculator': ['#w-vol', '#w-vol-unit'],
    '/tools/aquarium-equipment-calculator': ['#eq-volume', null]
  };
  const gallonsIn = (el) => {
    const vi = volInputs[path];
    if (vi) {
      const inp = document.querySelector(vi[0]);
      const unit = vi[1] && document.querySelector(vi[1]);
      const v = inp && parseFloat(inp.value);
      if (!(v > 0) || /will appear/i.test(el.textContent)) return null;
      return unit && /^l/i.test(unit.value) ? v / 3.785 : v;
    }
    const clone = el.cloneNode(true);
    clone.querySelectorAll('.tool-next-card,.tool-related-card').forEach((n) => n.remove());
    // Prefer the "recommended" figure when a calculator shows min + recommended.
    const rec = clone.querySelector('.rec .val, .res-box.rec');
    const text = ((rec && /gal|\bL\b/i.test(rec.textContent) ? rec.textContent + ' ' : '') + clone.textContent).replace(/\s+/g, ' ');
    let m = text.match(/(\d[\d,]*(?:\.\d+)?)\s*(?:US\s*)?(?:-\s*)?(?:gallons?|gal)\b/i);
    if (m) return parseFloat(m[1].replace(/,/g, ''));
    m = text.match(/(\d[\d,]*(?:\.\d+)?)\s*(?:L|litres?|liters?)\b/);
    return m ? parseFloat(m[1].replace(/,/g, '')) / 3.785 : null;
  };
  const nextCard = (gal) => {
    const size = SIZE_PAGES.find((s) => s >= Math.round(gal));
    const links = [];
    if (size) links.push([`/tank-sizes/${size}-gallon-fish-tank/`, `${size} Gallon Fish Tank guide`]);
    if (!/fish-tank-stocking-calculator/.test(path)) links.push(['/tools/fish-tank-stocking-calculator/', 'Stocking Calculator']);
    if (!/aquarium-heater-calculator/.test(path) && !COLDWATER.test(path)) links.push(['/tools/aquarium-heater-calculator/', 'Heater Calculator']);
    if (!/aquarium-weight-calculator/.test(path)) links.push(['/tools/aquarium-weight-calculator/', 'Tank Weight Calculator']);
    const g = Math.round(gal);
    const lead = size
      ? `Dimensions, filled weight and the best fish for a ${size}-gallon tank are in the ${size} gallon guide.`
      : `At ${g.toLocaleString()} gallons this is beyond a standard aquarium; check the stand and floor load first.`;
    return `<aside class="tool-next-card" data-gal="${g}" aria-label="Next steps for this tank size"><span class="tool-related-eyebrow">Next steps for your ~${g.toLocaleString()} gallon tank</span><p>${lead}</p><div class="tool-next-links">${links.map(([h, t], i) => `<a href="${h}"${i ? ' class="alt"' : ''}>${t} →</a>`).join('')}</div></aside>`;
  };
  const sizeSel = sizeTargets[path];
  if (sizeSel) {
    const run = () => {
      const target = document.querySelector(sizeSel);
      if (!target) return;
      const css = document.createElement('style');
      css.textContent = '.tool-next-card{margin:18px 0 0;padding:16px 18px;border:1px solid rgba(52,198,193,.55);border-radius:14px;background:rgba(28,180,166,.08);color:inherit}.tool-next-card p{margin:6px 0 12px;line-height:1.5}.tool-next-links{display:flex;flex-wrap:wrap;gap:8px}.tool-next-links a{display:inline-block;padding:9px 13px;border-radius:8px;background:#19b8ae;color:#06293a!important;font-weight:800;text-decoration:none}.tool-next-links a.alt{background:transparent;border:1px solid #19b8ae;color:inherit!important}.tool-related-eyebrow{display:block;font-size:.72rem;font-weight:800;letter-spacing:.08em;text-transform:uppercase;opacity:.78}';
      document.head.appendChild(css);
      let busy = false;
      const update = () => {
        if (busy) return;
        const gal = gallonsIn(target);
        const old = target.querySelector('.tool-next-card');
        if (!gal || gal < 1) { if (old) { busy = true; old.remove(); busy = false; } return; }
        if (old && old.dataset.gal === String(Math.round(gal))) return;
        busy = true;
        if (old) old.remove();
        target.insertAdjacentHTML('beforeend', nextCard(gal));
        busy = false;
      };
      update();
      new MutationObserver(update).observe(target, { childList: true, subtree: true, characterData: true });
    };
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', run, { once: true });
    else run();
  }

  const config = recommendations[path];
  if (!config) return;

  const placeholderPattern = /results? will show|choose a species|build a feeding plan|enter your water test|select (?:a |at least |two |fish)|add fish to compare|waiting for/i;
  const card = (item) => `<aside class="tool-related-card" aria-label="Related tool recommendation"><span class="tool-related-eyebrow">${config.eyebrow}</span><strong>${config.title}</strong><p>${config.description}</p><a href="${config.href}">${config.button}</a></aside>`;

  const addCardWhenReady = (target) => {
    const text = target.textContent.replace(/\s+/g, ' ').trim();
    const existing = target.querySelector('.tool-related-card');
    if (existing || !text || placeholderPattern.test(text)) return;
    target.insertAdjacentHTML('beforeend', card(config));
  };

  const start = () => {
    const style = document.createElement('style');
    style.textContent = '.tool-related-card{margin:18px 0 0;padding:18px;border:1px solid rgba(52,198,193,.55);border-radius:14px;background:linear-gradient(135deg,rgba(17,104,128,.24),rgba(28,180,166,.13));color:inherit}.tool-related-card strong{display:block;margin-top:4px;font-size:1.08rem;line-height:1.35}.tool-related-card p{margin:7px 0 14px;line-height:1.55}.tool-related-eyebrow{display:block;font-size:.72rem;font-weight:800;letter-spacing:.08em;text-transform:uppercase;opacity:.78}.tool-related-card a{display:inline-block;padding:10px 14px;border-radius:8px;background:#19b8ae;color:#06293a!important;font-weight:800;text-decoration:none}.tool-related-card a:hover,.tool-related-card a:focus-visible{background:#77f2e8;outline:2px solid currentColor;outline-offset:2px}';
    document.head.appendChild(style);
    config.targets.forEach((selector) => {
      const target = document.querySelector(selector);
      if (!target) return;
      addCardWhenReady(target);
      new MutationObserver(() => addCardWhenReady(target)).observe(target, { childList: true, subtree: true });
    });
  };

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', start, { once: true });
  else start();
})();
