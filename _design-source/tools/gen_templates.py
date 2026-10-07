"""Builds Pandora's JSON templates + header/footer groups from section presets (Canva copy).
Run: python _design-source/tools/gen_templates.py   (QA demo templates index.sections-demo*.json are git-ignored)."""
import json, os, re, glob
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))


def schema(name):
    t = open(f'sections/{name}.liquid', encoding='utf-8').read()
    return json.loads(t[t.index('{% schema %}') + 12:t.index('{% endschema %}')])


def sec(name, preset=None, settings=None, blocks=None):
    sc = schema(name)
    pr = None
    if sc.get('presets'):
        pr = next((p for p in sc['presets'] if p['name'] == preset), None) if preset else sc['presets'][0]
        assert pr is not None or preset is None, (name, preset, [p['name'] for p in sc['presets']])
    st = dict(pr.get('settings', {})) if pr else {}
    st.update(settings or {})
    st = {k: v for k, v in st.items() if v is not None}
    defs = {x['id']: x for x in sc.get('settings', []) if 'id' in x}
    bad = set(st) - set(defs)
    assert not bad, (name, bad)
    for k, v in st.items():
        if defs[k].get('type') == 'select': assert v in [o['value'] for o in defs[k]['options']], (name, k, v)
    out = {"type": name, "settings": st}
    bl = blocks if blocks is not None else (pr.get('blocks', []) if pr else [])
    if bl:
        btypes = {b['type']: {x['id']: x for x in b.get('settings', []) if 'id' in x} for b in sc.get('blocks', [])}
        out['blocks'] = {}; out['block_order'] = []
        for i, b in enumerate(bl, 1):
            assert b['type'] in btypes, (name, b['type'])
            bad = set(b.get('settings', {})) - set(btypes[b['type']])
            assert not bad, (name, b['type'], bad)
            for k, v in b.get('settings', {}).items():
                d = btypes[b['type']][k]
                if d.get('type') == 'select': assert v in [o['value'] for o in d['options']], (name, b['type'], k, v)
            bid = f"{b['type'].replace('@', '')}_{i}"
            out['blocks'][bid] = {"type": b['type'], "settings": b.get('settings', {})}
            out['block_order'].append(bid)
    return out


def write(path, secs, layout=None):
    assert len(secs) <= 25, path
    d = {"sections": {k: v for k, v in secs}, "order": [k for k, _ in secs]}
    if layout: d = {"layout": layout, **d}
    os.makedirs(os.path.dirname(path), exist_ok=True)
    json.dump(d, open(path, 'w', encoding='utf-8', newline='\n'), indent=2, ensure_ascii=False)


for f in glob.glob('templates/*.json') + glob.glob('templates/customers/*.json'):
    os.remove(f)

ALL = '/collections/all'
BEST = '/collections/all?sort_by=best-selling'
NEW = '/collections/all?sort_by=created-descending'
cat = lambda title: {"type": "collection", "settings": {"title": title}}
quote = lambda q: {"type": "testimonial", "settings": {"stars": 5, "quote": q, "author": "Customer name", "detail": "Verified buyer"}}

