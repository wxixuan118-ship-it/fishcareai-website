/*
 * Amazon search links matched to a calculator's result, shown right under it.
 * Each calculator calls one FCShop.<name>(resultEl, ...) after it renders.
 * Searches only (no ASINs, prices, ratings or images), same rule as
 * data-pipeline/shop_links/build.py. Clicks go to GA4 as buying_box_click with
 * placement "calc-<page>", like assets/shop-links.js and the heater calculator.
 */
(function () {
  'use strict';
  // Swap for a dedicated Amazon tracking ID once it exists in Associates Central.
  var TAG = 'fishcareai-20';
  var TANKS = [5, 10, 20, 29, 40, 55, 75, 90, 125, 150, 180];
  var KITS = [5, 10, 20, 29];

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
    if (document.getElementById('calc-shop-css')) return;
    var st = document.createElement('style');
    st.id = 'calc-shop-css';
    st.textContent =
      'body .calc-shop.calc-shop{margin:14px 0 0;padding:14px 16px;border-radius:12px;background:#fff!important;border:1px solid #D0E4F0;color:#1A2B3C!important;text-align:left}' +
      'body .calc-shop.calc-shop .cs-h{margin:0 0 8px;font-weight:800;font-size:.95rem;color:#0F3D5E!important}' +
      'body .calc-shop.calc-shop ul{list-style:none;margin:0;padding:0;display:grid;gap:8px}' +
      'body .calc-shop.calc-shop li{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:6px 12px;padding:9px 11px;border:1px solid #E3EEF6;border-radius:9px;background:#F8FBFE!important}' +
      'body .calc-shop.calc-shop li strong{display:block;color:#1A2B3C!important;font-size:.9rem}' +
      'body .calc-shop.calc-shop li span{display:block;color:#5A7A94!important;font-size:.8rem;line-height:1.45}' +
      'body .calc-shop.calc-shop.calc-shop.calc-shop li a{flex:none;background:#F5A623!important;color:#1A2B3C!important;font-weight:700;font-size:.82rem;padding:7px 12px;border-radius:8px;text-decoration:none}' +
      'body .calc-shop.calc-shop.calc-shop.calc-shop li a:hover{background:#E8961A!important}' +
      'body .calc-shop.calc-shop .cs-note{margin:9px 0 0;font-size:.74rem;color:#5A7A94!important;line-height:1.45}' +
      'body .calc-shop.calc-shop.calc-shop.calc-shop .cs-note a{color:#1B5E8B!important}' +
      'body .calc-shop.calc-shop .cs-note strong{color:#1A2B3C!important}';
    document.head.appendChild(st);
  }

  function box(el, page, heading, items) {
    if (!el || !items.length) return;
    css();
    var html = '<aside class="calc-shop" data-placement="calc-' + page + '" aria-label="' + esc(heading) + '">' +
      '<div class="cs-h">' + esc(heading) + '</div><ul>' +
      items.map(function (it, i) {
        return '<li><div><strong>' + esc(it.label) + '</strong><span>' + esc(it.why) + '</span></div>' +
          '<a href="' + esc(amz(it.q)) + '" target="_blank" rel="sponsored nofollow noopener" data-pick="' + esc(slug(it.id || it.q)) +
          '" data-pos="' + (i + 1) + '" aria-label="Search Amazon for ' + esc(it.label) + ' (paid link, opens in a new tab)">Search Amazon</a></li>';
      }).join('') +
      '</ul><div class="cs-note"><strong>Paid links.</strong> As an Amazon Associate I earn from qualifying purchases. ' +
      'These links open Amazon search results; we haven’t tested or checked the products listed there. ' +
      '<a href="/affiliate-disclosure/">Affiliate disclosure</a></div></aside>';
    el.insertAdjacentHTML('beforeend', html);
    var aside = el.lastElementChild;
    if ('IntersectionObserver' in window && typeof window.gtag === 'function') {
      var seen = false;
      var io = new IntersectionObserver(function (es) {
        if (seen || !es.some(function (e) { return e.isIntersecting; })) return;
        seen = true; io.disconnect();
        try { window.gtag('event', 'buying_box_view', { placement: 'calc-' + page, link_type: 'affiliate', page_path: location.pathname }); } catch (e) {}
      }, { threshold: 0.5 });
      io.observe(aside);
    }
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
    pump: function (el, gph, tdh) {
      var g = Math.ceil(gph / 500) * 500;
      box(el, 'koi-pond-pump', 'Shop for a pond pump', [
        { label: g.toLocaleString() + ' GPH pond pumps', q: g + ' GPH pond pump', why: 'Check each pump’s curve: it must still give ' + Math.round(gph).toLocaleString() + ' GPH at ' + tdh.toFixed(1) + ' ft of head.' },
        { label: 'Pond pump check valves', q: 'pond pump check valve', why: 'Stops the line draining back when the pump stops.' }
      ]);
    }
  };
})();
