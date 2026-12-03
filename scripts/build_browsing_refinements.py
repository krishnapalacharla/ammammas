"""Finish browsing layout, complementary recommendations and shared offer assets."""
from pathlib import Path
from html import unescape
import json,re
R=Path(__file__).resolve().parents[1];T=R/'theme'
data_path=R/'preview/reference-data.json';D=json.loads(data_path.read_text(encoding='utf-8'))
# These crossed-out amounts are proposed design references, requested for review.
# Native Shopify always replaces them with the merchant's real compare_at_price.
import math
for p in D['products']:p['design_reference_price']=150 if float(p['price'])==99 else math.ceil(float(p['price'])*1.35/10)*10
for c in D['campaigns']:
 p=next(p for p in D['products'] if p['handle']==c['handle']);c['reference_price']=p['design_reference_price']
if not any(c['handle']=='cow-ghee' for c in D['campaigns']):D['campaigns'].append({'handle':'cow-ghee','title':'One spoon.\nThen one more.','label':'THE FINISHING TOUCH','theme':3,'reference_price':340})
# Remove the old curated value-pack section, including its links, from both paths.
for k in ['heritageHome']:
 D[k]=re.sub(r'<section[^>]*class="bundle-section".*?</section>','',D[k],flags=re.S)
 def price_reference(m):
  amount=float(re.sub(r'[^0-9.]','',unescape(m[1])));ref=150 if amount==99 else math.ceil(amount*1.35/10)*10
  return '<span class="pantry-price"><del aria-label="Proposed reference price">&#8377;'+str(ref)+'</del> '+m[1]+'</span>'
 D[k]=re.sub(r'<span class="pantry-price">([^<]+)</span>',price_reference,D[k])
# Small placements between the homepage shelves, rather than one giant campaign list.
ad=lambda n:'<div class="ad-placement ad-placement-feature" data-ad-slot="'+str(n)+'" data-ad-format="feature" aria-label="Pantry special"></div>'
break_html='<section class="container pantry-pair display-ad-break" aria-label="Something for your next meal">'+ad(14)+ad(3)+'</section>'
D['heritageHome']=re.sub(r'<section[^>]*aria-label="Something for your next meal".*?</section>','',D['heritageHome'],flags=re.S)
D['heritageHome']=D['heritageHome'].replace('<section class="village-story"',break_html+'<section class="village-story"',1)
data_path.write_text(json.dumps(D,ensure_ascii=False),encoding='utf-8')
(R/'preview/heritage-home.html').write_text(D['heritageHome'],encoding='utf-8')
for p in (T/'sections').glob('heritage-*.liquid'):
 s=p.read_text(encoding='utf-8');s=re.sub(r'<section[^>]*class="bundle-section".*?</section>','',s,flags=re.S);p.write_text(s,encoding='utf-8')
p=T/'templates/index.json';s=p.read_text(encoding='utf-8');o=json.loads(s)
for key in list(o.get('sections',{})):
 if 'bundle' in o['sections'][key].get('type',''):o['sections'].pop(key);o['order']=[x for x in o['order'] if x!=key]
o['sections']['heritage-pantry-interlude']={'type':'heritage-pantry-interlude'}
if 'heritage-pantry-interlude' not in o['order']:o['order'].insert(o['order'].index('heritage-story'),'heritage-pantry-interlude')
p.write_text(json.dumps(o,indent=2),encoding='utf-8')
native_pickles='''<section class="pantry-section container priority-shelf" id="new-arrivals"><div class="section-heading"><div><span class="eyebrow">A spoonful of home</span><h2>Pickles for every plate.</h2></div><a href="/collections/pickles">Shop pickles &rarr;</a></div><div class="product-grid">{% assign pickle_handles = 'mango-pickle-300g,lemon-pickle-300g,cauliflower-pickle-300g' | split: ',' %}{% for handle in pickle_handles %}{% assign product = all_products[handle] %}{% if product != blank %}{% render 'product-card', product: product %}{% endif %}{% endfor %}</div></section>'''
(T/'sections/heritage-pantry-interlude.liquid').write_text(native_pickles+break_html+'\n{% schema %}{"name":"Pickles and pantry ideas","settings":[]}{% endschema %}',encoding='utf-8')
# Keep a single, short navigation row. All twelve categories remain in Shop all.
def clean_header(s,native=False):
 s=re.sub(r'<a class="value-nav".*?</a>','',s)
 s=re.sub(r'<nav class="container shopping-secondary".*?</nav>','',s,flags=re.S)
 marker='</nav></div><nav class="mobile-nav"'
 links=('<div class="nav-pages"><a href="/pages/about">Our Story</a><a href="/blogs/recipes">Recipes</a><a href="/pages/contact">Contact</a></div>' if native else '<div class="nav-pages"><a href="/about">Our Story</a><a href="/recipes">Recipes</a><a href="/contact">Contact</a></div>')
 if 'class="nav-pages"' not in s:s=s.replace(marker,links+marker)
 if not native:
  s=s.replace("categories.slice(0,6).map",'categories.map',1)
  # Explicitly replace the repeatedly appended mobile category lists.
  a=s.index('<nav class="mobile-nav"');b=s.index('</nav>',a)
  s=s[:a]+'''<nav class="mobile-nav" aria-label="More pages">${categories.map(([h,n])=>`<a href="/category/${h}">${n}</a>`).join('')}<a href="/about">Our Story</a><a href="/recipes">Recipes</a><a href="/contact">Contact</a>'''+s[b:]
 return s
