"""Second fashion copy pass (leftovers found by copyscan2.py)."""
import os, glob, json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
R = [
    ('"Easy care"', '"Easy returns"'),
    ('"heading": "Made to order"', '"heading": "Made in small runs"'), ('"default": "Made to order"', '"default": "Made in small runs"'),
    ('"kicker": "Made to order"', '"kicker": "Made in small runs"'),
    ('<p>Finishing touches to statement pieces — find what fits your space.</p>', '<p>From small treasures to statement pieces — find the perfect present.</p>'),
    ('Free standard shipping on orders over $100. Orders typically ship within 1–2 business days.', 'Free standard shipping on orders over $75. Orders typically ship within 1–2 business days.'),
    ('Free shipping over $100', 'Free shipping over $75'), ('On orders over $150', 'On orders over $75'), ('On orders over $100', 'On orders over $75'),
    ('Order a free fabric sample before you decide.', 'Not sure of your size? Our stylists can help.'),
    ('Free fabric samples', 'Free returns'),
    ('Measure your space', 'Find your size'),
    ('Plan your space', 'Find your fit'),
]
n = 0
for f in glob.glob('sections/*.liquid'):
    t = open(f, encoding='utf-8').read(); o = t
    for a, b in R: t = t.replace(a, b)
    if t != o:
        open(f, 'w', encoding='utf-8', newline='\n').write(t); n += 1
for f in glob.glob('sections/*.liquid'):
    t = open(f, encoding='utf-8').read()
    if '{% schema %}' in t: json.loads(t[t.index('{% schema %}') + 12:t.index('{% endschema %}')])
print('files changed', n)
