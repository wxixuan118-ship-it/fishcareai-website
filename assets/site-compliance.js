(function () {
  'use strict';

  var ADSENSE_CLIENT   = 'ca-pub-6697313643773879';
  var CLARITY_PROJECT_ID = 'xqyo3mgsli';

  // ── Single source of truth for all navigation items ───────────────────────
  var NAV_ITEMS = [
    { label: 'Home',          href: '/',                                    section: 'home' },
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
  // No ads, GA4, Clarity or Umami for our own browsers and tools. Open any page
  // once with ?noads=1 to mark a browser (?noads=0 undoes it). Scripts and
  // Claude's built-in browser are recognised without it. Keep every ad script,
  // whatever the network, behind OWN_VISIT: one placed directly in a page's
  // HTML (as the homepage once had) would bypass this check.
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
    box.textContent = noAdsParam === '1' ? 'Ads and analytics are off in this browser.'
      : 'Ads and analytics are back to normal in this browser.';
    document.body.appendChild(box);
    setTimeout(function () { if (box.parentNode) box.parentNode.removeChild(box); }, 6000);
  }
  if (document.body) confirmNoAds();
  else document.addEventListener('DOMContentLoaded', confirmNoAds);

  // ── Analytics / Ads ───────────────────────────────────────────────────────
  window.dataLayer = window.dataLayer || [];
  window.gtag = window.gtag || function () { window.dataLayer.push(arguments); };
  // Consent Mode defaults. Analytics is denied everywhere until the visitor
  // accepts. Ad signals are denied by default only in the EEA, UK and
  // Switzerland, where Google's certified CMP (TCF v2.2) asks first; elsewhere
  // ads are allowed until the visitor declines in the site banner.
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

  // Ads are not gated on the site's own banner. In the EEA, UK and
  // Switzerland, Google's certified consent message (AdSense > Privacy &
  // messaging, IAB TCF v2.2) collects ad consent when adsbygoogle.js loads.
  // A visitor who declined in the site banner gets non-personalised ads.
  // Switched off 2026-12-17: the AdSense account was closed. While this is
  // false no ad script, slot or Google consent message loads on any page.
  var ADS_ENABLED = false;
  function enableAds() {
    if (!ADS_ENABLED || OWN_VISIT) return;
    if (document.documentElement.dataset.adsenseContent !== 'true') return;
    if (readConsent() === 'denied') {
      (window.adsbygoogle = window.adsbygoogle || []).requestNonPersonalizedAds = 1;
    }
    // Content gate: never serve ads on a thin page, whatever the account says.
    var main = document.querySelector('main') || document.body;
    var bodyWords = (main.textContent || '').trim().split(/\s+/).filter(Boolean).length;
    if (bodyWords < 650) return;
    setupAdLayout();
    insertHeaderAd();
    insertTopAd();
    insertEndAd();
    // Some pages (the homepage) already include adsbygoogle.js in their HTML.
    if (document.querySelector('script[src*="pagead2.googlesyndication.com/pagead/js/adsbygoogle.js"]')) return;
    loadScript(
      'https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=' + ADSENSE_CLIENT,
      'fishcare-adsense', { crossorigin: 'anonymous' }
    );
  }

  // Ad layout. AdSense (Auto ads) is set to: bottom anchor, side rails, and a
  // few in-page banners (max 6, 730px apart; no vignettes, auto multiplex or
  // intent-driven links; one manual multiplex closes long articles). In-page ads get a labelled, spaced-out slot so they
  // read as a break between sections, not part of the text; unfilled slots
  // collapse. The bottom anchor pushes the app bar and floating buttons up.
  function setupAdLayout() {
    if (document.getElementById('fishcare-ad-layout-css')) return;
    var css = document.createElement('style');
    css.id = 'fishcare-ad-layout-css';
    var slot = '.google-auto-placed';
    css.textContent =
      ':root{--fc-anchor-h:0px}' +
      slot + '{clear:both;display:block;width:100%;max-width:100%;box-sizing:border-box;position:relative;' +
      'margin:2.75rem auto!important;padding:1.9rem 0 1.1rem!important;text-align:center;' +
      'border-top:1px solid rgba(128,140,160,.22);border-bottom:1px solid rgba(128,140,160,.22)}' +
      slot + '::before{content:"Advertisement";position:absolute;top:.65rem;left:0;right:0;' +
      'font:600 10.5px/1 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;' +
      'letter-spacing:.12em;text-transform:uppercase;color:rgba(128,140,160,.9)}' +
      // Vertical margins only: on phones Google gives full-width ads a negative
      // left margin to line them up with the screen. Overriding it pushed the ad
      // past the right edge and made the page scroll sideways.
      slot + ' ins.adsbygoogle{margin-top:0!important;margin-bottom:0!important}' +
      slot + ' ins.adsbygoogle:not([data-ad-status]){min-height:250px}' +
      slot + ':has(ins.adsbygoogle[data-ad-status="unfilled"]){display:none!important}' +
      '.fc-top-ad{clear:both;display:block;box-sizing:border-box;position:relative;text-align:center;margin:1.5rem auto 1.75rem;' +
      'padding:1.45rem 0 .7rem;border-top:1px solid rgba(128,140,160,.22);border-bottom:1px solid rgba(128,140,160,.22)}' +
      '.fc-top-ad::before{content:"Advertisement";position:absolute;top:.45rem;left:0;right:0;' +
      'font:600 10px/1 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;' +
      'letter-spacing:.12em;text-transform:uppercase;color:rgba(128,140,160,.9)}' +
      '.fc-top-ad ins.adsbygoogle{display:inline-block;margin:0 auto;vertical-align:top}' +
      '.fc-top-ad:has(ins.adsbygoogle[data-ad-status="unfilled"]){display:none!important}' +
      '@media print{.fc-top-ad{display:none!important}}' +
      '.fc-end-ad{clear:both;display:block;box-sizing:border-box;position:relative;width:100%;margin:3rem auto 1.5rem;' +
      'padding:1.9rem 0 1rem;border-top:1px solid rgba(128,140,160,.22)}' +
      '.fc-end-ad::before{content:"Sponsored";position:absolute;top:.65rem;left:0;right:0;text-align:center;' +
      'font:600 10.5px/1 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;' +
      'letter-spacing:.12em;text-transform:uppercase;color:rgba(128,140,160,.9)}' +
      '.fc-end-ad:has(ins.adsbygoogle[data-ad-status="unfilled"]){display:none!important}' +
      '@media print{.fc-end-ad{display:none!important}}' +
      '.fc-header-ad{display:block;box-sizing:border-box;position:relative;width:100%;text-align:center;' +
      'padding:1.35rem 0 .75rem;margin:0;clear:both;border-bottom:1px solid rgba(128,140,160,.18)}' +
      '.fc-header-ad::before{content:"Advertisement";position:absolute;top:.4rem;left:0;right:0;' +
      'font:600 10px/1 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif;' +
      'letter-spacing:.12em;text-transform:uppercase;color:rgba(128,140,160,.9)}' +
      '.fc-header-ad ins.adsbygoogle{display:inline-block;vertical-align:top}' +
      '.fc-header-ad:has(ins.adsbygoogle[data-ad-status="unfilled"]){display:none!important}' +
      '@media (max-width:1023px){.fc-header-ad{display:none!important}}' +
      '@media print{.fc-header-ad{display:none!important}}' +
      'html.fc-left-rail #fishcare-app-bar.fcab-desktop{display:none!important}' +
      '#fishcare-app-bar,#fishcare-fab,#fishcare-feedback.ffab-panel,#fc-consent{' +
      'translate:0 calc(-1 * var(--fc-anchor-h));transition:translate .25s ease}' +
      // No stacked ads. Auto ads also drops slots inside the footer, after it,
      // between hidden blocks and right next to our own banners, where no
      // content separates them (three in a row, seen 2026-12-13). These rules
      // exist before the slot does, so it has no width and is not filled.
      'footer ' + slot + ',body>footer~' + slot + ',' + slot + '+' + slot + ',' +
      '.fc-header-ad+' + slot + ',.fc-top-ad+' + slot + ',.fc-end-ad+' + slot + ',' +
      '.hide+' + slot + '{display:none!important}' +
      // The multiplex already closes the article: no second ad before the footer.
      'main:has(.fc-end-ad)~' + slot + '{display:none!important}' +
      '@media print{' + slot + '{display:none!important}}';
    document.head.appendChild(css);
    trackAnchorAd();
  }

  // Desktop header banner (ad unit "fishcareai-desktop-header"): one 728x90
  // strip between the site nav and the page's title area, on screens 1024px
  // and wider only. Phones keep just the in-content banner below the intro.
  var HEADER_AD_SLOT = '3685811054';
  function insertHeaderAd() {
    if (window.innerWidth < 1024 || document.querySelector('.fc-header-ad')) return false;
    // No ad before the H1: the strip goes right under the page's title band
    // (hero), on the reading surface. Pages without a title band, or with a
    // very tall one, get the in-content banner instead (see insertTopAd).
    var h1 = document.querySelector('h1');
    if (!h1) return false;
    var band = h1.closest('.hero,.guide-hero,.guide-photo-hero,.sp-hero,.wiki-hero,body>header,main>header,main>section:first-child');
    if (!band || !band.parentNode) return false;
    var r = band.getBoundingClientRect();
    if (r.height > 1100 || !band.nextElementSibling) return false;
    var box = document.createElement('div');
    box.className = 'fc-header-ad fc-header-ad--below';
    box.style.minHeight = 'calc(90px + 2.1rem)';
    box.innerHTML = '<ins class="adsbygoogle" style="display:inline-block;width:728px;height:90px"' +
      ' data-ad-client="' + ADSENSE_CLIENT + '" data-ad-slot="' + HEADER_AD_SLOT + '" data-full-width-responsive="false"></ins>';
    band.parentNode.insertBefore(box, band.nextSibling);
    (window.adsbygoogle = window.adsbygoogle || []).push({});
    return true;
  }

  // Top-of-content banner (ad unit "fishcareai-top-banner"). One fixed-size
  // slot right after the first real intro paragraph of <main>: never above
  // the title, never in front of a calculator or table, and its height is
  // reserved so the text does not jump when the ad arrives. The size is
  // picked from the column width: 728x90, 468x60, or 320x100 on phones.
  // Pages without an intro paragraph use the fallback below.
  var TOP_AD_SLOT = '2226097566';
  function insertTopAd() {
    if (document.querySelector('.fc-top-ad')) return;
    // Desktop gets the banner under the title band instead; this one is its
    // fallback there (pages with no title band), so it is still one ad.
    if (window.innerWidth >= 1024 && document.querySelector('.fc-header-ad')) return;
    var main = document.querySelector('main');
    if (!main) return;
    var ps = main.querySelectorAll('p');
    var h1El = document.querySelector('h1');
    var h1Bottom = h1El ? h1El.getBoundingClientRect().bottom + window.scrollY : 0;
    var target = null;
    for (var i = 0; i < ps.length && i < 40; i++) {
      var p = ps[i];
      if (p.closest('nav,table,li,blockquote,aside,details,form,figure,header,footer,[role="tablist"],.calc,.card-grid,.faq,.sharecite,[class*="cta"],[class*="partner"],[class*="shop"],[class*="affiliate"],[class*="buy"]')) continue;
      var words = (p.textContent || '').trim().split(/\s+/).length;
      if (words < 25) continue;
      var top = p.getBoundingClientRect().top + window.scrollY;
      if (top > 2600) return; // no intro near the top: leave it to Auto ads
      if (h1Bottom && top < h1Bottom) continue; // never above the page title
      target = p;
      break;
    }
    // Fallback for pages that open with cards or tables instead of an intro
    // paragraph (e.g. compatibility hubs): after the first content block
    // that sits directly in <main>, as long as more content follows it.
    if (!target) {
      var skip = /cta|partner|shop|affiliate|buy|calc|faq|sharecite|back-link|breadcrumb/i;
      for (var k = 0; k < main.children.length && k < 8; k++) {
        var el = main.children[k];
        if (!/^(SECTION|DIV|ARTICLE)$/.test(el.tagName) || skip.test(el.className || '')) continue;
        if (el.querySelector('form,input,select,button')) continue;
        if (el.getBoundingClientRect().height < 80) continue;
        if (h1Bottom && el.getBoundingClientRect().bottom + window.scrollY < h1Bottom) continue; // never above the page title
        if (el.getBoundingClientRect().top + window.scrollY > 2600) return;
        var next = el.nextElementSibling;
        if (!next) return;
        if (skip.test(next.className || '')) continue; // never right above a promo box
        target = el;
        break;
      }
    }
    if (!target) return;
    var w = target.parentNode.getBoundingClientRect().width;
    var size = w >= 728 ? [728, 90] : w >= 468 ? [468, 60] : w >= 320 ? [320, 100] : null;
    if (!size) return;
    var box = document.createElement('div');
    box.className = 'fc-top-ad';
    box.style.minHeight = 'calc(' + size[1] + 'px + 2.15rem)';
    // Fixed size, pinned inline: without display:inline-block in the style
    // attribute and full-width-responsive off, AdSense stretches the slot to a
    // full-width square (375x375) on phones.
    box.innerHTML = '<ins class="adsbygoogle" style="display:inline-block;width:' + size[0] + 'px;height:' + size[1] + 'px"' +
      ' data-ad-client="' + ADSENSE_CLIENT + '" data-ad-slot="' + TOP_AD_SLOT + '" data-full-width-responsive="false"></ins>';
    target.parentNode.insertBefore(box, target.nextSibling);
    (window.adsbygoogle = window.adsbygoogle || []).push({});
  }

  // End-of-article multiplex (ad unit "fishcareai-end-multiplex"): one grid
  // of sponsored links as the last block of <main>, after the article, its
  // FAQ and the site's own "Keep reading" links, so it only shows to readers
  // who have finished. Long pages only, so it never sits near the top ad.
  var END_AD_SLOT = '9006363997';
  function insertEndAd() {
    if (document.querySelector('.fc-end-ad')) return;
    var main = document.querySelector('main');
    if (!main) return;
    if (main.getBoundingClientRect().height < window.innerHeight * 2.5) return;
    var box = document.createElement('div');
    box.className = 'fc-end-ad';
    box.innerHTML = '<ins class="adsbygoogle" style="display:block" data-ad-format="autorelaxed"' +
      ' data-ad-client="' + ADSENSE_CLIENT + '" data-ad-slot="' + END_AD_SLOT + '"></ins>';
    main.appendChild(box);
    (window.adsbygoogle = window.adsbygoogle || []).push({});
  }

  function trackAnchorAd() {
    if (!window.MutationObserver || !document.body) return;
    var root = document.documentElement;
    var last = -1, queued = false;
    function measure() {
      queued = false;
      var h = 0;
      var a = document.querySelector('ins.adsbygoogle[data-anchor-status="displayed"]');
      if (a && a.getAttribute('data-anchor-shown') !== 'false') {
        var r = a.getBoundingClientRect();
        if (r.height > 0 && r.bottom >= window.innerHeight - 4) h = Math.round(r.height);
      }
      if (h !== last) { last = h; root.style.setProperty('--fc-anchor-h', h + 'px'); }
      // A displayed left side rail sits where the desktop QR card is.
      var leftRail = false;
      Array.prototype.forEach.call(document.querySelectorAll('ins.adsbygoogle'), function (el) {
        if (el === a || leftRail) return;
        var r = el.getBoundingClientRect();
        if (r.height > 200 && r.width > 0 && r.left < 340 &&
            getComputedStyle(el).position === 'fixed' && getComputedStyle(el).display !== 'none') leftRail = true;
      });
      root.classList.toggle('fc-left-rail', leftRail);
    }
    function schedule() {
      if (queued) return;
      queued = true;
      (window.requestAnimationFrame || setTimeout)(measure);
    }
    new MutationObserver(schedule).observe(document.body, {
      childList: true, subtree: true, attributes: true,
      attributeFilter: ['data-anchor-status', 'data-anchor-shown', 'style']
    });
    window.addEventListener('resize', schedule);
  }

  // ── Consent management ────────────────────────────────────────────────────
  // Two sources of consent, never both shown to one visitor:
  //  * EEA/UK/Switzerland on pages with ads: Google's certified CMP (TCF
  //    v2.2) asks. Ads follow the TC string; analytics follows TCF purposes
  //    1 (store information) and 8 (measure content performance). The site
  //    banner is not shown. Stored as "tcf-granted" / "tcf-denied".
  //  * Everyone else (and EEA visitors on pages without ads, where Google's
  //    CMP does not load): the site banner. "granted" turns analytics on;
  //    "denied" keeps analytics off and asks for non-personalised ads.
  // Nothing is pre-ticked.
  var CONSENT_KEY = 'fc_consent_v1';
  var TCF_WAIT_MS = 4000;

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

  // Site-banner choice: covers analytics and (outside TCF) ad signals.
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
    else (window.adsbygoogle = window.adsbygoogle || []).requestNonPersonalizedAds = 1;
    hideConsent();
  }

  // TCF choice: analytics only. Ads read the TC string themselves.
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

  // Calls back once with true when Google's CMP is present and GDPR applies
  // to this visitor, false otherwise (no CMP within TCF_WAIT_MS, or GDPR does
  // not apply). Keeps listening for later TCF choices.
  function watchTcf(cb) {
    var decided = false, waited = 0;
    function once(v) { if (!decided) { decided = true; cb(v); } }
    function listen() {
      try {
        window.__tcfapi('addEventListener', 2, function (tc, ok) {
          if (!ok || !tc || tc.gdprApplies === false) { once(false); return; }
          if (tc.gdprApplies !== true) return;
          once(true);
          if (tc.eventStatus === 'tcloaded' || tc.eventStatus === 'useractioncomplete') {
            var p = (tc.purpose && tc.purpose.consents) || {};
            var granted = !!(p[1] && p[8]);
            storeConsent(granted ? 'tcf-granted' : 'tcf-denied');
            applyAnalyticsConsent(granted);
          }
        });
      } catch (e) { once(false); }
    }
    (function poll() {
      if (typeof window.__tcfapi === 'function') { listen(); return; }
      if (waited >= TCF_WAIT_MS) { once(false); return; }
      waited += 250;
      setTimeout(poll, 250);
    })();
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
    box.innerHTML = (ADS_ENABLED
      ? '<p>Optional cookies for analytics and personalised ads. Decline keeps analytics off and ads non-personalised. '
      : '<p>Optional cookies for analytics. Decline keeps analytics off. ') + '<a href="/privacy/">Privacy</a></p>'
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
    enableAds();
    // Google's CMP only loads with the ad script, so only wait for it then.
    var adsOnPage = !!document.querySelector('script[src*="pagead2.googlesyndication.com/pagead/js/adsbygoogle.js"]');
    var choice = readConsent();
    if (choice === 'granted') applyConsent(true);
    else if (choice === 'denied') applyConsent(false);
    else if (choice === 'tcf-granted' || choice === 'tcf-denied') {
      // Earlier TCF choice: honour it now; Google's CMP re-reports it (or a
      // changed one) on pages where it loads.
      applyAnalyticsConsent(choice === 'tcf-granted');
      watchTcf(function () {});
    } else if (adsOnPage) {
      // Google's CMP knows the visitor's region from the IP address.
      watchTcf(function (tcfApplies) { if (!tcfApplies && !readConsent()) bannerOrDefault(); });
    } else {
      bannerOrDefault();
    }
  }

  // Outside the EEA, UK and Switzerland there is no site banner: analytics
  // runs by default and ads stay personalised. The choice can still be
  // changed from the privacy page ("cookie settings"), and a stored Decline
  // is always honoured. Where Google's CMP has not answered (pages without
  // ads), the device time zone decides; an unknown zone keeps the banner.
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
    var choice = readConsent() || '';
    if (choice.indexOf('tcf-') === 0 && window.googlefc) {
      window.googlefc.callbackQueue = window.googlefc.callbackQueue || [];
      window.googlefc.callbackQueue.push(function () { window.googlefc.showRevocationMessage(); });
      return;
    }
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
        source: APP_SOURCE, cta_text: 'Get it free'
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
    if (/^\/(fish-health|aquarium-fish-diseases)\//.test(path) || /(symptom|treatment|disease|ich-|fin-rot)/.test(path)) return 'Free health check for a sick fish';
    if (/^\/compatibility\//.test(path) || /tank-mates|stocking|compatib/.test(path)) return 'Ask FishCare about your own tank';
    if (/koi|pond/.test(path)) return 'Koi feeding by water temperature &amp; pond reminders';
    if (/saltwater|reef|marine|tang|clownfish|grouper|firefish|goby|damsel|lionfish|wrasse/.test(path)) return 'Chart alkalinity, calcium &amp; salinity';
    if (/cycle|cycling|new-tank|set-up-a-fish-tank/.test(path)) return 'Log ammonia, nitrite &amp; nitrate as you cycle';
    if (/(^|[\/-])water|nitrate|ammonia|nitrite|cloudy|-ph(\/|-|$)|aquarium-log|black-beard-algae|rid-of-algae/.test(path)) return 'Snap a test strip, see what it means';
    if (/^\/aquascaping\//.test(path)) return 'Free care plan for your first tank';
    if (/^\/(guides|species|tools|calculators|tank-sizes|tanks)\//.test(path)) return 'Free care plan &amp; reminders for your first tank';
    return 'Free health checks &amp; reminders';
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
        '<a class="fcab-cta fcab-link" href="' + href + '" target="_blank" rel="noopener">Get it free</a>' +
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
    // is answered (and hides if the consent box opens later). On pages with
    // ads it appears later (a third of the way down, at most ~3 screens), and on phones it tucks
    // away while the visitor scrolls down to read, coming back on scroll-up
    // and near the end of the page, so bar + anchor ad don't cover the text.
    var root = document.documentElement;
    var adsPage = root.dataset.adsenseContent === 'true';
    var mobile = platform !== 'desktop';
    if (adsPage && mobile) root.classList.add('fcab-compact');
    function threshold() {
      if (!adsPage) return 400;
      // A third of the way down, but never later than about three screens.
      var depth = (root.scrollHeight - window.innerHeight) * 0.33;
      return Math.max(400, Math.min(depth, window.innerHeight * 3));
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
      setTimeout(maybeShow, 4000);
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
      '#fishcare-fab .ffab-coffee{background:#FFDD00;color:#000;font-size:24px}' +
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
      '@media(max-width:620px){#fishcare-fab{right:10px;bottom:14px;gap:8px}#fishcare-fab .ffab-coffee{display:none}#fishcare-fab .ffab-btn{width:40px;height:40px;opacity:.88}' +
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

  function init() {
    setupFloatingActions();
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
    setupAppBanner();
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
