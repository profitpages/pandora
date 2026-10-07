import os, json, glob
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
p = 'snippets/icon.liquid'
t = open(p, encoding='utf-8').read()
new = '''    {%- when 'headphones' -%}<path d="M4 15v-3a8 8 0 0 1 16 0v3"/><rect x="3.5" y="14" width="4" height="6.5" rx="1.5"/><rect x="16.5" y="14" width="4" height="6.5" rx="1.5"/>
    {%- when 'hanger' -%}<path d="M12 8.5a2 2 0 1 0-2-2"/><path d="M12 8.5v1.2L3.6 15.6a1.3 1.3 0 0 0 .7 2.4h15.4a1.3 1.3 0 0 0 .7-2.4L12 9.7"/>
    {%- when 'scissors' -%}<circle cx="6.5" cy="17" r="2.5"/><circle cx="6.5" cy="7" r="2.5"/><path d="M8.6 8.4 20 16.5M8.6 15.6 20 7.5"/>
    {%- when 'dot' -%}'''
if "when 'headphones'" not in t:
    t = t.replace("    {%- when 'dot' -%}", new, 1)
open(p, 'w', encoding='utf-8', newline='\n').write(t)
ADD = [('headphones', 'Support'), ('hanger', 'Hanger'), ('scissors', 'Tailoring'), ('ruler', 'Size / fit'), ('sparkle', 'Sparkle')]
n = 0
for f in glob.glob('sections/*.liquid'):
    t = open(f, encoding='utf-8').read()
    if '{% schema %}' not in t: continue
    a = t.index('{% schema %}') + 12; b = t.index('{% endschema %}')
    sc = json.loads(t[a:b]); ch = [False]
    def fix(ss):
        for s in ss:
            if s.get('id') == 'icon' and s.get('type') == 'select':
                vals = {o['value'] for o in s['options']}
                if 'truck' in vals:
                    for v, l in ADD:
                        if v not in vals: s['options'].append({'value': v, 'label': l}); ch[0] = True
    fix(sc.get('settings', []))
    for bl in sc.get('blocks', []): fix(bl.get('settings', []))
    if ch[0]:
        t = t[:a] + '\n' + json.dumps(sc, indent=2, ensure_ascii=False) + '\n' + t[b:]
        open(f, 'w', encoding='utf-8', newline='\n').write(t); n += 1
print('sections', n)
