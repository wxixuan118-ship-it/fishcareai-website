/* One-question-at-a-time quiz engine for /tools/*-quiz pages
   (built by scripts/build_quiz_pages.py). Config: <script type="application/json" id="quiz-data">.
   kinds: "recommend" (score species), "checklist" (readiness), "trivia" (right/wrong + explanations). */
(function () {
  'use strict';
  var root = document.getElementById('quiz');
  var cfgEl = document.getElementById('quiz-data');
  if (!root || !cfgEl) return;
  var cfg = JSON.parse(cfgEl.textContent);
  var qs = cfg.questions, answers = [], i = 0, started = false;
  function track(n, p) { try { if (typeof window.gtag === 'function') window.gtag('event', n, Object.assign({ quiz: cfg.id }, p || {})); } catch (e) {} }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); }

  function renderQ() {
    var q = qs[i];
    var pct = Math.round(i / qs.length * 100);
    var opts = q.options.map(function (o, k) {
      var chk = answers[i] === k ? ' checked' : '';
      return '<label class="qz-opt"><input type="radio" name="qz" value="' + k + '"' + chk + '><span>' + esc(o.label || o) + '</span></label>';
    }).join('');
    root.innerHTML =
      '<div class="qz-progress" aria-hidden="true"><span style="width:' + pct + '%"></span></div>' +
      '<p class="qz-step">Question ' + (i + 1) + ' of ' + qs.length + '</p>' +
      '<fieldset class="qz-q"><legend>' + esc(q.q) + '</legend>' + opts + '</fieldset>' +
      '<div class="qz-fb" aria-live="polite"></div>' +
      '<div class="qz-nav">' + (i > 0 ? '<a href="#quiz" class="qz-back">← Back</a>' : '<span></span>') +
      '<button type="button" class="qz-next" disabled>' + (i === qs.length - 1 ? 'See my result' : 'Next') + ' →</button></div>';
    var next = root.querySelector('.qz-next');
    var fb = root.querySelector('.qz-fb');
    var locked = false;
    root.querySelectorAll('input[name=qz]').forEach(function (r) {
      r.addEventListener('change', function () {
        if (locked) return;
        answers[i] = +r.value;
        next.disabled = false;
        if (!started) { started = true; track('quiz_start'); }
        if (cfg.kind === 'trivia') {
          locked = true;
          var right = q.options[answers[i]].correct;
          root.querySelectorAll('.qz-opt').forEach(function (l, k) {
            l.classList.toggle('ok', !!q.options[k].correct);
            l.classList.toggle('bad', k === answers[i] && !right);
            l.querySelector('input').disabled = true;
          });
          fb.innerHTML = '<p class="' + (right ? 'ok' : 'bad') + '"><strong>' + (right ? 'Correct.' : 'Not quite.') + '</strong> ' + esc(q.why) +
            (q.link ? ' <a href="' + q.link[0] + '">' + esc(q.link[1]) + ' →</a>' : '') + '</p>';
        }
      });
    });
    next.addEventListener('click', function () {
      if (answers[i] === undefined) return;
      if (i < qs.length - 1) { i++; renderQ(); focusTop(); } else { finish(); }
    });
    var back = root.querySelector('.qz-back');
    if (back) back.addEventListener('click', function (e) { e.preventDefault(); i--; renderQ(); focusTop(); });
  }
  function focusTop() {
    var lg = root.querySelector('legend, h2');
    if (lg) { lg.setAttribute('tabindex', '-1'); lg.focus({ preventScroll: true }); }
    var r = root.getBoundingClientRect();
    if (r.top < 60 || r.top > window.innerHeight * 0.6) root.scrollIntoView({ block: 'start' });
  }
  function restart() { answers = []; i = 0; renderQ(); focusTop(); }

  function linkList(links) {
    return '<ul class="qz-links">' + links.map(function (l) { return '<li><a href="' + l[0] + '">' + esc(l[1]) + '</a></li>'; }).join('') + '</ul>';
  }

  function finishRecommend() {
    var a = function (key) { var idx = qs.findIndex(function (q) { return q.key === key; }); return qs[idx].options[answers[idx]].value; };
    var gal = a('gal'), heat = a('heat'), water = a('water'), style = a('style'), cleaner = a('cleaner');
    if (gal < 5) {
      return '<h2>Start with a bigger tank</h2><p>None of the beginner fish on our list should live in less than 5 gallons. A 5–10 gallon heated, filtered tank is the smallest setup we recommend, and 10–20 gallons is easier to keep stable.</p>' +
        linkList([['/guides/how-to-choose-an-aquarium/', 'How to choose an aquarium'], ['/guides/how-to-take-care-of-a-fish-in-a-bowl/', 'Why bowls are hard on fish'], ['/tools/aquarium-planner/', 'Plan a beginner tank']]);
    }
    var scored = cfg.species.filter(function (s) {
      if (s.min > gal) return false;
      if (heat === 'none' && !s.cool) return false;
      if (water === 'soft' && s.hard) return false;
      return true;
    }).map(function (s) {
      var sc = 0;
      if (s.tags.indexOf(style) >= 0) sc += 3;
      if (cleaner === 'yes' && s.tags.indexOf('cleaner') >= 0) sc += 2;
      if (water === 'hard' && s.hard) sc += 1;
      if (water === 'soft' && s.tags.indexOf('soft') >= 0) sc += 1;
      sc += s.ease;
      return { s: s, sc: sc };
    }).sort(function (x, y) { return y.sc - x.sc; });
    var top = scored.slice(0, 3).map(function (x) { return x.s; });
    if (!top.length) {
      return '<h2>No safe match yet</h2><p>With no heater and soft water, the beginner fish on our list are a poor fit. Adding a heater opens up almost every option.</p>' +
        linkList([['/tools/aquarium-heater-calculator/', 'Aquarium heater calculator'], ['/guides/best-freshwater-fish-for-beginners/', 'Best freshwater fish for beginners']]);
    }
    var cards = top.map(function (s, k) {
      return '<div class="qz-card"><h3>' + (k + 1) + '. ' + esc(s.name) + '</h3><p>' + esc(s.why) + '</p>' +
        '<p class="qz-facts">Tank: ' + esc(s.tank) + ' · Temp: ' + esc(s.temp) + ' · ' + esc(s.group) + '</p>' +
        '<a href="' + s.url + '">' + esc(s.name) + ' care guide →</a></div>';
    }).join('');
    var mix = top.filter(function (s) { return s.id !== 'betta-fish'; }).map(function (s) { return s.id; });
    var extra = [];
    if (mix.length >= 2) extra.push(['/tools/fish-compatibility-checker/?fish=' + mix.join(','), 'Check these fish together in the compatibility checker']);
    extra.push(['/tools/fish-tank-stocking-calculator/?gal=' + gal, 'See how many fish fit in ' + gal + ' gallons']);
    extra.push(['/guides/how-to-cycle-a-fish-tank/', 'Cycle the tank before you buy fish']);
    var note = heat === 'none' ? '<p class="qz-note">Unheated picks assume the room stays between about 65 and 77°F all year.</p>' : '';
    var bettaNote = top.some(function (s) { return s.id === 'betta-fish'; }) ? '<p class="qz-note">Keep only one male betta per tank, and avoid fin-nipping tank mates.</p>' : '';
    return '<h2>Your best matches</h2>' + cards + note + bettaNote + '<h3>Next steps</h3>' + linkList(extra);
  }

  function finishChecklist() {
    var fails = [], unsure = [];
    qs.forEach(function (q, k) {
      var v = q.options[answers[k]].value;
      if (v === 'no') fails.push(q); else if (v === 'unsure') unsure.push(q);
    });
    var critical = fails.filter(function (q) { return q.critical; });
    var title, lead;
    if (critical.length) { title = 'Not ready for fish yet'; lead = 'Fix these first. Adding fish now risks ammonia or chlorine poisoning, the most common cause of new-tank deaths.'; }
    else if (fails.length || unsure.length) { title = 'Almost ready'; lead = 'The essentials look fine. Sort out the items below before you add your first fish.'; }
    else { title = 'Your tank looks ready'; lead = 'Add a few fish at a time, test the water again after a few days, and feed lightly for the first two weeks.'; }
    var items = critical.concat(fails.filter(function (q) { return !q.critical; })).concat(unsure).map(function (q) {
      return '<li><strong>' + esc(q.short) + ':</strong> ' + esc(q.fix) + ' <a href="' + q.link[0] + '">' + esc(q.link[1]) + ' →</a></li>';
    }).join('');
    track('quiz_result', { result: critical.length ? 'not_ready' : fails.length || unsure.length ? 'almost' : 'ready' });
    return '<h2>' + title + '</h2><p>' + lead + '</p>' + (items ? '<ul class="qz-fix">' + items + '</ul>' : '') +
      '<h3>Useful next</h3>' + linkList(cfg.next);
  }

  function finishTrivia() {
    var right = 0;
    qs.forEach(function (q, k) { if (q.options[answers[k]].correct) right++; });
    var band = cfg.bands.filter(function (b) { return right >= b.min; })[0];
    var seen = {};
    var missed = qs.filter(function (q, k) {
      if (q.options[answers[k]].correct || !q.link || seen[q.link[0]]) return false;
      seen[q.link[0]] = 1; return true;
    });
    track('quiz_result', { score: right });
    return '<h2>You scored ' + right + ' out of ' + qs.length + '</h2><p>' + esc(band.text) + '</p>' +
      (missed.length ? '<h3>Read up on what you missed</h3>' + linkList(missed.map(function (q) { return q.link; })) : '') +
      '<h3>Try another quiz</h3>' + linkList(cfg.next);
  }

  function finish() {
    var html = cfg.kind === 'recommend' ? finishRecommend() : cfg.kind === 'checklist' ? finishChecklist() : finishTrivia();
    if (cfg.kind === 'recommend') track('quiz_result', {});
    root.innerHTML = '<div class="qz-result">' + html + '<p><button type="button" class="qz-again">Start again</button></p></div>';
    root.querySelector('.qz-again').addEventListener('click', restart);
    focusTop();
  }

  renderQ();
})();