# ---------- HOME (Canva order) ----------
write('templates/index.json', [
    ("hero", sec('split-hero')),
    ("categories", sec('collection-grid', settings={"kicker": "Explore the collection", "heading": "Shop by Category", "text": "", "heading_align": "left",
        "link_label": "View all", "link": "/collections", "label_position": "below", "tile_link_label": "", "ratio": "tall", "columns": 4, "columns_mobile": "2"},
        blocks=[cat('Dresses'), cat('Tops'), cat('Shoes'), cat('Bags')])),
    ("new_arrivals", sec('featured-products', settings={"kicker": "Just landed", "heading": "New Arrivals", "text": "", "heading_align": "center", "link_label": "",
        "limit": 4, "columns": 4, "layout": "grid", "card_style": "plain", "image_ratio": "portrait34", "quick_add_position": "overlay", "show_rating": False, "color_scheme": "scheme-1"})),
    ("sale_promo", sec('promo-banner', 'Editorial banner', settings={"color_scheme": "scheme-1"}, blocks=[
        {"type": "promo", "settings": {"layout": "chair", "kicker": "Limited time", "heading": "Summer Sale – Up to 40% Off",
            "text": "<p>A considered selection of seasonal pieces, now with a little more room to discover.</p>", "link_label": "Shop the sale", "link": "/collections/sale", "color_scheme": "scheme-4"}}])),
    ("best_sellers", sec('featured-products', settings={"kicker": "The icons", "heading": "Best Sellers", "text": "", "heading_align": "left", "link_label": "Shop all", "link": BEST,
        "link_position": "header", "limit": 4, "columns": 4, "layout": "grid", "card_style": "plain", "image_ratio": "portrait34", "quick_add_position": "overlay", "show_rating": True, "color_scheme": "scheme-1"})),
    ("story", sec('brand-story')),
    ("trust", sec('trust-bar', settings={"show_icons": True, "caps": True, "full_width": True, "color_scheme": "scheme-1"}, blocks=[
        {"type": "item", "settings": {"icon": "truck", "title": "Free shipping", "text": ""}},
        {"type": "item", "settings": {"icon": "return", "title": "Easy returns", "text": ""}},
        {"type": "item", "settings": {"icon": "shield-check", "title": "Secure payment", "text": ""}},
        {"type": "item", "settings": {"icon": "headphones", "title": "24/7 support", "text": ""}}])),
    ("instagram", sec('social-gallery', settings={"kicker": "Follow along", "heading": "@pandorafashi", "text": "", "layout": "grid", "columns": 6, "link_label": "", "color_scheme": "scheme-1"})),
    ("reviews", sec('testimonials', settings={"layout": "cards", "kicker": "From our community", "heading": "Words We Keep", "text": "", "color_scheme": "scheme-3"}, blocks=[
        quote("The pieces feel considered without trying too hard. I wear my blazer everywhere."),
        quote("Beautiful fabric, clean fit, and the kind of quality that makes getting dressed easy."),
        quote("This has become my first stop whenever I want something quietly special.")])),
    ("newsletter", sec('newsletter', settings={"layout": "center", "field_style": "box", "kicker": "A note from us", "heading": "Get 10% off your first order",
        "text": "<p>Join for first access to new collections, considered edits, and private offers.</p>", "placeholder": "Enter your email address", "button_label": "Subscribe",
        "consent": "By subscribing, you agree to receive email updates. You can unsubscribe at any time.", "color_scheme": "scheme-5"})),
])

