/*
 * Amazon search links matched to a calculator's result, shown right under it.
 * Each calculator calls one FCShop.<name>(resultEl, ...) after it renders; the species
 * tank-size calculators only load this script (tankSizeBox watches their result).
 * Searches only (no ASINs, prices, ratings or images), same rule as
 * data-pipeline/shop_links/build.py. Clicks go to GA4 as buying_box_click with
 * placement "calc-<page>", like assets/shop-links.js and the heater calculator.
 */
(function () {
  'use strict';
  // Calculator and tool pages' own Amazon tracking ID (2026-12-17). Same as TAG_CALC in
  // data-pipeline/shop_links/build.py.
  var TAG = 'fishcareai-calc-20';
  var TANKS = [5, 10, 20, 29, 40, 55, 75, 90, 125, 150, 180];
  var KITS = [5, 10, 20, 29];
  var CSS_VERSION = '20261213';
  // Widely sold adjustable heaters and the wattages each comes in (searches, not tested picks).
  var HEATERS = [
    { name: 'Aqueon Pro', q: 'Aqueon Pro', w: [50, 100, 150, 200, 250, 300], why: 'Shatterproof, adjustable.' },
    { name: 'Fluval M', q: 'Fluval M', w: [50, 100, 150, 200, 250], why: 'Slim glass, adjustable dial.' },
    { name: 'Eheim J\u00e4ger', q: 'Eheim Jager', w: [25, 50, 75, 100, 150, 200, 250, 300], why: 'Glass, adjustable dial.' },
    { name: 'Cobalt Neo-Therm', q: 'Cobalt Neo-Therm', w: [25, 50, 75, 100, 150, 200, 250, 300], why: 'Flat, shatterproof, adjustable.' }
  ];

  function esc(s) {
    return String(s).replace(/[&<>"']/g, function (c) {
      return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c];
    });
  }
  function amz(q) {
    return 'https://www.amazon.com/s?k=' + encodeURIComponent(q).replace(/%20/g, '+') + '&tag=' + TAG;
  }
  function slug(s) { return String(s).toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, ''); }
  function tankAtLeast(g) {
    for (var i = 0; i < TANKS.length; i++) if (TANKS[i] >= g) return TANKS[i];
    return null;
  }
  function tankNearest(g) {
    var best = TANKS[0];
    TANKS.forEach(function (t) { if (Math.abs(t - g) < Math.abs(best - g)) best = t; });
    return best;
  }

  function css() {
    if (document.querySelector('link[href*="/assets/shop-links.css"]')) return;
    var l = document.createElement('link');
    l.rel = 'stylesheet';
    l.href = '/assets/shop-links.css?v=' + CSS_VERSION;
    document.head.appendChild(l);
  }

  function box(el, page, heading, items, where) {
    if (!el || !items.length) return;
    css();
    var html = '<aside class="shop-links calc-shop" data-placement="calc-' + page + '" aria-label="' + esc(heading) + '">' +
      '<p class="sl-heading">' + esc(heading) + '</p>' +
      // Disclosure before the links, as in data-pipeline/shop_links/build.py.
      '<p class="sl-note"><strong>Paid links.</strong> As an Amazon Associate I earn from qualifying purchases. ' +
      'These links open Amazon search results; we haven’t tested or checked the products listed there. ' +
      '<a href="/affiliate-disclosure/">Affiliate disclosure</a></p><ul>' +
      items.map(function (it, i) {
        return '<li><div><strong>' + esc(it.label) + '</strong><span>' + esc(it.why) + '</span></div>' +
          '<a href="' + esc(amz(it.q)) + '" target="_blank" rel="sponsored nofollow noopener" data-pick="' + esc(slug(it.id || it.q)) +
          '" data-pos="' + (i + 1) + '" aria-label="See ' + esc(it.label) + ' on Amazon (paid link, opens in a new tab)">See options on Amazon</a></li>';
      }).join('') +
      '</ul></aside>';
    el.insertAdjacentHTML(where || 'beforeend', html);
    var aside = where === 'afterend' ? el.nextElementSibling : el.lastElementChild;
    if ('IntersectionObserver' in window && typeof window.gtag === 'function') {
      var seen = false;
      var io = new IntersectionObserver(function (es) {
        if (seen || !es.some(function (e) { return e.isIntersecting; })) return;
        seen = true; io.disconnect();
        try { window.gtag('event', 'buying_box_view', { placement: 'calc-' + page, link_type: 'affiliate', page_path: location.pathname }); } catch (e) {}
      }, { threshold: 0.5 });
      io.observe(aside);
    }
    return aside;
  }

  // Species tank-size calculators (/calculators/<fish>-tank-size/): a box under the
  // result with the tank the result names. "Recommended tank size" gives the
  // gallons; in the "how many fish" tab the chosen tank is in the .sub line.
  // Sizes above the largest standard tank (koi) get no box.
  function tankSizeBox() {
    var result = document.getElementById('result');
    if (!result) return;
    var current = null, shown = 0;
    function gallons() {
      var rec = result.querySelector('.res-box.rec'), min = result.querySelector('.res-box.min');
      if (!rec || !min) return 0;
      var forward = /tank size/i.test((rec.querySelector('.label') || {}).textContent || '');
      var src = forward ? rec.querySelector('.val') : min.querySelector('.sub');
      var m = src && src.textContent.match(/(\d+(?:\.\d+)?)\s*(?:US\s*)?gal/i);
      return m ? parseFloat(m[1]) : 0;
    }
    function sync() {
      var g = gallons(), t = g ? tankAtLeast(g) : null;
      if (t === shown) return;
      shown = t;
      if (current) { current.remove(); current = null; }
      if (!t) return;
      var items = [
        { label: t + ' gallon aquarium tanks', q: t + ' gallon aquarium tank', why: (t > g ? 'The nearest standard size at or above ' + g + ' gallons.' : 'The size this result names.') + ' Compare the footprint as well as the volume.' }
      ];
      if (KITS.indexOf(t) > -1) items.push({ label: t + ' gallon starter kits', q: t + ' gallon aquarium starter kit', why: 'Tank, lid, light and filter together. Most kits still need a heater.' });
      items.push({ label: t + ' gallon aquarium stands', q: t + ' gallon aquarium stand', why: 'The water alone weighs about ' + Math.round(t * 8.3) + ' lb: use a stand rated for the filled tank.' });
      // After the result and the app box that app-cta.js keeps right under it.
      var anchor = result.nextElementSibling && result.nextElementSibling.hasAttribute('data-app-cta-auto') ? result.nextElementSibling : result;
      // The live-fish box (fish-shop.js) stays above this one.
      if (anchor.nextElementSibling && anchor.nextElementSibling.hasAttribute('data-fish-shop')) anchor = anchor.nextElementSibling;
      current = box(anchor, 'tank-size', 'Shopping for a ' + t + ' gallon tank?', items, 'afterend');
    }
    new MutationObserver(sync).observe(result, { childList: true, subtree: true, characterData: true });
    sync();
  }
  if (/^\/calculators\/[^/]+-tank-size\/?$/.test(location.pathname)) {
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', tankSizeBox);
    else tankSizeBox();
  }

  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('.calc-shop a[data-pick]');
    if (!a || typeof window.gtag !== 'function') return;
    var box = a.closest('.calc-shop');
    try {
      window.gtag('event', 'buying_box_click', {
        product_id: 'calc:' + a.getAttribute('data-pick'), position: +a.getAttribute('data-pos'),
        placement: box.getAttribute('data-placement'), link_type: 'affiliate',
        page_path: location.pathname, transport_type: 'beacon'
      });
    } catch (err) {}
  });

  window.FCShop = {
    // Volume result: match the tank's full capacity to a standard tank size.
    tankVolume: function (el, fullGal) {
      if (!(fullGal >= 2 && fullGal <= 200)) return;
      var t = tankNearest(fullGal), items = [
        { label: t + ' gallon aquarium tanks', q: t + ' gallon aquarium tank', why: 'Glass or rimless tanks at this size, for a replacement or an upgrade.' },
        { label: t + ' gallon aquarium stands', q: t + ' gallon aquarium stand', why: 'Water alone weighs about ' + Math.round(t * 8.3) + ' lb at this size: use a stand rated for the tank.' }
      ];
      if (KITS.indexOf(t) > -1) items.push({ label: t + ' gallon starter kits', q: t + ' gallon aquarium starter kit', why: 'Tank, lid, light and filter together. Most kits still need a heater.' });
      box(el, 'aquarium-size', 'Shop for a ' + t + ' gallon tank', items);
    },
    // Species planner: the practical minimum, rounded up to a standard size.
    tankPlan: function (el, minGal, upGal) {
      var t = tankAtLeast(minGal); if (!t) return;
      var u = tankAtLeast(upGal);
      var items = [{ label: t + ' gallon aquarium tanks', q: t + ' gallon aquarium tank', why: 'The smallest standard tank that meets this minimum.' }];
      if (u && u !== t) items.push({ label: u + ' gallon aquarium tanks', q: u + ' gallon aquarium tank', why: 'The recommended upgrade: more stable water and room to add fish.' });
      if (KITS.indexOf(t) > -1) items.push({ label: t + ' gallon starter kits', q: t + ' gallon aquarium starter kit', why: 'Tank, lid, light and filter together. Most kits still need a heater.' });
      box(el, 'aquarium-size-planner', 'Shop for this tank size', items);
    },
    equipment: function (el, o) {
      var items = [];
      if (o.heaterW) items.push({ label: o.heaterW + ' W adjustable heaters', q: 'adjustable aquarium heater ' + o.heaterW + 'W', why: 'Matches the heater size above. Check it with a separate thermometer.' });
      if (o.type === 'shrimp') items.push({ label: 'Sponge filters', q: 'aquarium sponge filter', why: 'Safe for shrimp and fry; pair it with the air pump.' });
      else if (o.vol > 40 || o.type === 'saltwater') items.push({ label: 'Canister filters, ' + o.filterRec + '+ GPH', q: 'aquarium canister filter ' + o.filterRec + ' GPH', why: 'Rated flow at or above the recommended figure; real flow with media is lower.' });
      else items.push({ label: 'Hang-on-back filters for ' + o.vol + ' gallons', q: 'hang on back aquarium filter ' + o.vol + ' gallon', why: 'Look for a rated flow of ' + o.filterRec + ' GPH or more.' });
      if (o.type === 'planted') items.push({ label: 'Planted-tank LED lights', q: 'planted aquarium LED light ' + o.vol + ' gallon', why: 'Choose one the length of your tank, with a timer.' });
      else items.push({ label: 'Aquarium air pumps', q: 'aquarium air pump ' + o.vol + ' gallon', why: 'Rated for about ' + o.pumpLPH + ' L/h or your tank size.' });
      box(el, 'aquarium-equipment', 'Shop for this equipment', items);
    },
    substrate: function (el, key, label, buyLb) {
      var q = { gravel: 'aquarium gravel', 'fine-gravel': 'fine aquarium gravel', sand: 'aquarium sand', soil: 'aquarium plant soil substrate', 'crushed-coral': 'crushed coral aquarium substrate', aragonite: 'aragonite sand aquarium' }[key];
      if (!q) return;
      var lb = Math.ceil(buyLb);
      box(el, 'aquarium-substrate', 'Shop for ' + label, [
        { label: label.charAt(0).toUpperCase() + label.slice(1), q: q, why: 'You need about ' + lb + ' lb. Bags are usually sold by weight; add up the bags to reach it.' },
        { label: 'Gravel vacuums', q: 'aquarium gravel vacuum', why: 'Cleans the substrate at each water change.' }
      ]);
    },
    liner: function (el, matKey, matLabel, std) {
      var size = std ? std[0] + ' x ' + std[1] + ' ft ' : '';
      var mat = /epdm/.test(matKey) ? 'EPDM' : /pvc/.test(matKey) ? 'PVC' : 'RPE';
      box(el, 'koi-pond-liner', 'Shop for this liner', [
        { label: (std ? std[0] + ' × ' + std[1] + ' ft ' : '') + mat + ' pond liners', q: mat + ' pond liner ' + size, id: 'liner-' + mat + '-' + size, why: 'Fish-safe ' + matLabel + ' at the nearest standard size. Check the listing says fish safe.' },
        { label: 'Pond liner underlayment', q: 'pond liner underlayment', why: 'Goes under the liner to stop stones and roots puncturing it.' }
      ]);
    },
    // Aquarium planner: the first things its checklist tells the reader to buy.
    planner: function (el, vol, type) {
      var items;
      if (type === 'saltwater') items = [
        { label: 'Refractometers', q: 'aquarium salinity refractometer', why: 'Reads salinity more reliably than a swing-arm hydrometer. Calibrate it before use.' },
        { label: 'Marine salt mix', q: 'marine aquarium salt mix', why: 'Mix it in a separate container and check salinity before it goes in.' },
        { label: 'Saltwater test kits', q: 'saltwater aquarium master test kit', why: 'For ammonia, nitrite, nitrate and pH while the tank cycles.' }
      ];
      else if (type === 'shrimp') items = [
        { label: 'Sponge filters', q: 'aquarium sponge filter', why: 'Safe for shrimp and their young. It needs an air pump and airline.' },
        { label: 'GH and KH test kits', q: 'aquarium GH KH test kit', why: 'Shrimp are sensitive to hardness, so test it before adding minerals.' },
        { label: 'Shrimp mineral supplements', q: 'shrimp mineral GH supplement', why: 'For soft or RO water. Raise hardness slowly and follow the label.' }
      ];
      else if (type === 'goldfish') items = [
        { label: vol > 40 ? 'Canister filters' : 'Filters for ' + vol + ' gallons', q: vol > 40 ? 'aquarium canister filter' : 'aquarium filter ' + vol + ' gallon', why: 'Goldfish are messy: choose a filter rated well above your tank size.' },
        { label: 'Air pumps', q: 'aquarium air pump ' + vol + ' gallon', why: 'Adds the surface movement goldfish need. Check that airline and a stone are included.' },
        { label: 'Gravel vacuums', q: 'aquarium gravel vacuum', why: 'For the large weekly water changes. Match it to your tank size.' }
      ];
      else items = [
        { label: 'Liquid freshwater test kits', q: 'freshwater master test kit', why: 'Buy it before the fish: you need ammonia and nitrite readings to cycle the tank.' },
        { label: vol > 40 ? 'Canister filters' : 'Filters for ' + vol + ' gallons', q: vol > 40 ? 'aquarium canister filter' : 'aquarium filter ' + vol + ' gallon', why: 'Choose one rated for your tank size, with a flow your fish can handle.' },
        { label: 'Adjustable heaters', q: 'adjustable aquarium heater ' + vol + ' gallon', why: 'For tropical fish. Check the temperature with a separate thermometer.' },
        { label: 'Water conditioners', q: 'aquarium water conditioner', why: 'Check that it treats both chlorine and chloramine.' }
      ];
      box(el, 'aquarium-planner', 'The first things to buy for this ' + vol + ' gallon tank', items);
    },
    // Heater calculator: models sold at the per-heater size, plus a controller for big setups.
    heater: function (el, sz, n) {
      var items = [];
      if (sz && sz <= 300) {
        HEATERS.forEach(function (m) {
          if (items.length < 3 && m.w.indexOf(sz) > -1) items.push({ label: m.name + ' ' + sz + ' W', q: m.q + ' ' + sz + 'W aquarium heater', id: m.q + '-' + sz, why: m.why });
        });
      } else {
        items.push({ label: 'Titanium heaters', q: 'titanium aquarium heater with controller', id: 'titanium-large', why: 'Split the total across two or more; always run with a controller.' });
      }
      if (sz >= 200 || n > 1) items.push({ label: 'Inkbird ITC-306A controller', q: 'Inkbird ITC-306A aquarium temperature controller', id: 'inkbird-itc-306a', why: 'Cuts power if a heater sticks on.' });
      box(el, 'aquarium-heater', sz ? 'Heaters sold at ' + (n > 1 ? n + ' \u00d7 ' : '') + sz + ' W' : 'Heaters for this tank', items);
    },
    pump: function (el, gph, tdh) {
      var g = Math.ceil(gph / 500) * 500;
      box(el, 'koi-pond-pump', 'Shop for a pond pump', [
        { label: g.toLocaleString() + ' GPH pond pumps', q: g + ' GPH pond pump', why: 'Check each pump’s curve: it must still give ' + Math.round(gph).toLocaleString() + ' GPH at ' + tdh.toFixed(1) + ' ft of head.' },
        { label: 'Pond pump check valves', q: 'pond pump check valve', why: 'Stops the line draining back when the pump stops.' }
      ]);
    }
  };
})();
