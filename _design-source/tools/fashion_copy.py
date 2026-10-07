"""Rewrite the inherited (home decor) default copy as fashion copy for Pandora. Exact-string replacements only."""
import os, glob, json
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
R = [
    ('Made for everyday living, and kept for years.', 'Made to be worn, and kept for years.'),
    ('<p>Solid wood frames and tailored upholstery made for daily use.</p>', '<p>Natural fibres and careful construction, made for daily wear.</p>'),
    ('<p>Performance fabrics that stand up to children, pets and long evenings.</p>', '<p>Fabrics that soften with every wash and hold their shape for seasons.</p>'),
    ('Made to order, made for your room', 'Made in our atelier'),
    ('<p>Choose the fabric, the finish and the proportions. Our made-to-order service builds a piece around your room.</p>', '<p>From first sketch to final press, every piece passes through the same small team of pattern cutters and makers.</p>'),
    ('Meet a designer in the showroom or by video to talk through your space and budget.', 'Every collection starts as a sketch and a fabric swatch in our studio.'),
    ('White-glove delivery to the room of your choice, packaging removed.', 'Pressed, folded in tissue and sent in recycled packaging.'),
    ('"name": "Showrooms"', '"name": "Stores"'), ('Visit our showrooms', 'Visit our stores'),
    ('<p>Sit on the sofas, feel the fabrics and plan your room with a designer.</p>', '<p>Try the collection on, feel the fabrics and book a fitting with a stylist.</p>'),
    ('"name": "Showroom"', '"name": "Store"'),
    ('"title": "Decor"', '"title": "Accessories"'),
    ('Shop by room', 'Shop by category'),
    ('"title": "Sofas"', '"title": "Dresses"'), ('"title": "Lounge chairs"', '"title": "Tops"'), ('"title": "Tables"', '"title": "Knitwear"'),
    ('"title": "Lighting"', '"title": "Outerwear"'), ('"title": "Rugs"', '"title": "Shoes"'), ('"title": "Textiles"', '"title": "Bags"'),
    ('"title": "Living room"', '"title": "Women"'), ('"default": "Living room"', '"default": "Women"'), ('"title": "Bedroom"', '"title": "Men"'),
    ('"title": "Dining"', '"title": "Accessories"'), ('"title": "Home office"', '"title": "Sale"'),
    ('"default": "Furniture"', '"default": "Women’s Collection"'),
    ('<p>Thoughtfully designed pieces for rooms that feel considered, comfortable, and unmistakably yours.</p>', '<p>Considered contemporary essentials designed to move with you, season after season.</p>'),
    ('Designed for everyday living.', 'Designed to be worn often.'),
    ('Warm woods, organic textures, and timeless forms.', 'Fluid satins, soft tailoring and timeless shapes.'),
    ('Soft, looped\\nLiving rooms\\nHigh\\nno\\nyes\\nno', 'Fluid, lustrous\\nEvenings\\nMedium\\nno\\nyes\\nno'),
    ('Crisp, breathable\\nBedrooms\\nMedium\\nyes\\nno\\nyes', 'Crisp, breathable\\nWarm days\\nHigh\\nyes\\nno\\nyes'),
    ('Plush, rich\\nEvening rooms\\nHigh\\nno\\nyes\\nno', 'Soft, warm\\nCold days\\nHigh\\nno\\nyes\\nno'),
    ('"title": "Bouclé"', '"title": "Satin"'), ('"title": "Linen"', '"title": "Linen"'), ('"title": "Velvet"', '"title": "Merino"'),
    ('Forty-five unhurried minutes with a Pandora designer — in the showroom or by video — to plan a room that feels like y', 'Forty-five unhurried minutes with a Pandora stylist — in store or by video — to build a wardrobe that feels like y'),
    ('<p>Thoughtfully designed pieces for better everyday living.</p>', '<p>Contemporary fashion, thoughtfully chosen for every day.</p>'),
    ('"name": "Decor"', '"name": "Accessories"'),
    ('Something for every room', 'Something for everyone'),
    ('Vases, cushions, candles and throws.', 'Scarves, jewellery and small leather goods.'),
    ('Side tables, lamps and mirrors.', 'Knitwear, bags and silk pieces.'),
    ('Sofas, dining tables and sideboards.', 'Coats, tailoring and occasion dresses.'),
    ('Designed for better living', 'Autumn / Winter 2026'),
    ('Make space for beautiful living', 'The New Season Edit'),
    ('<p>Thoughtfully designed furniture and objects for a home that feels like you.</p>', '<p>Considered contemporary fashion, designed for the pieces you reach for again and again.</p>'),
    ('<p>Warm woods, organic textures, and timeless forms inspired by nature.</p>', '<p>Fluid satins, soft tailoring and timeless shapes for the new season.</p>'),
    ('<p>Discover the finishing touches that transform a room.</p>', '<p>Discover the finishing touches that make an outfit.</p>'),
    ('Shop home accessories', 'Shop accessories'),
    ('Soft Bouclé Fabric', 'Luminous satin'), ('Comfortable, tactile texture.', 'Soft drape, subtle sheen.'), ('Solid Wood Frame', 'Bias cut'),
    ('The art of slow living', 'The art of getting dressed'),
    ('<p>Create a home that gives you room to breathe. Discover timeless pieces, natural textures, and thoughtful details designed for everyday living.</p>',
     '<p>Pieces that feel considered without trying too hard — designed to layer, mix and wear for years.</p>'),
    ('Living, considered', 'The occasion edit'), ('The pieces that anchor a room', 'Designed for your next occasion'), ('Explore living room', 'Discover the edit'),
    ('A more considered way to furnish', 'A more considered way to dress'),
    ('<p>Start with one piece you love, then let the room grow around it.</p>', '<p>Start with one piece you love, then build the wardrobe around it.</p>'),
    ('<p>Choose from over 40 fabrics and three depths. Every made-to-order piece is built for your room in 8–10 weeks.</p>', '<p>Every piece comes with a size guide, free alterations advice and 30-day returns.</p>'),
    ('"default": "Elle Decor"', '"default": "Vogue"'), ('Living Journal', 'The Style Journal'), ('The armchair we keep coming back to.', 'The slip dress we keep coming back to.'), ('Home Weekly', 'Fashion Weekly'),
    ('<p>Warm woods, tactile fabrics and enduring forms, chosen to become part of your everyday.</p>', '<p>Effortless pieces for the places you are going — and the ones you discover along the way.</p>'),
    ('Free fabric samples available for every upholstered piece.', 'Free alterations advice on every order.'),
    ('Solid oak · Bouclé · Hand finished', 'Recycled satin · Bias cut · Midi length'),
    ('Includes white-glove delivery: room of choice, unpacking and packaging removal.', 'Sent pressed and folded in tissue, in recycled packaging.'),
    ('sofa, lamp, oak, bouclé', 'dresses, blazers, knitwear, bags'),
    ('"default": "Bouclé"', '"default": "Satin"'),
    ('Wool-blend loop\\nWarm, tactile feel\\nBest for living rooms', 'Recycled polyester satin\\nFluid, lustrous drape\\nBest for evenings'),
    ('Shop bouclé', 'Shop satin'),
    ('Stonewashed linen blend\\nRemovable, washable covers\\nBest for bedrooms', 'Washed linen\\nBreathable and crisp\\nBest for warm days'),
    ('Performance velvet\\nSpill resistant\\nBest for evening rooms', 'Fine merino\\nSoft and temperature-regulating\\nBest for layering'),
    ('Pieces for every room', 'Pieces for every day'),
    ('"default": "armchair"', '"default": "sparkle"'),
    ('<p>Sofas, armchairs and coffee tables made for long evenings.</p>', '<p>Dresses, tailoring and knitwear for every occasion.</p>'),
    ('<p>Beds, bedside tables and soft textiles for slower mornings.</p>', '<p>Shirts, coats and denim with a clean, easy fit.</p>'),
    ('<p>Tables and chairs made for gathering, every day.</p>', '<p>Bags, jewellery and the finishing touches.</p>'),
    ('White-glove delivery', 'Free shipping over $75'),
    ('<p>Room of choice, set up and packaging removed.</p>', '<p>Carefully packed and dispatched in 1–2 business days.</p>'),
    ('<p>Solid wood frames and a one-year warranty.</p>', '<p>Natural fibres and careful construction.</p>'),
    ('Your room, in three steps', 'Your fit, in three steps'),
    ('<p>Feel the fabrics and finishes at home before you decide.</p>', '<p>Check the size guide and the model’s size on every product page.</p>'),
    ('<p>White-glove delivery to the room of your choice.</p>', '<p>Free returns within 30 days if it isn’t quite right.</p>'),
    ('<p>Solid wood frames, tailored upholstery and finishes applied by hand in small family workshops.</p>', '<p>Pattern-cut in our studio and made in small runs by makers we know by name.</p>'),
    ('<p>Oak, travertine, linen and wool — chosen to age beautifully and feel warm to the touch.</p>', '<p>Silk, linen, merino and recycled satin — chosen to feel as good as they look.</p>'),
    ('White-glove, room of your choice', 'Free shipping and easy returns'),
    ('<p>Our team brings larger pieces into the room you choose, sets them up and takes the packaging away.</p>', '<p>Free shipping on orders over $75 and free returns within 30 days.</p>'),
    ('Make your home a little more beautiful.', 'Get 10% off your first order'),
    ('"default": "room"', '"default": "hero"'),
    ('<p>Every piece begins with responsibly sourced wood, natural fibres and a focus on lasting comfort.</p>', '<p>Every piece begins with natural fibres, careful cutting and a focus on lasting wear.</p>'),
    ('"default": "In their homes"', '"default": "Worn and loved"'),
    ('<p>Start with one piece you love, then let the room grow around it. Our furniture is designed to layer easily, age beautifully and feel at home from the very first day.</p>',
     '<p>Start with one piece you love, then build around it. Our pieces are designed to layer easily, wear beautifully and feel like yours from the very first day.</p>'),
    ('<p>Layer sculptural forms, tactile finishes, and low-lit warmth for an interior that feels effortlessly composed.</p>', '<p>Tap the dots to shop every piece in this look.</p>'),
    ('#HomeWithPandora', '#WornByPandora'), ('<p>Tap a room to shop the pieces in it.</p>', '<p>Tap a look to shop the pieces in it.</p>'), ('@oakandlinen', '@studio.amelia'),
    ('Made for real homes', 'Words We Keep'),
    ('Everything feels beautifully considered. The quality and design completely transformed our living room.', 'Share a few words from a real customer here.'),
    ('The lamp is even more beautiful in person. It gives the whole room a softer, warmer feeling.', 'Share a few words from a real customer here.'),
    ('From one armchair to a home full of considered pieces.', 'From one slip dress to a wardrobe of considered pieces.'),
    ('The first chair', 'The first dress'),
    ('One bouclé armchair, built in a small family workshop.', 'One bias-cut slip dress, sewn in a small studio.'),
    ('Sofas, tables and lighting designed to live together.', 'Tailoring, knitwear and accessories designed to work together.'),
    ('Responsibly sourced wood', 'Recycled and natural fibres'),
    ('Every piece now made from responsibly sourced wood.', 'Most of our fabrics are now natural or recycled.'),
    ('Thoughtful pieces for better everyday living.', 'Contemporary fashion, thoughtfully chosen.'),
    ('"default": "In real homes"', '"default": "Worn by you"'), ('<p>Real rooms from our community — tap to watch.</p>', '<p>Real outfits from our community — tap to watch.</p>'),
    ('The sofa everyone fights over.', 'The dress everyone asks about.'),
    ('Our reading corner, finally.', 'Dinner plans, sorted.'), ('The texture is unreal.', 'The drape is unreal.'),
    ('Delivery team set it all up.', 'Fits like it was made for me.'), ('Sat in every single day.', 'Worn every single week.'),
]
n = 0
for f in glob.glob('sections/*.liquid'):
    t = open(f, encoding='utf-8').read(); o = t
    for a, b in R: t = t.replace(a, b)
    if t != o:
        open(f, 'w', encoding='utf-8', newline='\n').write(t); n += 1
