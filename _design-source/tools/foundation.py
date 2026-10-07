"""Pandora foundation: color schemes, fonts, layout defaults (from the Canva tokens)."""
import json, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))

SCHEMES = {
    # name: bg, text, muted, accent, card, border, button, button_label, outline, shadow
    'scheme-1': ('Paper', '#faf8f5', '#111111', '#706b66', '#8f6a40', '#f1ece6', '#dcd7d0', '#111111', '#faf8f5', '#111111', '#2b2118'),
    'scheme-2': ('Linen', '#e8ddd1', '#111111', '#5d564f', '#7a5a36', '#faf8f5', '#d3c5b6', '#111111', '#faf8f5', '#111111', '#2b2118'),
    'scheme-3': ('Soft stone', '#eee8e1', '#111111', '#5f5952', '#7a5a36', '#faf8f5', '#d9d1c8', '#111111', '#faf8f5', '#111111', '#2b2118'),
    'scheme-4': ('Gold', '#8f6a40', '#ffffff', '#f3e8da', '#f3e2c8', '#9d7850', '#a8855e', '#ffffff', '#111111', '#ffffff', '#1d140b'),
    'scheme-5': ('Sand', '#d6b69a', '#111111', '#3f3428', '#111111', '#faf8f5', '#c4a284', '#111111', '#faf8f5', '#111111', '#2b2118'),
    'scheme-6': ('Ink', '#111111', '#faf8f5', '#cfc8c1', '#d6b69a', '#1d1c1b', '#3d3a37', '#faf8f5', '#111111', '#faf8f5', '#000000'),
    'scheme-7': ('Blush', '#e7ded8', '#111111', '#514d49', '#9b4e4e', '#faf8f5', '#d4c6bd', '#111111', '#faf8f5', '#111111', '#2b2118'),
    'scheme-8': ('Rose', '#9b5a55', '#ffffff', '#f6e3e1', '#f6e3e1', '#a8665f', '#b17670', '#ffffff', '#111111', '#ffffff', '#2a1210'),
}
keys = ['background', 'text', 'muted', 'accent', 'card', 'border', 'button', 'button_label', 'secondary_button_label', 'shadow']
defaults = {
    'logo_width': 170, 'wordmark_style': 'spaced', 'wordmark_font': 'heading',
    'type_heading_font': 'playfair_display_n4', 'type_body_font': 'inter_n4', 'heading_scale': 100, 'body_scale': 100,
    'title_case': 'none', 'heading_case': 'uppercase',
    'page_width': 1340, 'section_spacing': 80, 'radius_card': 0, 'radius_image': 0, 'radius_button': 0, 'button_weight': '700',
    'animations_enable': True, 'reveal_enable': True, 'parallax_enable': True, 'depth': 3, 'shadow_intensity': 60,
    'decor_enable': False, 'float_enable': False, 'grain_enable': False, 'slab_offset': 0,
    'card_style': 'plain', 'card_ratio': 'portrait34', 'card_quick_add': 'overlay', 'card_button': 'solid', 'card_show_type': False, 'card_show_rating': True,
    'free_shipping_threshold': 75, 'cart_reassurance': 'Free shipping over $75 · 30-day returns', 'cart_gift_label': 'This order is a gift',
    'color_action': '#8f6a40', 'color_action_label': '#ffffff', 'color_accent_button': '#faf8f5', 'color_accent_button_label': '#111111',
    'color_linen': '#ece7e0', 'color_blush': '#e7ded8', 'color_champagne': '#d6b69a', 'color_stars': '#8f6a40',
    'color_sale': '#9b4e4e', 'color_sale_text': '#ffffff', 'color_badge_new': '#111111', 'color_low_stock': '#9b4e4e',
    'search_suggestions': 'Dresses, Blazers, Knitwear, Bags',
}
labels = {'color_action': 'Button hover (gold)', 'color_linen': 'Image backdrop', 'color_blush': 'Blush', 'color_champagne': 'Sand'}
sp = 'config/settings_schema.json'
d = json.load(open(sp, encoding='utf-8'))
d[0]['theme_name'] = 'Pandora'
for g in d:
    for s in g.get('settings', []):
        i = s.get('id')
        if s.get('type') == 'color_scheme_group':
            defs = {x['id']: x for x in s['definition']}
            for k, v in zip(keys, SCHEMES['scheme-1'][1:]): defs[k]['default'] = v
        if i == 'card_ratio':
            s['options'] = [{'value': 'portrait34', 'label': 'Portrait 3:4 (Pandora)'}, {'value': 'portrait', 'label': 'Portrait 4:5'},
                            {'value': 'classic', 'label': 'Classic (4:4.75)'}, {'value': 'square', 'label': 'Square'}, {'value': 'tall', 'label': 'Tall 2:3'}]
        if i == 'radius_button': s['info'] = '0 = square (Pandora). 40 = pill.'
        if i in defaults: s['default'] = defaults[i]
        if i in labels: s['label'] = labels[i]
    if g.get('name') == 'Delivery':
        g['settings'] = [s for s in g['settings'] if s.get('id') != 'delivery_white_glove_tag']
json.dump(d, open(sp, 'w', encoding='utf-8', newline='\n'), indent=2, ensure_ascii=False)

data = {'current': dict(defaults)}
data['current'].update({'social_instagram': 'https://instagram.com', 'social_pinterest': 'https://pinterest.com', 'social_facebook': 'https://facebook.com'})
data['current']['color_schemes'] = {sid: {'settings': {**dict(zip(keys, v[1:])), 'background_gradient': ''}} for sid, v in SCHEMES.items()}
json.dump(data, open('config/settings_data.json', 'w', encoding='utf-8', newline='\n'), indent=2, ensure_ascii=False)

# product card: 3:4 and 2:3 ratios
p = 'snippets/product-card.liquid'
t = open(p, encoding='utf-8').read()
if "when 'portrait34'" not in t:
    t = t.replace("    when 'tall'\n      assign ratio_value = 0.75\n", "    when 'portrait34', 'tall34'\n      assign ratio_value = 0.75\n    when 'tall'\n      assign ratio_value = 0.667\n", 1)
open(p, 'w', encoding='utf-8', newline='\n').write(t)
print('ok', "when 'portrait34'" in t)
