/* Trajekt site script (2026). Mega menu, measurement, feed-audit form.
   Measurement note: GA4 (G-VV5KEK1JLX) is loaded through GTM-WCT2PCQT, while the page-level
   gtag (GT-M3KMQZWH) routes to Google Ads. So every event is pushed to the GTM dataLayer (for GA4,
   via a GTM event tag) AND sent with gtag (for Ads). GTM also reads gtag calls, whatever their send_to,
   and its GA4 tag fires on the event names we use. So the Ads copy must have its own name (ads_ prefix):
   with the same name every site event reached GA4 twice (measured on the live site, 20 Dec 2026). */
(function () {
  var dl = (window.dataLayer = window.dataLayer || []);
  var ADS_ID = 'AW-16511670068';
  var ADS_AUDIT = 'AW-16511670068/B1gUCPqJytAdELSusME9'; /* Google Ads conversion "Audit request" (GBP 50, count one) */
  function track(name, params) {
    params = params || {};
    var eid = params.event_id; delete params.event_id;   /* Meta only: the server sends the same lead with this id */
    params.page_path = location.pathname;
    try { dl.push(Object.assign({ event: name }, params)); } catch (e) {}
    try {
      if (typeof window.gtag === 'function') {
        window.gtag('event', 'ads_' + name, Object.assign({}, params, { send_to: ADS_ID }));
        if (name === 'generate_lead') window.gtag('event', 'conversion', { send_to: ADS_AUDIT, value: 50, currency: 'GBP' });
      }
    } catch (e) {}
    try { metaEvent(name, params, eid); } catch (e) {}
  }
  window.trajektTrack = track;

  /* ── Consent (UK PECR) + Meta pixel ──
     Consent Mode v2 defaults are set in <head> by build.py (denied until the visitor chooses).
     The choice is a cookie on .trajekt.co.uk so the app subdomain can honour it too.
     The Meta pixel loads only after Accept, and only once META_PIXEL_ID is filled in. */
  var META_PIXEL_ID = '2356115801905432';
  var CONSENT_COOKIE = 'tj_consent';
  function readConsent() { var m = document.cookie.match(/(?:^|; )tj_consent=([^;]+)/); return m ? m[1] : null; }
  function writeConsent(v) {
    var dom = /(^|\.)trajekt\.co\.uk$/.test(location.hostname) ? '; domain=.trajekt.co.uk' : '';
    document.cookie = CONSENT_COOKIE + '=' + v + '; max-age=15552000; path=/; SameSite=Lax' + dom + (location.protocol === 'https:' ? '; Secure' : '');
  }
  function granted() { return readConsent() === 'granted'; }
  function loadPixel() {
    if (!META_PIXEL_ID || window.fbq) return;
    /* Meta's standard base code */
    !function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};
    if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;
    s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');
    window.fbq('init', META_PIXEL_ID);
    window.fbq('track', 'PageView');
  }
  function scoreBand(s) { s = Number(s); if (!isFinite(s) || s <= 0) return ''; return s < 50 ? 'under_50' : s < 70 ? '50_69' : '70_plus'; }
  /* site event -> Meta event. Standard events where one fits, custom events otherwise. */
  function metaEvent(name, p, eid) {
    if (!window.fbq || !granted()) return;
    var id = eid || (name + '.' + Date.now().toString(36) + '.' + Math.random().toString(36).slice(2, 8)); /* eventID: Meta dedupes the pixel and server copies on it */
    var opt = { eventID: id };
    if (name === 'generate_lead') window.fbq('track', 'Lead', { content_name: p.service || p.tool || 'audit', content_category: p.vertical || '', score_band: scoreBand(p.avg_score) }, opt);
    else if (name === 'booking_click') window.fbq('track', 'Schedule', {}, opt);
    else if (name === 'tool_use' && p.tool === 'feed_check') window.fbq('trackCustom', 'FeedCheck', { score: Number(p.avg_score) || 0, score_band: scoreBand(p.avg_score), items: Number(p.items) || 0, source: p.matched || '' }, opt);
    else if (name === 'tool_use') window.fbq('trackCustom', 'ToolUse', { tool: p.tool || '' }, opt);
    else if (name === 'sign_up_click') window.fbq('trackCustom', 'SignUpClick', { tool: p.tool || '' }, opt);
    else if (name === 'audit_cta_click') window.fbq('trackCustom', 'AuditClick', {}, opt);
    else if (name === 'audit_form_start') window.fbq('trackCustom', 'AuditFormStart', {}, opt);
  }
  function applyConsent(v, fromUser) {
    var g = v === 'granted' ? 'granted' : 'denied';
    if (typeof window.gtag === 'function') window.gtag('consent', 'update', { ad_storage: g, ad_user_data: g, ad_personalization: g, analytics_storage: g });
    if (fromUser) { writeConsent(g); try { dl.push({ event: 'consent_update', consent: g }); } catch (e) {} }
    if (g === 'granted') loadPixel();
    else if (window.fbq) window.fbq('consent', 'revoke');
  }
  function consentBanner() {
    var old = document.getElementById('cc'); if (old) old.remove();
    var el = document.createElement('div');
    el.id = 'cc'; el.className = 'cc'; el.setAttribute('role', 'dialog'); el.setAttribute('aria-label', 'Cookie choices');
    el.innerHTML = '<p><strong>Cookies, your choice.</strong> We would like to use analytics and advertising cookies from Google and Meta to see what works and to show our ads to people who have visited. Nothing runs until you choose. <a href="/privacy#cookies">Details</a></p>'
      + '<div class="cc-b"><button type="button" class="btn btn-outline" data-cc="denied">Reject</button><button type="button" class="btn btn-primary" data-cc="granted">Accept</button></div>';
    el.addEventListener('click', function (e) {
      var b = e.target.closest ? e.target.closest('[data-cc]') : null; if (!b) return;
      applyConsent(b.getAttribute('data-cc'), true); el.remove();
    });
    document.body.appendChild(el);
  }
  (function initConsent() {
    var c = readConsent();
    if (c) applyConsent(c, false); else consentBanner();
    document.addEventListener('click', function (e) {
      var a = e.target.closest ? e.target.closest('[data-cookie-settings]') : null; if (!a) return;
      e.preventDefault(); consentBanner();
    });
  })();

  /* ── Mobile drawer ── */
  var burger = document.getElementById('nav-burger'), drawer = document.getElementById('nav-drawer');
  function setDrawer(open) {
    if (!burger || !drawer) return;
    drawer.classList.toggle('open', open); burger.classList.toggle('open', open);
    burger.setAttribute('aria-expanded', String(open)); document.body.style.overflow = open ? 'hidden' : '';
  }
  if (burger && drawer) {
    burger.addEventListener('click', function (e) { e.stopPropagation(); setDrawer(!drawer.classList.contains('open')); });
    drawer.querySelectorAll('a').forEach(function (a) { a.addEventListener('click', function () { setDrawer(false); }); });
    document.addEventListener('click', function (e) { if (drawer.classList.contains('open') && !drawer.contains(e.target) && !burger.contains(e.target)) setDrawer(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') setDrawer(false); });
  }

  /* ── Mega menu: click/tap + keyboard support (hover handled in CSS) ── */
  var items = document.querySelectorAll('.nav-item');
  function closeAll(except) {
    items.forEach(function (it) {
      if (it !== except) { it.classList.remove('open'); var b = it.querySelector('.nav-top'); if (b) b.setAttribute('aria-expanded', 'false'); }
    });
  }
  items.forEach(function (it) {
    var btn = it.querySelector('.nav-top');
    if (!btn) return;
    btn.addEventListener('click', function (e) {
      e.stopPropagation();
      var open = !it.classList.contains('open');
      closeAll(it);
      it.classList.toggle('open', open);
      btn.setAttribute('aria-expanded', String(open));
    });
  });
  document.addEventListener('click', function (e) { if (!e.target.closest || !e.target.closest('.nav-item')) closeAll(); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape') closeAll(); });

  /* ── Ad attribution hand-off to the app ──
     Visitors land here from ads (gclid / fbclid / utm_*), then sign up on app.trajekt.co.uk.
     Forward those parameters on every app link so the app can record where each account came
     from (Admin -> Accounts "Source") and Google/Meta can match the sign-up to the click.
     Parameters on the current URL are always forwarded (no storage). Only with consent do we
     also remember the landing parameters for the rest of this browser session (sessionStorage),
     so a visitor who browses a few pages before signing up is still attributed. */
  var ATTR_KEYS = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_term', 'utm_content', 'gclid', 'gbraid', 'wbraid', 'fbclid'];
  function landingAttr() {
    var q = new URLSearchParams(location.search), out = {}, any = false;
    ATTR_KEYS.forEach(function (k) { var v = q.get(k); if (v) { out[k] = v.slice(0, 200); any = true; } });
    if (any) {
      out.tj_lp = (q.get('tj_lp') || location.pathname).slice(0, 200);   /* tj_lp / tj_ref: carried from the page the ad opened */
      var ref = document.referrer || '';
      if (q.get('tj_ref')) out.tj_ref = q.get('tj_ref').slice(0, 200);
      else if (ref && !/^https?:\/\/([^/]*\.)?trajekt\.co\.uk/i.test(ref)) { try { out.tj_ref = new URL(ref).hostname; } catch (e) {} }
    }
    return any ? out : null;
  }
  (function rememberLanding() {
    var a = landingAttr();
    if (!a || !granted()) return;
    try { if (!sessionStorage.getItem('tj_attr')) sessionStorage.setItem('tj_attr', JSON.stringify(a)); } catch (e) {}
  })();
  /* Where this visit came from: the current URL, or (only with consent) the remembered landing. */
  function visitAttr() {
    var attr = landingAttr();
    if (!attr && granted()) { try { attr = JSON.parse(sessionStorage.getItem('tj_attr') || 'null'); } catch (e) {} }
    return attr;
  }
  window.trajektAttr = visitAttr;   /* sent with audit and help requests, so the lead email names the ad */
  /* A visitor who declines cookies keeps nothing in storage, so without this the ad's parameters were lost
     as soon as they clicked from the ad's page to /feed-audit (how the 17 Dec 2026 audit request arrived).
     On click, a link to another page of this site carries the parameters already in this page's address,
     as app links do. Only at click time, so crawlers never see the extra URLs; nothing is stored. */
  function carryAttr(a) {
    var attr = landingAttr();
    if (!attr) return;
    try {
      var u = new URL(a.href, location.href);
      if (u.origin !== location.origin || (u.pathname === location.pathname && u.search === location.search)) return;
      Object.keys(attr).forEach(function (k) { if (!u.searchParams.has(k)) u.searchParams.set(k, attr[k]); });
      a.href = u.toString();
    } catch (e) {}
  }
  /* For a website lead: an event id shared by the pixel and the server copy (so Meta counts it once), the
     visitor's cookie choice, Meta's browser cookies (only with consent) and the form's page. */
  window.trajektMetaIds = function () {
    var c = function (n) { var m = document.cookie.match(new RegExp('(?:^|; )' + n + '=([^;]+)')); return m ? decodeURIComponent(m[1]) : undefined; };
    var o = { consent: granted() ? 'granted' : 'denied', lp: location.pathname,
      eid: 'lead.' + Date.now().toString(36) + '.' + Math.random().toString(36).slice(2, 10) };
    if (o.consent === 'granted') { o.fbp = c('_fbp'); o.fbc = c('_fbc'); }
    return o;
  };
  function decorateAppLink(a) {
    var attr = visitAttr();
    if (!attr) return;
    try {
      var u = new URL(a.href);
      Object.keys(attr).forEach(function (k) { if (!u.searchParams.has(k)) u.searchParams.set(k, attr[k]); });
      a.href = u.toString();
    } catch (e) {}
  }

  /* ── Click measurement ── */
  document.addEventListener('click', function (e) {
    var a = e.target && e.target.closest ? e.target.closest('a[href]') : null;
    if (!a) return;
    var href = a.getAttribute('href') || '';
    var text = (a.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 100);
    if (href.indexOf('app.trajekt.co.uk') === -1) carryAttr(a);
    if (href.indexOf('app.trajekt.co.uk') > -1) {
      decorateAppLink(a);
      var clicked = { link_text: text, destination: href };
      if (a.getAttribute('data-fc')) clicked.tool = 'feed_check';   /* the sign-up button in a feed check result */
      track(/sign in/i.test(text) ? 'sign_in_click' : 'sign_up_click', clicked);
    } else if (href.indexOf('/feed-audit') === 0 || a.getAttribute('data-cta') === 'audit') {
      track('audit_cta_click', { link_text: text, destination: href });
    } else if (href.indexOf('mailto:') === 0) {
      track('email_click', { destination: href.replace(/\?.*$/, '') });
    } else if (href.indexOf('calendar.app.google') > -1) {
      track('booking_click', { destination: href });
    }
  }, true);

  /* ── Feed audit form ── */
  var form = document.getElementById('audit-form');
  if (!form) return;
  var started = Date.now();
  /* Audit links carry their source page after a # (/feed-audit#ref=pricing), not in the query string:
     Search Console showed Google crawling 57 copies of /feed-audit?ref=... (20 Dec 2026). Old ?ref= links still work. */
  var qs = new URLSearchParams(location.search), hs = new URLSearchParams(/^#ref=/.test(location.hash) ? location.hash.slice(1) : '');
  var q = { get: function (k) { return qs.get(k) || hs.get(k); } };
  var refField = form.querySelector('[name="page"]');
  if (refField) refField.value = q.get('ref') ? '/' + q.get('ref').replace(/^\//, '') : (document.referrer || '').replace(/^https?:\/\/[^/]+/, '') || location.pathname;
  var vertical = form.querySelector('[name="vertical"]');
  var vmap = { auto: 'Automotive dealer', leisure: 'Leisure vehicle dealer', awin: 'Affiliate brand (Awin)', ecommerce: 'Ecommerce retailer', agency: 'Agency' };
  var ref = (q.get('ref') || '').toLowerCase();
  var guess = q.get('v') || (/vehicle|automotive|dms|dealer|motorhome|caravan|campervan/.test(ref) ? (/motorhome|caravan|campervan|leisure/.test(ref) ? 'leisure' : 'auto') : /awin|affiliate/.test(ref) ? 'awin' : /agenc/.test(ref) ? 'agency' : '');
  if (vertical && vmap[guess]) vertical.value = vmap[guess];
  var svc = form.querySelector('[name="service"]');
  if (svc && q.get('service') === 'custom') svc.value = 'Custom feed build';

  var status = form.querySelector('.form-status');
  var btn = form.querySelector('button[type="submit"]');
  var endpoint = form.getAttribute('data-endpoint');
  var started_tracked = false;
  form.addEventListener('focusin', function () { if (!started_tracked) { started_tracked = true; track('audit_form_start', {}); } });

  function data() {
    var fd = new FormData(form), o = {};
    fd.forEach(function (v, k) { o[k] = o[k] ? o[k] + ', ' + v : v; });
    o.elapsed = Date.now() - started;
    var src = visitAttr(); if (src) o.src = src;
    var ids = window.trajektMetaIds(); Object.keys(ids).forEach(function (k) { if (ids[k] !== undefined) o[k] = ids[k]; });
    return o;
  }
  function mailtoFallback(o) {
    var body = ['Name: ' + (o.name || ''), 'Company: ' + (o.company || ''), 'Website: ' + (o.website || ''),
      'Vertical: ' + (o.vertical || ''), 'Platform / DMS: ' + (o.platform || ''), 'Channels: ' + (o.channels || ''),
      'Monthly ad spend: ' + (o.spend || ''), 'Interested in: ' + (o.service || ''), '', o.message || ''].join('\n');
    return 'mailto:hello@trajekt.co.uk?subject=' + encodeURIComponent('Feed audit request: ' + (o.company || o.website || '')) +
      '&body=' + encodeURIComponent(body);
  }
  function done(o) {
    form.classList.add('is-done');
    var ok = document.getElementById('audit-success');
    if (ok) { ok.hidden = false; ok.scrollIntoView({ behavior: 'smooth', block: 'center' }); }
    track('generate_lead', { vertical: o.vertical || '', service: o.service || '', spend: o.spend || '', event_id: o.eid });
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (!form.reportValidity()) return;
    var o = data();
    btn.disabled = true; btn.textContent = 'Sending...';
    if (status) { status.textContent = ''; status.className = 'form-status'; }
    var fallback = function () {
      btn.disabled = false; btn.textContent = 'Request my free audit';
      if (status) {
        status.className = 'form-status warn';
        status.innerHTML = 'Our form could not send just now. <a href="' + mailtoFallback(o) + '">Email your request instead</a> (it is pre-filled), or write to hello@trajekt.co.uk.';
      }
      track('audit_form_fallback', {});
    };
    if (!endpoint) return fallback();
    fetch(endpoint, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(o) })
      .then(function (r) { return r.json().catch(function () { return {}; }).then(function (j) { return { status: r.status, j: j }; }); })
      .then(function (res) {
        if (res.j && res.j.ok) return done(o);
        if (res.status === 400 && res.j && res.j.error) {
          btn.disabled = false; btn.textContent = 'Request my free audit';
          if (status) { status.className = 'form-status warn'; status.textContent = res.j.error; }
          return;
        }
        fallback();
      })
      .catch(fallback);
  });
})();

/* ── Instant feed checker (/feed-audit) ──
   POSTs the feed link to the app's /api/feed-check and shows the WHOLE report straight away (nothing is
   masked). An optional "help me fix this" form sends the sealed token back with a name and email so a
   specialist can follow up. "Email me these results" (under the score and again at the end) sends the
   token and an address; the server records the address and emails the report. ?url= on the page pre-fills and runs a check (the site-wide promo uses it).
   Events: tool_use (tool=feed_check) on a result, generate_lead on a help request. */
(function () {
  var form = document.getElementById('feed-check');
  var out = document.getElementById('fc-result');
  if (!form || !out) return;
  var track = window.trajektTrack || function () {};
  var endpoint = form.getAttribute('data-endpoint');
  var btn = form.querySelector('button[type="submit"]');
  var status = form.querySelector('.form-status');
  var token = null, teaser = null, started = Date.now();

  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function n(x) { return Number(x || 0).toLocaleString('en-GB'); }
  // Rule-engine reports (Google and every other channel): friendlier severity words, areas, coverage.
  function isGoogle(r) { return !!(r && r.checksRun); }
  function isG(r) { return !!(r && r.source && r.source.channel === 'google'); }
  function unit(r) { return (r && r.source && r.source.unit) || 'product'; }
  function units(r, k) { return k === 1 ? unit(r) : unit(r) + 's'; }
  function platform(r) { return (r && r.source && r.source.platform) || 'Google'; }
  var SEV_WORD = { critical: 'Fix now', warning: 'Worth fixing', opportunity: 'Opportunity', info: 'Notice' };
  function sevLabel(r, sev) { return isGoogle(r) ? (SEV_WORD[sev] || sev) : sev; }
  function covTone(c) { return c.level === 'optional' ? 'var(--accent2)' : c.pct >= 98 ? 'var(--green)' : (c.pct >= 70 || c.level === 'recommended') ? 'var(--amber)' : 'var(--red)'; }
  function coverage(r) {
    if (!isGoogle(r) || !r.coverage) return '';
    var row = function (c, ai) {
      if (!c.applies) return '<div class="fc-cv na"><span class="l">' + esc(c.label) + '</span><span class="v">Not needed for your ' + units(r) + '</span></div>';
      var col = ai ? (c.pct >= 80 ? 'var(--green)' : c.pct > 0 ? 'var(--amber)' : 'var(--t3)') : covTone(c);
      return '<div class="fc-cv"><span class="l">' + esc(c.label) + (c.level === 'required' && !ai ? ' <em>Required</em>' : '') + (c.maybe ? ' <i>not public</i>' : '') + '</span>' +
        '<span class="bar"><b style="width:' + Math.max(c.pct, 1.5) + '%;background:' + col + '"></b></span><span class="v" style="color:' + col + '">' + c.pct + '%</span></div>';
    };
    var cat = r.categories || {};
    var catLine = !isG(r) ? 'How complete the fields ' + r.source.channelLabel + ' uses are, across every ' + unit(r) + ' we checked.' : cat.apparel ? n(cat.apparel) + ' of your products look like clothing or accessories, so Google requires colour, gender and age group on them' + (cat.clothingShoes ? ', and size on ' + n(cat.clothingShoes) + ' clothing and shoe items' : '') + '.' : 'No clothing or accessories found, so Google\'s apparel rules do not apply.';
    var hasAi = !!(r.ai && r.ai.length);
    return '<div class="fc-covgrid"' + (hasAi ? '' : ' style="grid-template-columns:1fr"') + '><div class="fc-covcard"><h4>What ' + esc(platform(r)) + ' gets from your ' + units(r) + '</h4><p>' + esc(catLine) + '</p>' + r.coverage.map(function (c) { return row(c, false); }).join('') + '</div>' +
      (!hasAi ? '</div>' : '<div class="fc-covcard"><h4>Google AI readiness</h4><p>Optional attributes Google lists for conversational shopping such as AI Mode. They do not affect approval, but they give Google more to work with when shoppers ask questions.</p>' + (r.ai || []).map(function (c) { return row(c, true); }).join('') + '</div></div>');
  }
  function tone(p) { return p >= 90 ? 'var(--green)' : p >= 70 ? 'var(--amber)' : 'var(--red)'; }
  // Our own test runs (same rules as the visitor counter below), so Admin can leave them out of the list.
  function ownRun() {
    try { if (/[?&]notrack=1\b/.test(location.search) || localStorage.getItem('tj_notrack') === '1') return true; } catch (e) {}
    return /(?:^|; )tj_admin=1(?:;|$)/.test(document.cookie);
  }
  function post(body) {
    return fetch(endpoint, { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) })
      .then(function (r) { return r.json().catch(function () { return { ok: false, error: 'Something went wrong. Try again.' }; }); });
  }

  function ring(score) {
    var c = 2 * Math.PI * 54, off = c * (1 - Math.max(0, Math.min(100, score)) / 100);
    return '<div class="fc-ring" role="img" aria-label="Feed health score ' + score + ' out of 100">' +
      '<svg viewBox="0 0 128 128"><circle class="trk" cx="64" cy="64" r="54" fill="none" stroke-width="10"/>' +
      '<circle class="val" cx="64" cy="64" r="54" fill="none" stroke-width="10" stroke-linecap="round" stroke="' + tone(score) + '" stroke-dasharray="' + c.toFixed(1) + '" stroke-dashoffset="' + c.toFixed(1) + '" data-off="' + off.toFixed(1) + '"/></svg>' +
      '<div class="fc-num"><b>' + score + '</b><small>out of 100</small></div></div>';
  }
  function head(r) {
    var s = r.source, c = r.counts;
    var name = s.storeName || s.host;
    var notes = [];
    if (s.note) notes.push(s.note);
    if (s.sampled) notes.push('Your feed is large, so the first 20,000 ' + units(r) + ' were checked.');
    else if (s.truncated) notes.push('Your feed is large, so we checked the part that downloaded in time.');
    var g = isGoogle(r);
    notes.push(g ? 'Every point lost is tied to an issue listed below.' : 'Scored strictly: every issue costs points, and a critical issue caps the score at 45.');
    var found = g
      ? n(r.total) + ' ' + units(r, r.total) + ' checked against ' + n(r.checksRun) + ' ' + esc(platform(r)) + ' rules' + (isG(r) ? '' : ' for ' + esc(s.channelLabel)) + '. ' + (function () {
          var parts = [];
          if (c.critical) parts.push(c.critical + ' to fix now');
          if (c.warning) parts.push(c.warning + ' worth fixing');
          if (c.opportunity) parts.push(c.opportunity + ' opportunit' + (c.opportunity === 1 ? 'y' : 'ies'));
          return parts.length ? 'Found ' + (parts.length > 1 ? parts.slice(0, -1).join(', ') + ' and ' + parts[parts.length - 1] : parts[0]) + '.' : 'Nothing to fix.';
        })()
      : n(r.total) + ' products checked against ' + esc(s.channelLabel) + '. ' + c.critical + ' critical, ' + c.warning + ' warning' + (c.warning === 1 ? '' : 's') + ' and ' + c.info + ' notice' + (c.info === 1 ? '' : 's') + ' found.';
    return '<div class="fc-head">' + ring(r.score) + '<div><span class="x-eyebrow">Feed health score' + (r.grade ? ': ' + esc(r.grade) : '') + '</span><h3>' + esc(name) + '</h3>' +
      '<p>' + found + '</p>' +
      (notes.length ? '<p class="fc-note">' + esc(notes.join(' ')) + '</p>' : '') + '</div></div>';
  }
  function dims(r) {
    return '<div class="fc-sub">Coverage by area</div><div class="fc-dims">' + r.dims.map(function (d) {
      return '<div class="fc-dim"><div class="t">' + esc(d.label) + '<span>' + d.score + '%</span></div><div class="bar"><i style="width:' + d.score + '%;background:' + tone(d.score) + '"></i></div><div class="d">' + esc(d.detail) + '</div></div>';
    }).join('') + '</div>';
  }
  // Point an issue at the free tool that helps fix it.
  function toolFor(title) {
    if (/google product category/i.test(title)) return ['/google-product-category#finder', 'Find the right category ID'];
    if (/gtin/i.test(title)) return ['/gtin-checker', 'Check barcodes with the GTIN checker'];
    if (/title/i.test(title) && !/no title/i.test(title)) return ['/google-shopping-title-checker', 'Grade titles with the title checker'];
    return null;
  }
  function issueRow(i, full, r) {
    var ex = '', tool = toolFor(i.title || ''), ba = '';
    if (full && i.examples && i.examples.length) {
      var withFound = i.examples.some(function (e) { return e.found; });
      ex = '<details class="fc-ex"' + (withFound ? ' open' : '') + '><summary>' + (withFound ? 'What we found' : 'Show affected products') + '</summary><ul' + (withFound ? ' class="found"' : '') + '>' + i.examples.map(function (e) {
        var t = esc(e.title || e.id || 'Untitled product');
        var prod = e.link ? '<a href="' + esc(e.link) + '" target="_blank" rel="noopener nofollow">' + t + '</a>' : t;
        return '<li>' + (e.found ? '<code>' + esc(e.found) + '</code><span>' + prod + '</span>' : prod) + '</li>';
      }).join('') + (i.count > i.examples.length ? '<li class="more">and ' + n(i.count - i.examples.length) + ' more</li>' : '') + '</ul></details>';
    }
    if (i.example && i.example.bad) ba = '<div class="fc-ba"><div><span>Avoid</span>' + esc(i.example.bad) + '</div><div><span>Better</span>' + esc(i.example.good) + '</div></div>';
    return '<li><div class="fc-issue"><span class="fc-sev ' + i.sev + '">' + esc(sevLabel(r, i.sev)) + '</span><div><h4>' + esc(i.title) + '</h4><p>' + esc(i.detail) + '</p>' +
      (tool ? '<a class="fc-tool" href="' + tool[0] + '">' + tool[1] + '</a>' : '') + ba +
      (full && i.fixable ? '<span class="fc-fix">Fixable in bulk with a Trajekt rule</span>' : '') + ex + '</div>' +
      '<div class="n">' + n(i.count) + '<small>' + i.pct + '% of ' + units(r) + '</small></div></div></li>';
  }
  function cta(r) {
    return '<div class="fc-cta"><a class="btn btn-primary btn-lg" href="https://app.trajekt.co.uk/onboarding/" data-fc="signup">Fix these free for 90 days</a>' +
      '<a class="btn btn-outline btn-lg" href="#request" data-fc="specialist">Have a specialist review it</a></div>';
  }
  function animate() {
    var v = out.querySelector('.fc-ring .val');
    if (v) requestAnimationFrame(function () { requestAnimationFrame(function () { v.style.strokeDashoffset = v.getAttribute('data-off'); }); });
  }
  function bindCta(r) {
    out.querySelectorAll('[data-fc]').forEach(function (a) {
      a.addEventListener('click', function () {
        var kind = a.getAttribute('data-fc');
        /* 'signup' is counted by the click measurement above, like every other app link (counting it here too doubled it) */
        if (kind === 'specialist') {
          var site = document.querySelector('#audit-form [name="website"]');
          if (site && !site.value) site.value = r.source.host;
          var msg = document.querySelector('#audit-form [name="message"]');
          if (msg && !msg.value) msg.value = 'Ran the instant feed check (' + r.source.channelLabel + '): ' + r.score + '/100 on ' + n(r.total) + ' products.';
        }
      });
    });
  }

  // "Want help fixing this?": at the end of the report, and under the score once the report has been emailed.
  var helpAsked = false;
  function helpBox(place) {
    return '<div class="fc-gate" data-place="' + place + '"><h4>Want help fixing this?</h4>' +
      '<p>Leave your details and a feed specialist will go through these results with you. Free, and no obligation. Or fix them yourself with Trajekt, free for 90 days.</p>' +
      '<form novalidate><input name="name" autocomplete="name" placeholder="Your name" required maxlength="120" aria-label="Your name">' +
      '<input name="email" type="email" autocomplete="email" placeholder="Work email" required maxlength="160" aria-label="Work email">' +
      '<input name="company" autocomplete="organization" placeholder="Company" maxlength="160" aria-label="Company">' +
      '<div class="hp" aria-hidden="true" style="position:absolute;left:-9999px"><input name="hp" tabindex="-1" autocomplete="off"></div>' +
      '<button type="submit" class="btn btn-primary">Get help with this</button></form>' +
      '<p class="form-status" role="status" aria-live="polite"></p>' +
      '<p class="fine">We use your details only to follow up about your feed. See our <a href="/privacy">privacy policy</a>.</p></div>';
  }

  // "Email me these results": the same box under the score and at the end of the report.
  var mailTo = '';
  function emailBox(place) {
    return '<div class="fc-send" data-place="' + place + '"><div class="fc-send-in">' +
      '<div class="fc-send-t"><h4>' + (place === 'top' ? 'Email me these results' : 'Keep a copy of this report') + '</h4>' +
      '<p>We will send the full report to your inbox, with every issue and examples from your feed.</p></div>' +
      '<form novalidate><input name="email" type="email" inputmode="email" autocomplete="email" placeholder="you@yourstore.co.uk" required maxlength="160" aria-label="Email address to send the report to" value="' + esc(mailTo) + '">' +
      '<div class="hp" aria-hidden="true" style="position:absolute;left:-9999px"><input name="hp" tabindex="-1" autocomplete="off"></div>' +
      '<button type="submit" class="btn btn-primary btn-lg">Email my results</button></form></div>' +
      '<p class="form-status" role="status" aria-live="polite"></p>' +
      '<p class="fine">We keep your address so we can follow up about your feed. See our <a href="/privacy">privacy policy</a>.</p></div>';
  }
  function bindEmail() {
    out.querySelectorAll('.fc-send form').forEach(function (f) { f.addEventListener('submit', sendEmail); });
  }
  function emailSent(to) {
    out.querySelectorAll('.fc-send').forEach(function (box) {
      var place = box.getAttribute('data-place');
      box.classList.add('is-sent');
      box.innerHTML = '<div class="fc-send-t" tabindex="-1"><h4>Sent to ' + esc(to) + '</h4><p>It should arrive in a minute or two. If you cannot see it, check your spam folder.</p></div><button type="button" class="fc-send-again">Send to another address</button>';
      box.querySelector('.fc-send-again').addEventListener('click', function () {
        mailTo = '';
        var d = document.createElement('div'); d.innerHTML = emailBox(place);
        var fresh = d.firstChild; box.parentNode.replaceChild(fresh, box);
        var f = fresh.querySelector('form'); f.addEventListener('submit', sendEmail); f.email.focus();
      });
    });
    var top = out.querySelector('.fc-send[data-place="top"]');
    if (top && !helpAsked && out.querySelector('.fc-gate') && !out.querySelector('.fc-gate[data-place="top"]')) {
      top.insertAdjacentHTML('afterend', helpBox('top'));
      top.nextSibling.querySelector('form').addEventListener('submit', askHelp);
    }
    out.querySelectorAll('.fc-gate form').forEach(function (g) { if (!g.email.value) g.email.value = to; });
  }
  function sendEmail(e) {
    e.preventDefault();
    var f = e.target, box = f.closest('.fc-send'), place = box.getAttribute('data-place'), st = box.querySelector('.form-status'), b = f.querySelector('button'), mine = token;
    var email = f.email.value.trim();
    if (!/^[^\s@,;<>]+@[^\s@,;<>]+\.[^\s@,;<>]{2,}$/.test(email)) { st.textContent = 'Please add a valid email address.'; f.email.focus(); return; }
    b.disabled = true; b.textContent = 'Sending...'; st.textContent = '';
    var retry = function (msg) { b.disabled = false; b.textContent = 'Email my results'; st.textContent = msg; };
    post({ action: 'email', token: token, email: email, placement: place, hp: f.hp.value }).then(function (res) {
      if (mine !== token) return;                       // a new check was run while this one was sending
      if (!res.ok) return retry(res.error || 'Something went wrong. Try again.');
      mailTo = res.sent || email;
      emailSent(mailTo);
      box.querySelector('.fc-send-t').focus({ preventScroll: true });
      track('tool_use', { tool: 'feed_check_email', placement: place, avg_score: teaser ? teaser.score : '' });
    }).catch(function () { retry('Could not connect. Check your connection and try again.'); });
  }

  function grouped(r) {
    var order = [], by = {};
    r.issues.forEach(function (i) { var a = i.area || 'Other'; if (!by[a]) { by[a] = []; order.push(a); } by[a].push(i); });
    return order.map(function (a) {
      return '<div class="fc-area"><div class="fc-area-h">' + esc(a) + '<span>' + by[a].length + '</span></div><ul class="fc-issues">' + by[a].map(function (i) { return issueRow(i, true, r); }).join('') + '</ul></div>';
    }).join('');
  }
  function renderFull(r) {
    var fields = (r.fields || []).filter(function (f) { return f.required; });
    var issuesHtml = !r.issues.length ? '<p style="margin-top:26px">No issues found for this channel.</p>'
      : isGoogle(r) ? '<div class="fc-sub">Every issue, by area</div>' + grouped(r)
      : '<div class="fc-sub">All issues</div><ul class="fc-issues">' + r.issues.map(function (i) { return issueRow(i, true, r); }).join('') + '</ul>';
    out.innerHTML = head(r) + emailBox('top') + dims(r) + coverage(r) + issuesHtml +
      (fields.length ? '<div class="fc-sub">Required fields for ' + esc(r.source.channelLabel) + '</div><div class="fc-fields">' + fields.map(function (f) {
        return '<div><code>' + esc(f.key) + '</code><span style="color:' + tone(f.pct) + '">' + f.pct + '% filled</span></div>';
      }).join('') + '</div>' : '') +
      (r.titles ? '<div class="fc-sub">Titles</div><p style="color:var(--t2);font-size:14.5px">Average ' + r.titles.avg + ' characters (median ' + r.titles.median + '). ' + n(r.titles.short) + ' under 30 characters, ' + n(r.titles.long) + ' over 150, ' + n(r.titles.dupes) + ' sharing a title with another product.</p>' : '') +
      emailBox('bottom') + (r.issues.length ? helpBox('bottom') : '') + cta(r);
    out.hidden = false; helpAsked = false;
    animate(); bindCta(r); bindEmail();
    var g = out.querySelector('.fc-gate form');
    if (g) g.addEventListener('submit', askHelp);
  }

  function askHelp(e) {
    e.preventDefault();
    var g = e.target, box = g.parentNode, st = box.querySelector('.form-status'), b = g.querySelector('button'), mine = token;
    var body = { token: token, name: g.name.value.trim(), email: g.email.value.trim(), company: g.company.value.trim(), hp: g.hp.value };
    var src = window.trajektAttr && window.trajektAttr(); if (src) body.src = src;
    var ids = window.trajektMetaIds ? window.trajektMetaIds() : {}; Object.keys(ids).forEach(function (k) { if (ids[k] !== undefined) body[k] = ids[k]; });
    if (!body.name) { st.textContent = 'Please add your name.'; return; }
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(body.email)) { st.textContent = 'Please add a valid work email.'; return; }
    b.disabled = true; b.textContent = 'Sending...'; st.textContent = '';
    post(body).then(function (res) {
      if (mine !== token) return;                       // a new check was run while this one was sending
      if (!res.ok) { b.disabled = false; b.textContent = 'Get help with this'; st.textContent = res.error || 'Something went wrong. Try again.'; return; }
      track('generate_lead', { service: 'Feed check', vertical: '', spend: '', tool: 'feed_check', placement: box.getAttribute('data-place'), avg_score: teaser ? teaser.score : '', event_id: body.eid });
      helpAsked = true;
      var thanks = '<h4 tabindex="-1">Thanks, ' + esc(body.name.split(' ')[0]) + '. We have your results.</h4><p>A feed specialist will be in touch within one working day. If you would rather pick a time now, <a href="https://calendar.app.google/1wCfDuNrQB5SVvS88" target="_blank" rel="noopener">book a walkthrough</a>.</p>';
      out.querySelectorAll('.fc-gate').forEach(function (x) { x.innerHTML = thanks; });   // both copies, so nobody is asked twice
      box.querySelector('h4').focus({ preventScroll: true });
    }).catch(function () { b.disabled = false; b.textContent = 'Get help with this'; st.textContent = 'Could not connect. Check your connection and try again.'; });
  }

  var started_tracked = false;
  // ?url= (from the site-wide promo): pre-fill and run the check once.
  try {
    var pq = new URLSearchParams(location.search), pu = (pq.get('url') || '').trim();
    if (pu && pu.length <= 2000) {
      form.url.value = pu;
      var pc = (pq.get('channel') || '').replace(/[^a-z_]/g, '');
      if (pc && form.channel.querySelector('option[value="' + pc + '"]')) form.channel.value = pc;
      setTimeout(function () { if (form.requestSubmit) form.requestSubmit(); else btn.click(); }, 50);
    }
  } catch (e) {}
  form.addEventListener('focusin', function () { if (!started_tracked) { started_tracked = true; track('tool_use', { tool: 'feed_check_start' }); } });
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var url = form.url.value.trim();
    if (!url) { status.className = 'form-status warn'; status.textContent = 'Paste your feed link or your store address.'; return; }
    if (form.hp.value) return;
    btn.disabled = true; btn.textContent = 'Checking...';
    status.className = 'form-status'; status.textContent = 'Reading your feed. Large feeds can take up to 30 seconds.';
    out.hidden = true; token = null;
    post({ url: url, channel: form.channel.value, own: ownRun() }).then(function (res) {
      btn.disabled = false; btn.textContent = 'Check my feed';
      if (!res.ok) { status.className = 'form-status warn'; status.textContent = res.error || 'Something went wrong. Try again.'; return; }
      status.textContent = '';
      token = res.token; teaser = res.report;
      renderFull(res.report);
      out.scrollIntoView({ behavior: 'smooth', block: 'start' });
      track('tool_use', { tool: 'feed_check', items: res.report.total, avg_score: res.report.score, matched: res.report.source.kind });
    }).catch(function () {
      btn.disabled = false; btn.textContent = 'Check my feed';
      status.className = 'form-status warn'; status.textContent = 'Could not connect to the checker. Try again in a moment.';
    });
  });
})();

