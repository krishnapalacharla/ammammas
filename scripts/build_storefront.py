"""Priority shopping aisles, a shoppable multi-product banner and recurring pantry ads."""
from pathlib import Path
from html import escape as e
import json,re,sys,xml.etree.ElementTree as E
R=Path(__file__).resolve().parents[1];T=R/'theme';sys.path.insert(0,str(R/'scripts'))
from catalogue_groups import CATEGORIES,ALIASES,apply_categories
D=json.loads((R/'preview/reference-data.json').read_text(encoding='utf-8'));apply_categories(D)
legacy=json.loads((R/'brand-assets/legacy-studio-products.json').read_text(encoding='utf-8'))
for p in D['products']:
 if p['category']=='pickles':continue
 original=p.setdefault('captured_images',[x for x in p['images'] if '/studio-' not in x])
 if p['handle'] in legacy:
  p['images']=['/assets/'+legacy[p['handle']]['asset'],*original];p['studio_title']=p.get('studio_title',p['title']);p['studio_pack']=p.get('studio_pack','');p['studio_scale']=1
 else:p['images']=original
 p['images']=list(dict.fromkeys(p['images']))
P={p['handle']:p for p in D['products']}
# New logo is navbar-only. Footer continues to use the previous supplied lockup.
logo=E.parse(R/'brand-assets/navbar-logo-december.svg').getroot();logo.set('viewBox','160 304 1600 485');E.register_namespace('','http://www.w3.org/2000/svg');E.register_namespace('xlink','http://www.w3.org/1999/xlink');(T/'assets/ammammas-navbar-logo.svg').write_text(E.tostring(logo,encoding='unicode'),encoding='utf-8')
def amount(p):return '&#8377;'+format(float(p['price']),'.0f')
def quick(p,cls=''):
 if not p['available']:return '<a class="'+cls+'" href="'+p['url']+'">View product</a>'
 # The first captured size is used for quick add; other sizes remain available on the product page.
 return '<button type="button" class="'+cls+'" data-quick-add="'+p['handle']+'" data-quick-option="'+e(p['options'][0] if p['options'] else '',quote=True)+'">Add to bag <span aria-hidden="true">+</span></button>'
def hit(p,i=0):
 return '<div class="hero-item item-'+str(i)+'"><a class="hero-item-photo" href="'+p['url']+'" aria-label="'+e(p['title'],quote=True)+'"><img src="'+p['images'][0]+'" alt="'+e(p['studio_title'] if p.get('studio_title') else p['title'],quote=True)+'" '+('fetchpriority="high"' if i==0 else 'loading="lazy"')+'></a><div class="hero-item-buy"><span>'+amount(p)+'</span>'+quick(p)+'</div></div>'
def shelf_card(p):
 return '<article class="product-card pantry-card studio-card"><div class="pantry-picture"><a class="product-photo" href="'+p['url']+'"><img src="'+p['images'][0]+'" alt="'+e(p['title'],quote=True)+'" width="720" height="720" loading="lazy"></a><button class="save-product" data-save="'+p['handle']+'" aria-label="Save '+e(p['title'],quote=True)+'"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4"><path d="M20 5c-3-3-6-1-8 1-2-2-5-4-8-1-5 5 2 11 8 15 6-4 13-10 8-15Z"/></svg></button><div class="photo-quick">'+quick(p)+'</div></div><div class="pantry-label"><span class="pantry-category">'+e(next(n for h,n,_ in CATEGORIES if h==p['category']))+'</span><h3><a href="'+p['url']+'">'+e(p.get('studio_title') or p['title'])+'</a></h3><span class="studio-pack">'+e(p.get('studio_pack') or '')+'</span><div class="pantry-card-bottom"><span class="pantry-price">'+amount(p)+'</span><a class="pantry-shop" href="'+p['url']+'">View details</a></div></div></article>'