# ---------- PRODUCT ----------
coll = lambda h, src, c: {"type": "collapsible", "settings": {"heading": h, "source": src, "content": c}}
q = lambda qq, aa: {"type": "question", "settings": {"question": qq, "answer": aa}}
main_blocks = [
    {"type": "kicker", "settings": {"source": "collection"}},
    {"type": "title"},
    {"type": "price", "settings": {"show_stock": False, "show_rating": True}},
    {"type": "description"},
    {"type": "divider"},
    {"type": "variant_picker", "settings": {"label_prefix": "Select", "size_guide_option": "Size", "size_guide_label": "Size guide", "size_guide_title": "Size guide",
        "size_guide_text": "<p>Take your regular size for a close, fluid fit. Between sizes? Size up for a relaxed drape.</p><ul><li>XS — bust 80 cm · waist 62 cm · hip 88 cm</li><li>S — bust 84 cm · waist 66 cm · hip 92 cm</li><li>M — bust 88 cm · waist 70 cm · hip 96 cm</li><li>L — bust 94 cm · waist 76 cm · hip 102 cm</li><li>XL — bust 100 cm · waist 82 cm · hip 108 cm</li></ul><p>Use the size finder further down this page to match your measurements.</p>"}},
    {"type": "divider"},
    {"type": "buy_buttons", "settings": {"inline_qty": True, "show_buy_now": False, "show_wishlist": True}},
    {"type": "inventory", "settings": {"show_in_stock": False, "in_stock_text": "", "threshold": 5}},
    coll("Delivery", "shipping", "<p>Free shipping on orders over $75. Orders are carefully packed and dispatched within 1–2 business days.</p>"),
    coll("Returns", "custom", "<p>Returns are accepted within 30 days of delivery, provided your piece is unworn and returned with original tags.</p>"),
    coll("Garment care", "care", "<p>Follow the care label inside the garment. Steam gently and store on a padded hanger.</p>"),
    coll("Product details", "description", ""),
    coll("Materials", "materials", "<p>Fabric composition is listed on the care label.</p>"),
    coll("Fit & sizing", "custom", "<p>See the size guide for measurements. Model information is shown in the product description where available.</p>"),
]
write('templates/product.json', [
    ("main", sec('main-product', settings={"show_breadcrumb": True, "sticky_bar": True, "thumbs_position": "left", "lifestyle_first": False, "show_badge": False, "show_wishlist": False, "enable_zoom": True}, blocks=main_blocks)),
    ("fit_care", sec('fit-care')),
    ("bought_together", sec('frequently-bought')),
    ("trust", sec('trust-bar', settings={"show_icons": True, "caps": True, "full_width": True, "color_scheme": "scheme-3"}, blocks=[
        {"type": "item", "settings": {"icon": "truck", "title": "Free shipping over $75", "text": ""}},
        {"type": "item", "settings": {"icon": "return", "title": "30-day returns", "text": ""}},
        {"type": "item", "settings": {"icon": "shield-check", "title": "Secure payment", "text": ""}},
        {"type": "item", "settings": {"icon": "headphones", "title": "Stylist support", "text": ""}}])),
    ("promo", sec('image-with-text', settings={"layout": "split", "image_side": "left", "placeholder_art": "sofa", "min_height": 440, "kicker": "The Occasion Edit", "kicker_plain": True,
        "heading": "Designed for your next occasion", "text": "<p>From late dinners to unforgettable entrances, discover pieces that turn getting dressed into a ritual.</p>",
        "button_label": "Discover the edit", "button_link": ALL, "button_style": "solid", "color_scheme": "scheme-7", "section_scheme": "scheme-1"})),
    ("complete_look", sec('complete-the-look', settings={"kicker": "Styling notes", "heading": "Complete the look", "text": "", "link_label": "", "limit": 4, "columns": 4,
        "image_ratio": "portrait34", "show_bundle": False, "show_quick_add": True, "color_scheme": "scheme-1"})),
    ("lookbook", sec('lookbook', settings={"kicker": "Styled by us", "heading": "Ways to wear it", "columns": 3, "color_scheme": "scheme-1"})),
    ("size_finder", sec('size-finder', settings={"kicker": "Find your fit", "heading": "Which size am I?", "color_scheme": "scheme-3"})),
    ("reviews", sec('reviews', settings={"kicker": "Worn and loved", "heading": "Customer reviews", "write_label": "Write a review", "color_scheme": "scheme-1"})),
    ("faq", sec('faq', settings={"kicker": "Good to know", "heading": "Questions, answered", "text": "", "layout": "side", "style": "plus", "align": "left", "color_scheme": "scheme-1"}, blocks=[
        q("How does this piece fit?", "<p>Our pieces are cut for a close, fluid fit. Use the size guide or the size finder on this page — and if you are between sizes, size up for a relaxed drape.</p>"),
        q("When will my order arrive?", "<p>Orders are dispatched within 1–2 business days. Shipping is free on orders over $75.</p>"),
        q("Can I return or exchange it?", "<p>Yes. Return unworn pieces with their original tags within 30 days of delivery.</p>"),
        q("How should I care for it?", "<p>Follow the care label inside the garment. Steam rather than iron delicate fabrics, and store on a padded hanger.</p>")])),
    ("recommendations", sec('product-recommendations', settings={"intent": "related", "kicker": "You may also like", "heading": "More to discover", "limit": 4, "columns": 4,
        "layout": "grid", "card_style": "plain", "image_ratio": "portrait34", "show_quick_add": True, "color_scheme": "scheme-1"})),
    ("recent", sec('recently-viewed', settings={"kicker": "", "heading": "Recently viewed", "link_label": "", "color_scheme": "scheme-1"})),
    ("newsletter", sec('newsletter', settings={"layout": "split", "field_style": "line", "kicker": "A note from Pandora Fashi", "heading": "Get 10% off your first order",
        "text": "", "placeholder": "Your email address", "button_label": "Subscribe", "color_scheme": "scheme-6"})),
])

