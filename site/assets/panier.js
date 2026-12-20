(() => {
  const products = {
    MoIm9: ['Essentiel · Commerce', 19], PCx4D: ['Essentiel · Services', 19],
    q1mj5: ['Performance · Commerce', 39], qklbp: ['Performance · Services', 39],
    Maxhp: ['Entrepreneur Complet · Commerce', 69], OgCAe: ['Entrepreneur Complet · Services', 69],
  };
  const key = 'pilotageexcel-panier';
  let items = [];
  try {
    const saved = JSON.parse(localStorage.getItem(key) || '[]');
    if (Array.isArray(saved)) items = [...new Set(saved.filter(code => Object.hasOwn(products, code)))];
  } catch {}
  const euro = new Intl.NumberFormat('fr-FR', { style: 'currency', currency: 'EUR' });
  const button = document.createElement('button');
  button.type = 'button';
  button.className = 'cart-toggle';
  button.setAttribute('aria-haspopup', 'dialog');
  document.querySelector('header nav').append(button);
  const dialog = document.createElement('dialog');
  dialog.className = 'cart-dialog';
  dialog.setAttribute('aria-labelledby', 'cart-title');
  dialog.innerHTML = '<div class="cart-header"><h2 id="cart-title">Votre panier</h2><form method="dialog"><button class="button secondary" autofocus>Fermer</button></form></div><div class="cart-items" aria-live="polite"></div><div class="cart-summary"><p class="cart-total"></p><p class="fine">Le TTC France est indicatif. Pour un autre pays, Payhip confirme le total avant paiement.</p><a class="button cart-pay" data-event="checkout_click">Passer au paiement</a></div>';
  document.body.append(dialog);
  const list = dialog.querySelector('.cart-items');
  const summary = dialog.querySelector('.cart-summary');
  const pay = dialog.querySelector('.cart-pay');
  function render() {
    button.textContent = 'Panier (' + items.length + ')';
    list.replaceChildren();
    summary.hidden = !items.length;
    if (!items.length) {
      list.textContent = 'Votre panier est vide.';
      pay.removeAttribute('href');
      return;
    }
    for (const code of items) {
      const row = document.createElement('div');
      row.className = 'cart-row';
      const text = document.createElement('span');
      text.textContent = products[code][0] + ' · ' + euro.format(products[code][1] * 1.2) + ' TTC France';
      const remove = document.createElement('button');
      remove.className = 'cart-remove';
      remove.type = 'button';
      remove.textContent = 'Retirer';
      remove.setAttribute('aria-label', 'Retirer ' + products[code][0]);
      remove.addEventListener('click', () => {
        items = items.filter(item => item !== code);
        save();
        (list.querySelector('button') || dialog.querySelector('form button')).focus();
      });
      row.append(text, remove);
      list.append(row);
    }
    dialog.querySelector('.cart-total').textContent = 'Total TTC France · ' + euro.format(items.reduce((sum, code) => sum + products[code][1] * 1.2, 0));
    const query = new URLSearchParams();
    if (items.length === 1) query.set('link', items[0]);
    else for (const code of items) query.append('cart_links[]', code);
    const checkout = 'https://payhip.com/buy?' + query.toString();
    pay.href = window.pilotageCheckoutUrl ? window.pilotageCheckoutUrl(checkout) : checkout;
  }
  function save() {
    try { localStorage.setItem(key, JSON.stringify(items)); } catch {}
    render();
  }
  button.addEventListener('click', () => dialog.showModal());
  for (const add of document.querySelectorAll('a[data-cart-product]')) {
    add.addEventListener('click', event => {
      if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey || !dialog.showModal) return;
      const code = add.dataset.cartProduct;
      if (!Object.hasOwn(products, code)) return;
      event.preventDefault();
      if (!items.includes(code)) items.push(code);
      save();
      if (!dialog.open) dialog.showModal();
    });
  }
  render();
})();
