/* Assistant guidé PilotageExcel. Les boutons ne collectent rien.
   Le chat IA (Jotform) ne se charge que si le visiteur clique sur « Démarrer la discussion ».
   Les prix ci-dessous doivent rester identiques à ceux des pages packs. */
(() => {
  if (document.getElementById('pa')) return;
  const PRIX = { essentiel: '149 €', performance: '249 €', entrepreneur: '349 €', installation: '49 €', audit: '79 €' };
  const QUI = {
    agence: { nom: 'une agence', famille: 'services', gratuit: '/agences#cadeau', fichier: '« Marge par client »' },
    services: { nom: 'une entreprise de services', famille: 'services', gratuit: '/decouvrir/?pour=services#formulaire', fichier: '« Marge par client »' },
    restaurant: { nom: 'un restaurant ou une brasserie', famille: 'commerce', gratuit: '/decouvrir/?pour=restaurant#formulaire', fichier: '« Marge par plat »' },
    commerce: { nom: 'un commerce', famille: 'commerce', gratuit: '/decouvrir/#formulaire', fichier: '« Prévisionnel de trésorerie »' }
  };
  const BESOIN = {
    tresorerie: { t: 'Savoir ce qu’il reste en banque', pack: 'essentiel', nom: 'Essentiel', d: 'Il suit vos ventes, vos charges, votre résultat et votre trésorerie.', cadeau: '« Prévisionnel de trésorerie »' },
    marge: { t: 'Voir ce qui me rapporte vraiment', pack: 'performance', nom: 'Performance', d: 'Il ajoute vos marges et le montant à vendre avant de commencer à gagner.' },
    budget: { t: 'Préparer mon année', pack: 'entrepreneur', nom: 'Entrepreneur Complet', d: 'Il ajoute le budget sur douze mois et plusieurs scénarios.' }
  };
  const FAQ = {
    prix: ['Combien coûtent les packs ?', `Essentiel : ${PRIX.essentiel}. Performance : ${PRIX.performance}. Entrepreneur Complet : ${PRIX.entrepreneur}. Ce sont des prix TTC pour la France. Vous payez une seule fois, sans abonnement.`, [['Voir toutes les offres', '/offres']]],
    garantie: ['Et si le fichier ne me convient pas ?', 'Vous avez 14 jours. Écrivez-nous : nous vous aidons 15 minutes en visio. S’il ne vous convient toujours pas, nous vous remboursons en entier.', [['Lire les conditions', '/offres']]],
    aide: ['Pouvez-vous m’aider à l’installer ?', `Oui. En une séance en visio, nous mettons vos chiffres dans le fichier avec vous. Elle coûte ${PRIX.installation} TTC.`, [['Voir l’installation', '/offres']]],
    gratuit: ['Que contient le pack Excel gratuit ?', 'Trois fichiers vierges : le prévisionnel de trésorerie, la marge par client et la marge par plat. Vous les recevez par e-mail.', [['Recevoir le pack gratuit', '/decouvrir/#formulaire']]]
  };
  const IA = 'https://www.jotform.com/agent/01a2ae6ca73070008c24960cd6bfed64b360?embedMode=iframe&background=1&shadow=1';
  const st = document.createElement('style');
  st.textContent = `#pa,#pa *{box-sizing:border-box}#pa{position:fixed;right:16px;bottom:16px;z-index:30;font:16px/1.45 system-ui,-apple-system,"Segoe UI",sans-serif;color:#122b3b}
body:has(.measure-choice) #pa,body:has(#pa) dialog[open]~#pa{display:none}
#pa button{font:inherit;cursor:pointer}#pa-b{display:flex;align-items:center;gap:9px;border:0;border-radius:999px;background:#086956;color:#fff;font-weight:700!important;padding:12px 19px;min-height:48px;box-shadow:0 6px 22px #122b3b45}
#pa-b:hover{background:#064f41}#pa :focus-visible{outline:3px solid #e99a2c;outline-offset:2px}
#pa-p{display:flex;flex-direction:column;width:380px;max-width:calc(100vw - 32px);max-height:min(620px,calc(100dvh - 32px));background:#fff;border:1px solid #d5e4dc;border-radius:16px;box-shadow:0 16px 48px #122b3b4d;overflow:hidden}
#pa-p[hidden],#pa-b[hidden]{display:none}#pa-h{display:flex;justify-content:space-between;align-items:center;gap:12px;background:#122b3b;color:#fff;padding:12px 12px 12px 18px}#pa-h b{display:block;font-size:17px}#pa-h span{font-size:14px;color:#cfe5dc}
#pa-x{width:44px;height:44px;border:0;border-radius:10px;background:transparent;color:#fff;font-size:26px!important;line-height:1}#pa-x:hover{background:#ffffff1f}
#pa-c{padding:18px;overflow:auto;overscroll-behavior:contain}#pa-c p{margin:0 0 12px}#pa-q{font-size:18px;font-weight:700;outline:0}
#pa .o{display:block;width:100%;text-align:left;margin:0 0 9px;padding:12px 15px;min-height:48px;border:1px solid #b6d2c8;border-radius:11px;background:#f4faf7;color:#122b3b;font-weight:600;text-decoration:none}#pa .o:hover{background:#e3f2ea;border-color:#086956}
#pa .m{background:#086956;border-color:#086956;color:#fff;text-align:center;font-weight:700}#pa .m:hover{background:#064f41}
#pa .r{background:#edf6f1;border-radius:12px;padding:15px;margin:0 0 14px}#pa .r b{display:block;font-size:18px}#pa .r p:last-child{margin:0}
#pa .n{display:flex;gap:18px;flex-wrap:wrap;margin-top:6px}#pa .n button{border:0;background:none;color:#086956;font-weight:650;text-decoration:underline;padding:10px 0;min-height:44px}
#pa-p.ia{height:min(680px,calc(100dvh - 32px));max-height:none}#pa-p.ia #pa-c{flex:1;padding:0;display:flex;flex-direction:column;overflow:hidden}#pa-p.ia #pa-q{position:absolute;width:1px;height:1px;margin:0;overflow:hidden;clip-path:inset(50%)}#pa-p.ia #pa-h{padding-top:2px;padding-bottom:2px}#pa-p.ia #pa-h span{display:none}#pa-p.ia iframe{flex:1;width:100%;min-height:0;border:0}#pa-p.ia .n{margin:0;padding:0 16px}#pa .s{font-size:14px;color:#4b6270}#pa .s a{color:#086956}
@media(max-width:540px){#pa{right:12px;bottom:12px}#pa-p{width:calc(100vw - 24px);max-width:none;max-height:min(560px,78dvh)}#pa-p.ia{height:calc(100dvh - 24px);max-height:none}#pa-b{padding:11px 16px}}@media print{#pa{display:none}}`;
  document.head.append(st);
  const box = document.createElement('div');
  box.id = 'pa';
  box.innerHTML = `<button id="pa-b" type="button" aria-expanded="false" aria-controls="pa-p"><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round" aria-hidden="true"><path d="M4 4h16v12H10l-5 4v-4H4z"/></svg>Trouver mon fichier</button><section id="pa-p" role="dialog" aria-label="Assistant PilotageExcel" hidden><div id="pa-h"><div><b>Assistant PilotageExcel</b><span>Réponses automatiques</span></div><button id="pa-x" type="button" aria-label="Fermer l’assistant">×</button></div><div id="pa-c"></div></section>`;
  document.body.append(box);
  const $ = i => document.getElementById(i), c = $('pa-c');
  let qui, besoin, vu = false;
  const suivi = (n, p = {}) => { if (window.gtag) window.gtag('event', n, p); };
  const o = (t, a, k = '') => `<button type="button" class="o ${k}" data-a="${a}">${t}</button>`;
  const l = (t, h, k = '') => `<a class="o ${k}" href="${h}" data-l="${t}">${t}</a>`;
  const nav = (...b) => `<div class="n">${b.map(([t, a]) => `<button type="button" data-a="${a}">${t}</button>`).join('')}</div>`;
  const vue = (q, h) => { $('pa-p').classList.remove('ia'); c.innerHTML = `<p id="pa-q" tabindex="-1">${q}</p>${h}`; c.scrollTop = 0; if (vu) $('pa-q').focus({ preventScroll: true }); };
  const V = {
    debut: () => { vue('Bonjour ! Vous dirigez…', o('Une agence (com, web, marketing)', 'q:agence') + o('Un restaurant ou une brasserie', 'q:restaurant') + o('Une autre entreprise de services', 'q:services') + o('Un commerce', 'q:commerce') + o('Poser ma question à l’IA', 'ia') + nav(['Questions fréquentes', 'faq'])); },
    besoin: () => vue('Que voulez-vous en premier ?', Object.entries(BESOIN).map(([k, b]) => o(b.t, 'b:' + k)).join('') + o('Mieux comprendre mes chiffres', 'former') + nav(['Retour', 'debut'], ['J’ai une question', 'faq'])),
    etape: () => vue('Comment voulez-vous commencer ?', o('Essayer gratuitement', 'essai') + o('Voir une démonstration', 'demo') + o('Acheter le bon pack', 'achat') + nav(['Retour', 'besoin'])),
    essai: () => { const f = BESOIN[besoin].cadeau || QUI[qui].fichier; vue('Commencez par le pack Excel gratuit', `<div class="r"><b>${f}</b><p>Ce fichier répond à votre besoin. Vous le recevez par e-mail, avec deux autres fichiers vierges.</p></div>` + l('Recevoir mon pack Excel gratuit', QUI[qui].gratuit, 'm') + o('Voir plutôt une démonstration', 'demo') + nav(['Retour', 'etape'], ['Recommencer', 'debut'])); },
    demo: () => vue('Voyez le fichier en direct', '<div class="r"><b>15 minutes, gratuit</b><p>En visio, du lundi au vendredi. Vous voyez un fichier rempli et vous posez vos questions.</p></div>' + l('Choisir mon créneau', '/rendez-vous?type=demonstration', 'm') + o('Recevoir d’abord le pack gratuit', 'essai') + nav(['Retour', 'etape'], ['Recommencer', 'debut'])),
    achat: () => { const b = BESOIN[besoin]; vue(`Pour ${QUI[qui].nom}, je vous conseille`, `<div class="r"><b>Pack ${b.nom}, ${PRIX[b.pack]} TTC</b><p>${b.d}</p><p>Satisfait ou remboursé pendant 14 jours. Paiement unique.</p></div>` + l('Voir ce pack', `/${b.pack}-${QUI[qui].famille}`, 'm') + o('Voir une démonstration avant', 'demo') + nav(['Retour', 'etape'], ['J’ai une question', 'faq'])); },
    former: () => vue('Commencez par une formation courte', '<div class="r"><b>12 formations vidéo</b><p>Des modules d’environ 5 minutes, avec un cas chiffré à refaire dans Excel. Un module est offert.</p></div>' + l('Voir les formations', '/formations', 'm') + nav(['Retour', 'besoin'], ['Recommencer', 'debut'])),
    ia: () => vue('Discuter avec l’assistant IA', '<div class="r"><b>Une IA vous répond, pas une personne</b><p>Elle peut se tromper : vérifiez les prix sur la page des offres.</p></div><p class="s">La discussion passe par le service Jotform, qui l’enregistre. N’écrivez ni mot de passe, ni données bancaires. <a href="/mentions-legales">En savoir plus</a></p>' + o('Démarrer la discussion', 'chat', 'm') + nav(['Retour', 'debut'])),
    chat: () => { suivi('assistant_ia'); vue('Posez votre question', `<iframe src="${IA}" title="Discussion avec l’assistant IA PilotageExcel"></iframe>` + nav(['Quitter la discussion', 'debut'])); $('pa-p').classList.add('ia'); },
    faq: () => vue('Quelle est votre question ?', Object.entries(FAQ).map(([k, f]) => o(f[0], 'f:' + k)).join('') + o('Poser ma question à l’IA', 'ia') + l('Nous écrire', '/contact') + nav(['Trouver mon fichier', 'debut']))
  };
  function agir(a) {
    vu = true;
    const [k, v] = a.split(':');
    if (k === 'q') { qui = v; suivi('assistant_profil', { profil: v }); return V.besoin(); }
    if (k === 'b') { besoin = v; suivi('assistant_besoin', { profil: qui, besoin: v }); return V.etape(); }
    if (k === 'f') { suivi('assistant_question', { question: v }); return vue(FAQ[v][0], `<p>${FAQ[v][1]}</p>` + FAQ[v][2].map(x => l(x[0], x[1], 'm')).join('') + nav(['Autre question', 'faq'], ['Trouver mon fichier', 'debut'])); }
    V[k]();
  }
  const ouvrir = oui => { $('pa-p').hidden = !oui; $('pa-b').hidden = oui; $('pa-b').setAttribute('aria-expanded', oui); if (oui) { vu = true; if (!c.innerHTML) V.debut(); $('pa-q').focus({ preventScroll: true }); suivi('assistant_ouvert'); } else $('pa-b').focus({ preventScroll: true }); };
  $('pa-b').onclick = () => ouvrir(true);
  $('pa-x').onclick = () => ouvrir(false);
  box.addEventListener('keydown', e => { if (e.key === 'Escape') ouvrir(false); });
  c.addEventListener('click', e => {
    const b = e.target.closest('[data-a]'); if (b) return agir(b.dataset.a);
    const a = e.target.closest('[data-l]'); if (a) { suivi('assistant_clic', { choix: a.dataset.l, profil: qui || '', besoin: besoin || '' }); if (a.getAttribute('href').split(/[?#]/)[0].replace(/\/$/, '') === location.pathname.replace(/\/$/, '')) ouvrir(false); }
  });
})();