# ---------- COLLECTION ----------
tabs = [{"type": "tab", "settings": {"label": l}} for l in ['All Women', 'New In', 'Dresses', 'Tops', 'Shoes', 'Bags', 'Sale']]
write('templates/collection.json', [
    ("banner", sec('collection-hero', settings={"layout": "overlay", "show_breadcrumb": True, "kicker": "", "support": "", "link_label": "", "show_count": False, "color_scheme": "scheme-6"})),
    ("intro", sec('rich-text', settings={"alignment": "center", "width": 700, "card": False, "color_scheme": "scheme-1", "section_scheme": "scheme-1"}, blocks=[
        {"type": "kicker", "settings": {"text": "The collection"}},
        {"type": "heading", "settings": {"heading": "The Women’s Edit", "size": "section"}},
        {"type": "text", "settings": {"text": "<p>A study in modern proportion, tactile fabric, and pieces that make getting dressed feel instinctive.</p>"}}])),
    ("grid", sec('main-collection', settings={"filter_layout": "sidebar", "columns": 4, "columns_mobile": "2", "card_style": "plain", "image_ratio": "portrait34",
        "quick_add_position": "overlay", "per_page": 12, "load_more": True, "show_density": False}, blocks=tabs + [
        {"type": "promo", "settings": {"style": "overlay", "position": 5, "width": "half", "kicker": "", "heading": "Made for every moment",
            "text": "<p>Effortless pieces for the places you are going — and the ones you discover along the way.</p>", "link_label": "Shop the edit", "link": NEW, "color_scheme": "scheme-8"}}])),
    ("recent", sec('recently-viewed', settings={"kicker": "", "heading": "Recently Viewed", "link_label": "", "color_scheme": "scheme-3"})),
    ("newsletter", sec('newsletter', settings={"layout": "center", "field_style": "box", "kicker": "", "heading": "Get 10% off your first order",
        "text": "<p>Sign up for new arrivals, private edits and considered inspiration.</p>", "placeholder": "Email address", "button_label": "Subscribe",
        "consent": "By subscribing, you agree to receive Pandora Fashi news. You can unsubscribe at any time.", "color_scheme": "scheme-6"})),
    ("trust", sec('trust-bar', settings={"show_icons": True, "caps": True, "full_width": True, "color_scheme": "scheme-1"}, blocks=[
        {"type": "item", "settings": {"icon": "truck", "title": "Free shipping", "text": ""}},
        {"type": "item", "settings": {"icon": "return", "title": "Easy returns", "text": ""}},
        {"type": "item", "settings": {"icon": "shield-check", "title": "Secure payment", "text": ""}},
        {"type": "item", "settings": {"icon": "headphones", "title": "24/7 support", "text": ""}}])),
])

# ---------- Other pages ----------
write('templates/list-collections.json', [("main", sec('main-list-collections', settings={"kicker": "Discover Pandora", "heading": "All collections", "tile_link_label": "Explore →"}))])
write('templates/cart.json', [("main", sec('main-cart')),
    ("also", sec('featured-products', settings={"kicker": "", "heading": "You might also like", "heading_align": "left", "link_label": "", "limit": 4, "columns": 4, "card_style": "plain", "image_ratio": "portrait34"}))])
write('templates/search.json', [("main", sec('main-search'))])
write('templates/page.json', [("main", sec('main-page'))])
write('templates/page.contact.json', [("main", sec('main-page')), ("form", sec('contact-form')), ("stores", sec('boutiques'))])
write('templates/page.wishlist.json', [("main", sec('main-wishlist'))])
write('templates/blog.json', [("main", sec('main-blog'))])
write('templates/article.json', [("main", sec('main-article')),
    ("journal", sec('blog-posts', settings={"heading": "More from the journal", "kicker": "Keep reading", "link_label": ""}))])
