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

/* ── Instant feed checker (/feed-audit) ──
   POSTs the feed link to the app's /api/feed-check. The first answer is a teaser (score, dimensions,
   top issues, locked counts) plus a sealed token; posting the token with a name and email returns the
   full report. Events: tool_use (tool=feed_check) on a result, generate_lead on unlock. */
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
  function tone(p) { return p >= 90 ? 'var(--green)' : p >= 70 ? 'var(--amber)' : 'var(--red)'; }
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
    if (s.sampled) notes.push('Your feed is large, so the first 20,000 products were checked.');
    else if (s.truncated) notes.push('Your feed is large, so we checked the part that downloaded in time.');
    notes.push('Scored strictly: every issue costs points, and a critical issue caps the score at 45.');
    return '<div class="fc-head">' + ring(r.score) + '<div><span class="x-eyebrow">Feed health score' + (r.grade ? ': ' + esc(r.grade) : '') + '</span><h3>' + esc(name) + '</h3>' +
      '<p>' + n(r.total) + ' products checked against ' + esc(s.channelLabel) + '. ' +
      c.critical + ' critical, ' + c.warning + ' warning' + (c.warning === 1 ? '' : 's') + ' and ' + c.info + ' notice' + (c.info === 1 ? '' : 's') + ' found.</p>' +
      (notes.length ? '<p class="fc-note">' + esc(notes.join(' ')) + '</p>' : '') + '</div></div>';
  }
  function dims(r) {
    return '<div class="fc-sub">Coverage by area</div><div class="fc-dims">' + r.dims.map(function (d) {
      return '<div class="fc-dim"><div class="t">' + esc(d.label) + '<span>' + d.score + '%</span></div><div class="bar"><i style="width:' + d.score + '%;background:' + tone(d.score) + '"></i></div><div class="d">' + esc(d.detail) + '</div></div>';
    }).join('') + '</div>';
  }
  function issueRow(i, full) {
    var ex = '';
    if (full && i.examples && i.examples.length) {
      ex = '<details class="fc-ex"><summary>Show affected products</summary><ul>' + i.examples.map(function (e) {
        var t = esc(e.title || e.id || 'Untitled product');
        return '<li>' + (e.link ? '<a href="' + esc(e.link) + '" target="_blank" rel="noopener nofollow">' + t + '</a>' : t) + '</li>';
      }).join('') + (i.count > i.examples.length ? '<li>and ' + n(i.count - i.examples.length) + ' more</li>' : '') + '</ul></details>';
    }
    return '<li><div class="fc-issue"><span class="fc-sev ' + i.sev + '">' + i.sev + '</span><div><h4>' + esc(i.title) + '</h4><p>' + esc(i.detail) + '</p>' +
      (full && i.fixable ? '<span class="fc-fix">Fixable in bulk with a Trajekt rule</span>' : '') + ex + '</div>' +
      '<div class="n">' + n(i.count) + '<small>' + i.pct + '% of products</small></div></div></li>';
  }
  function lockedRow(l) {
    return '<li class="fc-lock"><div class="fc-issue"><span class="fc-sev ' + l.sev + '">' + l.sev + '</span><div><h4 aria-hidden="true">Hidden issue, unlock to see it</h4></div>' +
      '<div class="n">' + n(l.count) + '<small>products</small></div></div></li>';
  }
  function cta(r) {
    return '<div class="fc-cta"><a class="btn btn-primary btn-lg" href="https://app.trajekt.co.uk" data-fc="signup">Fix these free for 90 days</a>' +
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
        if (kind === 'signup') track('sign_up_click', { link_text: a.textContent, destination: 'app', tool: 'feed_check' });
        if (kind === 'specialist') {
          var site = document.querySelector('#audit-form [name="website"]');
          if (site && !site.value) site.value = r.source.host;
          var msg = document.querySelector('#audit-form [name="message"]');
          if (msg && !msg.value) msg.value = 'Ran the instant feed check (' + r.source.channelLabel + '): ' + r.score + '/100 on ' + n(r.total) + ' products.';
        }
      });
    });
  }

  function renderTeaser(r) {
    var shown = r.issues.map(function (i) { return issueRow(i, false); }).join('');
    var locked = (r.locked || []).map(lockedRow).join('');
    var gate = '';
    if ((r.locked || []).length || r.issues.length) {
      gate = '<div class="fc-gate"><h4>' + ((r.locked || []).length ? 'Unlock the other ' + r.locked.length + ' issue' + (r.locked.length === 1 ? '' : 's') + ' and the products affected' : 'See the products affected and how to fix them') + '</h4>' +
        '<p>Add your details to see every issue, example products for each one and which fields are filled. It stays on this page; we do not email it out.</p>' +
        '<form novalidate><input name="name" autocomplete="name" placeholder="Your name" required maxlength="120" aria-label="Your name">' +
        '<input name="email" type="email" autocomplete="email" placeholder="Work email" required maxlength="160" aria-label="Work email">' +
        '<input name="company" autocomplete="organization" placeholder="Company" maxlength="160" aria-label="Company">' +
        '<div class="hp" aria-hidden="true" style="position:absolute;left:-9999px"><input name="hp" tabindex="-1" autocomplete="off"></div>' +
        '<button type="submit" class="btn btn-primary">Unlock full report</button></form>' +
        '<p class="form-status" role="status" aria-live="polite"></p>' +
        '<p class="fine">We use your details to follow up about your feed. See our <a href="/privacy">privacy policy</a>.</p></div>';
    }
    out.innerHTML = head(r) + dims(r) +
      (r.issues.length ? '<div class="fc-sub">Top issues</div><ul class="fc-issues">' + shown + locked + '</ul>' : '<p style="margin-top:26px">No issues found for this channel. Nice work.</p>') +
      gate + cta(r);
    out.hidden = false;
    animate(); bindCta(r);
    var g = out.querySelector('.fc-gate form');
    if (g) g.addEventListener('submit', unlock);
  }

  function renderFull(r) {
    var fields = (r.fields || []).filter(function (f) { return f.required; });
    out.innerHTML = head(r) + dims(r) +
      (r.issues.length ? '<div class="fc-sub">All issues</div><ul class="fc-issues">' + r.issues.map(function (i) { return issueRow(i, true); }).join('') + '</ul>' : '<p style="margin-top:26px">No issues found for this channel.</p>') +
      (fields.length ? '<div class="fc-sub">Required fields for ' + esc(r.source.channelLabel) + '</div><div class="fc-fields">' + fields.map(function (f) {
        return '<div><code>' + esc(f.key) + '</code><span style="color:' + tone(f.pct) + '">' + f.pct + '% filled</span></div>';
      }).join('') + '</div>' : '') +
      (r.titles ? '<div class="fc-sub">Titles</div><p style="color:var(--t2);font-size:14.5px">Average ' + r.titles.avg + ' characters (median ' + r.titles.median + '). ' + n(r.titles.short) + ' under 30 characters, ' + n(r.titles.long) + ' over 150, ' + n(r.titles.dupes) + ' sharing a title with another product.</p>' : '') +
      cta(r);
    animate(); bindCta(r);
  }

  function unlock(e) {
    e.preventDefault();
    var g = e.target, st = g.parentNode.querySelector('.form-status'), b = g.querySelector('button');
    var body = { token: token, name: g.name.value.trim(), email: g.email.value.trim(), company: g.company.value.trim(), hp: g.hp.value };
    if (!body.name) { st.textContent = 'Please add your name.'; return; }
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(body.email)) { st.textContent = 'Please add a valid work email.'; return; }
    b.disabled = true; b.textContent = 'Unlocking...'; st.textContent = '';
    post(body).then(function (res) {
      if (!res.ok) { b.disabled = false; b.textContent = 'Unlock full report'; st.textContent = res.error || 'Something went wrong. Try again.'; return; }
      track('generate_lead', { service: 'Feed check', vertical: '', spend: '', tool: 'feed_check', avg_score: teaser ? teaser.score : '' });
      renderFull(res.report);
    }).catch(function () { b.disabled = false; b.textContent = 'Unlock full report'; st.textContent = 'Could not connect. Check your connection and try again.'; });
  }

  var started_tracked = false;
  form.addEventListener('focusin', function () { if (!started_tracked) { started_tracked = true; track('tool_use', { tool: 'feed_check_start' }); } });
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    var url = form.url.value.trim();
    if (!url) { status.className = 'form-status warn'; status.textContent = 'Paste your feed link or your store address.'; return; }
    if (form.hp.value) return;
    btn.disabled = true; btn.textContent = 'Checking...';
    status.className = 'form-status'; status.textContent = 'Reading your feed. Large feeds can take up to 30 seconds.';
    out.hidden = true; token = null;
    post({ url: url, channel: form.channel.value }).then(function (res) {
      btn.disabled = false; btn.textContent = 'Check my feed';
      if (!res.ok) { status.className = 'form-status warn'; status.textContent = res.error || 'Something went wrong. Try again.'; return; }
      status.textContent = '';
      token = res.token; teaser = res.report;
      renderTeaser(res.report);
      out.scrollIntoView({ behavior: 'smooth', block: 'start' });
      track('tool_use', { tool: 'feed_check', items: res.report.total, avg_score: res.report.score, matched: res.report.source.kind });
    }).catch(function () {
      btn.disabled = false; btn.textContent = 'Check my feed';
      status.className = 'form-status warn'; status.textContent = 'Could not connect to the checker. Try again in a moment.';
    });
  });
})();
