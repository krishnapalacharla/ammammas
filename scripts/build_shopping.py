"""Shopping navigation and discovery, shared by the preview and native Shopify theme."""
from pathlib import Path
from html import escape
import json,re
R=Path(__file__).resolve().parents[1];T=R/'theme'
D=json.loads((R/'preview/reference-data.json').read_text(encoding='utf-8'))
products={p['handle']:p for p in D['products']}
# Use only the final logo group; its supplied source includes a presentation backdrop.
import xml.etree.ElementTree as E
master=R/'brand-assets/ammammas-approved-december.svg'
if master.exists():
 E.register_namespace('','http://www.w3.org/2000/svg')
 E.register_namespace('xlink','http://www.w3.org/1999/xlink')
 logo=E.parse(master).getroot()
 for child in list(logo)[1:-1]:logo.remove(child)
 logo.set('viewBox','586 396 725 297')
 for name in ['ammammas-logo.svg','ammammas-footer-logo.svg','ammammas-full-logo.svg']:
  (T/'assets'/name).write_text(E.tostring(logo,encoding='unicode'),encoding='utf-8')
def action(p):
 if not p['available']:return '<span class="shop-stock">Currently unavailable</span>'
 attrs='data-choose-product="'+p['url']+'"' if len(p['options'])>1 else 'data-quick-add="'+p['handle']+'" data-quick-option="'+escape(p['options'][0] if p['options'] else '',quote=True)+'"'
 return '<button type="button" class="shop-card-add" '+attrs+'>'+('Choose size' if len(p['options'])>1 else 'Add to bag')+' <span aria-hidden="true">+</span></button>'
def cards(s):
 def replace(m):
  block=m.group(0)
  if 'shop-card-add' in block:return block
  h=re.search(r'data-save="([^"]+)"',block)
  if not h or h.group(1) not in products:return block
  block=block.replace('Choose options','View details')
  return block.removesuffix('</div></article>')+action(products[h.group(1)])+'</div></article>'
 return re.sub(r'<article class="[^"]*pantry-card.*?</article>',replace,s,flags=re.S)
promos='''<section class="container shopping-promos" aria-label="Shop pantry picks"><a class="shopping-promo" href="/#value-packs"><div><small>VALUE PACKS</small><strong>A fuller pantry</strong><span>Explore the combos →</span></div><img src="/assets/tiffin.svg" alt=""></a><a class="shopping-promo" href="/products?max=200"><div><small>EVERYDAY PICKS</small><strong>Under ₹200</strong><span>Little pantry favourites →</span></div><img src="/assets/mortar.svg" alt=""></a><a class="shopping-promo" href="/#new-arrivals"><div><small>NEW ARRIVALS</small><strong>Something to try</strong><span>Meet the latest additions →</span></div><img src="/assets/category-snacks.svg" alt=""></a></section>'''
home=cards(D['heritageHome'])
if 'shopping-promos' not in home:home=promos+home
home=home.replace('<section class="bundle-section">','<section class="bundle-section" id="value-packs">')
# Add a stable destination to the second pantry shelf.
if 'id="new-arrivals"' not in home:
 matches=list(re.finditer('<section class="pantry-section container"',home))
 if len(matches)>1:
  i=matches[1].end();home=home[:i]+' id="new-arrivals"'+home[i:]
D['heritageHome']=home;(R/'preview/reference-data.json').write_text(json.dumps(D,ensure_ascii=False),encoding='utf-8');(R/'preview/heritage-home.html').write_text(home,encoding='utf-8')
# Apply the same shelf changes to the generated native sections.
for path in (T/'sections').glob('heritage-*.liquid'):
 s=path.read_text(encoding='utf-8');s=cards(s)
 s=s.replace('<section class="bundle-section">','<section class="bundle-section" id="value-packs">')
 if 'New Arrivals' in s:s=s.replace('<section class="pantry-section container"','<section class="pantry-section container" id="new-arrivals"',1) if 'id="new-arrivals"' not in s else s
 if 'heritage-slider' in s and 'shopping-promos' not in s:
  native=re.sub(r'src="/assets/([^\"]+)"',lambda m:'src="{{ \''+m.group(1)+'\' | asset_url }}"',promos).replace('/products?max=200','/collections/all?filter.v.price.lte=200')
  s=native+s
 path.write_text(s,encoding='utf-8')
