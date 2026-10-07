"""Frequently bought together script + a 'pandora:variant' event from the product form (idempotent)."""
import os, json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
p = 'assets/theme.js'
t = open(p, encoding='utf-8').read()
old = "      if (idInput) idInput.value = v.id;\n"
assert old in t
if 'pandora:variant' not in t:
    t = t.replace(old, old + "      document.dispatchEvent(new CustomEvent('pandora:variant', { detail: v }));\n", 1)
js = r'''
  /* ---------- Pandora: frequently bought together ---------- */
  class FrequentlyBought extends HTMLElement {
    connectedCallback() {
      this.list = $('[data-fbt-list]', this);
      this.btn = $('[data-fbt-add]', this);
      this.err = $('[data-fbt-error]', this);
      this.addEventListener('change', (e) => { if (e.target.matches('[data-fbt-check]')) this.total(); });
      this.btn?.addEventListener('click', () => this.add());
      document.addEventListener('pandora:variant', (e) => this.syncCurrent(e.detail));
      if (this.hasAttribute('data-ready')) this.total();
      else this.load();
    }
    async load() {
      try {
        const doc = parse(await (await fetch(this.dataset.url)).text());
        const items = $$('[data-fbt-recs] [data-fbt-item]', doc);
        if (!items.length) { this.closest('.shopify-section')?.remove(); return; }
        items.forEach((li) => this.list.append(document.importNode(li, true)));
        this.setAttribute('data-ready', '');
        this.total();
      } catch (e) { this.closest('.shopify-section')?.remove(); }
    }
    syncCurrent(v) {
      const box = $('.fbt__item--current [data-fbt-check]', this);
      if (!box || !v) return;
      box.value = v.id;
      box.dataset.price = v.price;
      box.dataset.compare = v.compare_at_price || v.price;
      box.disabled = !v.available;
      if (!v.available) box.checked = false;
      const sub = $('.fbt__item--current .fbt__sub', this);
      if (sub && v.title && v.title !== 'Default Title') sub.textContent = `${sub.textContent.split(' · ')[0]} · ${v.title}`;
      const price = $('.fbt__item--current .fbt__price .price__now', this);
      if (price) price.textContent = formatMoney(v.price);
      this.total();
    }
    checked() { return $$('[data-fbt-check]:checked:not(:disabled)', this); }
    total() {
      const boxes = this.checked();
      const sum = boxes.reduce((n, b) => n + Number(b.dataset.price || 0), 0);
      const was = boxes.reduce((n, b) => n + Number(b.dataset.compare || b.dataset.price || 0), 0);
      $('[data-fbt-total]', this).textContent = formatMoney(sum);
      const wasEl = $('[data-fbt-was]', this);
      wasEl.hidden = !(was > sum);
      wasEl.textContent = was > sum ? formatMoney(was) : '';
      const c = $('[data-fbt-count]', this);
      if (c) c.textContent = (boxes.length === 1 ? c.dataset.one : c.dataset.other).replace('[count]', boxes.length);
      $$('[data-fbt-item]', this).forEach((li) => li.classList.toggle('is-off', !$('[data-fbt-check]', li)?.checked));
      if (this.btn) this.btn.disabled = boxes.length === 0;
    }
    async add() {
      const items = this.checked().map((b) => ({ id: Number(b.value), quantity: 1 }));
      if (!items.length) return;
      if (this.err) this.err.hidden = true;
      this.btn.classList.add('is-loading');
      let ok = false;
      try { await Cart.addItems(items); ok = true; Cart.afterAdd(); }
      catch (ex) { if (this.err) { this.err.textContent = ex.message; this.err.hidden = false; } }
      finally { this.btn.classList.remove('is-loading'); }
      if (ok) addedPop(this.btn);
    }
  }
  define('frequently-bought', FrequentlyBought);
'''
marker = "  /* ---------- Quote slider ---------- */"
if 'class FrequentlyBought' not in t:
    t = t.replace(marker, js.lstrip('\n') + '\n' + marker, 1)
open(p, 'w', encoding='utf-8', newline='\n').write(t)
c = 'assets/theme.css'
t = open(c, encoding='utf-8').read()
t = t.replace('fit-checker, size-finder { display: block; }', 'fit-checker, size-finder, frequently-bought { display: block; }')
open(c, 'w', encoding='utf-8', newline='\n').write(t)
L = json.load(open('locales/en.default.json', encoding='utf-8'))
L['sections'].update({'fbt_total': 'Total price', 'fbt_this_item': 'This item', 'fbt_count_one': 'For 1 item', 'fbt_count_other': 'For [count] items'})
json.dump(L, open('locales/en.default.json', 'w', encoding='utf-8', newline='\n'), indent=2, ensure_ascii=False)
print('ok')
