import json, glob, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
TARGET = {'featured-products.liquid', 'product-recommendations.liquid', 'main-collection.liquid', 'complete-the-look.liquid', 'collection-spotlight.liquid'}
for f in glob.glob('sections/*.liquid'):
    if os.path.basename(f) not in TARGET: continue
    t = open(f, encoding='utf-8').read()
    a = t.index('{% schema %}') + 12; b = t.index('{% endschema %}')
    sc = json.loads(t[a:b])
    for s in sc.get('settings', []):
        if s.get('id') == 'image_ratio' and s.get('type') == 'select':
            if 'portrait34' not in [o['value'] for o in s['options']]:
                s['options'].insert(0, {'value': 'portrait34', 'label': 'Portrait 3:4'})
            s['default'] = 'portrait34'
    t = t[:a] + '\n' + json.dumps(sc, indent=2, ensure_ascii=False) + '\n' + t[b:]
    open(f, 'w', encoding='utf-8', newline='\n').write(t)
    print(os.path.basename(f))
