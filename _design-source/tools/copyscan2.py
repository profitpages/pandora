"""Second copy scan: leftover decor / wrong-threshold phrases in section schemas."""
import os, glob, re
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
pat = re.compile(r'(?i)(fabric sample|\$100|\$150|plan your space|your space|showroom|made to order|made-to-order|white.glove|interior|furnish|easy care)')
for f in sorted(glob.glob('sections/*.liquid')):
    t = open(f, encoding='utf-8').read()
    if '{% schema %}' not in t: continue
    s = t[t.index('{% schema %}'):]
    for m in sorted(set(re.findall(r'"(?:default|text|title|heading|kicker|quote|content|values|facts|name)": "((?:[^"\\]|\\.)*)"', s))):
        if pat.search(m): print(os.path.basename(f), '|', m[:140])