slides=[
 ('EVERYDAY BREAKFAST','Mornings,\nsorted.','Dosa batter. A little pickle. A very good start.','batters',['idli-dosa-batter-1kg','mango-pickle-300g','lemon-pickle-300g'],'breakfast'),
 ('CHAPATIS & PAROTAS','Dinner without\nthe rolling pin.','Chapatis, parotas and pooris. Keep the pan ready.','flatbreads',['whole-wheat-chapati-pack-of-10','plain-parota-pack-of-5','methi-chapati-pack-of-10'],'flatbreads'),
 ('A LITTLE MORE FLAVOUR','Rice has\ngood company.','A spoon of podi. A little ghee. You know the rest.','podis',['ammammas-kandipodi','ammammas-curry-leaf-podi','ammammas-velluli-karam'],'podis')]
hero='<section class="storefront-hero" data-heritage-slider aria-roledescription="carousel" aria-label="Shop breakfast, flatbreads and podis">'
for i,(label,title,desc,cat,handles,theme) in enumerate(slides):
 hero+='<article class="heritage-slide storefront-slide '+theme+(' is-active' if i==0 else '')+'" data-slide="'+str(i)+'" aria-roledescription="slide" aria-label="'+str(i+1)+' of 3" aria-hidden="'+str(i!=0).lower()+'"><div class="storefront-hero-copy"><span class="eyebrow">'+label+'</span><h1>'+e(title).replace('\n','<br>')+'</h1><p>'+desc+'</p><a class="button" href="/category/'+cat+'">'+('Shop breakfast' if i==0 else 'Shop '+('chapatis & parotas' if i==1 else 'podis'))+' <span aria-hidden="true">→</span></a><small>Hover over a pack to add it to your bag.</small></div><div class="hero-product-scene" aria-label="Featured products">'+''.join(hit(P[h],n) for n,h in enumerate(handles))+'</div><span class="hero-granny-note">'+['“Breakfast first. Everything else later.”','“You eat. I’ll take the credit.”','“Just a little more on your rice.”'][i]+'</span></article>'
hero+='<div class="storefront-slider-bar"><div class="slider-dots" role="group" aria-label="Choose a banner">'+''.join('<button data-slide-to="'+str(i)+'" aria-label="Show banner '+str(i+1)+'" aria-pressed="'+str(i==0).lower()+'"><span></span></button>' for i in range(3))+'</div><div class="slider-controls"><button data-slide-prev aria-label="Previous banner">‹</button><button data-slide-pause aria-label="Pause slideshow" aria-pressed="false">Ⅱ</button><button data-slide-next aria-label="Next banner">›</button></div></div></section>'
categories='<section class="container aisle-section"><div class="aisle-heading"><span class="eyebrow">WHAT’S COOKING?</span><h2>Find your corner of the kitchen.</h2></div><div class="aisle-grid">'+''.join('<a href="/category/'+h+'"><span><img src="/assets/'+i+'" alt=""></span><strong>'+n+'</strong></a>' for h,n,i in CATEGORIES)+'</div></section>'
def shelf(title,eyebrow,handles,cat,id):return '<section class="pantry-section container priority-shelf" id="'+id+'"><div class="section-heading"><div><span class="eyebrow">'+eyebrow+'</span><h2>'+title+'</h2></div><a class="text-link" href="/category/'+cat+'">Shop all →</a></div><div class="product-grid pantry-grid">'+''.join(shelf_card(P[h]) for h in handles)+'</div></section>'
shelves=shelf('The everyday essentials.','BREAKFAST TO DINNER',['idli-dosa-batter-1kg','whole-wheat-chapati-pack-of-10','plain-parota-pack-of-5','methi-chapati-pack-of-10'],'flatbreads','everyday-essentials')
# 18 ads, all selling prices from the catalogue. The requested 150 reference for 99 products is a proposed display reference, not sourced MRP.
campaigns=[
('idli-dosa-batter-1kg','Breakfast?\nAlready sorted.','BATTER DAYS AHEAD'),('whole-wheat-chapati-pack-of-10','Rolling pin?\nOn leave.','DINNER, SIMPLIFIED'),('plain-parota-pack-of-5','Layers of love.\nZero kneading.','PAROTA PLANS'),('methi-chapati-pack-of-10','Greens.\nNo negotiations.','METHI MOMENTS'),('ragi-chapati-pack-of-10','A little ragi.\nA lot less effort.','THE EVERYDAY ROTI'),('moringa-chapati-pack-of-5','Granny said\n“eat your greens”.','MORINGA TO THE RESCUE'),('ammammas-dosa-idly-batter-0-5-kg','Small pack.\nBig breakfast plans.','JUST THE TWO OF US'),('plain-poori-pack-of-15','Sunday called.\nIt wants pooris.','PUFF UP YOUR PLANS'),('ammammas-kandipodi','Rice was feeling\na little lonely.','KANDI PODI'),('ammammas-curry-leaf-podi','Curry leaves.\nNo picking them out.','PODI, PLEASE'),('ammammas-velluli-karam','Tiny spoon.\nBig personality.','GARLIC LOVERS, ASSEMBLE'),('ammammas-flax-seed-podi','A little sprinkle.\nA clever little habit.','FLAX SEED PODI'),('ammammas-moringa-leaf-podi','Greens found\na new way in.','MORINGA LEAF PODI'),('mango-pickle-300g','One more spoon.\nYou know you want to.','MANGO PICKLE'),('lemon-pickle-300g','Tangy enough\nto wake up lunch.','LEMON PICKLE'),('sambhar-masala','The kitchen smells\nlike someone cares.','SAMBAR PLANS'),('chilli-powder','A little heat.\nA lot of character.','EVERYDAY SPICES'),('ammammas-ring-fryums','Lunch needs\na little crunch.','MAKE SOME NOISE')]
D['campaigns']=[]
for i,(h,title,label) in enumerate(campaigns):
 p=P[h];D['campaigns'].append({'handle':h,'title':title,'label':label,'theme':i%6,'reference_price':150 if float(p['price'])==99 else None})
