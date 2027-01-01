(function () {
  'use strict';

  var CLARITY_PROJECT_ID = 'xqyo3mgsli';

  // ── Single source of truth for all navigation items ───────────────────────
  var NAV_ITEMS = [
    { label: 'Home',          href: '/',                                    section: 'home' },
    { label: 'AI Fish Doctor',href: '/ai-fish-doctor/',                     section: 'ai-fish-doctor' },
    { label: 'Tools', href: '/tools/', section: 'tools' },
    { label: 'Guides',        href: '/guides/',                             section: 'guides' },
    { label: 'Encyclopedia',  href: '/species',                             section: 'species' },
    { label: 'Compatibility', href: '/compatibility/',                      section: 'compatibility' },
    { label: 'Fish Health',   href: '/fish-health',                         section: 'fish-health' },
    { label: 'Fish ID',       href: '/identify/',                           section: 'identify' },
    { label: 'App', href: '/app/', section: 'app', extraClass: 'nl-app-btn' },
    { label: 'About', href: '/about/', section: 'about' },
  ];

  // ── Footer link configuration ──────────────────────────────────────────────
  var FOOTER_EXPLORE = [
    { label: 'All Guides',    href: '/guides/' },
    { label: 'Encyclopedia',  href: '/species' },
    { label: 'Compatibility Guides', href: '/compatibility/' },
    { label: 'Fish Health',   href: '/fish-health' },
    { label: 'Clownfish Health Problems', href: '/aquarium-fish-diseases/clownfish/' },
    { label: 'Fish Identification', href: '/identify/' },
    { label: 'Tank Size Calculators', href: '/calculators/' },
  ];
  var FOOTER_TOOLS = [
    { label: 'AI Fish Doctor (Coral)',  href: '/ai-fish-doctor/' },
    { label: 'Tank Size Calculator',    href: '/tools/aquarium-size-calculator/' },
    { label: 'Stocking Calculator',     href: '/tools/fish-tank-stocking-calculator/' },
    { label: 'Compatibility Checker',   href: '/tools/fish-compatibility-checker/' },
    { label: 'Water Parameter Checker', href: '/tools/water-parameter-checker/' },
    { label: 'Betta Water Parameters',  href: '/tools/betta-fish-water-parameters/' },
    { label: 'Feeding Calculator',      href: '/tools/fish-feeding-calculator/' },
    { label: 'Substrate Calculator',    href: '/tools/aquarium-substrate-calculator/' },
    { label: 'Equipment Calculator',    href: '/tools/aquarium-equipment-calculator/' },
    { label: 'Aquarium Planner',        href: '/tools/aquarium-planner/' },
  ];
  var FOOTER_POND_TOOLS = [
    { label: 'Koi Pond Calculator',      href: '/tools/koi-pond-calculator/' },
    { label: 'Pond Stocking Calculator', href: '/tools/koi-pond-stocking-calculator/' },
    { label: 'Koi Feeding Calculator',   href: '/tools/koi-feeding-calculator/' },
    { label: 'Pond Liner Calculator',    href: '/tools/koi-pond-liner-calculator/' },
    { label: 'Pond Pump Calculator',     href: '/tools/koi-pond-pump-calculator/' },
    { label: 'Pond Salt Calculator',     href: '/tools/koi-pond-salt-calculator/' },
  ];
  var FOOTER_COMPANY = [
    { label: 'About',         href: '/about/' },
    { label: 'Contact',       href: '/contact/' },
    { label: 'Privacy Policy',href: '/privacy/' },
    { label: 'Terms',         href: '/terms/' },
    { label: 'Editorial Policy', href: '/editorial-policy/' },
    { label: 'Affiliate Disclosure', href: '/affiliate-disclosure/' },
    { label: 'Disclaimer',    href: '/disclaimer/' },
    { label: 'Resources',     href: '/resources/' },
    { label: 'Português (BR)', href: '/pt-br/' },
    { label: 'YouTube Channel', href: 'https://www.youtube.com/@FishCareAI', rel: 'me noopener', newTab: true },
  ];

  var COFFEE_URL     = 'https://buymeacoffee.com/vikiyananw6';
  // FormSubmit relays the form to this inbox. The first submission sends an
  // activation email there; nothing is delivered until that link is clicked.
  var FEEDBACK_ENDPOINT = 'https://formsubmit.co/ajax/support@fishcareai.com';

  // ── Our own visits ────────────────────────────────────────────────────────
  // No GA4, Clarity or Umami for our own browsers and tools. Open any page
  // once with ?noads=1 to mark a browser (?noads=0 undoes it). Scripts and
  // Claude's built-in browser are recognised without it.
  var OWN_VISIT_KEY = 'fc_no_ads';
  var noAdsParam = null;
  try { noAdsParam = new URLSearchParams(location.search).get('noads'); } catch (e) {}
  var OWN_VISIT = (function () {
    var own = noAdsParam === '1' || navigator.webdriver === true ||
      /HeadlessChrome|\bClaude\//.test(navigator.userAgent);
    try {
      if (noAdsParam === '1') localStorage.setItem(OWN_VISIT_KEY, '1');
      else if (noAdsParam === '0') localStorage.removeItem(OWN_VISIT_KEY);
      if (localStorage.getItem(OWN_VISIT_KEY) === '1') own = true;
    } catch (e) {}
    return own;
  })();

  // Confirms the choice, so it is clear on a phone that the browser was marked.
  function confirmNoAds() {
    if (noAdsParam !== '1' && noAdsParam !== '0') return;
    var box = document.createElement('div');
    box.setAttribute('role', 'status');
    box.style.cssText = 'position:fixed;left:16px;top:16px;z-index:99999;max-width:calc(100vw - 32px);box-sizing:border-box;' +
      'padding:10px 14px;border-radius:8px;background:#0f2233;color:#eafbff;border:1px solid rgba(255,255,255,.25);' +
      'font:14px/1.4 system-ui,-apple-system,sans-serif';
    box.textContent = noAdsParam === '1' ? 'Analytics is off in this browser.'
      : 'Analytics is back to normal in this browser.';
    document.body.appendChild(box);
    setTimeout(function () { if (box.parentNode) box.parentNode.removeChild(box); }, 6000);
  }
  if (document.body) confirmNoAds();
  else document.addEventListener('DOMContentLoaded', confirmNoAds);

  // ── Analytics ───────────────────────────────────────────────────────
  window.dataLayer = window.dataLayer || [];
  window.gtag = window.gtag || function () { window.dataLayer.push(arguments); };
  // Consent Mode defaults. Analytics is denied everywhere until the visitor
  // accepts. The site shows no ads; the ad signals only tell Google Analytics
  // what it may do, and are denied by default in the EEA, UK and Switzerland.
  var CONSENT_REGIONS = ['AT','BE','BG','HR','CY','CZ','DK','EE','FI','FR','DE','GR',
    'HU','IE','IT','LV','LT','LU','MT','NL','PL','PT','RO','SK','SI','ES','SE',
    'IS','LI','NO','GB','CH'];
  window.gtag('consent', 'default', {
    ad_storage: 'denied', analytics_storage: 'denied',
    ad_user_data: 'denied', ad_personalization: 'denied',
    region: CONSENT_REGIONS, wait_for_update: 500
  });
  window.gtag('consent', 'default', {
    ad_storage: 'granted', analytics_storage: 'denied',
    ad_user_data: 'granted', ad_personalization: 'granted',
    wait_for_update: 500
  });

  // ── Umami (self-hosted, cookieless) ───────────────────────────────────────
  // Sets no cookies and stores nothing on the device, so it runs for every
  // visitor without waiting for consent. data-domains keeps local and preview
  // copies of the site out of the stats.
  var UMAMI_SRC = 'https://stats.anysites.app/insight.js';
  var UMAMI_WEBSITE_ID = '065d8d99-a55c-46ea-b244-0783aba7f1a0';
  var UMAMI_DOMAINS = 'fishcareai.com,www.fishcareai.com';
  var umamiPending = [];

  function sendUmami(name, data) {
    try { window.umami.track(name, data); } catch (e) {}
  }

  function flushUmami() {
    if (!window.umami) return;
    umamiPending.splice(0).forEach(function (ev) { sendUmami(ev[0], ev[1]); });
  }

  function loadUmami() {
    if (OWN_VISIT || document.getElementById('fishcare-umami')) return;
    var s = document.createElement('script');
    s.id = 'fishcare-umami'; s.defer = true; s.src = UMAMI_SRC;
    s.setAttribute('data-website-id', UMAMI_WEBSITE_ID);
    s.setAttribute('data-domains', UMAMI_DOMAINS);
    s.onload = flushUmami;
    document.head.appendChild(s);
  }

  // Every gtag('event', name, params) on the site is also sent to Umami under
  // the same name, so page code keeps calling gtag only. GA itself still
  // waits for consent.
  (function () {
    var baseGtag = window.gtag;
    if (baseGtag.toUmami) return; // already wrapped (script included twice)
    window.gtag = function () {
      if (arguments[0] === 'event' && typeof arguments[1] === 'string') {
        var data = arguments[2] && typeof arguments[2] === 'object' ? arguments[2] : {};
        if (window.umami) sendUmami(arguments[1], data);
        else if (umamiPending.length < 20) umamiPending.push([arguments[1], data]);
      }
      return baseGtag.apply(this, arguments);
    };
    window.gtag.toUmami = true;
  })();

  loadUmami();

  function loadScript(src, id, attrs) {
    if (document.getElementById(id)) return;
    var s = document.createElement('script');
    s.id = id; s.async = true; s.src = src;
    Object.keys(attrs || {}).forEach(function (k) { s.setAttribute(k, attrs[k]); });
    document.head.appendChild(s);
  }

  function enableAnalytics() {
    if (OWN_VISIT) return;
    loadScript('https://www.googletagmanager.com/gtag/js?id=G-1L92P7VP30', 'fishcare-ga');
    window.gtag('js', new Date());
    window.gtag('config', 'G-1L92P7VP30', { anonymize_ip: true });
    enableClarity();
  }

  function enableClarity() {
    if (!CLARITY_PROJECT_ID || document.getElementById('fishcare-clarity')) return;
    window.clarity = window.clarity || function () {
      (window.clarity.q = window.clarity.q || []).push(arguments);
    };
    loadScript('https://www.clarity.ms/tag/' + encodeURIComponent(CLARITY_PROJECT_ID), 'fishcare-clarity');
  }

  // ── Consent management ────────────────────────────────────────────────────
  // The site banner asks visitors in the EEA, UK and Switzerland. "granted"
  // turns analytics on; "denied" keeps it off. "tcf-granted" / "tcf-denied"
  // are choices stored by a former consent tool and are still honoured.
  // Nothing is pre-ticked.
  var CONSENT_KEY = 'fc_consent_v1';

  function readConsent() {
    try { return localStorage.getItem(CONSENT_KEY); } catch (e) { return null; }
  }

  function storeConsent(value) {
    try { localStorage.setItem(CONSENT_KEY, value); } catch (e) {}
  }

  function hideConsent() {
    var el = document.getElementById('fc-consent');
    if (el && el.parentNode) el.parentNode.removeChild(el);
    document.documentElement.classList.remove('fc-consent-open');
  }

  // Site-banner choice.
  function applyConsent(granted) {
    if (typeof window.gtag === 'function') {
      window.gtag('consent', 'update', {
        ad_storage: granted ? 'granted' : 'denied',
        analytics_storage: granted ? 'granted' : 'denied',
        ad_user_data: granted ? 'granted' : 'denied',
        ad_personalization: granted ? 'granted' : 'denied'
      });
    }
    if (granted) enableAnalytics();
    hideConsent();
  }

  // Analytics only: the regional default, or a choice from the former tool.
  var analyticsOn = false;
  function applyAnalyticsConsent(granted) {
    if (typeof window.gtag === 'function') {
      window.gtag('consent', 'update', { analytics_storage: granted ? 'granted' : 'denied' });
    }
    if (granted && !analyticsOn) { analyticsOn = true; enableAnalytics(); }
    hideConsent();
  }

  function recordConsent(granted) {
    storeConsent(granted ? 'granted' : 'denied');
    applyConsent(granted);
  }

  function showConsent() {
    if (document.getElementById('fc-consent')) return;
    var box = document.createElement('div');
    box.id = 'fc-consent';
    box.setAttribute('role', 'dialog');
    box.setAttribute('aria-label', 'Cookie consent');
    // Compact: one short line plus two equal buttons. On phones it is a slim
    // strip (~100px) instead of a card covering a third of the screen; from
    // 761px wide the text and buttons sit on one row.
    if (!document.getElementById('fc-consent-css')) {
      var css = document.createElement('style');
      css.id = 'fc-consent-css';
      var c = '#fc-consent';
      css.textContent =
        c + '{position:fixed;left:10px;right:10px;bottom:10px;z-index:9999;max-width:620px;margin:0 auto;box-sizing:border-box;' +
        'background:#0f2233;color:#eafbff;border:1px solid rgba(255,255,255,.16);border-radius:12px;' +
        'padding:10px 12px;box-shadow:0 10px 30px rgba(0,0,0,.35);font:13px/1.4 system-ui,-apple-system,sans-serif;' +
        'display:flex;flex-wrap:wrap;align-items:center;gap:8px 12px}' +
        c + ' p{margin:0;flex:1 1 100%}' +
        c + ' a{color:#7fd6e8}' +
        c + ' .fcc-btns{display:flex;gap:8px;flex:1 1 100%}' +
        c + ' button{flex:1 1 0;padding:8px 12px;border-radius:9px;font-family:inherit;font-size:13px;font-weight:600;line-height:1.2;cursor:pointer;margin:0}' +
        c + ' [data-consent="yes"]{border:0;background:#2bb3c9;color:#04222b;font-weight:700}' +
        c + ' [data-consent="no"]{border:1px solid rgba(255,255,255,.35);background:transparent;color:#eafbff}' +
        '@media(min-width:761px){' + c + '{left:20px;right:20px;bottom:16px;padding:12px 14px;flex-wrap:nowrap}' +
        c + ' p{flex:1 1 auto}' + c + ' .fcc-btns{flex:0 0 auto}' + c + ' button{flex:0 0 auto;padding:8px 16px}}' +
        '@media print{' + c + '{display:none}}';
      document.head.appendChild(css);
    }
    box.innerHTML = '<p>Optional cookies for analytics. Decline keeps analytics off. <a href="/privacy/">Privacy</a></p>'
      + '<div class="fcc-btns">'
      + '<button type="button" data-consent="no">Decline</button>'
      + '<button type="button" data-consent="yes">Accept all</button>'
      + '</div>';
    document.documentElement.classList.add('fc-consent-open');
    box.addEventListener('click', function (e) {
      var btn = e.target && e.target.getAttribute && e.target.getAttribute('data-consent');
      if (btn === 'yes') recordConsent(true);
      else if (btn === 'no') recordConsent(false);
    });
    document.body.appendChild(box);
  }

  function initConsent() {
    var choice = readConsent();
    if (choice === 'granted') applyConsent(true);
    else if (choice === 'denied') applyConsent(false);
    else if (choice === 'tcf-granted' || choice === 'tcf-denied') {
      applyAnalyticsConsent(choice === 'tcf-granted');
    } else {
      bannerOrDefault();
    }
  }

  // Outside the EEA, UK and Switzerland there is no site banner: analytics
  // runs by default. The choice can still be
  // changed from the privacy page ("cookie settings"), and a stored Decline
  // is always honoured. The device time zone decides the region; an unknown
  // zone keeps the banner.
  function inConsentRegion() {
    var tz = '';
    try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone || ''; } catch (e) {}
    if (!tz) return true;
    return /^Europe\//.test(tz) ||
      /^(Atlantic\/(Reykjavik|Canary|Madeira|Azores|Faroe)|Arctic\/Longyearbyen)$/.test(tz);
  }

  function bannerOrDefault() {
    if (inConsentRegion()) { showConsent(); return; }
    applyAnalyticsConsent(true);
  }

  // Lets the privacy page reopen the consent choice ("Cookie settings").
  window.fishcareOpenConsent = function () {
    try { localStorage.removeItem(CONSENT_KEY); } catch (e) {}
    showConsent();
  };

  // ── Global chrome opt-out ─────────────────────────────────────────────────
  // Pages that ship their own header/footer and do not load
  // fishcare-glass-redesign.css set <html data-global-chrome="false">. They
  // still get analytics, but keep their own layout.
  // data-global-chrome="nav" keeps the page's own layout and footer markup but
  // still renders the global navbar.
  function chromeMode() {
    return document.documentElement.getAttribute('data-global-chrome') || '';
  }
  function globalChromeEnabled() {
    var m = chromeMode();
    return m !== 'false' && m !== 'nav';
  }

  // ── Determine active section from URL path ─────────────────────────────────
  function getActiveSection() {
    var path = window.location.pathname;
    if (/^\/(?:tools|calculators)(?:\/|$)/.test(path)) return 'tools';
    if (path === '/')                                         return 'home';
    if (path.indexOf('/guides/')  === 0)                     return 'guides';
    if (path.indexOf('/wiki/')    === 0 ||
        path.indexOf('/encyclopedia/') === 0 ||
        path.indexOf('/species')  === 0)                     return 'species';
    if (path.indexOf('/compatibility/') === 0)               return 'compatibility';
    if (path.indexOf('/aquarium-fish-diseases') === 0 ||
        path.indexOf('/fish-health') === 0)                   return 'fish-health';
    if (path.indexOf('/identify/') === 0)                    return 'identify';
    if (path.indexOf('/app/')     === 0)                     return 'app';
    if (path.indexOf('/about/')   === 0)                     return 'about';
    return '';
  }

  // ── Render the site header ─────────────────────────────────────────────────
  function renderHeader() {
    var section = getActiveSection();
    var links = NAV_ITEMS.map(function (item) {
      var isActive = item.section && item.section === section;
      var cls = 'nl' + (isActive ? ' act' : '') + (item.extraClass ? ' ' + item.extraClass : '');
      var ariaCurrent = isActive ? ' aria-current="page"' : '';
      return '<a class="' + cls + '" href="' + item.href + '"' + ariaCurrent + '>' + item.label + '</a>';
    }).join('');

    return (
      '<a class="brand" href="/" aria-label="FishCare AI home">' +
        '<img class="fishcare-logo-img" src="/assets/fishcare-logo.svg" alt="FishCare AI" width="142" height="36">' +
      '</a>' +
      '<div class="nlinks" id="fishcare-nlinks">' + links + '</div>'
    );
  }

  // ── Render a footer column ─────────────────────────────────────────────────
  function renderFooterCol(heading, items) {
    var links = items.map(function (item) {
      return '<a href="' + item.href + '"' +
        (item.rel ? ' rel="' + item.rel + '"' : '') +
        (item.newTab ? ' target="_blank"' : '') + '>' + item.label + '</a>';
    }).join('');
    return '<div class="ftcol"><h3>' + heading + '</h3>' + links + '</div>';
  }

  // ── Inject global header ───────────────────────────────────────────────────
  function setupGlobalNavigation() {
    if (/^\/(?:admin\/|__forms\.html$|yandex_[^/]+\.html$)/.test(window.location.pathname)) return;

    // Remove duplicate navs; keep or create the first one
    var navs = document.querySelectorAll('body > nav.nb, body > nav.site-nav');
    var nav = navs[0];
    navs.forEach(function (el, i) { if (i > 0) el.remove(); });

    if (!nav) {
      nav = document.createElement('nav');
      document.body.insertBefore(nav, document.body.firstChild);
    }

    nav.className = 'nb fishcare-global-nav';
    nav.id = 'fishcare-global-navigation';
    nav.setAttribute('aria-label', 'Main navigation');
    nav.innerHTML = renderHeader();
    if (!document.getElementById('fishcare-nav-styles')) {
      var css = document.createElement('link');
      css.id = 'fishcare-nav-styles'; css.rel = 'stylesheet';
      css.href = '/assets/site-navigation.css?v=20261122b';
      document.head.appendChild(css);
    }
  }

  // ── Global footer styles ───────────────────────────────────────────────────
  // Every page (static, proxied apps, chrome-opt-out pages) gets the same
  // footer look from here, independent of the page's own stylesheet.
  function injectFooterStyles() {
    if (document.getElementById('fishcare-footer-css')) return;
    // :root + doubled class out-ranks page rules such as
    // body.tools-dark-page a:not(.btn):not(.bp):not(.tbtn){color:...!important}
    var f = ':root body footer.ft.fc-footer.fc-footer';
    var css = document.createElement('style');
    css.id = 'fishcare-footer-css';
    css.textContent =
      f + '{display:block;background:#051A2C!important;border-top:1px solid rgba(255,255,255,.08)!important;' +
        'padding:64px 24px 32px!important;margin:0!important;color:rgba(255,255,255,.66);text-align:left;' +
        'font-family:inherit;line-height:1.6;font-size:16px;box-shadow:none!important;border-radius:0!important;max-width:none!important;width:auto!important}' +
      f + ' .con{max-width:1200px;margin:0 auto;padding:0}' +
      f + ' .ftg{display:grid;grid-template-columns:1.6fr repeat(4,1fr);gap:36px;margin:0 0 40px}' +
      f + ' .ftbr .logo{display:inline-block;margin:0 0 16px;line-height:0}' +
      f + ' .ftbr img{display:block;height:40px;width:auto;filter:none}' +
      f + ' .ftbr p{max-width:300px;margin:0;font-size:14px;line-height:1.65;color:rgba(255,255,255,.6)!important}' +
      f + ' .ftcol h3{margin:0 0 14px;padding:0;color:#fff!important;font-size:12px;font-weight:700;' +
        'text-transform:uppercase;letter-spacing:.12em;border:0;background:none}' +
      f + ' .ftcol a{display:block;margin:0;padding:4px 0;font-size:14px;color:rgba(255,255,255,.66)!important;text-decoration:none}' +
      f + ' a:hover{color:#8FF0E2!important}' +
      f + ' .ftb{margin:0;padding:20px 0 0;border-top:1px solid rgba(255,255,255,.1);text-align:left;font-size:13px;color:rgba(255,255,255,.5)!important}' +
      f + ' .ftb.badge-rail-wrap{border-top:0;padding-top:0;margin-top:12px}' +
      f + ' .legal-links{display:flex;flex-wrap:wrap;justify-content:flex-start;gap:6px 22px;margin:14px 0 0;padding:0}' +
      f + ' .legal-links a{padding:0;font-size:13px;color:rgba(255,255,255,.5)!important;text-decoration:none}' +
      '@media(max-width:900px){' + f + ' .ftg{grid-template-columns:1fr 1fr;gap:28px}' + f + ' .ftbr{grid-column:1/-1}}' +
      '@media(max-width:600px){' + f + '{padding:48px 16px 28px!important}}';
    document.head.appendChild(css);
  }

  // ── Inject global footer ───────────────────────────────────────────────────
  // One footer for the whole site. Any existing footer markup is replaced;
  // only the homepage badge rail (.badge-rail-wrap) is carried over.
  function setupGlobalFooter() {
    if (/^\/(?:admin\/|__forms\.html$|yandex_[^/]+\.html$)/.test(window.location.pathname)) return;

    var footer = document.querySelector('body > footer.ft');
    if (!footer && !globalChromeEnabled()) {
      // chrome-opt-out pages ship a plain <footer>; take over the last one
      // that is not part of an article
      var plain = Array.prototype.filter.call(document.querySelectorAll('footer'), function (el) {
        return !el.closest('article, main, section');
      });
      footer = plain[plain.length - 1] || null;
    }
    if (!footer) {
      footer = document.createElement('footer');
      document.body.appendChild(footer);
    }
    if (footer.getAttribute('data-global-footer') === '1') return;

    injectFooterStyles();
    var badges = footer.querySelector('.badge-rail-wrap');
    if (badges) badges.parentNode.removeChild(badges);

    footer.className = 'ft fc-footer';
    footer.setAttribute('data-global-footer', '1');

    var year = new Date().getFullYear();
    var grid =
      '<div class="con">' +
        '<div class="ftg">' +
          '<div class="ftbr">' +
            '<a class="logo" href="/" aria-label="FishCare AI home"><img class="fishcare-footer-logo-img" src="/assets/fishcare-logo.svg" alt="FishCare AI" width="158" height="40"></a>' +
            '<p>Practical aquarium care guides, fish encyclopedia, and free tools for freshwater and saltwater fishkeepers.</p>' +
          '</div>' +
          renderFooterCol('Explore', FOOTER_EXPLORE) +
          renderFooterCol('Aquarium Tools', FOOTER_TOOLS) +
          renderFooterCol('Koi &amp; Pond Tools', FOOTER_POND_TOOLS) +
          renderFooterCol('Company', FOOTER_COMPANY) +
        '</div>' +
        '<div class="ftb">© ' + year + ' EverTrend LLC. FishCare AI is a product of EverTrend LLC. All rights reserved.</div>' +
        '<nav class="legal-links" aria-label="Legal and company information">' +
          '<a href="/about/">About</a><a href="/contact/">Contact</a>' +
          '<a href="/editorial-policy/">Editorial Policy</a><a href="/affiliate-disclosure/">Affiliate Disclosure</a><a href="/privacy/">Privacy</a>' +
          '<a href="/terms/">Terms</a><a href="/disclaimer/">Disclaimer</a><a href="/image-credits/">Image Credits</a>' +
        '</nav>' +
      '</div>';

    footer.innerHTML = grid;
    if (badges) {
      var con = footer.querySelector('.con');
      con.insertBefore(badges, con.querySelector('.legal-links'));
    }
  }

  function addLegalLinks() {
    document.querySelectorAll('footer').forEach(function (footer) {
      if (footer.querySelector('.legal-links')) return;
      var nav = document.createElement('nav');
      nav.className = 'legal-links';
      nav.setAttribute('aria-label', 'Legal and company information');
      nav.innerHTML =
        '<a href="/about/">About</a><a href="/contact/">Contact</a>' +
        '<a href="/editorial-policy/">Editorial Policy</a><a href="/affiliate-disclosure/">Affiliate Disclosure</a><a href="/privacy/">Privacy</a>' +
        '<a href="/terms/">Terms</a><a href="/disclaimer/">Disclaimer</a><a href="/image-credits/">Image Credits</a>';
      footer.appendChild(nav);
    });
  }

  // ── Mobile navigation (hamburger menu) ────────────────────────────────────
  function setupMobileNavigation() {
    document.querySelectorAll('.nb').forEach(function (nav, index) {
      var links = nav.querySelector('#fishcare-nlinks, .nlinks, .nav');
      if (!links) return;
      if (!links.id) links.id = 'site-nav-' + index;

      // Replace or create the hamburger toggle
      var oldToggle = nav.querySelector('.hbg');
      var toggle = document.createElement('button');
      toggle.type = 'button';
      toggle.className = 'hbg';
      toggle.setAttribute('aria-label', 'Open navigation menu');
      toggle.setAttribute('aria-controls', links.id);
      toggle.setAttribute('aria-expanded', 'false');
      toggle.innerHTML = '<span></span><span></span><span></span>';
      if (oldToggle) oldToggle.replaceWith(toggle);
      else nav.appendChild(toggle);

      function openMenu() {
        links.classList.add('open');
        toggle.setAttribute('aria-expanded', 'true');
        toggle.setAttribute('aria-label', 'Close navigation menu');
        toggle.classList.add('hbg-open');
      }

      function closeMenu() {
        links.classList.remove('open');
        toggle.setAttribute('aria-expanded', 'false');
        toggle.setAttribute('aria-label', 'Open navigation menu');
        toggle.classList.remove('hbg-open');
      }

      toggle.addEventListener('click', function () {
        links.classList.contains('open') ? closeMenu() : openMenu();
      });

      // Escape closes the menu
      document.addEventListener('keydown', function (e) {
        if (e.key === 'Escape') closeMenu();
      });

      // Click outside closes the menu
      document.addEventListener('click', function (e) {
        if (!nav.contains(e.target)) closeMenu();
      });
    });
  }

  // ── Article schema injection ───────────────────────────────────────────────
  function ensureContentSchema() {
    if (document.querySelector('script[type="application/ld+json"]')) return;
    if (!/^\/(guides|wiki)\//.test(window.location.pathname)) return;
    var canonical   = document.querySelector('link[rel="canonical"]');
    var description = document.querySelector('meta[name="description"]');
    var headline    = document.querySelector('h1');
    if (!canonical || !headline) return;
    var schema = {
      '@context': 'https://schema.org',
      '@type': 'Article',
      headline: headline.textContent.trim(),
      description: description ? description.content : '',
      mainEntityOfPage: canonical.href,
      author: { '@type': 'Organization', name: 'FishCare AI Editorial Team' },
      publisher: { '@type': 'Organization', name: 'FishCare AI', url: 'https://www.fishcareai.com/' }
    };
    var s = document.createElement('script');
    s.type = 'application/ld+json';
    s.textContent = JSON.stringify(schema);
    document.head.appendChild(s);
  }

  // ── App banner ─────────────────────────────────────────────────────────────
  // Runs on every page, including the Next.js apps that turn the global chrome
  // off (/fish-health, /identify), so it carries its own CSS.
  //   iPhone/iPad: App Store bar, except in iOS Safari on pages with the
  //                apple-itunes-app meta, where Safari shows its own banner.
  //   Android:     Google Play bar (PLAY_LIVE; set false to hide it again).
  //   Desktop:     a small card with App Store and Google Play QR codes
  //                (/assets/app-qr-*.svg, same files as app-cta.js).
  // Copy must match the live app (hard paywall): no "free" or rating claims.
  var APP_STORE_URL = 'https://apps.apple.com/app/fishcare-ai/id6793299571';
  var PLAY_URL = 'https://play.google.com/store/apps/details?id=com.fishcareai.app';
  // Google Play listing is public (1.0.2 since 2026-11-15). Keep in step with app-cta.js.
  var PLAY_LIVE = true;
  // App Store Connect > App Analytics > Campaigns. Installs are only attributed once set.
  var APP_PROVIDER_TOKEN = '128992060';
  var APP_BANNER_KEY = 'fishcare-app-banner-v2';
  var APP_BANNER_SNOOZE_DAYS = 7;

  function appPlatform() {
    var ua = navigator.userAgent;
    if (/iPhone|iPod|iPad/.test(ua) || (/Macintosh/.test(ua) && navigator.maxTouchPoints > 1)) return 'ios';
    if (/Android/.test(ua)) return 'android';
    if (/Mobi|Tablet/.test(ua)) return 'other-mobile';
    return 'desktop';
  }

  // Page category drives the page_category / page_type event params. Keep in
  // step with pageInfo() in /assets/app-cta.js. The store campaign is the
  // page's CTA source (appSource()), like the in-page boxes.
  var APP_LANDING = { 'aquarium-app': 'freshwater', 'saltwater-aquarium-app': 'reef', 'koi-pond-app': 'koi' };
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
    if (APP_LANDING[s0]) return { category: 'app_page', type: 'landing_' + APP_LANDING[s0] };
    return { category: 'other', type: s0 ? s0.replace(/-/g, '_') : 'home' };
  }
  var PAGE = pageInfo(location.pathname);

  // One of the five CTA sources (health, freshwater, reef, koi, identify), by
  // path, in the same order as audienceOf() / sourceOf() in /assets/app-cta.js.
  function appSource(path) {
    var s0 = path.split('/')[1] || '';
    if (APP_LANDING[s0]) return APP_LANDING[s0];
    if (s0 === 'identify') return 'identify';
    var salt = /saltwater|reef|marine|tang|clownfish|grouper|firefish|goby|damsel|lionfish|wrasse|anthias|blenny|cardinalfish/.test(path);
    if (/^\/(fish-health|aquarium-fish-diseases)\//.test(path) || /(symptom|treatment|disease|ich-|fin-rot)/.test(path)) return salt ? 'reef' : 'health';
    if (/^\/compatibility\//.test(path) || /tank-mates|stocking|compatib/.test(path)) return 'freshwater';
    if (/koi|pond/.test(path)) return 'koi';
    if (salt) return 'reef';
    return 'freshwater';
  }
  var APP_SOURCE = appSource(location.pathname);

  function appStoreLink() {
    var params = 'ct=' + APP_SOURCE + '&mt=8';
    if (APP_PROVIDER_TOKEN) params = 'pt=' + APP_PROVIDER_TOKEN + '&' + params;
    return APP_STORE_URL + '?' + params;
  }

  function playLink(placement) {
    var ref = 'utm_source=website&utm_medium=web&utm_campaign=' + APP_SOURCE + '&utm_content=' + placement;
    return PLAY_URL + '&referrer=' + encodeURIComponent(ref);
  }

  // Sends the legacy name (app_cta_*, keeps history continuous) and the
  // Analytics 2.0 name (app_promo_* / app_store_click / google_play_click).
  var NEW_NAME = { app_cta_view: 'app_promo_view', app_cta_click: 'app_promo_click', app_cta_dismiss: 'app_promo_dismiss' };
  function trackApp(name, placement, variant, destination) {
    try {
      if (typeof window.gtag !== 'function') return;
      var p = {
        placement: placement, button_location: placement, variant: variant, page_path: location.pathname,
        page_category: PAGE.category, page_type: PAGE.type, destination: destination,
        campaign: 'website_app_promotion', view_type: 'insert', device: appPlatform(),
        source: APP_SOURCE, cta_text: 'Get the app'
      };
      if (name !== 'app_cta_view') p.transport_type = 'beacon';
      window.gtag('event', name, p);
      window.gtag('event', NEW_NAME[name], p);
      if (name === 'app_cta_click' && destination === 'app_store') window.gtag('event', 'app_store_click', p);
      if (name === 'app_cta_click' && destination === 'google_play') window.gtag('event', 'google_play_click', p);
    } catch (e) {}
  }

  function appBannerSnoozed() {
    try {
      var until = parseInt(localStorage.getItem(APP_BANNER_KEY), 10);
      return until > Date.now();
    } catch (e) { return false; }
  }

  function injectAppBannerStyles() {
    if (document.getElementById('fishcare-app-bar-css')) return;
    var css = document.createElement('style');
    css.id = 'fishcare-app-bar-css';
    var b = '#fishcare-app-bar';
    css.textContent =
      b + '{position:fixed;z-index:180;left:12px;right:72px;bottom:12px;max-width:460px;box-sizing:border-box;' +
      'display:flex;align-items:center;gap:8px;padding:9px 8px 9px 10px;border-radius:16px;' +
      'background:rgba(5,26,44,.97);border:1px solid rgba(125,235,255,.28);box-shadow:0 14px 40px rgba(0,0,0,.4);' +
      'color:#fff;font:14px/1.3 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;text-align:left;' +
      'transform:translateY(140%);transition:transform .35s ease}' +
      b + '.fcab-show{transform:translateY(0)}' +
      b + '.fcab-show.fcab-tucked,html.fc-consent-open ' + b + '{transform:translateY(160%)}' +
      'html.fcab-compact ' + b + ':not(.fcab-desktop) .fcab-sub{display:none}' +
      'html.fcab-compact ' + b + ':not(.fcab-desktop){padding:7px 8px 7px 10px}' +
      'html.fcab-compact ' + b + ':not(.fcab-desktop) .fcab-icon{width:32px;height:32px}' +
      b + ' *{box-sizing:border-box}' +
      b + ' .fcab-icon{width:38px;height:38px;border-radius:10px;flex:0 0 auto;display:block;background:#fff}' +
      b + ' .fcab-text{flex:1;min-width:0}' +
      b + ' .fcab-name{font-weight:700;font-size:.92rem;color:#fff;margin:0}' +
      b + ' .fcab-sub{font-size:.75rem;color:rgba(234,251,255,.7);margin:2px 0 0}' +
      b + ':not(.fcab-desktop) .fcab-name{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}' +
      b + ':not(.fcab-desktop) .fcab-sub{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}' +
      b + ' .fcab-cta{flex:0 0 auto;padding:8px 12px;border-radius:10px;background:#2EB8FF;color:#03223A!important;' +
      'font-weight:700;font-size:.85rem;text-decoration:none!important;white-space:nowrap}' +
      b + ' .fcab-close{flex:0 0 auto;width:24px;height:28px;margin:0;padding:0;border:0;background:none;' +
      'color:rgba(234,251,255,.55);font-size:20px;line-height:28px;cursor:pointer;align-self:flex-start}' +
      b + ' .fcab-close:hover{color:#fff}' +
      b + '.fcab-desktop{left:20px;right:auto;bottom:20px;width:300px;flex-wrap:wrap;padding:14px}' +
      b + ' .fcab-qr{display:flex;flex-wrap:wrap;gap:8px 12px;align-items:center;width:100%;margin-top:4px}' +
      b + ' .fcab-qrs{display:flex;gap:12px;width:100%}' +
      b + ' .fcab-qrs figure{margin:0;text-align:center;font-size:.72rem;font-weight:600;color:#fff}' +
      b + ' .fcab-qr img{display:block;width:92px;height:92px;margin:0 auto 4px;border-radius:8px;background:#fff;padding:4px;flex:0 0 auto}' +
      b + ' .fcab-qr p{margin:0;font-size:.78rem;color:rgba(234,251,255,.75)}' +
      b + ' .fcab-qr a{color:#7debff;font-weight:600}' +
      '@media (max-width:760px){' + b + '.fcab-desktop{display:none}}' +
      '@media print{' + b + '{display:none}}';
    document.head.appendChild(css);
  }

  function barLine(path) {
    // Identify pages are read by anglers, divers and snorkelers as much as by
    // fishkeepers. The app's "I only want to identify fish" mode is for them.
    if (/^\/identify(\/|$)/.test(path)) return 'Name fish you catch or spot from a photo &amp; log your finds';
    if (/^\/(fish-health|aquarium-fish-diseases)\//.test(path) || /(symptom|treatment|disease|ich-|fin-rot)/.test(path)) return 'Check a sick fish: risk level and first steps';
    if (/^\/compatibility\//.test(path) || /tank-mates|stocking|compatib/.test(path)) return 'Ask FishCare about your own tank';
    if (/koi|pond/.test(path)) return 'Koi feeding by water temperature &amp; pond reminders';
    if (/saltwater|reef|marine|tang|clownfish|grouper|firefish|goby|damsel|lionfish|wrasse/.test(path)) return 'Chart alkalinity, calcium &amp; salinity';
    if (/cycle|cycling|new-tank|set-up-a-fish-tank/.test(path)) return 'Log ammonia, nitrite &amp; nitrate as you cycle';
    if (/(^|[\/-])water|nitrate|ammonia|nitrite|cloudy|-ph(\/|-|$)|aquarium-log|black-beard-algae|rid-of-algae/.test(path)) return 'Snap a test strip, see what it means';
    if (/^\/aquascaping\//.test(path)) return 'Care plans &amp; reminders for your tank';
    if (/^\/(guides|species|tools|calculators|tank-sizes|tanks)\//.test(path)) return 'Care plans &amp; reminders for your tank';
    return 'Health checks, care plans &amp; reminders';
  }

  function setupAppBanner() {
    var path = window.location.pathname;
    // /app/ and the three app landing pages are download pages. Koi and pond pages are included: both live app
    // versions have a Pond tank type.
    if (/^\/(?:app\/|aquarium-app\/|saltwater-aquarium-app\/|koi-pond-app\/|admin\/|delete-account\/|tools\/|calculators\/|__forms\.html$|yandex_[^/]+\.html$)/.test(path)) return;
    if (document.getElementById('fishcare-app-bar') || appBannerSnoozed()) return;

    var platform = appPlatform();
    if (platform === 'desktop' && document.querySelector('.happ .happ-qr')) return;
    var ua = navigator.userAgent;
    var iosSafari = platform === 'ios' && /Safari/.test(ua) && !/CriOS|FxiOS|EdgiOS|GSA\//.test(ua);
    if (iosSafari && document.querySelector('meta[name="apple-itunes-app"]')) return;
    if (platform === 'android' && !PLAY_LIVE) return;
    if (platform === 'other-mobile') return;

    var placement = 'floating-bar';
    var variant = platform === 'desktop' ? 'desktop-qr' : platform;
    var destination = platform === 'desktop' ? 'app_page' : platform === 'ios' ? 'app_store' : 'google_play';
    var name = 'FishCare AI';
    // One line per audience; keep the audiences in step with audienceOf() in /assets/app-cta.js.
    var sub = barLine(path);
    var html;
    if (platform === 'desktop') {
      var stores = PLAY_LIVE ? 'iPhone, iPad and Android' : 'iPhone and iPad';
      html =
        '<img class="fcab-icon" src="/assets/pwa/apple-touch-icon.png" alt="" width="42" height="42">' +
        '<div class="fcab-text"><p class="fcab-name">' + name + ' for ' + stores + '</p>' +
        '<p class="fcab-sub">' + sub + '</p></div>' +
        '<button class="fcab-close" type="button" aria-label="Dismiss">&times;</button>' +
        '<div class="fcab-qr"><div class="fcab-qrs">' +
        '<figure><img src="/assets/app-qr-app-store.svg" alt="QR code to download FishCare AI on the App Store" width="92" height="92">App Store</figure>' +
        (PLAY_LIVE ? '<figure><img src="/assets/app-qr-google-play.svg" alt="QR code to get FishCare AI on Google Play" width="92" height="92">Google Play</figure>' : '') +
        '</div>' +
        '<p>Scan with your phone camera to get the app.<br><a class="fcab-link" href="/app/?utm_source=web&amp;utm_medium=floating-card&amp;src=fc_' + PAGE.category + '">See the app</a></p></div>';
    } else {
      var href = platform === 'ios' ? appStoreLink() : playLink(placement);
      html =
        '<img class="fcab-icon" src="/assets/pwa/apple-touch-icon.png" alt="" width="42" height="42">' +
        '<div class="fcab-text"><p class="fcab-name">' + name + '</p>' +
        '<p class="fcab-sub">' + sub + '</p></div>' +
        '<a class="fcab-cta fcab-link" href="' + href + '" target="_blank" rel="noopener">Get the app</a>' +
        '<button class="fcab-close" type="button" aria-label="Dismiss">&times;</button>';
    }

    function show() {
      if (document.getElementById('fishcare-app-bar')) return;
      injectAppBannerStyles();
      var bar = document.createElement('aside');
      bar.id = 'fishcare-app-bar';
      bar.setAttribute('aria-label', 'Get the FishCare AI app');
      if (platform === 'desktop') bar.className = 'fcab-desktop';
      bar.innerHTML = html;
      document.body.appendChild(bar);
      setTimeout(function () { bar.classList.add('fcab-show'); }, 60);
      trackApp('app_cta_view', placement, variant, destination);
      Array.prototype.forEach.call(bar.querySelectorAll('.fcab-link'), function (a) {
        a.addEventListener('click', function () { trackApp('app_cta_click', placement, variant, destination); });
      });
      bar.querySelector('.fcab-close').addEventListener('click', function () {
        bar.classList.remove('fcab-show');
        setTimeout(function () { bar.remove(); }, 350);
        trackApp('app_cta_dismiss', placement, variant, destination);
        try {
          localStorage.setItem(APP_BANNER_KEY, String(Date.now() + APP_BANNER_SNOOZE_DAYS * 864e5));
        } catch (e) {}
      });
    }

    // The card used to appear over the hero three seconds in, covering the
    // homepage search field. Show it only once the visitor has scrolled past
    // the hero, or immediately on pages too short to have a hero.
    // Only one bottom prompt at a time: the bar waits until the consent box
    // is answered (and hides if the consent box opens later). On content
    // pages it appears later (a third of the way down, at most ~3 screens), and on phones it tucks
    // away while the visitor scrolls down to read, coming back on scroll-up
    // and near the end of the page, so the bar doesn't cover the text.
    var root = document.documentElement;
    var contentPage = root.dataset.contentPage === 'true';
    var mobile = platform !== 'desktop';
    if (contentPage && mobile) root.classList.add('fcab-compact');
    function threshold() {
      if (!contentPage) return 650;
      // Show only after the visitor has meaningfully scrolled (55% down),
      // so the floating app bar never competes with the hero or Coral.
      var depth = (root.scrollHeight - window.innerHeight) * 0.55;
      return Math.max(650, Math.min(depth, window.innerHeight * 3.5));
    }
    var shown = false;
    function maybeShow() {
      if (shown) return;
      if (root.classList.contains('fc-consent-open')) {
        setTimeout(maybeShow, 1000);
        return;
      }
      shown = true;
      show();
    }
    var lastY = window.scrollY;
    window.addEventListener('scroll', function () {
      var y = window.scrollY;
      if (y > threshold()) maybeShow();
      var bar = shown && mobile && document.getElementById('fishcare-app-bar');
      if (bar && Math.abs(y - lastY) > 12) {
        var nearEnd = y + window.innerHeight > root.scrollHeight - 700;
        bar.classList.toggle('fcab-tucked', y > lastY && !nearEnd);
        lastY = y;
      }
    }, { passive: true });
    if (root.scrollHeight <= window.innerHeight + 300) {
      setTimeout(maybeShow, 18000);
    }
  }

  // ── Floating "Buy me a coffee" + feedback buttons ─────────────────────────
  // Self-contained styles so it also works on pages without the global CSS.
  // Sits below the app and consent banners (z-index 200 / 1000).
  function setupFloatingActions() {
    if (/^\/(?:admin\/|__forms\.html$|yandex_[^/]+\.html$)/.test(window.location.pathname)) return;
    if (document.getElementById('fishcare-fab')) return;

    var css = document.createElement('style');
    css.id = 'fishcare-fab-css';
    css.textContent =
      '#fishcare-fab{position:fixed;right:20px;bottom:24px;z-index:190;display:flex;' +
      'flex-direction:column;gap:12px;align-items:flex-end;font-family:inherit}' +
      '#fishcare-fab .ffab-btn{width:52px;height:52px;border-radius:50%;border:0;margin:0;cursor:pointer;display:flex;' +
      'align-items:center;justify-content:center;box-shadow:0 6px 20px rgba(0,0,0,.35);' +
      'transition:transform .15s ease;text-decoration:none;padding:0}' +
      '#fishcare-fab .ffab-btn:hover{transform:scale(1.08)}' +
      '#fishcare-fab .ffab-coffee{background:#173952;color:#fff;font-size:19px}' +
      '#fishcare-fab .ffab-feedback{background:#fff!important;color:#0F3D6E!important;border:0!important;padding:0!important}' +
      '#fishcare-feedback.ffab-panel{position:fixed;right:20px;bottom:150px;z-index:1001;width:320px;max-width:calc(100vw - 32px);' +
      'background:rgba(4,25,41,.98);color:#fff;border:1px solid rgba(125,235,255,.35);border-radius:16px;' +
      'box-shadow:0 24px 80px rgba(0,0,0,.52);padding:18px;font-size:.9rem}' +
      '#fishcare-feedback[hidden]{display:none}' +
      '#fishcare-feedback h2{margin:0 0 4px;font-size:1.05rem;color:#fff}' +
      '#fishcare-feedback p{margin:0 0 12px;color:rgba(255,255,255,.7);font-size:.82rem}' +
      '#fishcare-feedback textarea,#fishcare-feedback input{width:100%;box-sizing:border-box;margin:0 0 10px;padding:10px;' +
      'border-radius:10px;border:1px solid rgba(255,255,255,.25);background:rgba(255,255,255,.06);' +
      'color:#fff;font:inherit;font-size:.88rem}' +
      '#fishcare-feedback textarea{min-height:110px;resize:vertical}' +
      '#fishcare-feedback .ffab-actions{display:flex;gap:8px;justify-content:flex-end}' +
      '#fishcare-feedback .ffab-actions button{padding:9px 14px;border-radius:10px;cursor:pointer;font-size:.85rem;' +
      'border:1px solid rgba(255,255,255,.45)!important;background:transparent!important;color:#fff!important;box-shadow:none!important;margin:0}' +
      '#fishcare-feedback .ffab-actions .ffab-send{background:#27AE60!important;border-color:#27AE60!important}' +
      '#fishcare-feedback .ffab-actions button:disabled{opacity:.6;cursor:default}' +
      '#fishcare-feedback .ffab-status{min-height:1em;margin:0 0 8px;font-size:.82rem;color:#7debff}' +
      '#fishcare-feedback .ffab-hp{position:absolute;left:-9999px}' +
      '#fishcare-fab .ffab-coral{width:auto;height:46px;padding:0 18px;gap:9px;border-radius:999px;background:linear-gradient(135deg,#0ea5e9 0%,#0369a1 100%)!important;' +
      'color:#fff!important;font:600 14px/1 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif;white-space:nowrap;box-shadow:0 8px 24px rgba(14,165,233,.42)}' +
      '#fishcare-fab .ffab-coral svg{flex:0 0 auto}#fishcare-fab .ffab-coral[aria-busy=true]{opacity:.7;cursor:progress}' +
      // The hosted widget brings its own button; ours replaces it so it doesn't cover this stack.
      '#coral-fab{display:none!important}#coral-drawer{bottom:20px!important}' +
      '#coral-prompt-tip{display:flex;align-items:center;justify-content:space-between;gap:8px;padding:8px 12px;background:#eef8ff;border-bottom:1px solid #cce6f7;color:#0b3a55;font:500 12.5px/1.35 -apple-system,BlinkMacSystemFont,"Segoe UI",sans-serif}' +
      '#coral-prompt-tip button{flex:0 0 auto;border:0;border-radius:999px;background:#0ea5e9;color:#fff;padding:4px 10px;font:600 11.5px/1.2 inherit;cursor:pointer}' +
      '@media(max-width:620px){#fishcare-fab .ffab-coral{height:40px;padding:0 13px!important;font-size:12.5px}#coral-drawer{right:12px!important}}' +
      '@media print{#fishcare-fab,#coral-drawer,.fc-coral-inline{display:none!important}}' +
      '@media(max-width:620px){#fishcare-fab{right:10px;bottom:14px;gap:8px}#fishcare-fab .ffab-coffee{display:none}#fishcare-fab .ffab-btn:not(.ffab-coral){width:40px;height:40px;opacity:.88}' +
      '#fishcare-feedback.ffab-panel{right:12px;bottom:70px}}';
    document.head.appendChild(css);

    var wrap = document.createElement('div');
    wrap.id = 'fishcare-fab';
    wrap.innerHTML =
      '<a class="ffab-btn ffab-coffee" href="' + COFFEE_URL + '" target="_blank" rel="noopener" ' +
        'aria-label="Buy me a coffee" title="Buy me a coffee">☕</a>' +
      '<button class="ffab-btn ffab-feedback" type="button" aria-label="Send feedback" title="Send feedback" ' +
        'aria-expanded="false" aria-controls="fishcare-feedback">' +
        '<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" ' +
        'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">' +
        '<path d="M21 11.5a8.4 8.4 0 0 1-9 8.4 8.6 8.6 0 0 1-3.8-.9L3 20.5l1.5-4.6A8.4 8.4 0 1 1 21 11.5z"/></svg>' +
      '</button>';

    var panel = document.createElement('form');
    panel.id = 'fishcare-feedback';
    panel.className = 'ffab-panel';
    panel.hidden = true;
    panel.setAttribute('aria-label', 'Send feedback');
    panel.innerHTML =
      '<h2>Send us feedback</h2>' +
      '<p>Found a mistake, have an idea, or need help? We read every message.</p>' +
      '<textarea name="message" required maxlength="4000" placeholder="Your feedback"></textarea>' +
      '<input type="email" name="email" maxlength="200" placeholder="Your email (optional, for a reply)">' +
      '<input class="ffab-hp" type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true">' +
      '<div class="ffab-status" role="status"></div>' +
      '<div class="ffab-actions">' +
        '<button type="button" class="ffab-cancel">Close</button>' +
        '<button type="submit" class="ffab-send">Send</button>' +
      '</div>';

    document.body.appendChild(wrap);
    document.body.appendChild(panel);

    setupCoral(wrap);

    var toggle = wrap.querySelector('.ffab-feedback');
    var status = panel.querySelector('.ffab-status');
    var send = panel.querySelector('.ffab-send');

    function setOpen(open) {
      panel.hidden = !open;
      toggle.setAttribute('aria-expanded', String(open));
      if (open) panel.querySelector('textarea').focus();
    }
    toggle.addEventListener('click', function () { setOpen(panel.hidden); });
    panel.querySelector('.ffab-cancel').addEventListener('click', function () { setOpen(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !panel.hidden) setOpen(false); });

    panel.addEventListener('submit', function (e) {
      e.preventDefault();
      var message = panel.message.value.trim();
      if (!message) return;
      if (panel._honey.value) { setOpen(false); return; }
      send.disabled = true;
      status.textContent = 'Sending…';
      var email = panel.email.value.trim();
      var payload = {
        _subject: 'FishCare AI feedback',
        _template: 'table',
        _captcha: 'false',
        message: message,
        page: window.location.href
      };
      if (email) { payload.email = email; payload._replyto = email; }
      fetch(FEEDBACK_ENDPOINT, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
        body: JSON.stringify(payload)
      }).then(function (r) { return r.json(); }).then(function (data) {
        if (String(data.success) !== 'true') throw new Error(data.message || 'failed');
        panel.reset();
        status.textContent = 'Thanks! Your feedback was sent.';
        setTimeout(function () { setOpen(false); status.textContent = ''; }, 2500);
      }).catch(function () {
        status.innerHTML = 'Could not send. Please email <a style="color:#7debff" ' +
          'href="mailto:support@fishcareai.com">support@fishcareai.com</a>.';
      }).then(function () { send.disabled = false; });
    });
  }

  function trackBoth(eventName, props) {
    try {
      if (typeof window.gtag === 'function') window.gtag('event', eventName, props || {});
    } catch (e) {}
    try {
      if (window.umami && typeof window.umami.track === 'function') window.umami.track(eventName, props || {});
    } catch (e) {}
  }

  // ── "Ask Coral" chat assistant (visible on mobile + contextual auto-prompt) ─
  function setupCoral(wrap) {
    if (/^\/(?:delete-account|unsubscribe|ai-fish-doctor)(?:\/|$)/.test(window.location.pathname)) return;
    var defaultLabel = PAGE.category === 'health' ? 'AI Fish Doctor'
      : PAGE.category === 'compat' || PAGE.category === 'tools' ? 'AI Tank Help'
      : 'Ask AI Coral';
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'ffab-btn ffab-coral';
    btn.setAttribute('aria-label', defaultLabel + ' — AI aquarium assistant');
    btn.title = defaultLabel;
    btn.innerHTML =
      '<svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">' +
      '<path d="M11 3l2 6 6 2-6 2-2 6-2-6-6-2 6-2zM19 2l.8 2.2L22 5l-2.2.8L19 8l-.8-2.2L16 5l2.2-.8z"/></svg><span>' + defaultLabel + '</span>';
    wrap.insertBefore(btn, wrap.firstChild);

    function drawer() { return document.getElementById('coral-drawer'); }
    function label(text) { btn.querySelector('span').textContent = text; }

    function applyPromptToDrawer(promptText) {
      var d = drawer();
      if (!d || !promptText) return;
      var iframe = d.querySelector('iframe');
      if (iframe) {
        var targetSrc = 'https://coral.fishcareai.com/coral/?embed=1&q=' + encodeURIComponent(promptText);
        if (iframe.src !== targetSrc) iframe.src = targetSrc;
      }
      var existing = d.querySelector('#coral-prompt-tip');
      if (existing) existing.remove();
      var tip = document.createElement('div');
      tip.id = 'coral-prompt-tip';
      tip.innerHTML = '<span>Prompt ready: <strong></strong></span><button type="button">Copy</button>';
      tip.querySelector('strong').textContent = promptText.slice(0, 72) + (promptText.length > 72 ? '…' : '');
      tip.querySelector('button').addEventListener('click', function () {
        var b = this;
        if (navigator.clipboard) {
          navigator.clipboard.writeText(promptText).then(function () {
            b.textContent = 'Copied ✓';
            setTimeout(function () { b.textContent = 'Copy'; }, 1600);
          });
        }
      });
      var bar = d.querySelector('#coral-drawer-bar');
      if (bar && bar.nextSibling) d.insertBefore(tip, bar.nextSibling);
    }

    function openCoral(promptText, source) {
      var d = drawer();
      if (d) {
        if (promptText) applyPromptToDrawer(promptText);
        d.classList.add('open');
        trackBoth('coral_open', { page_path: location.pathname, page_category: PAGE.category, source: source || 'fab' });
        if (window.__fcRevealPwaSave) window.__fcRevealPwaSave('coral_open');
        return;
      }
      if (btn.getAttribute('aria-busy') === 'true') return;
      btn.setAttribute('aria-busy', 'true');
      btn.classList.remove('ffab-coral-fail');
      label('Opening…');
      var s = document.createElement('script');
      s.src = 'https://coral.fishcareai.com/embed/coral-widget.js';
      s.onload = function () {
        btn.removeAttribute('aria-busy');
        label(defaultLabel);
        if (drawer()) openCoral(promptText, source);
      };
      s.onerror = function () {
        s.remove();
        btn.classList.add('ffab-coral-fail');
        btn.removeAttribute('aria-busy');
        label('Unavailable, try again');
      };
      document.body.appendChild(s);
    }

    window.openFishCareCoral = openCoral;
    btn.addEventListener('click', function () { openCoral('', 'fab'); });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && drawer()) drawer().classList.remove('open');
    });
  }

  // ── Contextual Inline Coral Prompt Bar + No-Signup "My Tank" + PWA Save ───
  function setupContextualCoralAndTank() {
    var path = window.location.pathname;
    if (/^\/(?:admin|app|aquarium-app|saltwater-aquarium-app|koi-pond-app|ai-fish-doctor|delete-account|unsubscribe|privacy|terms|disclaimer|contact|about|editorial-policy|affiliate-disclosure)(?:\/|$)/.test(path)) return;
    if (document.getElementById('fc-coral-inline')) return;

    var h1 = document.querySelector('main h1, article h1, .hero h1, h1');
    if (!h1) return;
    var rawTitle = (h1.textContent || '').replace(/\s+/g, ' ').trim();
    var topic = rawTitle.replace(/\s*[:|–—-].*$/, '').replace(/FishCare\s*AI/i, '').trim().slice(0, 48) || 'my aquarium';

    // My Tank localStorage helper
    var TANK_KEY = 'fc_my_tank_v1';
    function readTank() {
      try {
        var obj = JSON.parse(localStorage.getItem(TANK_KEY) || '{}');
        return { species: Array.isArray(obj.species) ? obj.species : [] };
      } catch (e) { return { species: [] }; }
    }
    function saveTank(tank) {
      try { localStorage.setItem(TANK_KEY, JSON.stringify(tank)); } catch (e) {}
    }

    // Guess species label for My Tank on species / compatibility / guide / calculator pages
    var canSaveSpecies = /^(species|compat|guides|tools)$/.test(PAGE.category) && path !== '/' && !/^\/(species|compatibility|guides|tools|calculators)\/?$/.test(path);
    var speciesLabel = topic.replace(/\b(Care Guide|Compatibility|Tank Size|Calculator|Tank Mates|Profile|Guide|Diseases)\b/gi, '').trim();
    if (speciesLabel.length < 3 || speciesLabel.length > 34) canSaveSpecies = false;

    // Context-specific 1-click starter prompts
    var prompts;
    var headline;
    if (PAGE.category === 'health') {
      headline = 'Need help with a sick fish? Ask Coral AI (Free)';
      prompts = [
        'My fish has symptoms like "' + topic + '" — what should I check first?',
        'Give me emergency water change & quarantine steps',
        'Which aquarium medications are safe for plants & snails?'
      ];
    } else if (PAGE.category === 'compat') {
      headline = 'Unsure about tank mates? Ask Coral AI about your tank';
      prompts = [
        'Can ' + topic + ' live peacefully in a community tank?',
        'Best tank mates & minimum tank size for ' + topic,
        'Check my full aquarium stocking & compatibility'
      ];
    } else if (PAGE.type === 'fish_identifier') {
      headline = 'Have a fish photo? Ask Coral AI to identify & check care';
      prompts = [
        'How do I identify this fish from a photo?',
        'Is this species beginner-friendly & community safe?',
        'What tank size & water parameters does it need?'
      ];
    } else if (PAGE.category === 'species' || PAGE.category === 'guides' || PAGE.category === 'tools') {
      headline = 'Questions about ' + topic + '? Ask Coral AI instantly';
      prompts = [
        'Ideal tank size, temp & pH for ' + topic + '?',
        'Best tank mates for ' + topic + '?',
        'Top beginner mistakes to avoid with ' + topic
      ];
    } else {
      headline = 'Meet Coral · Free AI Fish Doctor & Tank Assistant';
      prompts = [
        'Check my fish symptoms or water parameters',
        'Can my fish species live together safely?',
        'Help me plan a beginner freshwater tank'
      ];
    }

    var css = document.createElement('style');
    css.id = 'fc-coral-inline-css';
    css.textContent =
      '.fc-coral-inline{margin:16px auto 20px;max-width:860px;padding:14px 16px;border-radius:16px;' +
      'background:linear-gradient(135deg,rgba(14,165,233,.10),rgba(11,111,164,.06));' +
      'border:1px solid rgba(14,165,233,.28);font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;text-align:left}' +
      '.fc-ci-top{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px;margin-bottom:10px}' +
      '.fc-ci-title{display:flex;align-items:center;gap:7px;font-weight:700;font-size:14px;color:inherit}' +
      '.fc-ci-dot{width:8px;height:8px;border-radius:50%;background:#10b981;box-shadow:0 0 0 3px rgba(16,185,129,.22)}' +
      '.fc-ci-tank-btn{border:1px solid rgba(14,165,233,.4);background:rgba(14,165,233,.12);color:#0369a1;' +
      'border-radius:999px;padding:5px 11px;font:600 12px/1.2 inherit;cursor:pointer;transition:background .15s}' +
      '.fc-ci-tank-btn:hover{background:rgba(14,165,233,.22)}' +
      '.fc-ci-tank-btn.saved{background:#10b981;border-color:#10b981;color:#fff}' +
      '.fc-ci-chips{display:flex;flex-wrap:wrap;gap:7px}' +
      '.fc-ci-chip{border:1px solid rgba(14,165,233,.32);background:#fff;color:#0b3a55;border-radius:999px;' +
      'padding:7px 12px;font:500 12.5px/1.25 inherit;cursor:pointer;transition:transform .12s,border-color .12s,background .12s;text-align:left}' +
      '.fc-ci-chip:hover{border-color:#0ea5e9;background:#f0f9ff;transform:translateY(-1px)}' +
      '.fc-ci-my-tank{margin-top:9px;padding-top:9px;border-top:1px dashed rgba(14,165,233,.25);display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px;font-size:12px}' +
      '.fc-ci-pwa{margin-top:10px;padding:9px 12px;border-radius:12px;background:rgba(16,185,129,.10);border:1px solid rgba(16,185,129,.35);display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px;font-size:12.5px}' +
      '.fc-ci-pwa[hidden]{display:none}' +
      '.fc-ci-pwa button{border:0;border-radius:999px;padding:5px 11px;font:600 12px/1.2 inherit;cursor:pointer}' +
      '.fc-ci-pwa-save{background:#0ea5e9;color:#fff}.fc-ci-pwa-x{background:transparent;color:inherit;opacity:.65}';
    document.head.appendChild(css);

    var box = document.createElement('section');
    box.id = 'fc-coral-inline';
    box.className = 'fc-coral-inline';
    box.setAttribute('aria-label', 'Ask Coral AI Assistant');

    var tank = readTank();
    var alreadySaved = canSaveSpecies && tank.species.indexOf(speciesLabel) !== -1;

    var html =
      '<div class="fc-ci-top">' +
        '<div class="fc-ci-title"><span class="fc-ci-dot" aria-hidden="true"></span><span>' + headline + '</span></div>' +
        (canSaveSpecies
          ? '<button type="button" class="fc-ci-tank-btn' + (alreadySaved ? ' saved' : '') + '" id="fc-add-tank">' +
              (alreadySaved ? '✓ In My Tank' : '+ Save to My Tank') +
            '</button>'
          : '') +
      '</div>' +
      '<div class="fc-ci-chips">' +
        prompts.map(function (q, i) {
          return '<button type="button" class="fc-ci-chip" data-idx="' + i + '">✨ ' + q.replace(/</g, '&lt;') + '</button>';
        }).join('') +
      '</div>' +
      '<div class="fc-ci-my-tank" id="fc-tank-summary" ' + (tank.species.length ? '' : 'hidden') + '></div>' +
      '<div class="fc-ci-pwa" id="fc-pwa-save" hidden>' +
        '<span>📲 <strong>Save FishCare AI</strong> to your Home Screen for 1-tap tank checks &amp; Coral AI</span>' +
        '<div><button type="button" class="fc-ci-pwa-save" id="fc-pwa-btn">Save App</button> <button type="button" class="fc-ci-pwa-x" id="fc-pwa-x" aria-label="Dismiss">✕</button></div>' +
      '</div>';
    box.innerHTML = html;

    // Insert cleanly right after the intro paragraph below H1 (or right after H1's header container)
    var anchor = h1.parentElement && /HEADER|DIV|SECTION/.test(h1.parentElement.tagName) && h1.parentElement.children.length <= 5
      ? h1.parentElement
      : h1;
    if (anchor.parentNode) anchor.parentNode.insertBefore(box, anchor.nextSibling);

    function renderTankSummary() {
      var cur = readTank();
      var el = box.querySelector('#fc-tank-summary');
      if (!el) return;
      if (!cur.species.length) { el.hidden = true; return; }
      el.hidden = false;
      el.innerHTML =
        '<span>🐠 <strong>My Tank (' + cur.species.length + '):</strong> ' + cur.species.join(', ').replace(/</g, '&lt;') + '</span>' +
        '<button type="button" class="fc-ci-tank-btn" id="fc-check-tank-ai">Ask Coral to check my tank →</button>';
      el.querySelector('#fc-check-tank-ai').addEventListener('click', function () {
        var q = 'Check compatibility, minimum tank size, and water parameters for my tank: ' + cur.species.join(', ');
        trackBoth('coral_my_tank_check', { species_count: cur.species.length });
        if (window.openFishCareCoral) window.openFishCareCoral(q, 'my_tank');
      });
    }
    renderTankSummary();

    Array.prototype.forEach.call(box.querySelectorAll('.fc-ci-chip'), function (chip) {
      chip.addEventListener('click', function () {
        var idx = parseInt(chip.getAttribute('data-idx'), 10) || 0;
        var q = prompts[idx] || '';
        trackBoth('coral_inline_prompt_click', { page_category: PAGE.category, prompt_idx: idx });
        if (window.openFishCareCoral) window.openFishCareCoral(q, 'inline_chip');
      });
    });

    var addBtn = box.querySelector('#fc-add-tank');
    if (addBtn) {
      addBtn.addEventListener('click', function () {
        var cur = readTank();
        var i = cur.species.indexOf(speciesLabel);
        if (i === -1) {
          cur.species.push(speciesLabel);
          if (cur.species.length > 12) cur.species.shift();
          saveTank(cur);
          addBtn.classList.add('saved');
          addBtn.textContent = '✓ In My Tank';
          trackBoth('tank_add_species', { species: speciesLabel, count: cur.species.length });
          revealPwaSave('tank_add');
        } else {
          cur.species.splice(i, 1);
          saveTank(cur);
          addBtn.classList.remove('saved');
          addBtn.textContent = '+ Save to My Tank';
        }
        renderTankSummary();
      });
    }

    // Non-intrusive post-action PWA Save Card (3x dedup: standalone / saved / 14d snooze)
    var deferredPrompt = null;
    window.addEventListener('beforeinstallprompt', function (e) { e.preventDefault(); deferredPrompt = e; });
    window.addEventListener('appinstalled', function () {
      try { localStorage.setItem('fc_a2hs_saved_v1', '1'); } catch (e) {}
      trackBoth('pwa_installed', { source: 'browser' });
    });
    function isStandalone() {
      return Boolean(window.navigator.standalone) || (window.matchMedia && window.matchMedia('(display-mode: standalone)').matches);
    }
    if (isStandalone()) {
      try {
        if (!sessionStorage.getItem('fc_pwa_launch')) {
          sessionStorage.setItem('fc_pwa_launch', '1');
          trackBoth('pwa_launch', { page_category: PAGE.category });
        }
      } catch (e) {}
    }
    function revealPwaSave(trigger) {
      try {
        if (isStandalone()) return;
        if (localStorage.getItem('fc_a2hs_saved_v1') === '1') return;
        if (Number(localStorage.getItem('fc_a2hs_snooze_v1') || '0') > Date.now()) return;
      } catch (e) {}
      var pwaEl = box.querySelector('#fc-pwa-save');
      if (!pwaEl || !pwaEl.hidden) return;
      pwaEl.hidden = false;
      trackBoth('a2hs_shown', { trigger: trigger, page_category: PAGE.category });
    }
    window.__fcRevealPwaSave = revealPwaSave;

    var pwaBtn = box.querySelector('#fc-pwa-btn');
    var pwaX = box.querySelector('#fc-pwa-x');
    if (pwaBtn) {
      pwaBtn.addEventListener('click', function () {
        trackBoth('a2hs_install_click', { mode: deferredPrompt ? 'native' : 'guide' });
        if (deferredPrompt) {
          var ev = deferredPrompt; deferredPrompt = null;
          ev.prompt();
          ev.userChoice.then(function (c) {
            trackBoth('a2hs_install_outcome', { outcome: c.outcome });
            if (c.outcome === 'accepted') {
              try { localStorage.setItem('fc_a2hs_saved_v1', '1'); } catch (e) {}
              box.querySelector('#fc-pwa-save').innerHTML = '<span>✨ <strong>Saved!</strong> FishCare AI is now 1 tap away on your Home Screen.</span>';
            }
          });
        } else {
          try { localStorage.setItem('fc_a2hs_saved_v1', '1'); } catch (e) {}
          box.querySelector('#fc-pwa-save').innerHTML = '<span>📲 In Safari/Chrome, tap <strong>Share ⎙ → Add to Home Screen</strong> (or press <strong>⌘D / Ctrl+D</strong>).</span>';
        }
      });
    }
    if (pwaX) {
      pwaX.addEventListener('click', function () {
        try { localStorage.setItem('fc_a2hs_snooze_v1', String(Date.now() + 14 * 864e5)); } catch (e) {}
        trackBoth('a2hs_dismissed', { page_category: PAGE.category });
        box.querySelector('#fc-pwa-save').hidden = true;
      });
    }
  }

  function init() {
    setupFloatingActions();
    setupContextualCoralAndTank();
    if (globalChromeEnabled()) {
      setupGlobalNavigation();
      setupGlobalFooter();
      setupMobileNavigation();
      addLegalLinks();
    } else {
      if (chromeMode() === 'nav') {
        setupGlobalNavigation();
        setupMobileNavigation();
      }
      setupGlobalFooter();
    }
    ensureContentSchema();
    initConsent();
    // Pages with their own app card, sticky bar and shopping boxes (care-actions.js).
    // app-cta.js reads the context and skips its app boxes there.
    var pathKey = location.pathname.replace(/(?:index\.html)?\/?$/, '');
    var context = {
      '/guides': 'guides', '/guides/betta-fish-care': 'betta',
      '/tools': 'tools', '/tools/water-parameter-checker': 'water',
      '/compatibility': 'compatibility', '/compatibility/betta-fish-and-goldfish': 'pair',
      '/fish-health': 'health', '/fish-health/betta-fish-black-spots': 'spots'
    }[pathKey];
    if (/^\/identify\/(reef|florida|gulf-of-mexico)-fish-identification$/.test(pathKey)) context = 'field';
    if (!context) {
      setupAppBanner();
    } else if (!document.body.getAttribute('data-fc-context')) {
      document.body.setAttribute('data-fc-context', context);
      var css = document.createElement('link');
      css.rel = 'stylesheet';
      css.href = '/assets/care-actions.css?v=20261219a';
      document.head.appendChild(css);
      var script = document.createElement('script');
      script.setAttribute('data-context', context);
      script.src = '/assets/care-actions.js?v=20261219a';
      script.onerror = setupAppBanner;
      document.body.appendChild(script);
    }
    registerServiceWorker();
  }

  // Makes the site installable (PWA) and serves /offline.html when a page
  // can't load. sw.js only intercepts failed navigations, so it is safe for
  // the proxied /species, /fish-health and /identify apps too.
  function registerServiceWorker() {
    if (!('serviceWorker' in navigator) || location.hostname !== 'www.fishcareai.com') return;
    var register = function () {
      navigator.serviceWorker.register('/sw.js').catch(function () {});
    };
    // The Next.js apps inject this script after the load event has fired.
    if (document.readyState === 'complete') register();
    else window.addEventListener('load', register);
  }

  // The script is normally deferred, but it is also injected after load by the
  // Next.js apps behind /species and /fish-health, where DOMContentLoaded has
  // already fired.
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
