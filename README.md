# Pandora: Shopify OS 2.0 theme (contemporary fashion)

Built from the Canva site `pandora-fashi-shopify-homepage` (home, product page, collection page). Canva source and extracted copy are in `_design-source/`.

**The look is editorial luxury:**
- paper (#faf8f5) and ink (#111)
- Playfair Display titles in sentence case with tight tracking, Inter body text
- small uppercase letter-spaced eyebrows and buttons
- square forms and hairline rules
- a gold hover, rose for sale

## 1. Install
1. *Online Store › Themes › Add theme › Upload zip*, then choose `pandora-fashion-theme.zip`.
2. Create the menus `main-menu` (header; a link titled "Sale" is shown in rose) and `footer`.
3. Create a page with the template `page.wishlist` and pick it in *Theme settings › Wishlist*.
4. Assign collections to the collection page's category tabs and to the home "Shop by Category" tiles.
5. Replace the placeholder illustrations with your photography (section 5).

## 2. Theme settings
- **Typography:** Playfair Display + Inter from Shopify's font library (self-hosted WOFF2, preloaded). Titles are in sentence case; eyebrows are uppercase.
- **Layout:** page width 1340px, square corners (radius 0), and buttons square at 0 (40 makes them pills).
- **Cards:**
  - 3:4 portrait images
  - quick add slides up from the bottom of the photo
  - wishlist heart
  - Sale / New badges
- **Free shipping threshold:** $75. It drives the cart progress bar; the announcement copy is set separately.

### Colour schemes
| Scheme | Use |
|---|---|
| 1 Paper | Page background |
| 2 Linen #e8ddd1 | Home hero copy panel |
| 3 Soft stone #eee8e1 | Reviews band, recently viewed |
| 4 Gold #8f6a40 | Sale promo panel (darkened from Canva #b28a5a so white text passes WCAG AA) |
| 5 Sand #d6b69a | Home newsletter |
| 6 Ink #111 | Announcement, collection banner, collection newsletter, footer |
| 7 Blush #e7ded8 | Product page "Occasion edit" promo |
| 8 Rose #9b5a55 | Collection promo tile (darkened from #b97978 for contrast) |

## 3. Pages (Canva order)

**Home:**
- Split hero ("The New Season Edit", photo right, linen copy panel)
- Shop by Category (4 tiles, names below)
- New Arrivals
- Sale promo ("Summer Sale – Up to 40% Off")
- Best Sellers (with stars from your reviews app)
- Brand story (round portrait between hairlines, italic signature)
- Trust strip
- @pandorafashi gallery (6)
- Words We Keep (reviews)
- Newsletter ("Get 10% off your first order")

**Product** (info column laid out exactly as the Canva page):
- Breadcrumb.
- **Gallery:** a vertical thumbnail column beside a full-size main image, with arrows, zoom, video/3D and a count.
- **Info column:**
  - grey uppercase collection eyebrow, serif title
  - price on the left with the star rating on the right of the same row (rating comes only from your reviews app)
  - description, then a hairline
  - **COLOUR**, with the chosen colour named on the right, and round swatches with a ring on the selected one
  - **SELECT SIZE**, with the size guide link on the right, and five equal square boxes (sold-out sizes crossed out)
  - another hairline
  - quantity box, ADD TO BAG and a square wishlist button
  - rose "Low stock — only 4 left in Rosewood, S." note, shown only when stock is low
  - uppercase accordions with chevrons: Delivery · Returns · Garment care · Product details · Materials · Fit & sizing
- Sticky add-to-bag bar on mobile.
- Then, in order:
  - Fit & care
  - **Frequently bought together**
  - trust strip
  - Occasion edit promo
  - Complete the look
  - Lookbook ("Ways to wear it")
  - Size finder
  - Customer reviews (app)
  - FAQ
  - You may also like
  - Recently viewed
  - dark newsletter

**Colour swatches:** Shopify's swatch data (category metafields) is used when set. Otherwise the colour comes from *Theme settings › Colour swatches* (one "Name: #hex" per line, with common fashion colours included), or from the colour name itself (e.g. navy, teal). This applies to options named Color, Colour or Shade.

**Frequently bought together:** this product plus up to 3 companions, each with a checkbox, a live total (with the compare-at total) and one "Add selected to bag" request. It follows the main product's chosen variant. Companions come from, in order:
1. the product metafield `custom.frequently_bought_together` (list of products)
2. products picked in the section
3. Shopify's complementary recommendations (set them up in Search & Discovery), then related ones
4. optionally, store products, so a new store isn't empty

**Collection** (laid out as the Canva page):
- **Full-width collection banner:** darkened photo, with "HOME / WOMEN" breadcrumb, large serif title and description in the bottom-left. It uses the collection's own title, description and image.
- **Category bar:** a centred row of small uppercase links, with the current collection underlined. It scrolls sideways on phones.
- **"The Women's Edit" intro.**
- **Toolbar** between two hairlines:
  - "12 PIECES" on the left
  - "SORT BY" with an underlined select, and a "FILTER" text button, on the right
- **"Refine" sidebar** (220px): filter groups separated by hairlines, colour swatches, price, and Clear all / Apply side by side.
  - On desktop the Filter button hides or shows the sidebar.
  - On tablets and phones it opens as a drawer.
- **4-column grid:** 3:4 photos with a second photo on hover, black "New" / rose "Sale" badges, a round wishlist heart and a quick-add bar that slides up.
- **Promo tile:** "Made for every moment" overlay, 2 columns wide.
- **Load more:** "01 02 03" page numbers above a dark LOAD MORE button. Products are added without reloading the page.
- **Recently viewed, newsletter, trust strip:** Recently viewed on soft stone, a dark newsletter with a joined email field and white button, then the trust strip.

### Pandora sections
- **Split hero:** photo beside a tinted copy panel, with two buttons. The photo stacks first on phones and can have its own mobile image.
- **Brand story:** a centred statement, a round portrait between hairlines, a signature and a link.

### Extra fashion sections
| Section | What it does |
|---|---|
| **Size finder** | Shoppers enter bust, waist and hip (cm or in). It recommends the smallest size from your chart that fits all three, notes when they're close to the next size, and shows the chart with the match highlighted. The chart is your own blocks (one per size); the preset numbers are a sample to replace. |
| **Dual banner** | Two tall editorial images side by side (Women / Men), each with an eyebrow, a serif title and a link. Can run full width. |
| **Lookbook** | A swipeable strip of styled looks (3:4 photos, "Look 1, 2…" tags, italic captions), each listing up to 4 tagged products with prices. |
| **Shop by colour** | Round swatches (a colour or a fabric photo) that open a collection filtered by colour (`?filter.v.option.color=…`). Turn on the colour filter in Search & Discovery and set your option name (Color/Colour). |
| **Fit & care** (product page) | A fit scale (runs small → true to size → runs large), model info and laundry care symbols, from the product metafields `custom.fit`, `custom.model_info` and `custom.care_symbols` (machine_wash, hand_wash, dry_clean, no_bleach, iron_low, no_tumble, line_dry, dry_flat). Hidden on products without them. Already placed on the product template. |
| **Welcome popup** | A newsletter dialog in the footer group: native `<dialog>` with Escape, backdrop click and "No thanks" to close. It appears once after a delay (8s) and not again for 14 days (both adjustable), then shows a thank-you after signup. In the theme editor it opens only while selected. Never on cart or password pages. Tagged `welcome-popup` in Customers. |

Collection tiles can show the name **below** the photo (Pandora) or on it. The collection grid's promo block has an **overlay** style (text on the photo) as well as the split style.

Every Haven extra section is included with fashion copy:
- TikTok-style video reviews, multirow, multicolumn
- image with text (incl. floating card), collection mosaic, comparison table (fabrics)
- fabric guide, styling appointment, stores, atelier process, timeline, gift guide
- shop the look, countdown, slideshow, FAQ and more

To preview them, add `?view=sections-demo`, `-2` or `-3` to the preview URL. These QA templates are not in the zip.

## 4. Product page fix (from the Canva prototype)
In the Canva product page the main image never showed. The thumbnails were re-ordered ahead of the main image, so the 74px thumbnail column of the grid held the main image and collapsed it to a sliver.

In the theme the gallery is a real two-column layout: the thumbnail rail in a fixed 76px column and the stage in the remaining space. On phones the thumbnails move under the image and the columns shrink to fit. The first image loads eagerly, so the gallery is never empty.

## 5. Placeholders to replace
Until you upload images, empty slots show Shopify's own line placeholders, muted to grey to suit the editorial look:
- home hero photo
- 4 category tiles
- sale promo photo
- brand story portrait
- social gallery (6)
- product promo
- collection banner (falls back to the collection image) and the collection promo tile

## 6. Content to check before launch
- **Reviews:** the "Words We Keep" quotes are the designer's Canva copy with placeholder names. Replace them with real customer words.
  - Product reviews come only from a review app. The theme shows no stars or reviews without one, so no invented "4.9 · 32 Reviews".
- **Sale promo:** "Up to 40% off" must match a real sale.
- **Newsletter:** "Get 10% off your first order" needs a real welcome discount.
- **Store figures:** "Free shipping over $75", "30-day returns" and "24/7 support" must match your store.
- **Size guide and size finder:** the measurements in the product size guide block and the size finder chart are a sample. Replace them, or link a size guide page.
- **Welcome popup:** it promises 10% off. Set up that discount or welcome email, change the copy, or switch the popup off in the footer group.

## 7. Apps
- **Reviews:** Judge.me, Okendo or Shopify Product Reviews.
  - Add the app block in the **Customer reviews** section.
  - Stars on cards use the standard `reviews.rating` metafield.
- **Search & Discovery:** set up filters for size, colour, category and price. Complementary products feed "Complete the look".

## 8. QA (dev store, preview theme #188913418323)
- **Desktop:** home, product and collection checked against Canva.
- **Gallery:** the thumbnail column and the 623px main stage measured correctly on desktop, with every image loaded.
- **Mobile layout check at 375 and 320px:** no horizontal overflow and no tiny text on home, product, collection, cart, search and the three demo pages.
- **Theme Check:** 0 errors (one warning inherited from the review card snippet).

## Profit Pages add-ons
Quantity breaks, bundle, reviews and cart upsells come from the store-builder kit (`scripts/theme-addons`). After regenerating templates with `gen_templates.py`, re-run `node store-builder/scripts/theme-addons/apply.cjs <this folder> <key>` so `templates/product.json` gets its quantity-breaks and bundle blocks back.

## Keeping in step with the store builder

The store builder's copy (`store-builder/themes/pandora/src`) is the live version. It has these, applied there:
- the hardening passes
- the theme editor in nine languages (`t:` keys, `locales/*.schema.json`)
- the add-ons kits in `scripts/theme-addons`, including the product-information blocks: Emoji benefits, Urgency text, Clickable discount, Shipping checkpoints and Quantity selector

This repo was synced from that copy on 2026-10-15.

After changing files here:
1. Commit, then import the theme: `node scripts/import-theme.mjs pandora ../pandora-fashion-theme`
2. Key and translate any new editor labels:
   - `node scripts/theme-schema-i18n.mjs pandora`
   - `railway run node scripts/i18n-translate.mjs schema`
3. Copy `themes/pandora/src` back here, so the two stay identical.

Never import an older checkout of this repo: it would undo the fixes made in the app.