/* Google product category finder (/google-product-category#finder): searches Google's en-GB taxonomy
   (data/google-product-taxonomy-en-GB.json, fetched on first use) in the browser. US words map to the UK
   file's terms. Events: tool_use (tool=gpc_finder) on the first result, (tool=gpc_finder_copy) on copy. */
(function () {
  var q = document.getElementById('gpc-q');
  if (!q) return;
  var box = q.closest('.gpc-box');
  var list = box.querySelector('.gpc-list');
  var meta = box.querySelector('.gpc-meta');
  var track = window.trajektTrack || function () {};
  var rows = null, loading = null, used = false, timer = null;
  var SYN = { sneaker: ['shoe'], trainer: ['shoe', 'trainer'], couch: ['sofa'], cellphone: ['mobile phone'], cell: ['mobile', 'cell'],
    faucet: ['tap'], flashlight: ['torch'], cookie: ['biscuit'], purse: ['handbag', 'purse'], sweater: ['jumper'], hoover: ['vacuum'],
    diaper: ['nappy', 'nappies', 'diaper'], pacifier: ['dummy', 'dummies'], eggplant: ['aubergine'], pants: ['trousers'], stroller: ['pushchair', 'stroller'],
    trash: ['bin'], tire: ['tyre', 'tire'], color: ['colour'], jewelry: ['jewellery'], closet: ['wardrobe', 'closet'],
    car: ['car', 'vehicle'], garden: ['garden', 'outdoor'], patio: ['patio', 'outdoor'], van: ['van', 'vehicle'],
    motorhome: ['motorhome', 'camper van'], campervan: ['camper van'], camper: ['camper'], motorcaravan: ['camper van'],
    caravan: ['travelling trailer', 'caravan'], rv: ['camper van'] };
  // Everyday words whose best category does not contain the word (or loses to a niche one): pin it first.
  var PIN = { car: 916, van: 916, motorhome: 920, campervan: 920, caravan: 4243, tyre: 911, tire: 911, protein: 525,
    supplement: 525, vitamin: 525, bike: 1026, bicycle: 1026, tshirt: 212, tshirts: 212, hoodie: 212, hoodies: 212, top: 212, shirt: 212 };
  var STOP = { and: 1, for: 1, of: 1, the: 1, with: 1, a: 1, in: 1, womens: 1, women: 1, mens: 1, men: 1, ladies: 1, gents: 1, unisex: 1, used: 1, new: 1, cheap: 1, best: 1, uk: 1, buy: 1, sale: 1, kids: 1, kid: 1, children: 1, childrens: 1 };

  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]; }); }
  function rx(s) { return s.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'); }
  function stem(t) { return t.length > 4 && /ies$/.test(t) ? t.slice(0, -3) : t.length > 4 && /(ses|xes|ches|shes)$/.test(t) ? t.slice(0, -2) : t.length > 3 && /s$/.test(t) && !/ss$/.test(t) ? t.slice(0, -1) : t; }
  // One entry per search word: the whole words (and plurals) it may match. The word still being typed
  // (no trailing space) also matches as a prefix, so results appear while typing.
  function terms(text) {
    var toks = text.toLowerCase().replace(/[^a-z0-9& -]+/g, ' ').split(/[\s-]+/).filter(function (t) { return t && t !== '&' && !STOP[t]; });
    var typing = !/\s$/.test(text);
    return toks.map(function (t, i) {
      var s = stem(t), prefix = typing && i === toks.length - 1;
      var words = SYN[s] || SYN[t] || [t, s].concat(/ies$/.test(t) ? [s + 'y'] : []);
      var mk = function (w, pre) {
        var re = new RegExp('(^|[^a-z0-9])' + rx(w) + (pre ? '' : '(s|es)?(?![a-z0-9])'));
        re.alt = rx(w) + (pre ? '[a-z]*' : '(?:s|es)?(?![a-z0-9])');
        return re;
      };
      var out = words.filter(function (w, j) { return words.indexOf(w) === j; }).map(function (w) { return mk(w, false); });
      if (prefix && !SYN[s] && !SYN[t]) out.push(mk(t, true));   // only the raw typed word acts as a prefix
      return out;
    });
  }
  function load() {
    if (loading) return loading;
    meta.textContent = 'Loading Google’s categories…';
    loading = fetch(q.getAttribute('data-src')).then(function (r) { return r.json(); }).then(function (d) {
      rows = d.c.map(function (r) { var path = r[1], lower = path.toLowerCase(), cut = lower.lastIndexOf(' > '); return { id: r[0], path: path, lower: lower, leaf: cut < 0 ? lower : lower.slice(cut + 3), depth: lower.split(' > ').length }; });
      meta.textContent = d.c.length.toLocaleString('en-GB') + ' categories loaded (Google file version ' + d.version + ').';
      if (q.value.trim()) search();
    }).catch(function () { loading = null; meta.textContent = 'Could not load the category list. Check your connection and try again.'; });
    return loading;
  }
  function pins(text) {
    var ids = {};
    text.toLowerCase().replace(/t-shirt/g, 'tshirt').split(/[^a-z0-9]+/).forEach(function (t) { var id = PIN[t] || PIN[stem(t)]; if (id) ids[id] = 1; });
    return ids;
  }
  function score(ts, lowerQ, needAll, pinned) {
    var hits = [];
    rows.forEach(function (r) {
      var s = 0, inLeaf = 0, matched = 0, missing = 0;
      for (var i = 0; i < ts.length; i++) {
        if (ts[i][0].test(r.leaf)) { s += 13; inLeaf++; matched++; }   // the word as typed (or its first synonym) beats other synonyms
        else if (ts[i].some(function (re) { return re.test(r.leaf); })) { s += 10; inLeaf++; matched++; }
        else if (ts[i].some(function (re) { return re.test(r.lower); })) { s += 2; matched++; }
        else missing++;
      }
      if (pinned[r.id]) { s += 80; matched = matched || 1; }
      else if (needAll && missing) return;
      if (!matched) return;
      if (inLeaf === ts.length) s += 25;
      if (r.leaf === lowerQ || r.leaf === lowerQ + 's') s += 60;
      s -= r.depth * 0.8 + r.leaf.length * 0.04;
      hits.push({ r: r, s: s });
    });
    return hits.sort(function (a, b) { return b.s - a.s; });
  }
  function search() {
    var text = q.value;
    if (!rows) { load(); return; }
    if (!text.trim()) { list.innerHTML = ''; meta.textContent = rows.length.toLocaleString('en-GB') + ' categories loaded. Type what you sell.'; return; }
    var hits = [], ts = [], partial = false;
    if (/^\s*\d+\s*$/.test(text)) {
      rows.forEach(function (r) { if (String(r.id) === text.trim()) hits.push({ r: r, s: 1 }); });
    } else {
      ts = terms(text);
      if (!ts.length) return;
      var lowerQ = text.trim().toLowerCase();
      // A pin applies to a one-word search, or as the fallback when no category has every word.
      var pinned = pins(text);
      hits = score(ts, lowerQ, true, ts.length === 1 ? pinned : {});
      if (!hits.length && ts.length > 1) { hits = score(ts, lowerQ, false, pinned); partial = hits.length > 0; }
    }
    var shown = hits.slice(0, 20);
    meta.textContent = !hits.length ? 'No category matches that. Try a broader word, for example “chairs” rather than “dining chairs”.'
      : partial ? 'No category has all of those words. Closest matches:'
      : hits.length > shown.length ? 'Best ' + shown.length + ' of ' + hits.length.toLocaleString('en-GB') + ' matches. Add a word to narrow it down.'
      : hits.length + (hits.length === 1 ? ' match.' : ' matches.');
    list.innerHTML = shown.map(function (h) {
      var parts = h.r.path.split(' > ');
      var html = parts.map(function (p, i) {
        var e = esc(p);
        ts.forEach(function (alts) { alts.forEach(function (re) { e = e.replace(new RegExp('(^|[^a-z0-9>])(' + re.alt + ')', 'gi'), '$1<mark>$2</mark>'); }); });
        return i === parts.length - 1 ? '<b>' + e + '</b>' : e;
      }).join(' <span class="gpc-sep">&rsaquo;</span> ');
      return '<li><span class="gpc-id">' + h.r.id + '</span><span class="gpc-path">' + html + '</span><button type="button" class="gpc-copy" data-id="' + h.r.id + '">Copy ID</button></li>';
    }).join('');
    if (hits.length && !used) { used = true; track('tool_use', { tool: 'gpc_finder' }); }
  }
  q.addEventListener('focus', load);
  q.addEventListener('input', function () { clearTimeout(timer); timer = setTimeout(search, 120); });
  list.addEventListener('click', function (e) {
    var b = e.target.closest('.gpc-copy');
    if (!b) return;
    var id = b.getAttribute('data-id');
    var done = function () { b.textContent = 'Copied'; b.classList.add('done'); setTimeout(function () { b.textContent = 'Copy ID'; b.classList.remove('done'); }, 1600); };
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(id).then(done, done); else done();
    track('tool_use', { tool: 'gpc_finder_copy' });
  });
})();

