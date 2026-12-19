/*
 * Tracks the Amazon category links rendered by data-pipeline/shop_links/build.py.
 * Event and parameter names match buying-box.js, so GA4 reports both together.
 * Category links use product_id "category:<key>".
 */
(function () {
  'use strict';

  function track(name, box, params) {
    try {
      if (typeof window.gtag !== 'function') return;
      params.placement = box.getAttribute('data-shop-links');
      params.link_type = 'affiliate';
      params.page_path = location.pathname;
      window.gtag('event', name, params);
    } catch (e) {}
  }

  function setup(box) {
    // Pages with a partner box include this script twice; count each box once.
    if (box.getAttribute('data-tracked')) return;
    box.setAttribute('data-tracked', '1');
    var links = Array.prototype.slice.call(box.querySelectorAll('a[data-category]'));
    function id(link) { return 'category:' + link.getAttribute('data-category'); }

    links.forEach(function (link, i) {
      link.addEventListener('click', function () {
        track('buying_box_click', box, { product_id: id(link), position: i + 1, transport_type: 'beacon' });
      });
    });

    if (!('IntersectionObserver' in window)) return;
    var observer = new IntersectionObserver(function (entries) {
      if (!entries.some(function (entry) { return entry.isIntersecting; })) return;
      observer.disconnect();
      track('buying_box_view', box, { product_ids: links.map(id).join(',') });
    }, { threshold: 0.5 });
    observer.observe(box);
  }

  Array.prototype.forEach.call(document.querySelectorAll('[data-shop-links]'), setup);
})();
