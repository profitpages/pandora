"""Adds the size finder and welcome popup scripts to assets/theme.js (idempotent)."""
import os, json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
p = 'assets/theme.js'
t = open(p, encoding='utf-8').read()
js = r'''
  /* ---------- Pandora: size finder (compares with the merchant's size chart) ---------- */
  class SizeFinder extends HTMLElement {
    connectedCallback() {
      this.unit = 'cm';
      this.rows = $$('[data-sfind-row]', this).map((r) => ({ el: r, size: r.dataset.size, bust: +r.dataset.bust, waist: +r.dataset.waist, hip: +r.dataset.hip }));
      $$('[data-sfind-unit]', this).forEach((b) => b.addEventListener('click', () => this.setUnit(b.dataset.sfindUnit)));
      $('[data-sfind-form]', this)?.addEventListener('submit', (e) => { e.preventDefault(); this.find(); });
    }
    setUnit(u) {
      if (u === this.unit) return;
      const f = u === 'in' ? 1 / 2.54 : 2.54;
      $$('[data-sfind-input]', this).forEach((i) => { if (i.value) i.value = (Number(i.value) * f).toFixed(1); });
      this.unit = u;
      $$('[data-sfind-unit]', this).forEach((b) => b.setAttribute('aria-pressed', String(b.dataset.sfindUnit === u)));
      $$('td[data-cm]', this).forEach((td) => { const v = Number(td.dataset.cm); td.textContent = u === 'in' ? (v / 2.54).toFixed(1) : v; });
    }
    find() {
      const note = $('[data-sfind-note]', this);
      const out = $('[data-sfind-size]', this);
      const k = this.unit === 'in' ? 2.54 : 1;
      const v = {};
      ['bust', 'waist', 'hip'].forEach((n) => { v[n] = Number($(`[name="${n}"]`, this).value) * k; });
      const given = Object.keys(v).filter((n) => v[n] > 0);
      this.rows.forEach((r) => r.el.classList.remove('is-match'));
      if (!given.length) { out.textContent = '—'; note.textContent = note.dataset.empty; return; }
      const fits = this.rows.filter((r) => given.every((n) => !r[n] || v[n] <= r[n]));
      if (!fits.length) { out.textContent = this.rows[this.rows.length - 1]?.size || '—'; note.textContent = note.dataset.over; return; }
      const best = fits[0];
      best.el.classList.add('is-match');
      out.textContent = best.size;
      const tight = given.some((n) => best[n] && best[n] - v[n] < 1.5);
      note.textContent = tight ? note.dataset.between : '';
    }
  }
  define('size-finder', SizeFinder);

  /* ---------- Pandora: welcome popup ---------- */
  class WelcomePopup extends HTMLElement {
    connectedCallback() {
      this.dialog = $('[data-welcome-dialog]', this);
      if (!this.dialog) return;
      $$('[data-welcome-close]', this).forEach((b) => b.addEventListener('click', () => this.close()));
      this.dialog.addEventListener('click', (e) => { if (e.target === this.dialog) this.close(); });
      this.dialog.addEventListener('close', () => this.remember());
      const section = this.closest('.shopify-section');
      if (window.Shopify?.designMode) {
        document.addEventListener('shopify:section:select', (e) => { if (e.target === section) this.open(); });
        document.addEventListener('shopify:section:deselect', (e) => { if (e.target === section) this.dialog.close(); });
        return;
      }
      if ($('[data-welcome-success]', this)) { this.open(); return; }
      if (this.seen()) return;
      this.timer = setTimeout(() => this.open(), (Number(this.dataset.delay) || 8) * 1000);
    }
    disconnectedCallback() { clearTimeout(this.timer); }
    seen() {
      try { const t = Number(localStorage.getItem(this.dataset.key)); return t && Date.now() - t < (Number(this.dataset.days) || 14) * 864e5; }
      catch (e) { return false; }
    }
    remember() { try { localStorage.setItem(this.dataset.key, String(Date.now())); } catch (e) { /* storage blocked */ } }
    open() {
      if (this.dialog.open || document.querySelector('dialog[open]')) return;
      this.dialog.showModal();
    }
    close() { this.dialog.close(); }
  }
  define('welcome-popup', WelcomePopup);
'''
marker = "  /* ---------- Quote slider ---------- */"
assert marker in t
if 'class SizeFinder' not in t:
    t = t.replace(marker, js.lstrip('\n') + '\n' + marker, 1)
open(p, 'w', encoding='utf-8', newline='\n').write(t)
c = 'assets/theme.css'
t = open(c, encoding='utf-8').read()
t = t.replace('video-reviews, before-after, fit-checker { display: block; }', 'video-reviews, before-after, fit-checker, size-finder { display: block; }')
open(c, 'w', encoding='utf-8', newline='\n').write(t)

L = json.load(open('locales/en.default.json', encoding='utf-8'))
L['sections'].update({
    'sfind_unit': 'Measurement unit', 'sfind_bust': 'Bust', 'sfind_waist': 'Waist', 'sfind_hip': 'Hip', 'sfind_size': 'Size', 'sfind_chart': 'Size chart',
    'sfind_your_size': 'Your size', 'sfind_empty': 'Enter at least one measurement.', 'sfind_between': 'You are close to the next size up — size up for a relaxed fit.',
    'sfind_over': 'Your measurements are above our chart. Contact us and we will help you find the right fit.',
    'look_number': 'Look {{ number }}',
    'fit_small': 'Runs small — we recommend sizing up.', 'fit_true': 'True to size — take your usual size.', 'fit_large': 'Runs large — we recommend sizing down.',
    'fit_scale_small': 'Runs small', 'fit_scale_true': 'True to size', 'fit_scale_large': 'Runs large',
    'care_machine_wash': 'Machine wash cold', 'care_hand_wash': 'Hand wash', 'care_dry_clean': 'Dry clean', 'care_no_bleach': 'Do not bleach',
    'care_iron_low': 'Iron on low', 'care_no_tumble': 'Do not tumble dry', 'care_line_dry': 'Line dry', 'care_dry_flat': 'Dry flat',
    'fitcare_hint': 'Fit & care: add the product metafields custom.fit, custom.model_info or custom.care_symbols to show it on this product.',
    'club_email': 'Email'})
json.dump(L, open('locales/en.default.json', 'w', encoding='utf-8', newline='\n'), indent=2, ensure_ascii=False)
print('ok')
