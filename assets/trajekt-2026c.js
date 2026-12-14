/* Trajekt site script (2026). Mega menu, measurement, feed-audit form.
   Measurement note: GA4 (G-VV5KEK1JLX) is loaded through GTM-WCT2PCQT, while the page-level
   gtag (GT-M3KMQZWH) only routes to Google Ads. So every event is pushed to the GTM dataLayer
   (for GA4 via a GTM event tag) AND sent with gtag (for Ads), never to only one of them. */
(function () {
  var dl = (window.dataLayer = window.dataLayer || []);
  function track(name, params) {
    params = params || {};
    params.page_path = location.pathname;
    try { dl.push(Object.assign({ event: name }, params)); } catch (e) {}
    try { if (typeof window.gtag === 'function') window.gtag('event', name, params); } catch (e) {}
  }
  window.trajektTrack = track;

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

  /* ── Click measurement ── */
  document.addEventListener('click', function (e) {
    var a = e.target && e.target.closest ? e.target.closest('a[href]') : null;
    if (!a) return;
    var href = a.getAttribute('href') || '';
    var text = (a.textContent || '').replace(/\s+/g, ' ').trim().slice(0, 100);
    if (href.indexOf('app.trajekt.co.uk') > -1) {
      track(/sign in/i.test(text) ? 'sign_in_click' : 'sign_up_click', { link_text: text, destination: href });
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
  var q = new URLSearchParams(location.search);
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
    track('generate_lead', { vertical: o.vertical || '', service: o.service || '', spend: o.spend || '' });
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
