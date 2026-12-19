/*
 * App call-to-action, shared by the static site and the species app.
 *
 * What a visitor sees depends on the device:
 *   iPhone/iPad  App Store box
 *   Android      Google Play box (PLAY_LIVE; set false to hide it again)
 *   Desktop      the same box with two QR codes (App Store and Google Play) instead
 *                of a store button; qrPair() builds them for every desktop box
 *
 * Fish-health pages ship a free water-checker box as plain HTML ([data-app-cta]).
 * On freshwater symptom and disease pages (HANDOFF placements) this script turns
 * it into a link to the free symptom checker, with the page's sign ticked, on
 * every device; the app box sits under the checker's result. On saltwater pages
 * (the checker is freshwater-only) phones get a store box instead. Fish-health
 * pages, and disease hubs that got the checker link, also get a store box
 * before the FAQ. On desktop the store boxes carry the two store QR codes.
 * Tool pages load this script with data-tool="<name>"; a box is added after the
 * tool's result. Tank-size calculators, and tools whose slug is a key in TOOLS, are
 * matched by path, so they need no data-tool attribute.
 * Compatibility pages (pairs and species hubs), care guides, aquascaping guides,
 * species profiles and tank-size pages without a static box get a box from
 * placeAutoBox(); long guides get a second one near
 * the top.
 *
 * Photo identification charts (/identify/<slug>) get one after the photo chart.
 *
 * Every box is a soft card written for one audience (audienceOf(): sick fish,
 * water testing, new tanks, stocking, feeding, equipment, daily care, ponds,
 * saltwater). It leads with the reader's problem and the feature that solves it,
 * then a line of fine print on what needs FishCare Plus. On desktop the button
 * goes to the matching #for-... card on /app/; on phones it goes to the store,
 * with a small "What's included" link to /app/. site-compliance.js picks the
 * floating bar's line from the same audiences.
 *
 * Every box also has a source (SOURCES: health, freshwater, reef, koi,
 * identify), picked from its audience by sourceOf(). The source sets the button
 * ("Track My Reef Tank"), the "First tank free" / "First pond free" note, the
 * desktop landing page (/aquarium-app/, /saltwater-aquarium-app/,
 * /koi-pond-app/) and the store attribution: App Store ct=<source> (with pt),
 * Google Play referrer utm_source=website&utm_campaign=<source>. Every view and
 * click event carries source and cta_text. Custom store pages are not approved
 * yet, so all sources open the generic store listing.
 *
 * Copy here describes what is live in BOTH stores (app 1.3.x): tanks and ponds
 * with care plans and reminders, water test logging, test strip photo reading
 * (not for ponds), AI photo health checks and fish ID, Ask FishCare, guest use
 * and FishCare Plus. Free: the first tank or pond; 3 test reads, 5 Ask FishCare
 * questions and 1 AI photo look a month; 30 days of water history. Plus still
 * has a daily cap, so say "no monthly limit", never "unlimited". Pond salt and
 * temperature-based feeding are free. Do not describe 1.4.0 features (new
 * paywalls, the in-app fish guide, reef trend chart, recovery photo compare)
 * until 1.4.0 is live in both stores. Check ../fishcare-ai-app/src (Scan.tsx,
 * StripScan.tsx, Ask.tsx, App.tsx FREE_HISTORY_DAYS) before changing what it
 * promises.
 */
