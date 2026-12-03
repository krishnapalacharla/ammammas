# Browsing refinement review — 3 December 2026

- Three photographic landing scenes retained; consistent three-line headlines stay in the empty left-hand region. Breakfast copy expanded.
- One short category/navigation row replaces the separate secondary row. All twelve categories remain in Shop all; repeated mobile links removed.
- Value Packs removed from the homepage, navigation and native homepage order.
- Nineteen genuine alpha PNG product cutouts replace the feathered ad photographs. New ad panels appear between homepage shelves, after groups of catalogue products, beside product details and within editorial pages. A small number appears at once; the pool rotates and general-page starting positions vary by route.
- Chapati/batter pages prioritise pickle ads. Pickle pages introduce batter, ghee, flatbreads and podis. The current product is excluded. Unavailable ghee has a product link rather than an Add button.
- Captured Recently Viewed markup is removed. People also buy this uses the updated studio catalogue and a selectable three-item combination with the actual selling-price sum. One of each selected item is added together; no extra bundle discount is claimed.
- Offline additions remain local. Native Shopify resolves current variants, prices and availability, then submits one multi-item cart request. Native checkout/cart requires connected-store validation.
- Crossed-out amounts in the offline design are proposed reference prices requested for presentation, not verified historical selling prices or MRPs. Current selling prices and captured stock are unchanged. Native ads and cards use only real Shopify compare-at prices.

Validation: complete preview/theme rebuild and Cloudflare export; JavaScript syntax; desktop 1440 px and mobile 390/320 px across home, catalogue, chapati, pickle, ghee, contact, story and recipes. Verified search, quick add, no horizontal overflow, complete product images, granny-only popup asset, contextual offer images, selection totals and multi-product local cart additions. Native live-store submission is not exercised against production.

## Compact browsing follow-up

Category pages show products before offers. The thirteen category links are replaced by one labelled selector; sorting remains alongside it. Smaller page titles and artwork reduce the space before the grid. Short categories keep standard-size product cards and use only the existing lower-page offer placement.

Feature ads reduced from 270 px to 160 px on desktop (about 178 px on mobile). Rail ads also reduced. Captions wrap naturally without forced line breaks. A short product bob and pulsing label dot draw attention periodically, pause on hover/focus, and respect reduced-motion preferences. Landing typography is smaller and vertically centred; tablet banners use the original photograph ratio with the ad rail below.

Checked category/product order, category options, ad size, motion and overflow at 1440, 1024, 820, 390 and 320 px. Selling prices remain unchanged. Fixed currency-entity parsing in the generator for proposed reference-price typography.

## Contact and recipe reading flow

Removed the duplicate automatic footer ads on contact, recipe index and recipe detail pages. Contact has one compact offer beside its details and one after the form. Recipe-index ads occupy complete rows between recipe groups, adapt to the column count on resize, and reflow when filters hide cards. Recipe details have an ingredients-side offer and one before related recipes. These pages show two offers rather than four grouped at the end. Contact hero, form, closing copy and offer spacing use consistent gaps; ad interiors share caption, price, image and control insets.

Verified desktop and 390/320 px layouts, two separated placements, recipe filtering, no horizontal overflow and no runtime errors.

## Banner density and smaller granny aside

Kept long editorial banners at their existing width and approximately 145 px desktop height. Increased headline, price and product scale to occupy the composition; narrow placements adapt through container queries. Granny sayings now use a compact 280 px desktop / 265 px mobile bubble, a small portrait and 12–13 px quote. The bubble passes clicks through to underlying content, keeps its dismiss button interactive, and hides while a form field is being edited. Search also suppresses the popup.

Checked editorial placements at 1440/390/320 px, popup dimensions and click-through styles, form-focus dismissal and browser runtime errors.

## Living kitchen artwork

Village chimneys now emit soft filled smoke clouds with blurred, irregular edges, staggered rise, expansion, sideways drift and fading opacity. These are translucent warm-grey plumes, without outlined smoke strokes. Cooking illustrations use the same softer vapour treatment for pans, cups and hot food. Stove flames flicker gently, village foliage sways, the contact telephone rays pulse occasionally, and the mortar pestle moves subtly.

All repeated uses of these seven shared SVGs update together in the native theme and offline preview. Original artwork is preserved in brand-assets/line-art-originals and regenerated through scripts/animate_kitchen_art.py. Reduced motion uses both internal SVG media rules and a static fragment selected by the shared heritage runtime, including preference changes and dynamically loaded sections.

Verified all seven SVGs load, animated screenshots differ over time, reduced-motion screenshots have zero changing pixels, and no browser runtime errors occur.

### Smoke art direction refinement

Replaced the blurred grey chimney clouds with layered filled S-curves inspired by the supplied ribbon-smoke reference. Tapered ochre, terracotta and warm brown ribbons gently sway and change curvature while remaining attached to the chimney mouths. Kitchen scenes now use pale cream vapour with a slight warm highlight instead of grey smoke, so cups and food read as warm rather than burnt. Browser frame checks confirm motion, no runtime errors, and zero frame changes with reduced motion.

### Continuous smoke ripples

Chimney ribbons now use travelling sine-wave curves converted into matching cubic paths, with eight interpolated phases and a continuous 4.8-second cycle. The base remains fixed at the chimney mouth; the wave travels upward through all three warm-colour layers. Removed the earlier rigid sway and subtle single-layer morph. Browser screenshot comparisons confirm movement in both chimney regions; reduced motion remains static.