write('templates/404.json', [("main", sec('main-404')),
    ("best", sec('featured-products', settings={"kicker": "While you're here", "heading": "Best Sellers", "heading_align": "left", "link_label": "", "card_style": "plain", "image_ratio": "portrait34", "limit": 4, "columns": 4}))])
write('templates/password.json', [("main", sec('main-password'))], layout='password')
for n, s in [("login", "main-login"), ("register", "main-register"), ("account", "main-account"), ("order", "main-order"),
             ("addresses", "main-addresses"), ("activate_account", "main-reset-password"), ("reset_password", "main-reset-password")]:
    write(f'templates/customers/{n}.json', [("main", sec(s))])

# ---------- QA demo pages ----------
optional = [s for s in sorted(os.path.basename(f)[:-7] for f in glob.glob('sections/*.liquid'))
            if not s.startswith('main-') and s not in ('header', 'footer', 'announcement-bar', 'cart-drawer', 'cart-icon-bubble',
               'predictive-search', 'quick-add', 'card-render', 'cart-recommendations')]
entries = []
for n in optional:
    sc = schema(n)
    if not sc.get('presets'): continue
    eo = sc.get('enabled_on')
    if eo and 'index' not in eo.get('templates', []): continue
    for p in sc['presets']:
        key = re.sub(r'[^a-z0-9]+', '_', (n + '_' + p['name']).lower())[:40]
        entries.append((key, sec(n, p['name'])))
for i in range(0, len(entries), 25):
    write(f'templates/index.sections-demo{"" if i == 0 else "-" + str(i // 25 + 1)}.json', entries[i:i + 25])
print('demo sections:', len(entries))

# ---------- Header & footer groups ----------
hg = {"type": "header", "name": "Header group", "sections": {
    "announcement": {"type": "announcement-bar", "blocks": {
        "a1": {"type": "announcement", "settings": {"text": "Free shipping on orders over $75", "link": "", "icon": "none"}},
        "a2": {"type": "announcement", "settings": {"text": "New arrivals every week", "link": "", "icon": "none"}}},
        "block_order": ["a1", "a2"], "settings": {"enable": True, "color_scheme": "scheme-6", "caps": True, "interval": 5}},
    "header": {"type": "header", "settings": {"menu": "main-menu", "logo_position": "left", "nav_style": "caps", "sticky": True, "mega_images": True, "cart_style": "icon",
        "show_search": True, "show_account": True, "show_wishlist": True, "color_scheme": "scheme-1", "menu_scheme": "scheme-1",
        "sheet_note": "Free shipping on orders over $75."}}},
    "order": ["announcement", "header"]}
json.dump(hg, open('sections/header-group.json', 'w', encoding='utf-8', newline='\n'), indent=2, ensure_ascii=False)
fg = {"type": "footer", "name": "Footer group", "sections": {"footer": {"type": "footer", "blocks": {
    "shop": {"type": "menu", "settings": {"heading": "Shop", "menu": "main-menu"}},
    "help": {"type": "menu", "settings": {"heading": "Help", "menu": "footer"}},
    "about": {"type": "menu", "settings": {"heading": "About", "menu": "footer"}},
    "contact": {"type": "text", "settings": {"heading": "Contact", "text": "<p>hello@yourstore.com<br>Mon–Fri, 9am–5pm</p>"}}},
    "block_order": ["shop", "help", "about", "contact"],
    "settings": {"color_scheme": "scheme-6", "blurb": "<p>Contemporary fashion, thoughtfully chosen for every day.</p>", "show_social": True,
                 "show_country": True, "show_language": True, "show_policies": True, "show_payment": True}},
    "welcome": sec('welcome-popup')}, "order": ["footer", "welcome"]}
json.dump(fg, open('sections/footer-group.json', 'w', encoding='utf-8', newline='\n'), indent=2, ensure_ascii=False)
print(sorted(os.listdir('templates')))
