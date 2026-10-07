import json, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))

def edit_schema(path, fn):
    t = open(path, encoding='utf-8').read()
    a = t.index('{% schema %}') + 12; b = t.index('{% endschema %}')
    sc = json.loads(t[a:b]); fn(sc)
    return t[:a] + '\n' + json.dumps(sc, indent=2, ensure_ascii=False) + '\n' + t[b:]

# collection tile: optional label below the photo (Canva "Shop by Category")
p = 'snippets/collection-tile.liquid'
t = open(p, encoding='utf-8').read()
t = t.replace("<a class=\"ctile\" href=\"{{ tile_url }}\"", "<a class=\"ctile{% if label == 'below' %} ctile--below{% endif %}\" href=\"{{ tile_url }}\"", 1)
t = t.replace("  <span class=\"ctile__shade\" aria-hidden=\"true\"></span>\n", "  {%- unless label == 'below' -%}<span class=\"ctile__shade\" aria-hidden=\"true\"></span>{%- endunless -%}\n", 1)
t = t.replace("Usage: {% render 'collection-tile', collection: c,", "Usage: {% render 'collection-tile', label: 'below', collection: c,", 1)
open(p, 'w', encoding='utf-8', newline='\n').write(t)

p = 'sections/collection-grid.liquid'
t = open(p, encoding='utf-8').read()
t = t.replace("{%- render 'collection-tile', collection: b.collection,", "{%- render 'collection-tile', label: s.label_position, collection: b.collection,", 1)
def f(sc):
    if not any(x.get('id') == 'label_position' for x in sc['settings']):
        i = next(i for i, x in enumerate(sc['settings']) if x.get('id') == 'tile_link_label')
        sc['settings'].insert(i, {'type': 'select', 'id': 'label_position', 'label': 'Name position',
                                  'options': [{'value': 'below', 'label': 'Below the photo (Pandora)'}, {'value': 'overlay', 'label': 'On the photo'}], 'default': 'below'})
open(p, 'w', encoding='utf-8', newline='\n').write(t)
new = edit_schema(p, f)
open(p, 'w', encoding='utf-8', newline='\n').write(new)

# collection grid promo: overlay style (image with text on it, Canva "Made for every moment")
p = 'sections/main-collection.liquid'
t = open(p, encoding='utf-8').read()
t = t.replace('<li class="grid-promo grid-promo--{{ promo.settings.width }}{% if promo.settings.image_right %}',
              '<li class="grid-promo grid-promo--{{ promo.settings.width }} grid-promo--{{ promo.settings.style }}{% if promo.settings.image_right %}', 1)
def g(sc):
    for bl in sc['blocks']:
        if bl['type'] == 'promo' and not any(x.get('id') == 'style' for x in bl['settings']):
            bl['settings'].insert(0, {'type': 'select', 'id': 'style', 'label': 'Style',
                                      'options': [{'value': 'overlay', 'label': 'Text on the image (Pandora)'}, {'value': 'split', 'label': 'Image beside a colour panel'}], 'default': 'overlay'})
open(p, 'w', encoding='utf-8', newline='\n').write(t)
new = edit_schema(p, g)
open(p, 'w', encoding='utf-8', newline='\n').write(new)
print('ok')
