"""Product section: rating beside the price, variant-aware low-stock note, optional 'In stock' line (Canva product page)."""
import os, json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
p = 'sections/main-product.liquid'
t = open(p, encoding='utf-8').read()

old_price_end = '''                {%- if block.settings.show_stock -%}
                  <p class="pdp__stock pdp__stock--inline" data-inventory>'''
new_price_end = '''                {%- if block.settings.show_rating -%}{%- render 'rating', product: product, show_count: true, link: '#reviews' -%}{%- endif -%}
                {%- if block.settings.show_stock -%}
                  <p class="pdp__stock pdp__stock--inline" data-inventory>'''
assert old_price_end in t
if 'block.settings.show_rating' not in t:
    t = t.replace(old_price_end, new_price_end, 1)

old_inv = '''                  {%- if current_variant.inventory_management == 'shopify' and current_variant.inventory_quantity > 0 and current_variant.inventory_quantity <= block.settings.threshold -%}
                    <span class="dot dot--low"></span>{{ 'products.low_stock' | t: count: current_variant.inventory_quantity }}
                  {%- else -%}
                    <span class="dot"></span>{%- if block.settings.in_stock_text != blank -%}{{ block.settings.in_stock_text | escape }}{%- else -%}{{ 'products.in_stock' | t }}{%- endif -%}
                  {%- endif -%}'''
new_inv = '''                  {%- if current_variant.inventory_management == 'shopify' and current_variant.inventory_quantity > 0 and current_variant.inventory_quantity <= block.settings.threshold -%}
                    {%- if product.has_only_default_variant -%}
                      <span class="pdp__low">{{ 'products.low_stock_note' | t: count: current_variant.inventory_quantity }}</span>
                    {%- else -%}
                      <span class="pdp__low">{{ 'products.low_stock_variant' | t: count: current_variant.inventory_quantity, variant: current_variant.title | replace: ' / ', ', ' }}</span>
                    {%- endif -%}
                  {%- elsif block.settings.show_in_stock -%}
                    <span class="dot"></span>{%- if block.settings.in_stock_text != blank -%}{{ block.settings.in_stock_text | escape }}{%- else -%}{{ 'products.in_stock' | t }}{%- endif -%}
                  {%- endif -%}'''
assert old_inv in t
t = t.replace(old_inv, new_inv, 1)

a = t.index('{% schema %}') + 12; b = t.index('{% endschema %}')
sc = json.loads(t[a:b])
for bl in sc['blocks']:
    if bl['type'] == 'price' and not any(s.get('id') == 'show_rating' for s in bl['settings']):
        bl['settings'].append({'type': 'checkbox', 'id': 'show_rating', 'label': 'Show star rating beside the price', 'default': True,
                               'info': 'From your reviews app (reviews.rating metafield). Hidden when the product has no reviews.'})
    if bl['type'] == 'inventory' and not any(s.get('id') == 'show_in_stock' for s in bl['settings']):
        bl['settings'].insert(0, {'type': 'checkbox', 'id': 'show_in_stock', 'label': 'Show a line when stock is fine', 'default': True})
        for s in bl['settings']:
            if s.get('id') == 'threshold': s['label'] = 'Show "Low stock" when this many or fewer are left'
t = t[:a] + '\n' + json.dumps(sc, indent=2, ensure_ascii=False) + '\n' + t[b:]
open(p, 'w', encoding='utf-8', newline='\n').write(t)

L = json.load(open('locales/en.default.json', encoding='utf-8'))
L['products']['low_stock_note'] = 'Low stock — only {{ count }} left.'
L['products']['low_stock_variant'] = 'Low stock — only {{ count }} left in {{ variant }}.'
json.dump(L, open('locales/en.default.json', 'w', encoding='utf-8', newline='\n'), indent=2, ensure_ascii=False)
print('ok')