p=T/'sections/header.liquid';p.write_text(clean_header(p.read_text(encoding='utf-8'),True),encoding='utf-8')
p=R/'preview/preview.js';s=p.read_text(encoding='utf-8');a=s.index('function header()');b=s.index('function footer()',a);s=s[:a]+clean_header(s[a:b])+s[b:]
# Remove captured product recommendation markup: its embedded old photos cannot be used.
s=s.replace("let extra=[...source.querySelectorAll('main>section')].map(n=>n.outerHTML).join('');", "let extra=[...source.querySelectorAll('main>section')].filter(n=>!/recently\\s*viewed/i.test(n.textContent)).map(n=>n.outerHTML).join('');")
s=s.replace('<span class="pantry-price">${money(p.price)}</span>','<span class="pantry-price"><del aria-label="Proposed reference price">${money(p.design_reference_price)}</del> ${money(p.price)}</span>')
s=s.replace('<p class="detail-price">${money(p.price)}</p>','<p class="detail-price"><del aria-label="Proposed reference price">${money(p.design_reference_price)}</del> ${money(p.price)}</p>')
s=s.replace("document.querySelector('#catalog-results').innerHTML=grid(list);window.initHeritage?.()", "document.querySelector('#catalog-results').innerHTML=grid(list);document.querySelector('#MainContent').removeAttribute('data-offers-distributed');window.initHeritage?.();window.initPantryCampaigns?.(data.products,data.campaigns)")
# Preview multi-product add is local only. One status message after the complete selection.
if 'window.ammammasAddSelection=' not in s:
 s=s.replace('function showCart(){',"""window.ammammasAddSelection=function(handles){const selected=handles.map(h=>data.products.find(p=>p.handle===h));if(selected.some(p=>!p||!p.available))throw new Error('One of these products is unavailable.');selected.forEach(p=>{const option=p.options[0]||'',key=p.handle+'|'+option,line=cart.find(x=>x.key===key);if(line)line.quantity++;else cart.push({key,handle:p.handle,quantity:1,option})});persist();toast('Added '+selected.length+' products to your bag')};
function showCart(){""")
p.write_text(s,encoding='utf-8')
# Category and stock metadata are needed for contextual offers and real bundle totals.
cutouts_path=R/'brand-assets/product-cutouts.json';cutouts=json.loads(cutouts_path.read_text(encoding='utf-8')) if cutouts_path.exists() else {}
payload={'products':[{k:p.get(k) for k in ['handle','title','studio_title','price','available','images','url','options','category','design_reference_price']} for p in D['products']],'campaigns':D['campaigns']}
for p in payload['products']:
 if p['handle'] in cutouts:p['cutout']='/assets/'+cutouts[p['handle']]
for p in D['products']:
 if p['handle'] in cutouts:p['cutout']='/assets/'+cutouts[p['handle']]
data_path.write_text(json.dumps(D,ensure_ascii=False),encoding='utf-8')
(T/'assets/pantry-campaigns.json').write_text(json.dumps(payload,ensure_ascii=False),encoding='utf-8')
p=T/'sections/main-product.liquid';s=p.read_text(encoding='utf-8')
if 'data-current-product' not in s:s=s.replace('class="container product-detail"','class="container product-detail" data-current-product="{{ product.handle }}"')
if 'product.compare_at_price > product.price' not in s:s=s.replace('<p class="detail-price" data-product-price>','<p class="detail-price" data-product-price>{% if product.compare_at_price > product.price %}<del>{{ product.compare_at_price | money }}</del> {% endif %}')
p.write_text(s,encoding='utf-8')
p=T/'snippets/product-card.liquid';s=p.read_text(encoding='utf-8')
if 'product.compare_at_price > product.price' not in s:s=s.replace('<span class="pantry-price">','<span class="pantry-price">{% if product.compare_at_price > product.price %}<del>{{ product.compare_at_price | money }}</del> {% endif %}')
p.write_text(s,encoding='utf-8')
# Same runtime handles the offline catalogue and native storefront.
for name in ['preview/index.html','scripts/build_preview.py']:
 p=R/name;s=p.read_text(encoding='utf-8')
 if '/assets/browsing.js' not in s:s=s.replace('</head>','<link rel="stylesheet" href="/assets/browsing.css"><script defer src="/assets/browsing.js"></script></head>')
 p.write_text(s,encoding='utf-8')
for name in ['theme/layout/theme.liquid','scripts/build_theme.py']:
 p=R/name;s=p.read_text(encoding='utf-8')
 if "'browsing.css'" not in s:s=s.replace('</head>',"{{ 'browsing.css' | asset_url | stylesheet_tag }}<script src=\"{{ 'browsing.js' | asset_url }}\" defer></script></head>")
 p.write_text(s,encoding='utf-8')
print('Clean navigation, value-pack removal, and complementary shopping metadata built.')