/* ── Visitor counter (first-party, cookieless; Dec 2026) ──
   GA4 counts Meta's crawlers and misses everyone who declines cookies, so the site also counts
   real people itself: one beacon per page view to the Trajekt app (/api/site-hit, Admin → Site visitors).
   Sent only once the page has been on screen ~2.5s or the visitor really interacts, so bots that load
   and leave are never counted; the server drops crawlers and data-centre traffic too.
   No cookie, no identifier and nothing stored on the device. Not counted: Trajekt admins (tj_admin flag
   cookie set by the app on admin sign-in), anyone who opts out with ?notrack=1 (remembered in this
   browser at their request; ?notrack=0 undoes it), automated browsers. */
(function () {
  var ENDPOINT = 'https://app.trajekt.co.uk/api/site-hit';
  var DWELL_MS = 2500;
  if (!/(^|\.)trajekt\.co\.uk$/.test(location.hostname) || !navigator.sendBeacon || navigator.webdriver) return;
  try {
    var ls = window.localStorage;
    if (/[?&]notrack=1\b/.test(location.search)) ls.setItem('tj_notrack', '1');
    else if (/[?&]notrack=0\b/.test(location.search)) ls.removeItem('tj_notrack');
    if (ls.getItem('tj_notrack') === '1') return;
  } catch (e) {}
  if (/(?:^|; )tj_admin=1(?:;|$)/.test(document.cookie)) return;

  function param(k) { var m = new RegExp('[?&]' + k + '=([^&#]*)').exec(location.search); try { return m ? decodeURIComponent(m[1].replace(/\+/g, ' ')).slice(0, 100) : ''; } catch (e) { return ''; } }
  /* Only the referrer's origin is sent (the server only needs the site name). A referrer on our own
     site means a page within the same visit, which the server does not count as a new visit. */
  var ref = (/^https?:\/\/[^\/?#]+/i.exec(document.referrer || '') || [''])[0];

  var sent = false, shown = 0, timer = null;
  var EVENTS = ['pointerdown', 'keydown', 'touchstart', 'wheel'];
  function send() {
    if (sent) return;
    sent = true;
    clearInterval(timer);
    EVENTS.forEach(function (t) { removeEventListener(t, onInteract, true); });
    var body = JSON.stringify({ p: location.pathname, r: ref, us: param('utm_source'), um: param('utm_medium'), uc: param('utm_campaign'), g: param('gclid') ? 1 : 0, f: param('fbclid') ? 1 : 0 });
    try { navigator.sendBeacon(ENDPOINT, body); } catch (e) {}
  }
  function onInteract(e) { if (e.isTrusted && !document.prerendering) send(); }
  EVENTS.forEach(function (t) { addEventListener(t, onInteract, { capture: true, passive: true }); });
  timer = setInterval(function () {
    if (document.visibilityState === 'visible' && !document.prerendering) shown += 250;
    if (shown >= DWELL_MS) send();
  }, 250);
})();
