/*
 * Imperial Tropicals (live fish) affiliate box on compatibility, fish-health, guide
 * and calculator pages. Built by data-pipeline/fish_shop/build.py; edit the template.
 * Loaded by app-cta.js. Clicks go to GA4 as buying_box_click, like shop-links.js.
 */
(function () {
  'use strict';
  var FISH = {"guppy":{"n":"Guppies","p":[["Assorted Fancy Guppy","assorted-fancy-guppy"],["Red Dragon Mosaic Guppy","red-dragon-mosaic-guppy"],["Tequila Sunrise Guppy","tequila-sunrise-guppy-poecilia-reticulata"]]},"molly":{"n":"Mollies","p":[["Black Molly","black-molly"],["Creamsicle Dalmatian Molly","creamsicle-dalmatian-molly-poecilia-sphenops"]]},"platy":{"n":"Platies","p":[["Assorted Platy","assorted-platy-xiphophorus-maculatus"],["Red Wag Platy","red-wag-platy"],["Red Calico Platy","red-calico-platy"]]},"swordtail":{"n":"Swordtails","p":[["Assorted Swordtail","mixed-swordtail"],["Green Swordtail","green-swordtail"],["Neon Swordtail","neon-swordtail"]]},"angelfish":{"n":"Angelfish","p":[["Silver Angelfish","silver-angelfish-pterophyllum-scalare"],["Marble Angelfish","marble-angelfish"],["Koi Veil-Tail Angelfish","koi-veil-tail-angelfish"]]},"oscar":{"n":"Oscars","p":[["Tiger Oscar","tiger-oscar-astronotus-ocellatus"],["Albino Red Tiger Oscar","albino-red-tiger-oscar-astronotus-ocellatus"]]},"discus":{"n":"Discus","p":[["Red Eye Discus","red-eye-discus-symphysodon-tarzoo"]]},"honey-gourami":{"n":"Honey gouramis","p":[["Honey Gourami","honey-gourami-trichogaster-chuna"]]},"bristlenose-pleco":{"n":"Bristlenose plecos","p":[["Albino Bushynose","albino-bushy-nose"],["Longfin Chocolate Bushynose","longfin-chocolate-pleco"],["Green Dragon Bushynose","green-dragon-bushynose-ancistrus-sp"]]},"congo-tetra":{"n":"Congo tetras","p":[["Congo Tetra","congo-tetra-phenacogrammus-interruptus"]]},"ember-tetra":{"n":"Ember tetras","p":[["Ember Tetra","ember-tetra-hyphessobrycon-amandae"]]},"black-neon-tetra":{"n":"Black neon tetras","p":[["Black Neon Tetra","black-neon-tetra-hyphessobrycon-herbertaxelrodi"]]},"glowlight-tetra":{"n":"Glowlight tetras","p":[["Glowlight Tetra","glo-light-tetra"],["Albino Glowlight Tetra","albino-glowlight-tetra-hemigrammus-erythrozonus"]]},"serpae-tetra":{"n":"Serpae tetras","p":[["Red Serpae Tetra","red-fin-serpae-tetra-hyphessobrycon-eques"],["Longfin Serpae Tetra","longfin-serpae-tetra-hyphessobrycon-eques"]]},"black-skirt-tetra":{"n":"Black skirt tetras","p":[["Black Skirt Tetra","black-skirt-tetra-gymnocorymbus-ternetzi"]]},"black-phantom-tetra":{"n":"Black phantom tetras","p":[["Black Phantom Tetra","black-phantom-tetra"]]},"lemon-tetra":{"n":"Lemon tetras","p":[["Lemon Tetra","lemon-tetra"]]},"red-eye-tetra":{"n":"Red eye tetras","p":[["Red Eye Tetra","red-eye-tetra"]]},"x-ray-tetra":{"n":"X-ray tetras","p":[["X-Ray Pristella Tetra","pristella-tetra-pristella-maxillaris"]]},"columbian-tetra":{"n":"Colombian tetras","p":[["Red and Blue Colombian Tetra","red-and-blue-colombian-tetra-hyphessobrycon-columbianus"]]},"harlequin-rasbora":{"n":"Harlequin rasboras","p":[["Harlequin Rasbora","rasbora-heteromorpha"]]},"white-cloud-mountain-minnow":{"n":"White cloud minnows","p":[["Gold White Cloud Mountain Minnow","gold-white-cloud-mountain-minnow"]]},"cherry-barb":{"n":"Cherry barbs","p":[["Cherry Barb","cherry-barb"],["Longfin Cherry Barb","long-fin-cherry-barb-puntius-titteya"],["Albino Cherry Barb","albino-cherry-barb-puntius-titteya"]]},"tiger-barb":{"n":"Tiger barbs","p":[["Tiger Barb","tiger-barb"],["Albino Tiger Barb","albino-tiger-barbs"]]},"rosy-barb":{"n":"Rosy barbs","p":[["Rosy Glass Barb","rosy-barb-pethia-conchonius"],["Longfin Rosy Barb","rosy-barb"]]},"denison-barb":{"n":"Denison barbs","p":[["Roseline Shark","roseline-shark-tank-raised"]]},"corydoras":{"n":"Corydoras","p":[["Panda Corydoras","panda-cory-corydoras-panda"],["Green Aeneus Cory","bronze-cory-corydoras-aeneus"],["Gold Laser Cory","gold-laser-cory-corydoras-sp-cw010"]]},"bronze-cory":{"n":"Bronze corys","p":[["Green Aeneus Cory","bronze-cory-corydoras-aeneus"]]},"panda-cory":{"n":"Panda corys","p":[["Panda Corydoras","panda-cory-corydoras-panda"]]},"peacock-cichlid":{"n":"Peacock cichlids","p":[["Eureka Red Peacock","eureka-peacock-aulonocara-sp"],["OB Peacock","ob-peacock-aulonocara"],["Dragon Blood Peacock","dragon-blood-peacock-aulonocara-sp"]]},"electric-yellow-cichlid":{"n":"Yellow labs","p":[["Yellow Lab","yellow-labs"]]},"frontosa-cichlid":{"n":"Frontosas","p":[["Kigoma 7 Stripe Frontosa","kigoma-7-stripe-frontosa-cyphotilapia-frontosa"],["Six Stripe Frontosa","six-stripe-frontosa-cyphotilapia-frontosa-burundi-lake-tanganyika"]]},"severum-cichlid":{"n":"Severums","p":[["Gold Severum","gold-severum-heros-efasciatus"],["Colombian Green Severum","green-severum"]]},"german-blue-ram":{"n":"Ram cichlids","p":[["Electric Blue Ram","electric-blue-ram-mikrogeophagus-ramirezi"],["Gold Ram","gold-ram-mikrogeophagus-ramirezi"]]},"green-terror-cichlid":{"n":"Green terrors","p":[["Green Terror","green-terror-andinoacara-rivulatus"]]},"neon-rainbowfish":{"n":"Neon dwarf rainbowfish","p":[["Neon Dwarf Rainbowfish","neon-dwarf-rainbowfish-1"]]},"bosemans-rainbowfish":{"n":"Boesemani rainbowfish","p":[["Boesemani Rainbowfish","boesemani-rainbowfish-melanotaenia-boesemani"]]},"threadfin-rainbowfish":{"n":"Threadfin rainbowfish","p":[["Threadfin Rainbowfish","threadfin-rainbowfish-iriatherina-werneri"]]},"rainbowfish":{"n":"Rainbowfish","p":[["Boesemani Rainbowfish","boesemani-rainbowfish-melanotaenia-boesemani"],["Turquoise Rainbowfish","turquoise-rainbowfish"],["Neon Dwarf Rainbowfish","neon-dwarf-rainbowfish-1"]]},"clown-loach":{"n":"Clown loaches","p":[["Clown Loach","clown-loach"]]},"yoyo-loach":{"n":"Yoyo loaches","p":[["Yo Yo Loach","yo-yo-loach-botia-lohachata"]]},"senegal-bichir":{"n":"Senegal bichirs","p":[["Senegal Bichir","senegal-bichir-polypterus-senegalus"]]},"pictus-catfish":{"n":"Pictus catfish","p":[["Polkadot Pictus Catfish","pictus-catfish-pimelodus-pictus"]]},"silver-dollar":{"n":"Silver dollars","p":[["Silver Dollar","silver-dollar-metynnis-hypsauchen"]]}};
  var PAGES = {"/calculators/guppy-tank-size/":"guppy","/calculators/molly-fish-tank-size/":"molly","/calculators/angelfish-tank-size/":"angelfish","/calculators/oscar-fish-tank-size/":"oscar","/calculators/swordtail-fish-tank-size/":"swordtail","/calculators/discus-fish-tank-size/":"discus","/guides/rainbow-fish-care/boesemani/":"bosemans-rainbowfish","/guides/rainbow-fish-care/":"rainbowfish","/guides/oscar-fish-care/":"oscar","/guides/swordtail-fish-care-and-breeding/":"swordtail","/guides/molly-fish-care/":"molly","/guides/guppy-fish-care/":"guppy","/guides/angelfish-care/":"angelfish","/guides/discus-fish-care/":"discus"};
  var SICK = /disease|not-eating|hole-in-the-head|white-spots|black-spots|color-change|swimming-problems|(^|\/)ich/;
  var path = location.pathname.replace(/\/?$/, '/');

  function link(handle) {
    return 'https://imperialtropicals.com/discount/FISHCAREAI?redirect=' +
      encodeURIComponent('/products/' + handle + '?aff=34') + '&aff=34';
  }
  function prefixed(slug) {
    return Object.keys(FISH).filter(function (k) { return slug.indexOf(k + '-') === 0; })
      .sort(function (a, b) { return b.length - a.length; })[0];
  }

  function plan() {
    var m = path.match(/^\/compatibility\/([^/]+)\/$/);
    if (m) {
      var pair = m[1].split('-and-');
      // Never sell a fish for a pairing the page advises against.
      var chip = document.querySelector('.verdict-chip');
      if (pair.length > 1 && (!chip || /not compatible/i.test(chip.textContent))) return null;
      var caution = chip && /caution/i.test(chip.textContent);
      return { place: 'fish-compat', keys: pair, each: pair.length > 1 ? 2 : 3, caution: caution,
        note: caution ? 'This pair needs caution, so read the risks on this page before you buy.' : '' };
    }
    m = path.match(/^\/fish-health\/([^/]+)\/$/);
    if (m) return { place: 'fish-health-fish', keys: [prefixed(m[1])], each: 2, end: true,
      note: 'Wait until the tank is healthy, and quarantine new fish.' };
    if (SICK.test(path.split('/').slice(3).join('/'))) return null;
    var page = Object.keys(PAGES).filter(function (p) { return path.indexOf(p) === 0; })
      .sort(function (a, b) { return b.length - a.length; })[0];
    if (page) return { place: page.indexOf('/calc') === 0 ? 'fish-calc' : 'fish-guide', keys: [PAGES[page]], each: 3,
      note: 'Make sure your tank is cycled and big enough first.' };
    return null;
  }

  // The spot goes before a heading's own block, so it never lands inside a card; a
  // wrapper that holds several sections is not a block.
  function block(el, root) {
    while (el.parentElement && el.parentElement !== root && el.parentElement.querySelectorAll('h2').length < 2) el = el.parentElement;
    return el;
  }
  function anchor(p) {
    var main = document.querySelector('article.artc') || document.querySelector('main') || document.querySelector('article');
    if (!main) return null;
    if (p.place === 'fish-compat') {
      // The verdict is in the page header, so the box follows it. A caution pair shows
      // its first card (the risks) before the box.
      var card = main.querySelector('.card');
      if (card) return p.caution ? { under: block(card, main) } : block(card, main);
    }
    if (p.place === 'fish-calc') {
      // Under the result and its app box, above the Amazon box (calc-shop.js keeps it there).
      var el = document.getElementById('result');
      if (!el) return null;
      if (el.nextElementSibling && el.nextElementSibling.matches('[data-app-cta-auto]')) el = el.nextElementSibling;
      return { under: el };
    }
    var heads = Array.prototype.slice.call(main.querySelectorAll('h2'));
    var end = heads.filter(function (h) { return /faq|frequently asked/i.test(h.id + ' ' + h.textContent); })[0];
    var spot;
    if (p.end) {
      // Fish-health: straight after the treatment section, so the box never delays the fix.
      var fix = -1;
      heads.forEach(function (h, i) {
        if (fix < 0 && (h.id === 'fix' || /what to do|treat|what helps|how to (fix|help)/i.test(h.textContent))) fix = i;
      });
      spot = heads[(fix < 0 ? 1 : fix) + 1] || end;
      if (end && heads.indexOf(spot) > heads.indexOf(end)) spot = end;
    } else {
      // Guides: after the introduction, or after the first section when there is none.
      var range = document.createRange();
      range.setStart(main, 0);
      if (heads[0]) range.setEndBefore(heads[0]);
      spot = range.toString().replace(/\s+/g, ' ').length > 400 ? heads[0] : heads[1] || end;
    }
    return spot ? block(spot, main) : null;
  }

  function track(name, p, params) {
    try {
      if (typeof window.gtag !== 'function') return;
      params.placement = p.place;
      params.link_type = 'affiliate';
      params.page_path = location.pathname;
      window.gtag('event', name, params);
    } catch (e) {}
  }

  function run() {
    var p = plan();
    if (!p || document.querySelector('[data-fish-shop]')) return;
    var found = p.keys.filter(function (k) { return k && FISH[k]; });
    var items = [];
    found.forEach(function (k) { items = items.concat(FISH[k].p.slice(0, p.each)); });
    var before = items.length && anchor(p);
    if (!before) return;
    if (!document.querySelector('link[href*="/assets/shop-links.css"]')) {
      var css = document.createElement('link');
      css.rel = 'stylesheet';
      css.href = '/assets/shop-links.css?v=20261213';
      document.head.appendChild(css);
    }
    // One short row per fish, also on phones, so the box can sit high on the page.
    var style = document.createElement('style');
    style.textContent = ':is(#sl,.shop-links)[data-fish-shop] li{flex-wrap:nowrap;padding:6px 0}' +
      ':is(#sl,.shop-links)[data-fish-shop] li>a{min-height:40px}';
    document.head.appendChild(style);
    var names = found.map(function (k) { return FISH[k].n; }).join(' and ');
    var box = document.createElement('aside');
    box.className = 'shop-links';
    box.setAttribute('data-fish-shop', p.place);
    box.setAttribute('aria-label', names + ' at Imperial Tropicals');
    box.innerHTML = '<p class="sl-heading">' + (p.end ? 'Restocking later? ' : '') + names + ' at Imperial Tropicals</p>' +
      '<p class="sl-note"><strong>Paid links.</strong> We may earn a commission. 5% off with code FISHCAREAI, applied by the link. ' +
      p.note + ' <a href="/affiliate-disclosure/">Affiliate disclosure</a></p><ul>' +
      items.map(function (it) {
        return '<li><div><strong>' + it[0] + '</strong></div><a href="' + link(it[1]) +
          '" data-category="imperial-' + it[1] + '" target="_blank" rel="sponsored nofollow noopener" aria-label="View ' + it[0].replace(/"/g, '&quot;') +
          ' at Imperial Tropicals (paid link, opens in a new tab)">View fish</a></li>';
      }).join('') + '</ul>';
    if (before.under) before.under.insertAdjacentElement('afterend', box);
    else before.parentElement.insertBefore(box, before);
    var links = Array.prototype.slice.call(box.querySelectorAll('a[data-category]'));
    links.forEach(function (a, i) {
      a.addEventListener('click', function () {
        track('buying_box_click', p, { product_id: 'category:' + a.getAttribute('data-category'), position: i + 1, transport_type: 'beacon' });
      });
    });
    if (!('IntersectionObserver' in window)) return;
    var io = new IntersectionObserver(function (es) {
      if (!es.some(function (e) { return e.isIntersecting; })) return;
      io.disconnect();
      track('buying_box_view', p, { product_ids: links.map(function (a) { return 'category:' + a.getAttribute('data-category'); }).join(',') });
    }, { threshold: 0.5 });
    io.observe(box);
  }

  run();
})();