# founder note
p = 'sections/founder-note.liquid'
t = open(p, encoding='utf-8').read()
if 'I started Pandora Fashi because the rooms' in t:
    a = t.index('I started Pandora Fashi because the rooms'); e = t.index('</p>', a)
    t = t[:a] + 'I started Pandora Fashi because the clothes we love most are rarely the loudest — they are the most considered. Every piece we make is one we would reach for again and again.' + t[e:]
    open(p, 'w', encoding='utf-8', newline='\n').write(t)
# placeholder drawing labels
LBL = {'room': 'Editorial (wide)', 'chair': 'Dress', 'sofa': 'Lifestyle', 'lamp': 'Coat', 'vase': 'Bag', 'table': 'Shoes', 'bed': 'Lifestyle (alt)', 'plant': 'Accessory', 'hero': 'Editorial (wide)'}
for f in ['sections/hero.liquid', 'sections/image-with-text.liquid', 'sections/slideshow.liquid']:
    t = open(f, encoding='utf-8').read()
    a = t.index('{% schema %}') + 12; b = t.index('{% endschema %}')
    sc = json.loads(t[a:b])
    def fix(ss):
        for s in ss:
            if s.get('id') in ('placeholder_art', 'art') and s.get('options'):
                for o in s['options']: o['label'] = LBL.get(o['value'], o['label'])
                s['label'] = 'Placeholder illustration'
    fix(sc.get('settings', []))
    for bl in sc.get('blocks', []): fix(bl.get('settings', []))
    t = t[:a] + '\n' + json.dumps(sc, indent=2, ensure_ascii=False) + '\n' + t[b:]
    open(f, 'w', encoding='utf-8', newline='\n').write(t)
for f in glob.glob('sections/*.liquid'):
    t = open(f, encoding='utf-8').read()
    if '{% schema %}' in t: json.loads(t[t.index('{% schema %}') + 12:t.index('{% endschema %}')])
print('files changed', n)