def ad(c):
 p=P[c['handle']];return '<article class="pantry-ad ad-theme-'+str(c['theme'])+'"><div class="ad-copy"><span class="ad-eyebrow">'+c['label']+'</span><h3>'+e(c['title']).replace('\n','<br>')+'</h3><p class="ad-price">'+('<del aria-label="Proposed reference price">&#8377;150</del>' if c['reference_price'] else '')+'<strong>'+amount(p)+'</strong></p><a href="'+p['url']+'">See '+e(p.get('studio_title') or p['title'])+' →</a></div><div class="ad-product"><a href="'+p['url']+'" aria-label="View '+e(p['title'],quote=True)+'"><img src="'+p['images'][0]+'" alt="'+e(p['title'],quote=True)+'" loading="lazy"></a><div class="ad-quick">'+quick(p)+'</div></div></article>'
D['pantryAds']='<section class="pantry-ad-section container" aria-labelledby="pantry-picks-title"><div class="section-heading"><div><span class="eyebrow">A LITTLE SOMETHING FOR YOUR PANTRY</span><h2 id="pantry-picks-title">Good food. Little prices.</h2></div><span class="ad-scroll-hint">18 little finds · swipe to explore</span></div><div class="pantry-ad-grid">'+''.join(ad(c) for c in D['campaigns'])+'</div></section>'
# Replace only the shopping sections; keep the existing story and service content.
old=D['heritageHome'];tail=old[old.index('<section class="bundle-section"'):]
# Old homepage composites containing non-pickle redesigns are replaced with the proper original packaging.
for p in D['products']:
 if p['category']=='pickles':continue
 shot=next((x for x in p['images'] if 'studio-legacy-' in x),p['images'][0])
 for previous in ['studio-ghee-250.jpg','studio-ghee-500.jpg','studio-murukulu.jpg','studio-janthikalu.jpg','studio-karam.jpg','studio-coriander.jpg','studio-ring-fryums.jpg','studio-tube-fryums.jpg','studio-triangle-fryums.jpg']:
  # Handle-based previous assets are mapped only for the corresponding product.
  mapping={'cow-ghee':'studio-ghee-250.jpg','cow-ghee-500ml':'studio-ghee-500.jpg','murukulu':'studio-murukulu.jpg','jantikalu':'studio-janthikalu.jpg','ammammas-nalla-karam':'studio-karam.jpg','dhaniya-powder':'studio-coriander.jpg','ammammas-ring-fryums':'studio-ring-fryums.jpg','ammammas-tube-fryums':'studio-tube-fryums.jpg','ammammas-crispy-triangle-frym':'studio-triangle-fryums.jpg'}
  if mapping.get(p['handle'])==previous:tail=tail.replace('/assets/'+previous,shot)
