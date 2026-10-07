"""One-off: rebrand the forked Haven backbone as Pandora."""
import os, glob
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
for s in ['room-gallery', 'room-makeover', 'swatch-band', 'product-dimensions', 'fit-checker']:
    p = f'sections/{s}.liquid'
    if os.path.exists(p): os.remove(p)
ren = {'assets/section-haven-extras.css': 'assets/section-guides.css', 'assets/section-haven-more.css': 'assets/section-more.css', 'assets/section-haven.css': 'assets/section-core.css'}
for a, b in ren.items():
    if os.path.exists(a): os.replace(a, b)
files = [f for d in ('assets', 'sections', 'snippets', 'config', 'locales', 'layout', 'templates') for f in glob.glob(f'{d}/**/*', recursive=True) if os.path.isfile(f)]
subs = [('section-haven-extras.css', 'section-guides.css'), ('section-haven-more.css', 'section-more.css'), ('section-haven.css', 'section-core.css'),
        ('HavenCart', 'PandoraCart'), ('HavenFormatMoney', 'PandoraFormatMoney'),
        ('"value": "haven"', '"value": "classic"'), ('"default": "haven"', '"default": "classic"'), ("ratio: 'haven'", "ratio: 'classic'"),
        ('"image_ratio": "haven"', '"image_ratio": "classic"'), ('Haven (4:4.75)', 'Classic (4:4.75)'),
        ("'haven:", "'pandora:"), ('@havenandco', '@pandorafashi'),
        ('Haven & Co.', 'Pandora Fashi'), ('HAVEN & CO.', 'PANDORA FASHI'), ('HAVEN', 'PANDORA'), ('Haven', 'Pandora')]
n = 0
for f in files:
    try: t = open(f, encoding='utf-8').read()
    except UnicodeDecodeError: continue
    o = t
    for a, b in subs: t = t.replace(a, b)
    if t != o:
        open(f, 'w', encoding='utf-8', newline='\n').write(t); n += 1
print('changed', n)
