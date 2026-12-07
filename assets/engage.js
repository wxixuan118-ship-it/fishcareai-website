/* Reading-path and on-page tool behaviour for blocks written by
   scripts/add_engagement_blocks.py:
   - #fc-nextbar: "Up next" strip under the sticky header after 55% scroll
     (target from this script tag's data-next / data-next-title)
   - .fc-compat / .fc-symptom / .fc-stock: mini forms that open the full tool
     with the reader's answers prefilled
   - .fc-video: click-to-load YouTube (youtube-nocookie) embed
   - .fc-back: return-visitor card from the cycle tracker / aquarium log data
     already saved in this browser */
(function () {
  'use strict';
  var me = document.currentScript;
  function track(name, params) {
    try { if (typeof window.gtag === 'function') window.gtag('event', name, params || {}); } catch (e) {}
  }
  function ss(k, v) { try { if (v === undefined) return sessionStorage.getItem(k); sessionStorage.setItem(k, v); } catch (e) { return null; } }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

  /* ---------- Up next strip ---------- */
  function headerBottom() {
    var cands = document.querySelectorAll('#fishcare-global-navigation, header, nav');
    var best = 0;
    for (var i = 0; i < cands.length; i++) {
      var cs = getComputedStyle(cands[i]);
      if (cs.position !== 'sticky' && cs.position !== 'fixed') continue;
      var r = cands[i].getBoundingClientRect();
      if (r.top <= 1 && r.bottom > best && r.bottom < 200) best = r.bottom;
    }
    return best;
  }
  function nextBar() {
    var href = me && me.getAttribute('data-next');
    var title = me && me.getAttribute('data-next-title');
    if (!href || !title || ss('fc-next-off') === '1') return;
    var bar = document.createElement('div');
    bar.id = 'fc-nextbar';
    bar.setAttribute('role', 'complementary');
    bar.setAttribute('aria-label', 'Up next');
    bar.innerHTML = '<span>Up next:</span><a href="' + esc(href) + '">' + esc(title) + ' →</a><button type="button" aria-label="Hide">×</button>';
    document.body.appendChild(bar);
    var shown = false, ticking = false;
    function check() {
      ticking = false;
      var doc = document.documentElement;
      var max = doc.scrollHeight - window.innerHeight;
      var p = max > 0 ? window.scrollY / max : 0;
      var on = p > 0.55 && p < 0.97;
      if (on) bar.style.top = headerBottom() + 'px';
      bar.classList.toggle('on', on);
      if (on && !shown) { shown = true; track('engage_next_view', { next: href }); }
    }
    window.addEventListener('scroll', function () { if (!ticking) { ticking = true; requestAnimationFrame(check); } }, { passive: true });
    bar.querySelector('a').addEventListener('click', function () { track('engage_next_click', { next: href }); });
    bar.querySelector('button').addEventListener('click', function () { ss('fc-next-off', '1'); bar.remove(); track('engage_next_dismiss', {}); });
  }

  /* ---------- Mini tool forms ---------- */
  function minis() {
    document.querySelectorAll('.fc-compat form').forEach(function (f) {
      f.addEventListener('submit', function (ev) {
        ev.preventDefault();
        var base = f.getAttribute('data-fish').split(',').filter(Boolean);
        var add = f.querySelector('select').value;
        if (add && base.indexOf(add) < 0) base.push(add);
        track('engage_tool_open', { tool: 'compatibility', fish: base.join(',') });
        location.href = '/tools/fish-compatibility-checker/?fish=' + base.join(',') + '#compat-results';
      });
    });
    document.querySelectorAll('.fc-symptom form').forEach(function (f) {
      f.addEventListener('submit', function (ev) {
        ev.preventDefault();
        var s = [];
        f.querySelectorAll('input[name=s]:checked').forEach(function (b) { s.push(b.value); });
        var type = f.querySelector('select[name=type]');
        var q = '?s=' + s.join(',') + (type && type.value === 'cold' ? '&type=cold' : '');
        track('engage_tool_open', { tool: 'symptom', signs: s.join(',') });
        location.href = '/tools/fish-symptom-checker/' + q + '#sc-tool';
      });
    });
    document.querySelectorAll('.fc-stock form').forEach(function (f) {
      f.addEventListener('submit', function (ev) {
        ev.preventDefault();
        var g = Math.round(Number(f.querySelector('input').value));
        track('engage_tool_open', { tool: 'stocking', gal: g || 0 });
        location.href = '/tools/fish-tank-stocking-calculator/' + (g > 0 && g < 5000 ? '?gal=' + g : '');
      });
    });
  }

  /* ---------- Click-to-load video ---------- */
  function videos() {
    document.querySelectorAll('.fc-video[data-yt] button').forEach(function (b) {
      b.addEventListener('click', function () {
        var fig = b.closest('.fc-video');
        var id = fig.getAttribute('data-yt');
        if (!/^[\w-]{11}$/.test(id)) return;
        var ifr = document.createElement('iframe');
        ifr.src = 'https://www.youtube-nocookie.com/embed/' + id + '?autoplay=1&rel=0';
        ifr.title = b.getAttribute('aria-label') || 'Video';
        ifr.allow = 'accelerometer; autoplay; encrypted-media; gyroscope; picture-in-picture';
        ifr.allowFullscreen = true;
        b.parentNode.replaceChild(ifr, b);
        track('engage_video_play', { video: id });
      });
    });
  }

  /* ---------- Return-visitor card ---------- */
  function daysSince(key) {
    var p = String(key || '').split('-');
    if (p.length !== 3) return null;
    var then = new Date(+p[0], +p[1] - 1, +p[2]);
    var now = new Date(); now.setHours(0, 0, 0, 0);
    var d = Math.round((now - then) / 864e5);
    return isFinite(d) && d >= 0 ? d : null;
  }
  function welcomeBack() {
    if (ss('fc-back-off') === '1') return;
    var path = location.pathname;
    var msg = null, href = null, cta = null, kind = null;
    try {
      var cy = JSON.parse(localStorage.getItem('fc-cycle-tracker-v1') || 'null');
      var day = cy && daysSince(cy.start);
      if (day !== null && day >= 1 && day <= 60 && path.indexOf('/tools/aquarium-cycle-tracker') !== 0) {
        msg = 'Your tank is on day ' + (day + 1) + ' of cycling. Check today’s ammonia and nitrite.';
        href = '/tools/aquarium-cycle-tracker/'; cta = 'Open my cycle tracker'; kind = 'cycle';
      }
    } catch (e) {}
    if (!msg) {
      try {
        var lg = JSON.parse(localStorage.getItem('fc-aquarium-log-v1') || 'null');
        if (lg && lg.entries && lg.entries.length && path.indexOf('/tools/aquarium-log') !== 0) {
          var last = lg.entries.map(function (e) { return e.d; }).sort().pop();
          var ago = daysSince(last);
          if (ago !== null && ago >= 3 && ago <= 45) {
            var name = lg.tank && lg.tank.name ? '“' + lg.tank.name + '”' : 'your tank';
            msg = 'Your last water test for ' + name + ' was ' + ago + ' days ago.';
            href = '/tools/aquarium-log/'; cta = 'Log today’s test'; kind = 'log';
          }
        }
      } catch (e) {}
    }
    if (!msg) return;
    var host = document.querySelector('article') || document.querySelector('main');
    var h1 = host && host.querySelector('h1');
    var card = document.createElement('div');
    card.className = 'fc-back';
    card.innerHTML = '<p>' + esc(msg) + '</p><span><a class="fc-btn" href="' + href + '">' + esc(cta) + '</a> <button type="button" class="fc-x" aria-label="Hide">×</button></span>';
    if (h1 && h1.parentNode) h1.parentNode.insertBefore(card, h1.nextSibling);
    else if (host) host.insertBefore(card, host.firstChild);
    else {
      // pages without <article>/<main> (the homepage): place it after the hero section
      var top = document.querySelector('h1');
      var sec = top && (top.closest('section') || top.parentNode);
      if (!sec || !sec.parentNode) return;
      card.style.maxWidth = '1100px';
      card.style.margin = '20px auto';
      card.style.width = 'calc(100% - 32px)';
      sec.parentNode.insertBefore(card, sec.nextSibling);
    }
    track('engage_back_view', { kind: kind });
    card.querySelector('a').addEventListener('click', function () { track('engage_back_click', { kind: kind }); });
    card.querySelector('button').addEventListener('click', function () { ss('fc-back-off', '1'); card.remove(); });
  }

  /* ---------- TOC: close long lists on small screens ---------- */
  function toc() {
    if (window.innerWidth > 700) return;
    document.querySelectorAll('details.fc-toc').forEach(function (d) {
      if (d.querySelectorAll('li').length > 6) d.removeAttribute('open');
    });
  }

  function init() { toc(); minis(); videos(); nextBar(); welcomeBack(); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