D['heritageHome']=hero+categories+shelves+D['pantryAds']+shelf('Pick a pickle.','A SPOONFUL OF HOME',['mango-pickle-300g','lemon-pickle-300g','cauliflower-pickle'],'pickles','new-arrivals')+tail
(R/'preview/reference-data.json').write_text(json.dumps(D,ensure_ascii=False),encoding='utf-8');(R/'preview/heritage-home.html').write_text(D['heritageHome'],encoding='utf-8')
# Shared native theme views use the same composition. Actual live prices and availability are resolved in the Shopify integration.
def native(s):
 return re.sub(r'/assets/([^" ]+)',lambda m:"{{ '"+m[1]+"' | asset_url }}",s).replace('href="/category/','href="/collections/').replace('href="/products"','href="/collections/all"')
def section(name,s):return native(s)+'\n{% schema %}\n'+json.dumps({'name':name,'settings':[]})+'\n{% endschema %}'
for handle,name,markup in [('heritage-slider','Shoppable pantry banners',hero),('heritage-categories','Shop by purpose',categories),('heritage-featured','Everyday essentials',shelves),('heritage-arrivals','Pantry product ads',D['pantryAds'])]:
 (T/'sections'/(handle+'.liquid')).write_text(section(name,markup),encoding='utf-8')
# Update the generated navigation categories and navbar logo without changing the footer logo.
p=R/'preview/preview.js';s=p.read_text(encoding='utf-8');s=re.sub(r'const categories=\[.*?\];\n?(?:const categoryAliases=.*?;\nconst categoryMatches=.*?;\n?)?', 'const categories='+json.dumps([[h,n] for h,n,_ in CATEGORIES],ensure_ascii=False)+';\nconst categoryAliases='+json.dumps(ALIASES)+';\nconst categoryMatches=(p,c)=>!c||p.category===c||(categoryAliases[c]||[]).includes(p.category);',s,count=1)
s=s.replace("(!category||p.category===category)","categoryMatches(p,category)").replace("(!cat||p.category===cat)","categoryMatches(p,cat)")
s=s.replace("categories.find(c=>c[0]===category)?.[1]||'All Products'","categories.find(c=>c[0]===category)?.[1]||({'spices':'All Podis & Spices','ready-to-cook':'All Ready to Cook','fryum-factory':'Papads & Fryums','retro':'Traditional Treats'}[category])||'All Products'")
s=s.replace("categories.some(c=>c[0]===category)?'category-'+category:'mortar'", "({batters:'category-ready-to-cook',flatbreads:'category-ready-to-cook',podis:'category-spices','blended-masalas':'mortar','everyday-spices':'spice-sprig',chutneys:'coconut',papads:'category-fryum-factory',fryums:'category-fryum-factory','traditional-treats':'category-retro'})[category]||'mortar'")
a=s.index('function header()');b=s.index('function footer()',a);head=s[a:b].replace('/assets/ammammas-logo.svg','/assets/ammammas-navbar-logo.svg')
head=head.replace('${categories.map(([h,n])=>`<a href="/category/${h}"', '${categories.slice(0,6).map(([h,n])=>`<a href="/category/${h}"')
head=head.replace('<a class="shop-all" href="/products">All products</a>','<details class="category-menu"><summary>Shop all <span aria-hidden="true">⌄</span></summary><div><a href="/products">All products</a>${categories.map(([h,n])=>`<a href="/category/${h}">${n}</a>`).join(\'\')}</div></details>')
head=head.replace('<nav class="mobile-nav" aria-label="More pages">${categories.map(([h,n])=>`<a href="/category/${h}">${n}</a>`).join(\'\')}', '<nav class="mobile-nav" aria-label="More pages">')
head=head.replace('<nav class="mobile-nav" aria-label="More pages">','<nav class="mobile-nav" aria-label="More pages">${categories.map(([h,n])=>`<a href="/category/${h}">${n}</a>`).join(\'\')}')
s=s[:a]+head+s[b:]
# Every inner page has the same complete campaign collection, rotated by current category in the UI later.
s=s.replace("document.querySelector('#MainContent').innerHTML=body;", "document.querySelector('#MainContent').innerHTML=body+(path!=='/'?data.pantryAds||'':'');")
# Hover purchase controls on every catalogue photograph.
s=s.replace('</svg></button></div><div class="pantry-label">', '</svg></button></div><div class="pantry-label">')
s=s.replace('${icon(\'heart\')}</button></div><div class="pantry-label">', '${icon(\'heart\')}</button><div class="photo-quick">${p.available?`<button type="button" data-quick-add="${p.handle}" data-quick-option="${esc(p.options[0]||\'\')}">Add to bag +</button>`:`<a href="${p.url}">View product</a>`}</div></div><div class="pantry-label">')
p.write_text(s,encoding='utf-8')
# Navbar-only replacement in the native header, plus all purpose-based aisles.
p=T/'sections/header.liquid';s=p.read_text(encoding='utf-8').replace("'ammammas-logo.svg'","'ammammas-navbar-logo.svg'")
a=s.index('<nav class="container shopping-nav"');b=s.index('</nav>',a)
nav='<nav class="container shopping-nav" aria-label="Shop by category"><details class="category-menu"><summary>Shop all <span aria-hidden="true">⌄</span></summary><div><a href="/collections/all">All products</a>'+''.join('<a href="/collections/'+h+'">'+n+'</a>' for h,n,_ in CATEGORIES)+'</div></details>'+''.join('<a href="/collections/'+h+'">'+n+'</a>' for h,n,_ in CATEGORIES[:6])+'<a class="value-nav" href="/#value-packs">Value packs</a>'
s=s[:a]+nav+s[b:];p.write_text(s,encoding='utf-8')
(R/'docs/catalogue-aisles.json').write_text(json.dumps({'categories':D['categories'],'aliases':ALIASES,'campaigns':D['campaigns'],'reference_price_note':'150 crossed-out reference for 99-priced products was requested as a design treatment; merchant MRP not independently verified.'},indent=2,ensure_ascii=False),encoding='utf-8')
print('Purpose-based aisles, 3 multi-product banners, 18 recurring ads and original-pack studio imagery applied.')

