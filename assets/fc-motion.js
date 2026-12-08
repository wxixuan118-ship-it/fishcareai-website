/* FishCare motion clips: play muted loops only while on screen; respect reduced motion. */
(function () {
  var vids = document.querySelectorAll('video.fc-motion-video');
  if (!vids.length) return;
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  function track(name, v) {
    if (typeof window.gtag === 'function') {
      window.gtag('event', name, { motion_id: v.getAttribute('data-motion-id') || '', page_path: location.pathname });
    }
  }

  Array.prototype.forEach.call(vids, function (v) {
    var btn = v.parentNode.querySelector('.fc-motion-toggle');
    var userPaused = reduce, seen = false, half = false;

    function label() {
      if (!btn) return;
      var paused = v.paused;
      btn.textContent = paused ? '▶' : '❚❚';
      btn.setAttribute('aria-label', paused ? 'Play animation' : 'Pause animation');
    }
    function play() {
      var p = v.play();
      if (p && p.catch) p.catch(function () {});
    }

    v.addEventListener('play', function () { if (!seen) { seen = true; track('motion_view', v); } label(); });
    v.addEventListener('pause', label);
    v.addEventListener('timeupdate', function () {
      if (!half && v.duration && v.currentTime >= v.duration / 2) { half = true; track('motion_half', v); }
    });
    if (btn) {
      btn.addEventListener('click', function () {
        if (v.paused) { userPaused = false; play(); } else { userPaused = true; v.pause(); }
      });
    }
    label();

    if (!('IntersectionObserver' in window)) { if (!userPaused) play(); return; }
    new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting && e.intersectionRatio >= 0.5) { if (!userPaused) play(); }
        else if (!v.paused) { v.pause(); }
      });
    }, { threshold: [0, 0.5] }).observe(v);
  });
})();
