/* Tank Builder page */
(function () {
  'use strict';
  var T = window.FCTank, F = T.F, esc = T.esc, PRE = window.FC_TANK_PRESETS;
  function $(id) { return document.getElementById(id); }
  var shared = T.fromQuery(location.search), tank = shared || T.load(), unit = 'gal', scene = null, lastPicks = [], sel = -1;
  if (shared) T.track('tank_open_shared');
  try { scene = window.FishCareTank.mount($('tb-scene'), { label: 'Your tank, drawn to scale' }); } catch (e) {}

  function num(x, d) { return Number(x).toLocaleString('en-US', { maximumFractionDigits: d || 0 }); }
  function vol(g) { return unit === 'L' ? num(g * T.L) + ' L' : num(g, g < 10 ? 1 : 0) + ' gal'; }
  function commit() { if (!shared) T.save(tank); render(); }
  function href(k) { return F[k].url || '/compatibility/' + F[k].hub + '/'; }

  var undoT;
  function toast(msg, prev) {
    $('tb-undo-t').textContent = msg; $('tb-undo').hidden = false; $('tb-undo-b').hidden = !prev;
    $('tb-undo-b').onclick = function () { tank = prev; $('tb-undo').hidden = true; commit(); };
    clearTimeout(undoT); undoT = setTimeout(function () { $('tb-undo').hidden = true; }, 6000);
  }
  function copy() { return JSON.parse(JSON.stringify(tank)); }
  function add(k, n, src) {
    var isNew = !tank.fish[k], was = T.keys(tank).length;
    tank.fish[k] = (tank.fish[k] || 0) + n; if (tank.fish[k] > 200) tank.fish[k] = 200;
    T.track('tank_add_species', { species: k, count: n, source: src });
    if (isNew && was === 2) T.track('tank_third_species', { source: src });
    commit();
  }
  function remove(k) { var p = copy(); delete tank.fish[k]; commit(); toast(F[k].n + ' removed', p); }

  function range(list, key, lo, hi, w) {
    function bar(a, b, c) { return '<div class="' + c + '"><i style="left:' + (a - lo) / (hi - lo) * 100 + '%;width:' + Math.max(1.5, (b - a) / (hi - lo) * 100) + '%"></i></div>'; }
    return '<div class="ftk-rows2" aria-hidden="true">' + list.map(function (k) { return bar(F[k][key][0], F[k][key][1], ''); }).join('') + (w ? bar(w[0], w[1], 'sum') : '') + '</div>';
  }

  function render() {
    var a = T.analyze(tank), ks = a.keys, w = a.water;
    $('tb-shared').hidden = !shared;
    if (document.activeElement !== $('tb-gal')) $('tb-gal').value = unit === 'L' ? Math.round(tank.gal * T.L) : tank.gal;
    $('tb-filter').value = tank.filter; $('tb-plants').value = tank.plants;

    if (scene) {
      var len = window.FishCareTank.lengthForGallons(tank.gal);
      scene.setTank({ lengthIn: len, plants: tank.plants, cloud: Math.max(0, Math.min(1, (a.pct - 105) / 60)) });
      var info = scene.setFish(ks.map(function (k) { return { key: k, name: F[k].n, count: tank.fish[k], adultIn: F[k].adult, school: F[k].group > 1 }; }));
      $('tb-cap').textContent = 'Fish are drawn at adult size in a tank about ' + num(len) + ' in (' + num(len * 2.54) + ' cm) long.' + (info && info.shown < info.total ? ' Showing ' + info.shown + ' of ' + info.total + '.' : '');
    }

    $('tb-clear').hidden = !ks.length; $('tb-empty').hidden = !!ks.length;
    $('tb-list').innerHTML = ks.map(function (k) {
      var f = F[k], n = esc(f.n);
      return '<li>' + T.thumb(k, 'th') + '<div><a class="nm" href="' + href(k) + '" data-go="' + k + '">' + n + '</a><small>' + f.adult + ' in adult · ' + (f.group > 1 ? 'groups of ' + f.group + '+' : (k === 'betta' ? 'one per tank' : 'no group needed')) + '</small></div>' +
        '<div class="ftk-step"><button type="button" data-dec="' + k + '" aria-label="One fewer ' + n + '">−</button><output aria-label="' + n + ' count">' + tank.fish[k] + '</output><button type="button" data-inc="' + k + '" aria-label="One more ' + n + '">+</button></div>' +
        '<button type="button" class="ftk-x" data-rm="' + k + '" aria-label="Remove ' + n + '">×</button></li>';
    }).join('');

    var nb = a.issues.filter(function (i) { return i.lv === 'bad'; }).length, nw = a.issues.length - nb;
    var sub = a.lv === 'empty' ? 'Add a fish to see how it does.' : a.lv === 'good' ? 'Everything here gets along and fits.' : [nb ? nb + ' to fix' : '', nw ? nw + ' to watch' : ''].filter(Boolean).join(', ');
    $('tb-light').innerHTML = '<span class="ftk-mark" data-lv="' + a.lv + '"></span><div><h2>' + a.label + '</h2><p>' + sub + '</p></div>';
    $('tb-mob-t').innerHTML = '<strong>' + a.label + '</strong><small>' + Math.round(a.pct) + '% stocked' + (sub && a.issues.length ? ' · ' + sub : '') + '</small>';

    var h = '<div class="ftk-meter"><div class="lab"><span>Stocking</span><strong>' + (ks.length ? Math.round(a.pct) + '% · ' + a.band.label : '0%') + '</strong></div><div class="ftk-track"><i style="left:' + Math.min(100, a.pct / 1.5) + '%"></i></div></div>';
    if (w) {
      h += '<div class="ftk-ranges"><div class="ftk-range"><div class="lab"><span>Shared temperature</span><strong>' + (w.tOk ? w.tLo + '–' + w.tHi + '°F (' + T.c(w.tLo) + '–' + T.c(w.tHi) + '°C)' : 'None') + '</strong></div>' + range(ks, 't', 60, 90, w.tOk && [w.tLo, w.tHi]) + '</div>' +
        '<div class="ftk-range"><div class="lab"><span>Shared pH</span><strong>' + (w.pOk ? w.pLo.toFixed(1) + '–' + w.pHi.toFixed(1) : 'None') + '</strong></div>' + range(ks, 'ph', 4, 9, w.pOk && [w.pLo, w.pHi]) + '</div></div>';
      var c = a.change, f = a.flow;
      h += '<dl class="ftk-facts"><div><dt>Water change</dt><dd>' + (Math.round(c.lo) === Math.round(c.hi) || unit === 'gal' && c.hi - c.lo < .8 ? 'About ' + vol(Math.max(c.hi, .5)) : vol(c.lo).replace(/ \w+$/, '') + '–' + vol(c.hi)) + '<small>' + c.pct + ', ' + c.every + '</small></dd></div>' +
        '<div><dt>Filter flow</dt><dd>' + (unit === 'L' ? num(f.lo * T.L) + (f.hi > f.lo ? '–' + num(f.hi * T.L) : '') + ' L/h' : num(f.lo) + (f.hi > f.lo ? '–' + num(f.hi) : '') + ' GPH') + '<small>rated flow to look for</small></dd></div></dl>';
    }
    $('tb-panel').innerHTML = h;
    $('tb-acts').hidden = !ks.length;

    $('tb-issues-sec').hidden = !a.issues.length;
    $('tb-issues').innerHTML = a.issues.map(function (x, i) {
      return '<li><span class="ftk-mark" data-lv="' + x.lv + '"></span><div><strong>' + esc(x.title) + '</strong><p>' + esc(x.text) + (x.url ? ' <a href="' + x.url + '">Read the pair guide</a>' : '') + '</p>' +
        (x.fixes.length ? '<div class="ftk-fix">' + x.fixes.map(function (f, j) { return '<button type="button" class="ftk-btn sm" data-fix="' + i + '.' + j + '">' + esc(f.label) + '</button>'; }).join('') + '</div>' : '') + '</div></li>';
    }).join('');
    render.issues = a.issues;

    var sug = T.suggest(tank, 6); $('tb-sug-sec').hidden = !ks.length;
    $('tb-sug').innerHTML = sug.length ? sug.map(function (s) {
      var f = F[s.k];
      return '<article class="ftk-card">' + T.thumb(s.k, 'ph') + '<div class="bd"><a class="nm" href="' + href(s.k) + '" data-go="' + s.k + '">' + esc(f.n) + '</a><span class="sc"><span class="ftk-mark" data-lv="good"></span>' + s.score + '/100 match</span><span class="kv">' + f.t[0] + '–' + f.t[1] + '°F · pH ' + f.ph[0].toFixed(1) + '–' + f.ph[1].toFixed(1) + '<br>Brings stocking to ' + Math.round(s.pct) + '%</span><span class="sp"></span><button type="button" class="ftk-btn sm" data-sug="' + s.k + '">Add ' + s.n + '</button></div></article>';
    }).join('') : '';
    $('tb-sug-none').hidden = !!sug.length;
    $('tb-sug-none').textContent = a.lv === 'bad' ? 'Fix the problems above first, then we can suggest more fish.' : 'Nothing else we rate fits this tank safely. Leaving it as it is would be a good choice.';
  }

  /* picker */
  var q = $('tb-q'), box = $('tb-opts');
  function words(k) { return (F[k].n + ' ' + F[k].grp + ' ' + F[k].hub).toLowerCase(); }
  function light(k) {
    var t = copy(), was = T.analyze(tank); if (!was.keys.length) return tank.gal < F[k].min ? ['bad', 'Needs ' + F[k].min + ' gal'] : ['', F[k].adult + ' in'];
    t.fish[k] = F[k].group; var a = T.analyze(t), mine = a.issues.filter(function (x) { return !was.issues.some(function (y) { return y.title === x.title; }); });
    return mine.some(function (x) { return x.lv === 'bad'; }) ? ['bad', 'Avoid'] : mine.length ? ['warn', 'With care'] : ['good', 'Good match'];
  }
  function openList() {
    var s = q.value.trim().toLowerCase();
    lastPicks = Object.keys(F).filter(function (k) { return !tank.fish[k] && (!s || words(k).indexOf(s) > -1); }); sel = lastPicks.length && s ? 0 : -1;
    box.innerHTML = lastPicks.length ? lastPicks.map(function (k, i) { var l = light(k); return '<button type="button" role="option" id="tb-o' + i + '" tabindex="-1" aria-selected="' + (i === sel) + '" data-pick="' + k + '">' + T.thumb(k, 'th') + '<span>' + esc(F[k].n) + '</span><small data-lv="' + l[0] + '">' + l[1] + '</small></button>'; }).join('') : '<p>No match in this list of ' + Object.keys(F).length + ' species.</p>';
    box.hidden = false; q.setAttribute('aria-expanded', 'true'); mark();
  }
  function mark() { [].forEach.call(box.children, function (b, i) { if (b.setAttribute) b.setAttribute('aria-selected', i === sel); if (i === sel) b.scrollIntoView({ block: 'nearest' }); }); if (sel > -1) q.setAttribute('aria-activedescendant', 'tb-o' + sel); else q.removeAttribute('aria-activedescendant'); }
  function closeList() { box.hidden = true; q.setAttribute('aria-expanded', 'false'); q.removeAttribute('aria-activedescendant'); }
  function pick(k) { q.value = ''; closeList(); add(k, F[k].group, 'builder_search'); }
  q.addEventListener('focus', openList); q.addEventListener('click', openList); q.addEventListener('input', openList);
  q.addEventListener('keydown', function (e) {
    if (e.key === 'ArrowDown' || e.key === 'ArrowUp') { e.preventDefault(); if (box.hidden) openList(); if (lastPicks.length) sel = (sel + (e.key === 'ArrowDown' ? 1 : -1) + lastPicks.length) % lastPicks.length; mark(); }
    else if (e.key === 'Enter') { e.preventDefault(); if (!box.hidden && lastPicks[sel]) pick(lastPicks[sel]); } else if (e.key === 'Escape') closeList();
  });
  q.addEventListener('blur', function () { setTimeout(function () { if (!box.contains(document.activeElement)) closeList(); }, 120); });
  box.addEventListener('mousedown', function (e) { e.preventDefault(); });

  document.addEventListener('click', function (e) {
    var b = e.target.closest('button,a'); if (!b) return; var d = b.dataset, p, k;
    if (d.inc) { k = d.inc; tank.fish[k] = Math.min(200, tank.fish[k] + 1); commit(); refocus('inc', k); }
    else if (d.dec) { k = d.dec; if (tank.fish[k] > 1) { tank.fish[k]--; commit(); refocus('dec', k); } else remove(k); }
    else if (d.rm) remove(d.rm);
    else if (d.sug) add(d.sug, F[d.sug].group, 'builder_suggestion');
    else if (d.pick) pick(d.pick);
    else if (d.pre) { p = copy(); var r = PRE[d.pre]; tank = T.clean(r); shared = null; commit(); T.track('tank_preset', { preset: r.id }); toast(r.name + ' loaded', T.keys(p).length ? p : null); $('tb-main').scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth' }); }
    else if (d.fix) { var ij = d.fix.split('.'), f = render.issues[ij[0]].fixes[ij[1]]; p = copy();
      if (f.op === 'remove') delete tank.fish[f.k]; else if (f.op === 'count') tank.fish[f.k] = f.n; else if (f.op === 'gal') tank.gal = f.n; else if (f.op === 'filter') tank.filter = f.n;
      T.track('tank_fix', { op: f.op }); commit(); toast('Done: ' + f.label, p); }
    else if (d.go) T.track('tank_species_click', { species: d.go });
  });
  function refocus(a, k) { var x = document.querySelector('[data-' + a + '="' + k + '"]'); if (x) x.focus(); }

  $('tb-clear').onclick = function () { var p = copy(); tank.fish = {}; commit(); toast('Tank emptied', p); };
  $('tb-gal').addEventListener('input', function () { var v = Number(this.value), g = unit === 'L' ? v / T.L : v; var ok = g >= 1 && g <= 2000; this.setAttribute('aria-invalid', !ok); if (ok) { tank.gal = Math.round(g * 10) / 10; commit(); } });
  $('tb-gal').addEventListener('blur', function () { this.removeAttribute('aria-invalid'); render(); });
  $('tb-unit').onchange = function () { unit = this.value; render(); };
  $('tb-filter').onchange = function () { tank.filter = this.value; commit(); };
  $('tb-plants').onchange = function () { tank.plants = this.value; commit(); };
  $('tb-keep').onclick = function () { shared = null; commit(); history.replaceState(null, '', location.pathname); toast('Saved as your tank'); };
  $('tb-mine').onclick = function () { shared = null; tank = T.load(); history.replaceState(null, '', location.pathname); render(); };
  $('tb-share').onclick = function () {
    var u = location.origin + location.pathname + T.toQuery(tank); T.track('tank_share');
    function manual() { window.prompt('Copy this link', u); }
    if (navigator.clipboard) navigator.clipboard.writeText(u).then(function () { toast('Link copied'); }, manual); else manual();
  };
  $('tb-mob-b').onclick = function () { $('tb-side').scrollIntoView({ behavior: 'smooth', block: 'start' }); };
  window.addEventListener('pageshow', function (e) { if (e.persisted && !shared) { tank = T.load(); render(); } });
  T.dock(document.querySelector('.ftk-mob'));
  render();
})();