path=T/'snippets/product-card.liquid';s=path.read_text(encoding='utf-8')
if 'shop-card-add' not in s:s=s.replace('</div></div></article>','''</div>{% if product.available %}{% if product.variants.size > 1 %}<a class="shop-card-add" href="{{ product.url }}">Choose size <span aria-hidden="true">+</span></a>{% else %}<button type="button" class="shop-card-add" data-quick-add="{{ product.handle }}">Add to bag <span aria-hidden="true">+</span></button>{% endif %}{% else %}<span class="shop-stock">Currently unavailable</span>{% endif %}</div></article>''')
path.write_text(s,encoding='utf-8')
cats=[('pickles','Pickles'),('spices','Spice Powders'),('ready-to-cook','Ready to Cook'),('ghee','Ghee'),('snacks','Snacks'),('fryum-factory','Fryum Factory'),('retro','Retro')]
search='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5"><circle cx="10.5" cy="10.5" r="6.5"/><path d="m16 16 5 5"/></svg>'
header='''<div class="announcement">{{ section.settings.announcement | escape }}</div><header class="site-header shopping-header"><div class="container shopping-top"><a class="shop-brand" href="{{ routes.root_url }}" aria-label="Home"><img class="brand-logo" src="{{ 'ammammas-logo.svg' | asset_url }}" width="220" height="90" alt="{{ shop.name | escape }}"></a><form class="shop-search" action="{{ routes.search_url }}" role="search"><input type="hidden" name="type" value="product"><label class="sr-only" for="shop-search-input">Search all products</label><input id="shop-search-input" name="q" type="search" autocomplete="off" placeholder="Search pickles, podis, snacks & more" aria-controls="shop-search-panel" aria-expanded="false"><button type="submit" aria-label="Search">'''+search+'''</button><span class="search-hint">Start typing anywhere to search</span></form><div class="shopping-tools"><a href="/pages/wishlist">{% render 'icon', name: 'heart' %}<span>Saved</span></a><a href="{{ routes.cart_url }}">{% render 'icon', name: 'bag' %}<span>My bag <b class="bag-count">{{ cart.item_count }}</b></span></a><button class="shop-more" data-mobile-toggle aria-label="More pages" aria-expanded="false">{% render 'icon', name: 'menu' %}</button></div></div><div class="shopping-nav-wrap"><nav class="container shopping-nav" aria-label="Shop by category"><a class="shop-all" href="{{ routes.all_products_collection_url }}">All products</a>'''+''.join('<a href="/collections/'+h+'">'+n+'</a>' for h,n in cats)+'''<a class="value-nav" href="/#value-packs">Value packs</a></nav></div><nav class="container shopping-secondary" aria-label="About Ammamma's"><span>Good food, just a few clicks away.</span><a href="/pages/about">Our Story</a><a href="/blogs/recipes">Recipes</a><a href="/pages/contact">Help & Contact</a></nav><nav class="mobile-nav" aria-label="More pages"><a href="/pages/about">Our Story</a><a href="/blogs/recipes">Recipes</a><a href="/pages/contact">Help & Contact</a></nav></header>'''
header+='\n{% schema %}\n'+json.dumps({'name':'Shopping header','settings':[{'type':'text','id':'announcement','label':'Announcement','default':'A little tradition. A pantry full of favourites.'}]})+'\n{% endschema %}'
(T/'sections/header.liquid').write_text(header,encoding='utf-8')
print('Shopping header, featured picks and quick-add shelves generated.')

# Carry the clearer stock and shopping links into live product pages.
path=T/'sections/main-product.liquid';markup=path.read_text(encoding='utf-8')
if 'product-stock' not in markup:
 markup=markup.replace('</p><div>{{ product.description }}</div>', '</p><p class="product-stock {% unless product.available %}is-unavailable{% endunless %}">{% if product.available %}In stock{% else %}Currently unavailable{% endif %}</p><div>{{ product.description }}</div>')
if 'continue-shopping' not in markup:
 markup=markup.replace('</div></section><script', '<a class="continue-shopping" href="{{ routes.all_products_collection_url }}">Continue shopping</a></div></section><script')
path.write_text(markup,encoding='utf-8')