# Live Shopify resolves catalogue prices, compare-at values and availability for each campaign.
native_ads='<section class="pantry-ad-section container"><div class="section-heading"><div><span class="eyebrow">A LITTLE SOMETHING FOR YOUR PANTRY</span><h2>Good food. Little prices.</h2></div></div><div class="pantry-ad-grid">'
for campaign in D['campaigns']:
 product=P[campaign['handle']];block=ad(campaign)
 static_price='<p class="ad-price">'+('<del aria-label="Proposed reference price">&#8377;150</del>' if campaign['reference_price'] else '')+'<strong>'+amount(product)+'</strong></p>'
 live_price='<p class="ad-price">{% if ad_product.compare_at_price > ad_product.price %}<del>{{ ad_product.compare_at_price | money }}</del>{% endif %}<strong>{{ ad_product.price | money }}</strong></p>'
 block=block.replace(static_price,live_price).replace(quick(product),'{% if ad_product.available %}<button type="button" data-quick-add="'+product['handle']+'">Add to bag +</button>{% else %}<a href="{{ ad_product.url }}">View product</a>{% endif %}')
 native_ads+="{% assign ad_product = all_products['"+product['handle']+"'] %}{% if ad_product != blank %}"+native(block)+'{% endif %}'
native_ads+='</div></section>'
(T/'snippets/pantry-ads.liquid').write_text(native_ads,encoding='utf-8')
(T/'sections/heritage-arrivals.liquid').write_text("{% render 'pantry-ads' %}"+'\n{% schema %}'+json.dumps({'name':'Pantry product ads','settings':[]})+'{% endschema %}',encoding='utf-8')
for name in ['theme/layout/theme.liquid','scripts/build_theme.py']:
 path=R/name;markup=path.read_text(encoding='utf-8')
 token="{% unless template.name == 'index' %}{% render 'pantry-ads' %}{% endunless %}"
 if token not in markup:markup=markup.replace("{% section 'footer' %}",token+"{% section 'footer' %}")
 path.write_text(markup,encoding='utf-8')
