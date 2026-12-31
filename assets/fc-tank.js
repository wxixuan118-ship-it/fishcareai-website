/* FishCare "My tank": shared rules, storage, species-page card and the floating tank bar.
   Needs fc-tank-data.js first. Bioload rules match the live stocking calculator. */
(function (global) {
  'use strict';
  var D = global.FC_TANK_DATA, F = D.fish, L = 3.785411784;
  var KEY = 'fc_tank_v1', PAGE = '/tools/tank-builder/';
  var FILTERS = { basic: .85, good: 1, advanced: 1.15 };
  var TURN = { basic: 3, good: 5, advanced: 8 };
  var PLANTS = { none: 1, some: 1.05, heavy: 1.15 };
  var BANDS = [
    { max: 60, key: 'light', label: 'Lightly stocked', lo: 20, hi: 25, turn: [4, 5], every: 'once a week' },
    { max: 90, key: 'well', label: 'Well stocked', lo: 25, hi: 25, turn: [5, 6], every: 'once a week' },
    { max: 110, key: 'full', label: 'Fully stocked', lo: 30, hi: 40, turn: [6, 8], every: 'once a week' },
    { max: 130, key: 'heavy', label: 'Heavily stocked', lo: 40, hi: 50, turn: [8, 10], every: 'once a week, or split into two' },
    { max: Infinity, key: 'over', label: 'Overstocked', lo: 50, hi: 50, turn: [10, 10], every: 'twice a week until you reduce the stock' }
  ];
  var SIZES = [5, 10, 15, 20, 29, 40, 55, 75, 100, 125];

  // Never suggest community fish for a Malawi cichlid tank, or the reverse, even where a pair page rates them Compatible.
  var MALAWI = { yellowlab: 1 };

  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }
  function c(f) { return Math.round((f - 32) * 5 / 9); }
  function empty() { return { gal: 20, filter: 'good', plants: 'some', fish: {} }; }
  function clean(t) {
    var o = empty(); if (!t) return o;
    var g = Number(t.gal); if (g >= 1 && g <= 2000) o.gal = Math.round(g * 10) / 10;
    if (FILTERS.hasOwnProperty(t.filter)) o.filter = t.filter;
    if (PLANTS.hasOwnProperty(t.plants)) o.plants = t.plants;
    Object.keys(t.fish || {}).forEach(function (k) {
      var n = Math.floor(Number(t.fish[k]));
      if (F.hasOwnProperty(k) && n > 0) o.fish[k] = Math.min(n, 200);
    });
    return o;
  }
  var memory = null; // keeps the tank for this page view when storage is blocked
  function load() { try { var s = localStorage.getItem(KEY); return clean(s ? JSON.parse(s) : memory); } catch (e) { return clean(memory); } }
  function save(t) { memory = clean(t); try { localStorage.setItem(KEY, JSON.stringify(memory)); } catch (e) {} renderBar(); }
  function keys(t) { return Object.keys(t.fish); }
  function track(name, p) { try { if (typeof global.gtag === 'function') global.gtag('event', name, p || {}); } catch (e) {} }

  function toQuery(t) {
    return '?gal=' + t.gal + '&filter=' + t.filter + '&plants=' + t.plants +
      (keys(t).length ? '&fish=' + keys(t).map(function (k) { return k + '.' + t.fish[k]; }).join('_') : '');
  }
  function fromQuery(q) {
    var p = new URLSearchParams(q); if (!p.get('fish')) return null;
    var fish = {}; p.get('fish').split('_').forEach(function (x) { var a = x.split('.'); fish[a[0]] = a[1]; });
    var t = clean({ gal: p.get('gal'), filter: p.get('filter'), plants: p.get('plants'), fish: fish });
    return keys(t).length ? t : null;
  }

  function pair(a, b) {
    var x = F[a].hub, y = F[b].hub; if (x === y) return { v: 'same' };
    var k = [x, y].sort(), r = D.pairs[k.join('|')];
    return r ? { v: r[0], score: r[1], why: r[2], url: r[3] === 0 ? '' : '/compatibility/' + k[0] + '-and-' + k[1] + '/' } : { v: 'none' };
  }
  function water(list) {
    if (!list.length) return null;
    var w = { tLo: 0, tHi: 999, pLo: 0, pHi: 14 };
    list.forEach(function (k) {
      var f = F[k];
      if (f.t[0] > w.tLo) { w.tLo = f.t[0]; w.tLoBy = k; } if (f.t[1] < w.tHi) { w.tHi = f.t[1]; w.tHiBy = k; }
      if (f.ph[0] > w.pLo) { w.pLo = f.ph[0]; w.pLoBy = k; } if (f.ph[1] < w.pHi) { w.pHi = f.ph[1]; w.pHiBy = k; }
    });
    w.tOk = w.tHi > w.tLo; w.pOk = w.pHi - w.pLo > .05;
    return w;
  }

  /* Every problem carries one or two fixes: {op, k, n, label} */
  function analyze(t) {
    var ks = keys(t), issues = [], loadGal = 0, count = 0, pairs = [];
    var cap = t.gal * FILTERS[t.filter] * PLANTS[t.plants];
    function add(lv, kind, title, text, fixes, url) { issues.push({ lv: lv, kind: kind, title: title, text: text, fixes: fixes || [], url: url }); }
    function rm(k) { return { op: 'remove', k: k, label: 'Remove ' + F[k].n }; }
    function size(g) { var s = SIZES.filter(function (x) { return x >= g; })[0] || g; return { op: 'gal', n: s, label: 'Try ' + s + ' gallons' }; }

    ks.forEach(function (k) {
      var f = F[k], n = t.fish[k]; loadGal += f.gal * n; count += n;
      if (t.gal < f.min) add('bad', 'size', f.n + ' needs a bigger tank', 'Minimum ' + f.min + ' gallons at adult size (' + f.adult + ' in). A stronger filter does not change that.', [size(f.min), rm(k)]);
      else if (f.rec && t.gal < f.rec) add('warn', 'size', f.n + ' would like more room', t.gal + ' gallons clears the bare minimum. The species profile recommends about ' + f.rec + '.', [size(f.rec)]);
      if (k === 'betta' && n > 1) add('bad', 'group', 'Keep one betta', 'Males fight, and groups of females often fail too.', [{ op: 'count', k: k, n: 1, label: 'Keep 1' }]);
      else if (n < f.group) add('warn', 'group', f.n + ': ' + n + ' is too few', 'They settle in groups of ' + f.group + ' or more.', [{ op: 'count', k: k, n: f.group, label: 'Make it ' + f.group }]);
    });
    for (var i = 0; i < ks.length; i++) for (var j = i + 1; j < ks.length; j++) {
      var p = pair(ks[i], ks[j]); p.a = ks[i]; p.b = ks[j]; pairs.push(p);
      var nm = F[ks[i]].n + ' + ' + F[ks[j]].n;
      if (p.v === 'bad' || p.v === 'warn') add(p.v, 'pair', nm, p.why, [rm(ks[i]), rm(ks[j])], p.url);
      else if (p.v === 'none') add('warn', 'pair', nm, 'We have not rated this pair yet. Check it before you buy.', []);
    }
    var w = water(ks);
    if (w && !w.tOk) add('bad', 'water', 'No shared temperature', F[w.tLoBy].n + ' starts at ' + w.tLo + '°F, but ' + F[w.tHiBy].n + ' stops at ' + w.tHi + '°F.', [rm(w.tLoBy), rm(w.tHiBy)]);
    if (w && !w.pOk) add('bad', 'water', 'No shared pH', F[w.pLoBy].n + ' starts at pH ' + w.pLo + ', but ' + F[w.pHiBy].n + ' stops at ' + w.pHi + '.', [rm(w.pLoBy), rm(w.pHiBy)]);

    if (w && w.tOk && w.pOk) {
      if (w.tHi - w.tLo < 3) add('warn', 'water', 'Narrow shared temperature', 'Only ' + w.tLo + '–' + w.tHi + '°F suits everyone. Use a reliable heater and a thermometer.', []);
      if (w.pHi - w.pLo < .35) add('warn', 'water', 'Narrow shared pH', 'Only pH ' + w.pLo.toFixed(1) + '–' + w.pHi.toFixed(1) + ' suits everyone. Test your tap water before you buy.', []);
    }

    var pct = cap ? loadGal / cap * 100 : 0, band = BANDS.filter(function (b) { return pct < b.max; })[0];
    if (ks.length) {
      if (band.key === 'over') add('bad', 'load', 'Too many fish for this tank', 'The waste load is ' + Math.round(pct) + '% of what this setup can handle.', [size(loadGal / FILTERS[t.filter] / PLANTS[t.plants])]);
      else if (band.key === 'heavy') add('warn', 'load', 'Heavily stocked', 'The waste load is ' + Math.round(pct) + '% of capacity. It leaves no room for a missed water change.', [size(loadGal / FILTERS[t.filter] / PLANTS[t.plants])]);
      if (TURN[t.filter] < band.turn[0] - 1) add('warn', 'load', 'Filter is on the small side', 'This stock needs about ' + band.turn[0] + '× the tank volume per hour. A basic filter manages about ' + TURN[t.filter] + '×.', t.filter === 'advanced' ? [] : [{ op: 'filter', n: t.filter === 'basic' ? 'good' : 'advanced', label: 'Use a stronger filter' }]);
    }
    issues.sort(function (a, b) { return (a.lv === 'bad' ? 0 : 1) - (b.lv === 'bad' ? 0 : 1); });
    var lv = !ks.length ? 'empty' : issues.some(function (x) { return x.lv === 'bad'; }) ? 'bad' : issues.length ? 'warn' : 'good';
    return { keys: ks, count: count, load: loadGal, cap: cap, pct: pct, band: band, water: w, pairs: pairs, issues: issues, lv: lv,
      label: { empty: 'Empty tank', good: 'Good to go', warn: 'Workable, with care', bad: 'Needs changes' }[lv],
      change: { lo: t.gal * band.lo / 100, hi: t.gal * band.hi / 100, pct: band.lo === band.hi ? band.lo + '%' : band.lo + '–' + band.hi + '%', every: band.every },
      flow: { lo: t.gal * band.turn[0], hi: t.gal * band.turn[1] } };
  }

  /* Species that are rated Compatible with everything in the tank, share its water and still fit. */
  function suggest(t, max) {
    var ks = keys(t), before = analyze(t); if (!ks.length) return [];
    return Object.keys(F).filter(function (k) { return !t.fish[k]; }).map(function (k) {
      var f = F[k], lo = 100;
      if (t.gal < (f.rec || f.min) || (MALAWI[k] ? 1 : 0) !== (ks.some(function (x) { return MALAWI[x]; }) ? 1 : 0)) return null;
      for (var i = 0; i < ks.length; i++) { var p = pair(k, ks[i]); if (p.v !== 'good') return null; lo = Math.min(lo, p.score); }
      var w = water(ks.concat(k)); if (w.tHi - w.tLo < 3 || w.pHi - w.pLo < .35) return null;
      var pct = (before.load + f.gal * f.group) / before.cap * 100; if (pct > 100) return null;
      return { k: k, score: lo, pct: pct, n: f.group };
    }).filter(Boolean).sort(function (a, b) { return b.score - a.score || a.pct - b.pct; }).slice(0, max || 6);
  }

  function addFish(k, n, source) {
    var t = load(), was = keys(t).length, isNew = !t.fish[k];
    t.fish[k] = isNew ? n : t.fish[k] + n; save(t);
    track('tank_add_species', { species: k, count: n, source: source });
    if (isNew && was === 2) track('tank_third_species', { source: source });
    return t;
  }
  function thumb(k, cls) {
    var f = F[k];
    return f.img ? '<img class="' + cls + '" src="' + f.img + '" alt="" width="96" height="72" loading="lazy" decoding="async">'
                 : '<span class="' + cls + ' ftk-noimg" aria-hidden="true">' + esc(f.n.charAt(0)) + '</span>';
  }

  /* Phones: the summary sits under the nav once you scroll, because the app bar, feedback
     button and anchor ad already own the bottom edge. */
  function dock(el) {
    var nav = document.querySelector('.nb'), tick = false;
    function set() {
      tick = false;
      el.style.setProperty('--ftk-top', (nav ? Math.max(0, Math.round(nav.getBoundingClientRect().bottom)) : 0) + 'px');
      el.classList.toggle('ftk-show', global.scrollY > 260);
    }
    global.addEventListener('scroll', function () { if (!tick) { tick = true; global.requestAnimationFrame(set); } }, { passive: true });
    global.addEventListener('resize', set); set();
  }

  /* ── Floating bar (species pages) ── */
  var bar;
  function renderBar() {
    if (typeof document === 'undefined' || !document.body || document.body.hasAttribute('data-tank-builder')) return;
    var t = load(), a = analyze(t);
    if (!a.keys.length) { if (bar) bar.hidden = true; return; }
    if (!bar) { bar = document.createElement('a'); bar.className = 'ftk-bar'; bar.href = PAGE; document.body.appendChild(bar); bar.addEventListener('click', function () { track('tank_bar_open'); }); dock(bar); }
    bar.hidden = false;
    bar.innerHTML = '<span class="ftk-dot" data-lv="' + a.lv + '"></span><span class="ftk-bar-t"><strong>My tank: ' + a.label + '</strong><small>' + t.gal + ' gal · ' + a.keys.length + ' species · ' + Math.round(a.pct) + '% stocked</small></span><span class="ftk-bar-go">Open tank</span>';
  }

  /* ── Species page card ── */
  function initSpecies(box) {
    var k = box.getAttribute('data-species'), f = F[k], $ = function (s) { return box.querySelector(s); };
    var gal = $('[name=gal]'), vu = $('[name=vu]'), temp = $('[name=temp]'), tu = $('[name=tu]'), ph = $('[name=ph]'), out = $('.ftk-fit-out');
    var t0 = load(); if (keys(t0).length) gal.value = t0.gal;
    function row(lv, name, text) { return '<li data-lv="' + lv + '"><span class="ftk-mark" data-lv="' + lv + '"></span><span><strong>' + name + '</strong> ' + text + '</span></li>'; }
    function val(el) { return el.value.trim() === '' ? null : Number(el.value); }
    function check(user) {
      var g = val(gal), T = val(temp), P = val(ph), rows = [], worst = 'good', R = { good: 0, warn: 1, bad: 2 };
      function put(lv, n, x) { rows.push(row(lv, n, x)); if (R[lv] > R[worst]) worst = lv; }
      if (g !== null) {
        if (!(g > 0)) put('bad', 'Tank', 'Enter a volume above 0.');
        else {
          var u = vu.value === 'L' ? g / L : g, need = f.rec || f.min, show = function (x) { return vu.value === 'L' ? Math.round(x * L) + ' L' : x + ' gallons'; };
          if (u < f.min - .3) put('bad', 'Tank', 'is too small. Plan on at least ' + show(f.min) + '.');
          else if (u < need - .3) put('warn', 'Tank', 'clears the bare minimum. About ' + show(need) + ' is better.');
          else put('good', 'Tank', 'is big enough.');
        }
      }
      if (T !== null) {
        var fh = tu.value === 'C' ? T * 9 / 5 + 32 : T, rg = tu.value === 'C' ? c(f.t[0]) + '–' + c(f.t[1]) + '°C' : f.t[0] + '–' + f.t[1] + '°F';
        var off = fh < f.t[0] ? f.t[0] - fh : fh > f.t[1] ? fh - f.t[1] : 0, dir = fh < f.t[0] ? 'cool' : 'warm';
        if (off < .6) put('good', 'Temperature', 'is right. Aim for ' + rg + '.'); else if (off <= 3) put('warn', 'Temperature', 'is slightly ' + dir + '. Aim for ' + rg + '.'); else put('bad', 'Temperature', 'is too ' + dir + '. Aim for ' + rg + '.');
      }
      if (P !== null) {
        var po = P < f.ph[0] ? f.ph[0] - P : P > f.ph[1] ? P - f.ph[1] : 0, pr = f.ph[0].toFixed(1) + '–' + f.ph[1].toFixed(1);
        if (P < 3 || P > 11) put('bad', 'pH', 'reading looks wrong. Test again.');
        else if (po < .01) put('good', 'pH', 'is right. Aim for ' + pr + '.'); else if (po <= .5) put('warn', 'pH', 'is slightly ' + (P < f.ph[0] ? 'low' : 'high') + '. Aim for ' + pr + ', and keep it steady.'); else put('bad', 'pH', 'is too ' + (P < f.ph[0] ? 'low' : 'high') + '. Aim for ' + pr + '.');
      }
      if (!rows.length) { out.innerHTML = '<p class="ftk-hint">Fill in what you know. You can leave any box blank.</p>'; return; }
      out.innerHTML = '<p class="ftk-verdict" data-lv="' + worst + '">' + { good: rows.length === 3 ? 'Your tank suits this fish' : 'Fine so far', warn: 'Close, with one thing to adjust', bad: 'Not yet' }[worst] + '</p><ul class="ftk-rows">' + rows.join('') + '</ul>';
      if (user) { clearTimeout(check._t); check._t = setTimeout(function () { track('tank_fit_check', { species: k, result: worst }); }, 1200); }
    }
    [gal, vu, temp, tu, ph].forEach(function (e) { e.addEventListener('input', function () { check(true); }); });
    check();
    var say = $('.ftk-say');
    function paint() {
      var t = load(), a = analyze(t);
      [].forEach.call(box.querySelectorAll('[data-add]'), function (b) {
        var id = b.getAttribute('data-add'), n = t.fish[id];
        b.textContent = n ? (id === k ? 'In your tank (' : 'Added (') + n + ')' : b.getAttribute('data-label'); b.classList.toggle('is-in', !!n); b.disabled = !!n;
      });
      if (a.keys.length && t.fish[k]) say.innerHTML = 'Your tank: <strong>' + a.label + '</strong>, ' + Math.round(a.pct) + '% stocked. <a href="' + PAGE + '">See the details</a>';
      else say.textContent = '';
    }
    box.addEventListener('click', function (e) {
      var b = e.target.closest('[data-add]'); 
      if (b) {
        var id = b.getAttribute('data-add'), t = load(), g = val(gal);
        if (!keys(t).length && g > 0) { t.gal = vu.value === 'L' ? g / L : g; save(t); }
        addFish(id, F[id].group, id === k ? 'species_main' : 'species_mate'); paint(); return;
      }
      var a = e.target.closest('a[data-mate]'); if (a) track('tank_mate_click', { from: k, to: a.getAttribute('data-mate') });
    });
    paint(); global.addEventListener('pageshow', paint);
  }

  var api = { F: F, load: load, save: save, clean: clean, keys: keys, analyze: analyze, suggest: suggest, pair: pair, water: water, toQuery: toQuery, fromQuery: fromQuery, track: track, esc: esc, thumb: thumb, dock: dock, c: c, L: L };
  global.FCTank = api;
  if (typeof document !== 'undefined') {
    var go = function () { [].forEach.call(document.querySelectorAll('.ftk-species[data-species]'), initSpecies); renderBar(); };
    document.readyState === 'loading' ? document.addEventListener('DOMContentLoaded', go) : go();
    global.addEventListener('pageshow', renderBar);
  }
})(typeof window !== 'undefined' ? window : globalThis);
