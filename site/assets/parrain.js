(() => {
  // Code parrain reçu par un lien (?parrain=CODE) : gardé 30 jours dans ce navigateur, seulement pour le rappeler au moment de payer.
  const key = 'pilotageexcel-parrain', duree = 30 * 864e5, forme = /^[A-Z0-9-]{4,20}$/;
  const recu = (new URLSearchParams(location.search).get('parrain') || '').trim().toUpperCase();
  let code = '';
  try {
    if (forme.test(recu)) localStorage.setItem(key, JSON.stringify({ code: recu, date: Date.now() }));
    const garde = JSON.parse(localStorage.getItem(key) || 'null');
    if (garde && forme.test(garde.code) && Date.now() - garde.date < duree) code = garde.code;
    else localStorage.removeItem(key);
  } catch {}
  if (!code && forme.test(recu)) code = recu;
  if (!code) return;
  const style = document.createElement('style');
  style.textContent = '.parrain-bar{background:#122b3b;color:#fff;padding:.65rem 1rem;font:500 1rem/1.4 system-ui,-apple-system,Segoe UI,sans-serif}.parrain-bar div{max-width:1140px;margin:auto;display:flex;flex-wrap:wrap;gap:.5rem 1rem;align-items:center}.parrain-bar p{margin:0;flex:1 1 20rem}.parrain-bar strong{color:#a1e9d1}.parrain-bar button,.parrain-panier button{font:inherit;font-weight:700;cursor:pointer;border-radius:.5rem;min-height:44px;padding:.4rem .9rem;border:1px solid #a1e9d1;background:#a1e9d1;color:#122b3b}.parrain-bar button.retirer{background:transparent;color:#fff;border-color:transparent;text-decoration:underline;font-weight:500;padding-inline:.3rem}.parrain-bar button:focus-visible,.parrain-panier button:focus-visible{outline:3px solid #e9c75b;outline-offset:2px}.parrain-panier{background:#edf6f1;border-radius:.6rem;padding:.8rem;margin:.6rem 0 1rem}.parrain-panier p{margin:0 0 .5rem}';
  document.head.append(style);
  function copier(bouton) {
    const fini = ok => { bouton.textContent = ok ? 'Code copié' : code; setTimeout(() => { bouton.textContent = 'Copier le code'; }, 2500); };
    if (navigator.clipboard) navigator.clipboard.writeText(code).then(() => fini(true), () => fini(false)); else fini(false);
  }
  function bouton(texte, action, classe) {
    const b = document.createElement('button');
    b.type = 'button'; b.textContent = texte; if (classe) b.className = classe;
    b.addEventListener('click', () => action(b));
    return b;
  }
  function phrase(avant, apres) {
    const p = document.createElement('p'), s = document.createElement('strong');
    s.textContent = code; p.append(avant, s, apres); return p;
  }
  const barre = document.createElement('aside'), dedans = document.createElement('div');
  barre.className = 'parrain-bar'; barre.setAttribute('aria-label', 'Votre réduction de parrainage');
  dedans.append(phrase('10 % de réduction pour votre premier achat avec le code ', '. Collez-le au moment de payer, ou donnez-le pendant votre rendez-vous sur mesure.'),
    bouton('Copier le code', copier),
    bouton('Retirer', () => { try { localStorage.removeItem(key); } catch {} barre.remove(); document.querySelector('.parrain-panier')?.remove(); }, 'retirer'));
  barre.append(dedans);
  const saut = document.querySelector('.skip');
  if (saut) saut.after(barre); else document.body.prepend(barre);
  const payer = document.querySelector('.cart-pay');
  if (payer) {
    const bloc = document.createElement('div');
    bloc.className = 'parrain-panier';
    bloc.append(phrase('Votre réduction de 10 % : copiez le code ', ' et collez-le dans « Code du bon de réduction » sur la page de paiement.'), bouton('Copier le code', copier));
    payer.before(bloc);
  }
})();
