(() => {
  const id = window.pilotageAnalyticsId;
  if (!/^G-[A-Z0-9]+$/.test(id)) return;
  const key = 'pilotage-mesure-v1';
  let choice;
  try { choice = localStorage.getItem(key); } catch {}
  let enabled = false;
  const attributionKey = 'pilotage-attribution-v1';
  const campaignKeys = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term', 'utm_id'];
  let campaign = {};
  function readCampaign() {
    const incoming = new URLSearchParams(location.search);
    const fresh = {};
    for (const name of campaignKeys) {
      const value = incoming.get(name);
      if (value && /^[\p{L}\p{N}_.:/ +()-]{1,160}$/u.test(value)) fresh[name] = value;
    }
    if (!fresh.utm_source) {
      try {
        const host = new URL(document.referrer).hostname;
        if (/(^|\.)facebook\.com$/.test(host) || host === 'fb.com') {
          fresh.utm_source = 'facebook';
          fresh.utm_medium = 'social';
        } else if (/(^|\.)instagram\.com$/.test(host)) {
          fresh.utm_source = 'instagram';
          fresh.utm_medium = 'social';
        }
      } catch {}
    }
    try {
      campaign = fresh.utm_source ? fresh : JSON.parse(sessionStorage.getItem(attributionKey) || '{}');
      if (fresh.utm_source) sessionStorage.setItem(attributionKey, JSON.stringify(fresh));
    } catch { campaign = fresh; }
  }
  function checkoutUrl(raw) {
    if (!enabled || !raw) return raw;
    try {
      const url = new URL(raw, location.href);
      if (url.protocol !== 'https:' || !['payhip.com', 'boutique.pilotageexcel.fr'].includes(url.hostname)) return raw;
      for (const name of campaignKeys) {
        if (campaign[name] && !url.searchParams.has(name)) url.searchParams.set(name, campaign[name]);
      }
      return url.href;
    } catch { return raw; }
  }
  function decorateLinks() {
    document.querySelectorAll('a[href]').forEach(link => {
      const current = link.getAttribute('href');
      const next = checkoutUrl(current);
      if (current !== next) link.setAttribute('href', next);
    });
  }
  function enable() {
    if (enabled) return;
    enabled = true;
    readCampaign();
    window.pilotageCheckoutUrl = checkoutUrl;
    decorateLinks();
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () { window.dataLayer.push(arguments); };
    const script = document.createElement('script');
    script.async = true;
    script.src = 'https://www.googletagmanager.com/gtag/js?id=' + id;
    document.head.append(script);
    window.gtag('js', new Date());
    window.gtag('set', 'linker', { domains: ['pilotageexcel.fr', 'boutique.pilotageexcel.fr', 'payhip.com'], accept_incoming: true });
    window.gtag('config', id, { allow_google_signals: false, allow_ad_personalization_signals: false });
    if (document.body.dataset.product) window.gtag('event', 'view_item', { items: [{ item_id: document.body.dataset.product }] });
  }
  function save(value) {
    try { localStorage.setItem(key, value); } catch {}
    if (value === 'yes') enable();
    else if (enabled) {
      window['ga-disable-' + id] = true;
      enabled = false;
      campaign = {};
      try { sessionStorage.removeItem(attributionKey); } catch {}
      document.querySelectorAll('a[href]').forEach(link => {
        try {
          const url = new URL(link.href);
          if (!['payhip.com', 'boutique.pilotageexcel.fr'].includes(url.hostname)) return;
          for (const name of campaignKeys) url.searchParams.delete(name);
          link.href = url.href;
        } catch {}
      });
    }
  }
  function show() {
    if (document.querySelector('.measure-choice')) return;
    const panel = document.createElement('aside');
    panel.className = 'measure-choice';
    panel.setAttribute('aria-label', 'Mesure d’audience');
    panel.innerHTML = '<p>Autoriser la mesure d’audience pour nous aider à améliorer le site ?</p><button type="button" class="button secondary" data-choice="no">Refuser</button> <button type="button" class="button" data-choice="yes">Autoriser</button>';
    panel.addEventListener('click', event => {
      const answer = event.target.closest('[data-choice]');
      if (!answer) return;
      if (answer.dataset.choice === 'yes') window['ga-disable-' + id] = false;
      save(answer.dataset.choice);
      panel.remove();
    });
    document.body.append(panel);
  }
  const settings = document.createElement('button');
  settings.type = 'button';
  settings.className = 'privacy-settings';
  settings.textContent = 'Préférences de mesure';
  settings.addEventListener('click', show);
  document.querySelector('footer .wrap')?.append(settings);
  if (choice === 'yes') enable();
  else if (choice !== 'no') show();
  document.addEventListener('click', event => {
    if (!enabled) return;
    const link = event.target.closest('a[href]');
    if (link) link.setAttribute('href', checkoutUrl(link.getAttribute('href')));
    const action = event.target.closest('a[data-event]');
    if (action) window.gtag('event', action.dataset.event, { item_id: action.dataset.item || '', transport_type: 'beacon' });
  }, true);
})();