(function () {
  'use strict';

  var STORE_URL = 'https://apps.apple.com/app/fishcare-ai/id6793299571';
  var PLAY_URL = 'https://play.google.com/store/apps/details?id=com.fishcareai.app';
  // Google Play listing is public (1.0.2 since 2026-11-15). Keep in step with site-compliance.js.
  var PLAY_LIVE = true;
  // App Store Connect > App Analytics > Campaigns. Installs are only attributed once set.
  var PROVIDER_TOKEN = '128992060';
  // Store QR codes for desktop. They encode the store links with ct=fc_qr /
  // utm_medium=qr (made with segno, error level L). Remake both if a store URL changes.
  var QR_CODES = [
    { src: '/assets/app-qr-app-store.svg', label: 'App Store', alt: 'QR code to download FishCare AI on the App Store' },
    { src: '/assets/app-qr-google-play.svg', label: 'Google Play', alt: 'QR code to get FishCare AI on Google Play', play: true }
  ];

  // Deep-rewrite test pages (reports/fish-health-deep-test-2026-09-28.csv): keep
  // their layout unchanged until the 11/23 re-check.
  var FREEZE_UNTIL = Date.UTC(2026, 10, 24);
  var FROZEN_HEALTH = ['blood-parrot-cichlid-black-spots','blood-parrot-cichlid-white-spots','oscar-not-eating','betta-fish-curled-body','bristlenose-pleco-aggressive','common-pleco-jumping','common-pleco-floating','ember-tetra-pale-color','blood-parrot-cichlid-aggressive','neon-tetra-bloated','guppy-black-spots','neon-tetra-aggressive','blood-parrot-cichlid-hiding','common-pleco-aggressive','guppy-losing-color','dwarf-gourami-bloated','guppy-not-eating','ember-tetra-aggressive','flowerhorn-cichlid-not-eating','betta-imbellis-curled-body','ember-tetra-hiding','bristlenose-pleco-hiding','chili-rasbora-pale-color','common-pleco-pale-color','dwarf-gourami-aggressive','guppy-fin-rot','betta-fish-darting','kuhli-loach-jumping','molly-black-spots','cardinal-tetra-pale-color','oscar-pale-color','goldfish-losing-color','betta-fish-rapid-breathing','blood-parrot-cichlid-not-eating','kuhli-loach-pale-color','molly-hiding','flowerhorn-cichlid-jumping','molly-aggressive','rainbow-shark-hiding','bristlenose-pleco-black-spots','flowerhorn-cichlid-losing-color','common-pleco-hiding','goldfish-jumping','betta-fish-black-spots','koi-not-eating','weather-fish-floating','guppy-jumping','bristlenose-pleco-torn-fins','bristlenose-pleco-bloated','guppy-hiding','ember-tetra-losing-color','silver-arowana-not-eating','betta-fish-floating','molly-jumping','betta-fish-jumping','black-neon-tetra-pale-color','guppy-bloated','flowerhorn-cichlid-cloudy-eyes','cardinal-tetra-white-spots','black-neon-tetra-hiding','cardinal-tetra-losing-color','oscar-jumping','flowerhorn-cichlid-aggressive','blood-parrot-cichlid-swimming-sideways','blood-parrot-cichlid-losing-color','neon-tetra-hiding','guppy-curled-body','honey-gourami-bloated','bristlenose-pleco-pale-color','common-pleco-torn-fins','bristlenose-pleco-not-eating','common-pleco-not-eating','common-pleco-losing-color','guppy-rapid-breathing','silver-arowana-jumping','weather-fish-jumping','giant-gourami-bloated','dwarf-gourami-losing-color','oscar-white-spots','honey-gourami-hiding'];

  var ua = navigator.userAgent;
  var platform = /iPhone|iPod|iPad/.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1) ? 'ios'
    : /Android/.test(ua) ? 'android'
    : /Mobi|Tablet/.test(ua) ? 'other' : 'desktop';
  // app-store | play | qr | null
  var target = platform === 'ios' ? 'app-store'
    : platform === 'android' ? (PLAY_LIVE ? 'play' : null)
    : platform === 'desktop' ? 'qr' : null;
  var APP = platform === 'ios' ? 'The FishCare AI app for iPhone and iPad'
    : platform === 'android' ? 'The FishCare AI Android app'
    : 'The FishCare AI app for ' + (PLAY_LIVE ? 'iPhone, iPad and Android' : 'iPhone and iPad');
  // Device line for the fine print, so the card body can stay about the reader.
  var FREE = 'Free to download for ' + (platform === 'ios' ? 'iPhone and iPad' : platform === 'android' ? 'Android' : (PLAY_LIVE ? 'iPhone, iPad and Android' : 'iPhone and iPad')) + '. ';

  // The five CTA sources (PRD 1.4.0 "官网落地页 CTA 方案"). One action per page:
  //   button   the button text on every device
  //   note     shown next to the button (tank and pond sources only)
  //   page     where the button goes on desktop (phones go to the store);
  //            the QR codes sit next to it
  // Custom store product pages are not approved yet: every source opens the
  // generic listing, attributed by ct / referrer (storeLink()).
  var SOURCES = {
    health: { button: 'Track My Fish’s Recovery', note: 'First tank free', page: '/app/#for-sick-fish' },
    freshwater: { button: 'Manage My Aquarium', note: 'First tank free', page: '/aquarium-app/' },
    reef: { button: 'Track My Reef Tank', note: 'First tank free', page: '/saltwater-aquarium-app/' },
    koi: { button: 'Protect My Koi', note: 'First pond free', page: '/koi-pond-app/' },
    identify: { button: 'Identify My Fish', note: '', page: '/identify/' }
  };

  // One soft card per audience. anchor = the card id on /app/ (#who-its-for).
  // plus = what the fine print says needs FishCare Plus.
  var AUDIENCES = {
    sick: {
      heading: '🩺 Keep track of how your fish recovers',
      body: 'Add your tank to FishCare AI, log each water test and run an AI photo health check when something changes. Reminders keep water changes and the next test on schedule.',
      plus: 'Free for your first tank, with one AI photo health check a month. FishCare Plus adds more tanks and removes the monthly limit.',
      anchor: 'for-sick-fish'
    },
    // Saltwater disease pages: the reef action, written for a sick fish.
    reefHealth: {
      heading: '🪸 Keep your reef water steady while fish recover',
      body: 'Log salinity, alkalinity, calcium and temperature in FishCare AI and see each reading against its target range. Run an AI photo health check when something changes.',
      plus: 'Free for your first tank, with 30 days of history and one AI photo health check a month. FishCare Plus adds more tanks, keeps every reading and removes the monthly limit.',
      anchor: 'for-saltwater'
    },
    water: {
      heading: '💧 Tired of matching test colors by eye?',
      body: 'Snap the strip or color card. FishCare AI reads it, charts each value against the safe range and reminds you when to test again.',
      plus: 'Free: 3 test reads a month and 30 days of history for your first tank. FishCare Plus removes the monthly limit and keeps the full history.',
      anchor: 'for-water-testing'
    },
    cycle: {
      heading: '🧪 Cycling a new tank?',
      body: 'Log ammonia, nitrite and nitrate in FishCare AI as the tank cycles and see each reading against its safe range. A reminder tells you when to test again.',
      plus: 'Free for your first tank, with 30 days of history. FishCare Plus adds more tanks and keeps the full history.',
      anchor: 'for-new-tanks'
    },
    stock: {
      heading: '🐟 About to add a fish?',
      body: 'Add your tank to FishCare AI and ask FishCare before you buy: answers use your tank\'s size, water type and the fish already in it. A care plan with reminders keeps the tank on track.',
      plus: 'Free for your first tank, with 5 Ask FishCare questions a month. FishCare Plus adds more tanks and removes the monthly limit.',
      anchor: 'for-stocking'
    },
    feeding: {
      heading: '⏰ Never wonder "did I feed them?"',
      body: 'FishCare AI reminds you when to feed and when to change the water, and keeps a record for each tank. Not sure how much to feed? Ask FishCare answers from your tank\'s own details.',
      plus: 'Care plans, reminders and records are free for your first tank, with 5 Ask FishCare questions a month. FishCare Plus adds more tanks and removes the monthly limit.',
      anchor: 'for-daily-care'
    },
    plan: {
      heading: '📋 Got the numbers? Keep the tank on track',
      body: 'Add this tank to FishCare AI for a care plan with feeding, water change and test reminders, and a log of every water test.',
      plus: 'Free for your first tank. FishCare Plus adds more tanks and the full water history.',
      anchor: 'for-daily-care'
    },
    care: {
      heading: '📅 Let your phone remember the tank chores',
      body: 'FishCare AI gives each tank a care plan with feeding and water-change reminders and a water test log. If a fish looks unwell, run an AI photo health check.',
      plus: 'Care plans, reminders and records are free for your first tank. FishCare Plus adds more tanks.',
      anchor: 'for-daily-care'
    },
    pond: {
      heading: '🎏 Keeping koi or a pond?',
      body: 'FishCare AI has a pond home for koi: a care plan with maintenance reminders, a log of your water tests, feeding guided by water temperature and pond salt dosed in safe steps.',
      plus: 'Free for your first pond, including temperature-based feeding and pond salt. FishCare Plus adds more ponds and tanks.',
      anchor: 'for-ponds'
    },
    salt: {
      heading: '🪸 Put your reef on a chart',
      body: 'Log salinity, alkalinity, calcium, magnesium and phosphate in FishCare AI and see each one against its target range, with reminders for tests and water changes.',
      plus: 'Free for your first tank, with 30 days of history. FishCare Plus adds more tanks and keeps every reading.',
      anchor: 'for-saltwater'
    },
    // /identify/ pages. Anglers, divers and fishkeepers want different things
    // from the same photo identifier; idOther is for pages about animals and
    // plants the identifier does not cover (corals, snails, crabs...).
    idCatch: {
      heading: '🎣 Keep a log of every fish you catch',
      body: 'Photograph the fish before you let it go. FishCare AI gives the likely species and its look-alikes, and saves the photo with the place, the date and your notes on bait or size.',
      plus: '5 identifications a month with a free account. FishCare Plus removes the monthly limit.',
      anchor: 'for-fish-id'
    },
    idDive: {
      heading: '🤿 Name the fish from your last dive',
      body: 'Pick an underwater photo from your library. FishCare AI gives the likely species and its look-alikes, and saves each sighting with the dive site, the date and your notes.',
      plus: '5 identifications a month with a free account. FishCare Plus removes the monthly limit.',
      anchor: 'for-fish-id'
    },
    idTank: {
      heading: '🐠 Found out what it is? Look after it',
      body: 'FishCare AI names the fish from a photo. Add it to your tank for a care plan with reminders, and ask FishCare whether it suits the fish you already keep.',
      plus: 'Free for your first tank, with 5 identifications a month. FishCare Plus adds more tanks and removes the monthly limit.',
      anchor: 'for-fish-id'
    },
    idOther: {
      heading: '🐟 Spotted a fish too?',
      body: 'FishCare AI names freshwater, saltwater and reef fish from a photo and keeps every find in one log with the place, the date and your notes.',
      plus: 'It identifies fish only. 5 identifications a month with a free account. FishCare Plus removes the monthly limit.',
      anchor: 'for-fish-id'
    }
  };

  // Which of the five sources an audience belongs to.
  function sourceOf(audience) {
    if (audience === 'sick') return 'health';
    if (audience === 'salt' || audience === 'reefHealth') return 'reef';
    if (audience === 'pond') return 'koi';
    if (/^id[A-Z]/.test(audience)) return 'identify';
    return 'freshwater';
  }

  // Audience for an /identify/ page, by slug.
  function identifyAudience(slug) {
    if (/^coral-/.test(slug)) return 'salt';
    if (/^(algae-|aquarium-(plant|snail|shrimp))/.test(slug)) return 'water';
    if (/^(jellyfish|crab|shark-tooth)/.test(slug)) return 'idOther';
    if (/-types$|^aquarium-fish|^angelfish|^koi-vs/.test(slug)) return 'idTank';
    if (/^(reef|caribbean|hawaii|parrot|butterfly|wrasse)/.test(slug)) return 'idDive';
    return 'idCatch';
  }

  // Which audience a page speaks to. Order matters: a koi disease page is a
  // sick-fish page, a reef salinity guide is a saltwater page.
  function audienceOf(path) {
    if (/^\/(fish-health|aquarium-fish-diseases)\//.test(path) || /(symptom|treatment|disease|ich-|fin-rot)/.test(path)) return 'sick';
    if (/^\/compatibility\//.test(path) || /tank-mates|stocking|compatib/.test(path)) return 'stock';
    if (/koi|pond/.test(path)) return 'pond';
    if (/saltwater|reef|marine|tang|clownfish|grouper|firefish|goby|damsel|lionfish|wrasse/.test(path)) return 'salt';
    if (/cycle|cycling|new-tank|set-up-a-fish-tank/.test(path)) return 'cycle';
    if (/(^|[\/-])water|nitrate|ammonia|nitrite|cloudy|-ph(\/|-|$)|aquarium-log|black-beard-algae|rid-of-algae/.test(path)) return 'water';
    if (/^\/(tank-sizes|tanks)\/|tank-size|size-calculator|choose-an-aquarium|how-big/.test(path)) return 'stock';
    if (/feed|-eat(\/|$)|food/.test(path)) return 'feeding';
    if (/equipment|heater|substrate|weight|planner|filter|hardscape|aquascap|care-kit/.test(path)) return 'plan';
    return 'care';
  }

  // Symptom and disease pages hand the reader to the free symptom checker
  // first: a result on the page, then the app box under that result
  // (fcAppHook in the checker). The checker uses freshwater rules, so
  // saltwater pages keep the store box. symptomOf() picks the checker's chip
  // from the page slug, so the reader lands with their sign already ticked.
  var CHECKER = '/tools/fish-symptom-checker/';
  var HANDOFF = ['fish-health', 'disease-hub', 'guide-health'];
  var SALT_RE = /saltwater|reef|marine|tang|clownfish|grouper|firefish|goby|damsel|lionfish|wrasse|anthias|blenny|cardinalfish/;
  var COLD_RE = /goldfish|koi|white-cloud|weather-?(fish|loach)/;
  var SYMPTOMS = [
    [/white-spots/, 'white_spots', 'white spots'],
    [/fin-rot|torn-fins/, 'fin_rot', 'ragged fins'],
    [/gasping|rapid-breathing|coughing/, 'gasping', 'fast breathing'],
    [/swimming-sideways|floating|sinking/, 'sideways', 'trouble staying upright'],
    [/not-eating|sunken-belly/, 'not_eating', 'not eating'],
    [/pale-color|losing-color/, 'pale', 'faded color']
  ];
  function symptomOf(path) {
    for (var i = 0; i < SYMPTOMS.length; i++) if (SYMPTOMS[i][0].test(path)) return SYMPTOMS[i];
    return null;
  }
  function checkerLink(path, placement) {
    var sym = symptomOf(path);
    var q = ['utm_source=web', 'utm_medium=' + encodeURIComponent(placement)];
    if (sym) q.push('s=' + sym[1]);
    if (COLD_RE.test(path)) q.push('type=cold');
    return CHECKER + '?' + q.join('&') + '#sc-tool';
  }

  // changed: show the box once the result element differs from its initial
  // content and is visible, for tools whose result starts as a placeholder.
  var TOOLS = {
    'aquarium-equipment-calculator': { ready: '#equip-result:not(:empty)', audience: 'plan' },
    'aquarium-heater-calculator': { ready: '#h-out', changed: true, audience: 'plan' },
    'aquarium-size-calculator': { ready: '#vol-result', changed: true, audience: 'plan' },
    'aquarium-substrate-calculator': { ready: '#sub-result:not(:empty)', audience: 'plan' },
    // /aquascaping/hardscape/ sloped-substrate calculator (script tag carries data-tool)
    'hardscape-substrate': { ready: '#sub-out[data-analyzed="true"]', audience: 'plan' },
    'aquarium-weight-calculator': { ready: '#w-out', changed: true, audience: 'plan' },
    'fish-feeding-calculator': { ready: '#feeding-result:not(:empty)', audience: 'feeding' },
    'fish-tank-stocking-calculator': { ready: '#stock-result:not(:empty)', audience: 'stock' },
    'water-parameter-checker': { ready: '#calc-result[data-analyzed="true"]', audience: 'water' },
    'betta-fish-water-parameters': { ready: '#betta-result[data-analyzed="true"]', audience: 'water' },
    'aquarium-log': { ready: '#log-out[data-has="true"]', audience: 'water' },
    'fish-compatibility-checker': { ready: '#compat-results:not(:empty)', audience: 'stock' },
    'tank-size': {
      ready: '#result:not(:empty), #gr-result:not(:empty), #rf-result:not(:empty), #tg-result:not(:empty)',
      audience: 'stock',
      // The box heading repeats the reader's own number, so it reads as the
      // next step after this result rather than an ad.
      heading: function (root) {
        var rec = root.querySelector('.res-box.rec .val');
        var min = root.querySelector('.res-box.min');
        var label = min && min.querySelector('.label');
        if (!rec || !label) return null;
        var val = rec.textContent.trim();
        if (/tank size/i.test(label.textContent)) return '✅ Aim for ' + val + '. Next: pick tank mates that fit it';
        var comfy = min.querySelector('.val');
        return comfy ? '✅ ' + comfy.textContent.trim() + ' is comfortable. Next: keep them healthy' : null;
      }
    },
    'aquarium-planner': { ready: '#planner-result .hs', resultRoot: '#planner-result', audience: 'plan' },
    // Koi pond tools: the result shares a grid with the form, so the box goes
    // inside the result (inside: true) to stay in the result column.
    'koi-feeding-calculator': { ready: '#feed-result', changed: true, inside: true, audience: 'pond' },
    'koi-pond-calculator': { ready: '#pond-result', changed: true, inside: true, audience: 'pond' },
    'koi-pond-liner-calculator': { ready: '#liner-result', changed: true, inside: true, audience: 'pond' },
    'koi-pond-pump-calculator': { ready: '#pump-result', changed: true, inside: true, audience: 'pond' },
    'koi-pond-salt-calculator': { ready: '#salt-result', changed: true, inside: true, audience: 'pond' },
    'koi-pond-stocking-calculator': { ready: '#stock-result', changed: true, inside: true, audience: 'pond' }
    // aquarium-cycle-tracker, fish-symptom-checker, fish-treatment-planner and
    // water-change-schedule ship their own .app-next box (fcAppHook in the page).
  };

  var script = document.currentScript;
  var toolName = script && script.getAttribute('data-tool');
  if (!toolName && /^\/calculators\/[^/]+-tank-size\//.test(location.pathname)) toolName = 'tank-size';
  if (!toolName) {
    var toolSlug = (location.pathname.match(/^\/tools\/([^/]+)\/?$/) || [])[1];
    if (toolSlug && Object.prototype.hasOwnProperty.call(TOOLS, toolSlug)) toolName = toolSlug;
  }

  // Page category drives the page_category / page_type event params (the
  // store campaign is the source, see storeLink()). Keep in step with
  // pageInfo() in /assets/site-compliance.js.
  var LANDING = { 'aquarium-app': 'freshwater', 'saltwater-aquarium-app': 'reef', 'koi-pond-app': 'koi' };
  function pageInfo(path) {
    var seg = path.replace(/^\/+|\/+$/g, '').split('/');
    var s0 = seg[0] || '', s1 = seg[1] || '';
    if (/^(fish-health|aquarium-fish-diseases)$/.test(s0)) {
      return { category: 'health', type: !s1 ? 'health_hub' : s0 === 'fish-health' ? 'health_symptom' : 'health_species_diseases' };
    }
    if (s0 === 'compatibility') {
      return { category: 'compat', type: !s1 ? 'compat_hub' : /-and-|-vs-/.test(s1) ? 'compat_pair' : 'compat_species_hub' };
    }
    if (/^(guides|aquascaping|resources)$/.test(s0)) return { category: 'guides', type: s1 ? 'guide' : 'guides_hub' };
    if (/^(species|amphibians|wiki|encyclopedia)$/.test(s0)) return { category: 'species', type: s1 ? 'species_profile' : 'species_hub' };
    if (/^(tools|calculators|tank-sizes|tanks|identify)$/.test(s0)) {
      return { category: 'tools', type: s0 === 'tools' && s1 ? 'tool_' + s1.replace(/-/g, '_') : s0 === 'identify' ? 'fish_identifier' : s1 ? 'tank_size_calculator' : s0 + '_hub' };
    }
    if (s0 === 'app') return { category: 'app_page', type: 'app_landing' };
    if (LANDING[s0]) return { category: 'app_page', type: 'landing_' + LANDING[s0] };
    return { category: 'other', type: s0 ? s0.replace(/-/g, '_') : 'home' };
  }
  var PAGE = pageInfo(location.pathname);
  // Source for groups and links that are not tied to one audience.
  var PAGE_SOURCE = LANDING[location.pathname.split('/')[1]] ||
    (/^\/identify\//.test(location.pathname) ? 'identify' : sourceOf(audienceOf(location.pathname)));

  // Store link for this device, attributed to one of the five sources.
  // App Store: pt (provider token) + ct=<source> (App Analytics > Campaigns;
  // Apple shows a campaign once it has 5 first-time downloads). Google Play:
  // the install referrer, utm_campaign=<source>, utm_content=<placement>.
  function storeLink(placement, source, store) {
    source = SOURCES[source] ? source : 'freshwater';
    if ((store || target) === 'play') {
      return PLAY_URL + '&referrer=' + encodeURIComponent('utm_source=website&utm_medium=web&utm_campaign=' + source + '&utm_content=' + placement);
    }
    var params = 'ct=' + source + '&mt=8';
    if (PROVIDER_TOKEN) params = 'pt=' + PROVIDER_TOKEN + '&' + params;
    return STORE_URL + '?' + params;
  }

  // Where a desktop button goes: the source's landing page (or /app/ card).
  // No link back to the page the visitor is already on.
  function sourcePage(source) {
    var page = (SOURCES[source] || SOURCES.freshwater).page;
    return page.split('#')[0] === location.pathname ? null : page;
  }

  function appPageLink(placement, anchor) {
    return '/app/?utm_source=web&utm_medium=' + encodeURIComponent(placement) + '&src=fc_' + PAGE.category + (anchor ? '#' + anchor : '');
  }

  // The App Store and Google Play QR codes side by side, for desktop boxes.
  function qrPair(size, note) {
    var wrap = document.createElement('div');
    wrap.className = 'app-qr-pair';
    wrap.style.cssText = 'flex:0 0 auto;text-align:center;font-size:.72rem;line-height:1.3;color:rgba(255,255,255,.85)';
    var row = document.createElement('div');
    row.style.cssText = 'display:flex;gap:12px;justify-content:center';
    QR_CODES.forEach(function (q) {
      if (q.play && !PLAY_LIVE) return;
      var fig = document.createElement('div');
      fig.style.textAlign = 'center';
      fig.innerHTML = '<img src="' + q.src + '" alt="' + q.alt + '" width="' + size + '" height="' + size + '" loading="lazy" ' +
        'style="display:block;width:' + size + 'px;height:' + size + 'px;margin:0 auto 4px;padding:5px;border-radius:8px;background:#fff!important;box-sizing:content-box">' +
        '<strong style="font-weight:600;color:#fff">' + q.label + '</strong>';
      row.appendChild(fig);
    });
    wrap.appendChild(row);
    if (note) {
      var p = document.createElement('div');
      p.style.cssText = 'margin-top:6px';
      p.textContent = note;
      wrap.appendChild(p);
    }
    return wrap;
  }

  // Where a box's link goes, for the destination param.
  function destinationOf(href) {
    if (/apps\.apple\.com/.test(href)) return 'app_store';
    if (/play\.google\.com/.test(href)) return 'google_play';
    if (/^\/app\/|fishcareai\.com\/app\//.test(href)) return 'app_page';
    if (/^\/(aquarium-app|saltwater-aquarium-app|koi-pond-app)\//.test(href)) return 'landing_page';
    return 'web_tool';
  }

  // Sends the legacy name (app_cta_*, keeps history continuous) and the
  // Analytics 2.0 name (app_promo_* / app_store_click / google_play_click).
  // source = one of SOURCES; cta_text = the button text the visitor saw.
  function track(name, placement, variant, destination, source, ctaText) {
    try {
      if (typeof window.gtag !== 'function') return;
      var p = {
        placement: placement, button_location: placement, variant: variant, page_path: location.pathname,
        page_category: PAGE.category, page_type: PAGE.type, destination: destination,
        campaign: 'website_app_promotion', view_type: 'visible_50', device: platform,
        source: source || 'freshwater', cta_text: ctaText || ''
      };
      if (name === 'app_cta_click') p.transport_type = 'beacon';
      window.gtag('event', name, p);
      window.gtag('event', name === 'app_cta_view' ? 'app_promo_view' : 'app_promo_click', p);
      if (name === 'app_cta_click' && destination === 'app_store') window.gtag('event', 'app_store_click', p);
      if (name === 'app_cta_click' && destination === 'google_play') window.gtag('event', 'google_play_click', p);
    } catch (e) {}
  }

  function instrument(box, links, placement, variant, source, ctaText) {
    ctaText = ctaText || (SOURCES[source] || SOURCES.freshwater).button;
    box.setAttribute('data-cta-source', source || 'freshwater');
    Array.prototype.forEach.call(links, function (link) {
      link.addEventListener('click', function () { track('app_cta_click', placement, variant, destinationOf(link.getAttribute('href') || ''), source, ctaText); });
    });
    if (!('IntersectionObserver' in window)) return;
    var observer = new IntersectionObserver(function (entries) {
      if (!entries.some(function (entry) { return entry.isIntersecting; })) return;
      observer.disconnect();
      var first = links[0];
      track('app_cta_view', placement, variant, first ? destinationOf(first.getAttribute('href') || '') : 'qr', source, ctaText);
    }, { threshold: 0.5 });
    observer.observe(box);
  }

  // Fish-health boxes that do not hand off to the symptom checker (saltwater
  // pages: the checker is freshwater-only) become the reef box on every
  // device; any other static box becomes the health box.
  function initStaticBoxes() {
    var boxes = document.querySelectorAll('[data-app-cta]');
    Array.prototype.forEach.call(boxes, function (box) {
      var placement = box.getAttribute('data-app-cta');
      var link = box.querySelector('a');
      if (!link) return;
      var salt = SALT_RE.test(location.pathname);
      if (HANDOFF.indexOf(placement) !== -1 && !salt) {
        initHandoffBox(box, link, placement);
        return;
      }
      if (!target) return;
      var audience = salt ? 'reefHealth' : 'sick';
      var source = sourceOf(audience);
      var copy = AUDIENCES[audience];
      var heading = box.querySelector('h3, h4');
      var body = box.querySelector('p');
      if (heading) heading.textContent = copy.heading;
      if (body) body.textContent = copy.body + ' ' + FREE + copy.plus;
      setButton(link, placement, source);
      link.insertAdjacentElement('afterend', noteEl(source));
      if (target === 'qr' && !box.querySelector('.app-qr-pair')) {
        var qrs = qrPair(84, 'Scan with your phone camera to get the app');
        qrs.style.marginTop = '16px';
        qrs.style.textAlign = 'left';
        qrs.firstChild.style.justifyContent = 'flex-start';
        box.appendChild(qrs);
      }
      instrument(box, link.getAttribute('href') ? [link] : [], placement, 'static-' + audience + '-' + target, source);
    });
  }

  // A button for one source on this device: the store on phones, the source's
  // landing page on desktop (null = hidden: already on that page).
  function setButton(link, placement, source) {
    var label = (SOURCES[source] || SOURCES.freshwater).button + ' →';
    link.textContent = label;
    if (target === 'qr') {
      var page = sourcePage(source);
      if (page) {
        link.href = page;
        link.removeAttribute('target');
      } else {
        link.removeAttribute('href');
        link.hidden = true;
      }
    } else {
      link.href = storeLink(placement, source);
      link.target = '_blank';
      link.rel = 'noopener';
    }
    return link;
  }

  // "First tank free" / "First pond free" next to the button.
  function noteEl(source) {
    var note = document.createElement('span');
    note.className = 'app-cta-note';
    note.textContent = (SOURCES[source] || {}).note || '';
    note.style.cssText = 'display:inline-block;margin:8px 0 0 12px;font-size:.82rem;font-weight:600;color:#fff;vertical-align:middle';
    if (!note.textContent) note.hidden = true;
    return note;
  }

  // A static health box turned into a link to the symptom checker, on every
  // device. Tracked as tool_handoff_* so it does not count as an app click;
  // the app click is counted on the checker's result ("Track My Fish's
  // Recovery", source health).
  function initHandoffBox(box, link, placement) {
    var sym = symptomOf(location.pathname);
    var heading = box.querySelector('h3, h4');
    var body = box.querySelector('p');
    if (heading) heading.textContent = '🩺 Not sure what it is? Check your fish in 1 minute';
    if (body) body.textContent = 'Tick the signs you see' + (sym ? ' (we have already ticked ' + sym[2] + ')' : '') +
      ' and add your water readings if you have them. You get a risk level, the most likely causes and three things to do right now. Free, no sign-up.';
    link.textContent = 'Check My Fish →';
    link.href = checkerLink(location.pathname, placement);
    link.removeAttribute('target');
    box.setAttribute('data-handoff', 'symptom-checker');
    box.setAttribute('data-cta-source', 'health');
    var p = { placement: placement, page_path: location.pathname, page_category: PAGE.category, page_type: PAGE.type,
      tool: 'fish_symptom_checker', symptom: sym ? sym[1] : 'none', device: platform, source: 'health', cta_text: 'Check My Fish' };
    function ev(name) { try { if (typeof window.gtag === 'function') window.gtag('event', name, p); } catch (e) {} }
    link.addEventListener('click', function () { ev('tool_handoff_click'); });
    if (!('IntersectionObserver' in window)) return;
    var observer = new IntersectionObserver(function (entries) {
      if (!entries.some(function (entry) { return entry.isIntersecting; })) return;
      observer.disconnect();
      ev('tool_handoff_view');
    }, { threshold: 0.5 });
    observer.observe(box);
  }

  // Hand-written link groups ([data-app-links="<placement>"], e.g. the homepage
  // band and the landing pages): [data-store] becomes the store button on
  // phones, a[data-anchor] go to that card on /app/, [data-qr] shows on desktop
  // only, [data-free] gets the device line and [data-note] the "First tank
  // free" note. data-source="<source>" sets the button text and attribution;
  // on desktop a sourced group shows its QR codes instead of the button.
  // Groups without data-source keep the old desktop link to /app/.
  function initLinkGroups() {
    var groups = document.querySelectorAll('[data-app-links]');
    Array.prototype.forEach.call(groups, function (group) {
      var placement = group.getAttribute('data-app-links');
      var source = group.getAttribute('data-source');
      var sourced = !!SOURCES[source];
      if (!sourced) source = PAGE_SOURCE;
      var links = [];
      var store = group.querySelector('[data-store]');
      if (store) {
        if (target === 'app-store' || target === 'play') {
          store.href = storeLink(placement, source);
          store.target = '_blank';
          store.rel = 'noopener';
          store.textContent = sourced ? SOURCES[source].button + ' →' : (target === 'play' ? 'Free on Google Play →' : 'Free on the App Store →');
          links.push(store);
        } else if (sourced && target === 'qr' && group.querySelector('[data-qr]')) {
          store.hidden = true;
        } else if (sourced) {
          setButton(store, placement, source);
          if (store.getAttribute('href')) links.push(store);
        } else {
          store.href = appPageLink(placement);
          store.textContent = 'See the app →';
          links.push(store);
        }
      }
      Array.prototype.forEach.call(group.querySelectorAll('a[data-anchor]'), function (a) {
        a.href = appPageLink(placement, a.getAttribute('data-anchor'));
        links.push(a);
      });
      var qr = group.querySelector('[data-qr]');
      if (qr) {
        qr.hidden = target !== 'qr';
        if (target === 'qr' && !qr.querySelector('.app-qr-pair')) {
          qr.innerHTML = '';
          qr.appendChild(qrPair(Number(qr.getAttribute('data-qr')) || 96, qr.getAttribute('data-note') || 'Scan with your phone camera'));
        }
      }
      var free = group.querySelector('[data-free]');
      if (free) free.textContent = FREE.trim();
      var note = group.querySelector('[data-note]');
      if (note && sourced) note.textContent = SOURCES[source].note;
      instrument(group, links, placement, 'links-' + (target || 'none'), source,
        sourced ? null : (store && store.textContent.replace(/\s*\u2192$/, '')) || 'app links');
    });
  }

  function buildBox(placement, audience) {
    var copy = AUDIENCES[audience] || AUDIENCES.care;
    var source = sourceOf(audience);
    var box = document.createElement('div');
    box.className = 'app-cta-tool app-cta-soft';
    box.setAttribute('data-app-cta-auto', placement);
    box.setAttribute('data-audience', audience);
    box.style.cssText = 'margin:16px 0;padding:18px 20px;border-radius:12px;background:linear-gradient(135deg,#0F3D5E,#2E9E7D);color:#fff;text-align:left;max-width:100%;box-sizing:border-box;' +
      (target === 'qr' ? 'display:flex;flex-wrap:wrap;align-items:center;gap:16px' : '');
    var text = document.createElement('div');
    text.style.cssText = target === 'qr' ? 'flex:1 1 260px;min-width:0' : '';
    var heading = document.createElement('div');
    heading.style.cssText = 'font-weight:700;font-size:1rem;margin-bottom:6px;color:#fff';
    heading.textContent = copy.heading;
    var body = document.createElement('p');
    body.style.cssText = 'margin:0 0 12px;font-size:.88rem;line-height:1.55;color:rgba(255,255,255,.92)';
    body.textContent = copy.body;
    text.appendChild(heading);
    text.appendChild(body);
    box.appendChild(text);
    var link = document.createElement('a');
    // Phones: a full-width, thumb-sized button. Desktop: an inline button
    // beside the QR codes.
    var linkCss = target === 'qr'
      ? 'display:inline-block;padding:9px 16px;border-radius:8px;background:#fff;color:#0F3D5E;font-weight:700;font-size:.88rem;text-decoration:none'
      : 'display:flex;align-items:center;justify-content:center;width:100%;min-height:48px;box-sizing:border-box;padding:10px 16px;border-radius:10px;background:#fff;color:#0F3D5E;font-weight:700;font-size:1rem;text-align:center;text-decoration:none';
    var links = [];
    setButton(link, placement, source);
    link.style.cssText = linkCss;
    if (link.getAttribute('href')) {
      text.appendChild(link);
      links.push(link);
    }
    var row = document.createElement('div');
    row.style.cssText = target === 'qr' ? 'display:inline' : 'margin-top:8px;font-size:.82rem';
    var note = noteEl(source);
    if (target !== 'qr') note.style.margin = '0 14px 0 0';
    row.appendChild(note);
    if (target !== 'qr') {
      var more = document.createElement('a');
      // Tank and pond sources: their landing page; health and identify: the /app/ card.
      var page = /^(freshwater|reef|koi)$/.test(source) ? sourcePage(source) : null;
      more.href = page || appPageLink(placement, copy.anchor);
      more.textContent = "What's included";
      more.style.cssText = 'display:inline-block;font-size:.82rem;color:#fff;text-decoration:underline;text-underline-offset:2px';
      row.appendChild(more);
      links.push(more);
      more.style.setProperty('color', '#fff', 'important');
      more.style.setProperty('background', 'transparent', 'important');
    }
    text.appendChild(row);
    if (target === 'qr') box.appendChild(qrPair(92, 'Scan with your phone camera'));
    // Article styles colour links with !important on some pages; keep the button readable.
    link.style.setProperty('color', '#0F3D5E', 'important');
    var fine = document.createElement('p');
    fine.style.cssText = 'margin:10px 0 0;font-size:.74rem;line-height:1.45;color:rgba(255,255,255,.72)';
    fine.textContent = FREE + copy.plus;
    text.appendChild(fine);
    instrument(box, links, placement, 'soft-' + audience + '-' + target, source);
    return box;
  }

  function initToolBox() {
    var tool = TOOLS[toolName];
    if (!tool || !target) return;
    var box = buildBox('tool-' + toolName, tool.audience);
    var defaultHeading = (AUDIENCES[tool.audience] || AUDIENCES.care).heading;
    var initial = tool.changed && document.querySelector(tool.ready);
    var initialHtml = initial ? initial.innerHTML : null;

    function sync() {
      var ready = document.querySelector(tool.ready);
      if (ready && tool.changed) {
        var html = ready.innerHTML.replace(box.outerHTML, '');
        if (!html.trim() || html === initialHtml || ready.offsetParent === null) ready = null;
      }
      if (!ready) {
        if (box.parentNode) box.parentNode.removeChild(box);
        return;
      }
      var root = tool.resultRoot ? document.querySelector(tool.resultRoot) : ready;
      if (!root) return;
      if (tool.heading) {
        var text = null;
        try { text = tool.heading(root); } catch (e) {}
        var h = box.firstChild && box.firstChild.firstChild;
        if (h && h.textContent !== (text || defaultHeading)) h.textContent = text || defaultHeading;
      }
      if (tool.inside) {
        if (root.lastElementChild !== box) root.appendChild(box);
      } else if (root.nextElementSibling !== box) {
        root.insertAdjacentElement('afterend', box);
      }
    }

    new MutationObserver(sync).observe(document.body, {
      childList: true,
      subtree: true,
      attributes: true,
      attributeFilter: ['data-analyzed', 'class', 'style', 'hidden']
    });
    sync();
  }

  function topBlock(el, root) {
    while (el.parentElement && el.parentElement !== root) el = el.parentElement;
    return el;
  }

  function faqHeading(headings) {
    return Array.prototype.filter.call(headings, function (h) {
      return /faq|frequently asked/i.test(h.textContent);
    })[0];
  }

  function placeAutoBox() {
    if (!target || toolName || document.querySelector('[data-app-cta]')) return;
    var path = location.pathname;
    var kind = /^\/compatibility\/[^/]+\/?$/.test(path) ? 'compat'
      : /^\/(guides|species|amphibians|tank-sizes|tanks)\/.+/.test(path) || /^\/aquascaping\//.test(path) ? 'guide-care' : null;
    if (!kind) return;
    var audience = audienceOf(path);
    // A saltwater disease guide is a reef page (the symptom checker is freshwater-only).
    if (audience === 'sick' && SALT_RE.test(path)) audience = 'reefHealth';
    // Tank-size pages use <article> for small cards; only take an article that holds the text.
    var art = document.querySelector('article');
    var root = art && art.querySelectorAll('h2').length >= 2 ? art : document.querySelector('main');
    if (!root) return;
    var headings = root.querySelectorAll('h2');
    if (!headings.length) return;
    if (kind === 'compat') {
      // After the first section, which holds the verdict.
      topBlock(headings[0], root).insertAdjacentElement('afterend', buildBox('compat', audience));
      return;
    }
    // Saltwater guides: the reef box goes after the first core answer (the
    // first h2 section), once per page.
    if (audience === 'salt' || audience === 'reefHealth') {
      var second = headings[1] && topBlock(headings[1], root);
      if (second && second !== topBlock(headings[0], root)) {
        second.insertAdjacentElement('beforebegin', buildBox('guide-reef', audience));
        return;
      }
    }
    var faq = faqHeading(headings);
    var faqBlock = faq && topBlock(faq, root);
    if (faqBlock) faqBlock.insertAdjacentElement('beforebegin', buildBox('guide-care', audience));
    else root.appendChild(buildBox('guide-care', audience));
    // Long care guides: a second box after the opening sections, so readers who
    // never reach the FAQ still see one.
    if (headings.length >= 10) {
      var early = topBlock(headings[3], root);
      if (early !== faqBlock && early.previousElementSibling && !early.previousElementSibling.hasAttribute('data-app-cta-auto')) {
        early.insertAdjacentElement('beforebegin', buildBox('guide-care-top', audience));
      }
    }
  }

  // Identify charts: one box straight after the photo chart (or the first
  // section where a page has no chart), while the reader still has a fish to
  // name. /identify/ itself has its own app card, and the app guide page is
  // already about the app.
  function placeIdentifyBox() {
    var slug = (location.pathname.match(/^\/identify\/([^/]+)\/?$/) || [])[1];
    if (!target || !slug || slug === 'fish-identifier-app') return;
    var root = document.querySelector('main');
    if (!root || root.querySelector('[data-app-cta-auto]')) return;
    var photo = root.querySelector('.id-cards, table.id-chart tbody img');
    var after = photo ? topBlock(photo, root) : root.querySelector('section.content-section');
    if (after) after.insertAdjacentElement('afterend', buildBox('identify-chart', identifyAudience(slug)));
  }

  // Fish-health symptom pages: a second box before the FAQ, after the treatment
  // and vet sections.
  // Disease hubs whose top box became the checker link get the same store box,
  // so the page still offers the app directly.
  function placeFishHealthEnd() {
    if (!target) return;
    var slug = (location.pathname.match(/^\/fish-health\/([^/]+)\/?$/) || [])[1];
    var hub = (location.pathname.match(/^\/aquarium-fish-diseases\/([^/]+)\/?$/) || [])[1];
    if (hub && document.querySelector('[data-handoff]')) slug = hub;
    if (!slug || !document.querySelector('[data-app-cta]')) return;
    if (Date.now() < FREEZE_UNTIL && FROZEN_HEALTH.indexOf(slug) !== -1) return;
    var root = document.querySelector('article') || document.querySelector('main');
    if (!root || root.querySelector('[data-app-cta-auto="fish-health-end"]')) return;
    var faq = faqHeading(root.querySelectorAll('h2'));
    if (!faq) return;
    topBlock(faq, root).insertAdjacentElement('beforebegin', buildBox('fish-health-end', SALT_RE.test(location.pathname) ? 'reefHealth' : 'sick'));
  }

  // Freshwater fish-health symptom pages: one paid link to the liquid test kit,
  // because every one of these pages tells the reader to test the water first.
  // It sits after the page's opening section. No medicine
  // links. Saltwater pages are skipped: the kit is freshwater-only. Same markup,
  // notice and GA4 events as data-pipeline/shop_links/build.py; keep the ASIN in
  // step with PRODUCTS['api-test-kit'] there.
  var TEST_KIT_URL = 'https://www.amazon.com/dp/B000255NCI?tag=fishcareai-20';
  function placeHealthShop() {
    var path = location.pathname;
    if (!/^\/fish-health\/[^/]+\/?$/.test(path) || SALT_RE.test(path)) return;
    var root = document.querySelector('article') || document.querySelector('main');
    if (!root || document.querySelector('[data-shop-links="shop-fish-health"]')) return;
    var headings = Array.prototype.slice.call(root.querySelectorAll('h2'));
    // After the opening section, so it is seen before the long middle of the page.
    var before = headings[1] || headings[0];
    if (!before || before === faqHeading(headings)) before = headings[0];
    if (!before) return;
    if (!document.querySelector('link[href*="/assets/shop-links.css"]')) {
      var css = document.createElement('link');
      css.rel = 'stylesheet';
      css.href = '/assets/shop-links.css?v=20261213';
      document.head.appendChild(css);
    }
    var box = document.createElement('aside');
    box.className = 'shop-links';
    box.setAttribute('data-shop-links', 'shop-fish-health');
    box.setAttribute('aria-label', 'Test the water first');
    box.innerHTML = '<p class="sl-heading">Before you treat: test the water</p>' +
      '<p class="sl-note"><strong>Paid links.</strong> As an Amazon Associate I earn from qualifying purchases. ' +
      'This link opens a product page on Amazon. We haven\'t tested this product. ' +
      '<a href="/affiliate-disclosure/">Affiliate disclosure</a></p>' +
      '<ul><li><div><strong>API Freshwater Master Test Kit</strong>' +
      '<span>Poor water is behind many fish health problems. This kit reads ammonia, nitrite, nitrate and pH, so you know whether the water is part of it.</span></div>' +
      '<a href="' + TEST_KIT_URL + '" data-category="api-test-kit" target="_blank" rel="sponsored nofollow noopener" ' +
      'aria-label="Check the price of API Freshwater Master Test Kit on Amazon (paid link, opens in a new tab)">Check price on Amazon</a></li></ul>';
    topBlock(before, root).insertAdjacentElement('beforebegin', box);
    function ev(name, params) {
      try {
        if (typeof window.gtag !== 'function') return;
        params.placement = 'shop-fish-health';
        params.link_type = 'affiliate';
        params.page_path = path;
        window.gtag('event', name, params);
      } catch (e) {}
    }
    box.querySelector('a[data-category]').addEventListener('click', function () {
      ev('buying_box_click', { product_id: 'category:api-test-kit', position: 1, transport_type: 'beacon' });
    });
    if (!('IntersectionObserver' in window)) return;
    var observer = new IntersectionObserver(function (entries) {
      if (!entries.some(function (entry) { return entry.isIntersecting; })) return;
      observer.disconnect();
      ev('buying_box_view', { product_ids: 'category:api-test-kit' });
    }, { threshold: 0.5 });
    observer.observe(box);
  }

  // Hand-written boxes that only need the QR codes ([data-app-qr], e.g. the
  // tool pages' "Then what?" box): filled on desktop, left empty elsewhere.
  function initQrSlots() {
    if (target !== 'qr') return;
    Array.prototype.forEach.call(document.querySelectorAll('[data-app-qr]'), function (slot) {
      if (slot.querySelector('.app-qr-pair')) return;
      var qrs = qrPair(Number(slot.getAttribute('data-app-qr')) || 84, slot.getAttribute('data-note') || 'Scan with your phone camera');
      qrs.style.textAlign = 'left';
      qrs.firstChild.style.justifyContent = 'flex-start';
      slot.appendChild(qrs);
      slot.hidden = false;
    });
  }

  // Live-fish affiliate box (assets/fish-shop.js picks the fish and the spot).
  function loadFishShop() {
    if (!/^\/(compatibility|fish-health|guides|calculators)\//.test(location.pathname)) return;
    if (/^\/guides\/betta-fish-care\/?$/.test(location.pathname)) return;
    var s = document.createElement('script');
    s.src = '/assets/fish-shop.js?v=20261219b';
    s.onload = function () {
      if (!document.querySelector('[data-fish-shop]')) loadDirectory();
    };
    s.async = true;
    document.body.appendChild(s);
  }

  // Freshwater compatibility, guide and tank-size pages with no product match in
  // fish-shop.js: one Imperial Tropicals store link instead. Saltwater species, sick-fish
  // guides and /fish-health/ pages get nothing. On a pair the page advises against, the
  // copy points to other fish and never to this pair.
  function loadDirectory() {
    var parts = location.pathname.replace(/(?:index\.html)?\/?$/, '').split('/');
    var group = parts[1], slug = parts[2] || '', sub = parts[3] || '';
    var freshwater = /(?:^|-)(?:betta-fish|angelfish|guppy|goldfish|discus|oscar|molly|swordtail|platy|danio|pleco|tetra|barb|gourami|loach|rasbora|cichlid|cory|corydoras|ram|rainbowfish|otocinclus|silver-dollar|senegal-bichir|african-butterfly-fish|rainbow-shark)$/;
    var compat = group === 'compatibility' && !sub && (!slug || slug.split('-and-').every(function (s) { return s !== 'flame-angelfish' && freshwater.test(s); }));
    var guide = group === 'guides' && (!sub || /^(types|male-vs-female|tank-mates)$/.test(sub)) &&
      /^(?:(?:angelfish|betta|betta-fish|guppy|guppy-fish|molly|molly-fish|discus|discus-fish|oscar|oscar-fish|goldfish|rainbow-fish|zebra-danio-fish|cardinal-tetra|neon-tetra|corydoras|bristlenose-pleco|german-blue-ram|otocinclus|julii-cory|panda-cory|pygmy-cory|swordtail|platy|pleco)-care(?:-guide)?|angelfish-tank-mates|swordtail-fish-care-and-breeding)$/.test(slug);
    var calculator = group === 'calculators' && /^(angelfish|betta-fish|discus-fish|goldfish|guppy|molly-fish|oscar-fish|rainbow-fish|swordtail-fish|zebra-danio)-tank-size$/.test(slug);
    if (!compat && !guide && !calculator) return;

    var chip = document.querySelector('.verdict-chip');
    var avoid = slug.indexOf('-and-') !== -1 && !/^[^a-z]*compatible\b/i.test(chip ? chip.textContent : '');
    var root = document.querySelector('main article,article.artc,main,.artc,.article') || document;
    var headings = Array.prototype.slice.call(root.querySelectorAll('h2'));
    var result = document.querySelector('#result');
    var anchor = calculator ? result && (result.closest('.calc-wrap') || result)
      : compat ? document.querySelector('main > .card,main > section,.sec') || headings[1]
      : (headings.filter(function (h) { return /buying|where to buy|how much.*cost|choosing|tank mates/i.test(h.textContent); })[0] || {}).nextElementSibling || headings[2];
    if (!anchor) return;
    // After the app box, whichever of the two loads first.
    var next = anchor.nextElementSibling;
    if (next && next.matches('#care-promo,[data-app-cta-auto]')) anchor = next;

    var title = avoid ? 'Explore other freshwater fish' : 'Looking for your next freshwater fish?';
    var body = avoid ? 'Review the compatibility verdict above before choosing a different tank mate.'
      : calculator ? 'Check adult size and group needs before stocking a fully cycled tank.'
      : 'Check stock, shipping to your area and the live arrival policy before ordering.';
    var box = document.createElement('aside');
    box.id = 'live-fish';
    box.setAttribute('data-imperial', group);
    box.setAttribute('aria-label', 'Imperial Tropicals, paid link');
    box.style.cssText = 'clear:both;grid-column:1/-1;box-sizing:border-box;display:flex;align-items:center;flex-wrap:wrap;gap:18px;margin:24px auto;max-width:min(970px,calc(100vw - 32px));padding:clamp(18px,3vw,28px);background:linear-gradient(115deg,#092338,#104d55);border:1px solid #37717a;border-radius:18px;text-align:left;scroll-margin-top:96px';
    box.innerHTML = '<div style="flex:1 1 265px"><span style="color:#83e8d8;font:750 11px system-ui;letter-spacing:1.3px">IMPERIAL TROPICALS · LIVE FISH</span>' +
      '<div role="heading" aria-level="3" style="color:#fff;font:750 24px/1.2 system-ui;margin:9px 0">' + title + '</div>' +
      '<div style="color:#c8dfeb;font:15px/1.5 system-ui">' + body + '</div>' +
      '<div style="color:#bdd4df;font:12px/1.5 system-ui;margin-top:12px">Paid link. We may earn a commission. 5% off with code FISHCAREAI, applied by the link. <a href="/affiliate-disclosure/" style="color:#9ce6fc!important">Affiliate disclosure</a></div></div>' +
      '<a data-category="imperial-freshwater" href="https://imperialtropicals.com/discount/FISHCAREAI?aff=34" target="_blank" rel="sponsored nofollow noopener" aria-label="Browse freshwater fish at Imperial Tropicals (paid link, opens in a new tab)" style="display:inline-flex;align-items:center;justify-content:center;min-height:48px;box-sizing:border-box;padding:12px 17px;background:#ffb547!important;color:#231806!important;border-radius:11px;font:750 14px system-ui;text-decoration:none!important">Browse freshwater fish ↗</a>';
    if (guide && anchor.tagName === 'H2') anchor.insertAdjacentElement('beforebegin', box);
    else anchor.insertAdjacentElement('afterend', box);

    // Same events as fish-shop.js.
    var placement = { compatibility: 'fish-compat', guides: 'fish-guide', calculators: 'fish-calc' }[group] + '-store';
    function ev(name, params) {
      try {
        if (typeof window.gtag !== 'function') return;
        params.placement = placement;
        params.link_type = 'affiliate';
        params.page_path = location.pathname;
        window.gtag('event', name, params);
      } catch (e) {}
    }
    box.querySelector('a[data-category]').addEventListener('click', function () {
      ev('buying_box_click', { product_id: 'category:imperial-freshwater', position: 1, transport_type: 'beacon' });
    });
    if (!('IntersectionObserver' in window)) return;
    var observer = new IntersectionObserver(function (entries) {
      if (!entries.some(function (entry) { return entry.isIntersecting; })) return;
      observer.disconnect();
      ev('buying_box_view', { product_ids: 'category:imperial-freshwater' });
    }, { threshold: 0.5 });
    observer.observe(box);
  }

  function init() {
    initQrSlots();
    // Pages with their own app card from care-actions.js (see site-compliance.js init()).
    if (document.body.getAttribute('data-fc-context')) {
      placeHealthShop();
      loadFishShop();
      return;
    }
    initStaticBoxes();
    initLinkGroups();
    if (toolName) initToolBox();
    placeAutoBox();
    placeIdentifyBox();
    placeFishHealthEnd();
    placeHealthShop();
    loadFishShop();
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
