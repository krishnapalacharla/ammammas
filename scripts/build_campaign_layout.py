"""Use photographic hero scenes and a few rotating display-ad placements."""
from pathlib import Path
from html import escape as e
import json,re
R=Path(__file__).resolve().parents[1];T=R/'theme';D=json.loads((R/'preview/reference-data.json').read_text(encoding='utf-8'));P={p['handle']:p for p in D['products']}
def slot(n,kind='rail'):
 return '<div class="ad-placement ad-placement-'+kind+'" data-ad-slot="'+str(n)+'" data-ad-format="'+kind+'" aria-label="Pantry offer"></div>'
scenes=[('Mornings,\nmade a little\neasier.','Crisp dosas, fluffy idlis and your favourite pickle. Breakfast is one less thing to think about.','Shop breakfast','batters',['idli-dosa-batter-1kg','mango-pickle-300g','lemon-pickle-300g'],'EVERYDAY BREAKFAST'),('Dinner,\nminus the\nrolling pin.','Soft chapatis and flaky parotas. A warm dinner, with a little more evening left for you.','Shop chapatis & parotas','flatbreads',['whole-wheat-chapati-pack-of-10','plain-parota-pack-of-5','methi-chapati-pack-of-10'],'YOUR EVENING, BACK'),('Rice has\nvery good\ncompany.','A little podi. A little ghee. Turn that everyday bowl of rice into a very happy plate.','Shop podis','podis',['ammammas-kandipodi','ammammas-curry-leaf-podi','ammammas-velluli-karam'],'ONE SPOON MORE')]
hero='<div class="container landing-ad-layout"><section class="photographic-hero" data-heritage-slider aria-roledescription="carousel" aria-label="Ammamma’s kitchen scenes">'
for i,(title,desc,cta,cat,handles,label) in enumerate(scenes):
 hero+='<article class="scene-slide'+(' is-active' if i==0 else '')+'" data-slide="'+str(i)+'" aria-label="'+str(i+1)+' of 3" aria-hidden="'+str(i!=0).lower()+'"><img class="landing-scene" src="/assets/landing-scene-'+str(i+1)+'.jpg" alt="'+['Ammamma’s batter and two pickle jars with a South Indian breakfast','Chapati, parota and methi chapati packs on a dinner table','Three podi jars with rice, ghee and a serving spoon'][i]+'" '+('fetchpriority="high"' if i==0 else 'loading="lazy"')+'><div class="scene-copy"><span class="eyebrow">'+label+'</span><h1>'+e(title).replace('\n','<br>')+'</h1><p>'+desc+'</p><a class="button" href="/category/'+cat+'">'+cta+' →</a></div><div class="scene-hotspots">'
 for n,h in enumerate(handles):
  p=P[h];hero+='<div class="scene-hotspot hotspot-'+str(n)+'" tabindex="0" aria-label="'+e(p['title'],quote=True)+'"><div><a href="'+p['url']+'">'+e(p.get('studio_title') or p['title'])+'</a><button type="button" data-quick-add="'+h+'" data-quick-option="'+e(p['options'][0] if p['options'] else '',quote=True)+'">&#8377;'+format(float(p['price']),'.0f')+' · Add +</button></div></div>'
 hero+='</div></article>'
hero+='<div class="photo-slider-controls"><div class="slider-dots">'+''.join('<button data-slide-to="'+str(i)+'" aria-label="Show banner '+str(i+1)+'" aria-pressed="'+str(i==0).lower()+'"><span></span></button>' for i in range(3))+'</div><div class="slider-controls"><button data-slide-prev aria-label="Previous banner">‹</button><button data-slide-pause aria-label="Pause slideshow">Ⅱ</button><button data-slide-next aria-label="Next banner">›</button></div></div></section><aside class="landing-ad-rail" aria-label="Pantry specials">'+slot(0)+slot(1)+'</aside></div>'
old_ads=D['pantryAds'];new_ads='<section class="container display-ad-break pantry-pair" aria-label="A little pantry special">'+slot(7,'feature')+slot(12,'feature')+'</section>'
home=D['heritageHome'];a=home.index('<section class="storefront-hero"');b=home.index('<section class="container aisle-section"',a);home=home[:a]+hero+home[b:];home=home.replace(old_ads,new_ads)
D['heritageHome']=home;D['pantryAds']=new_ads
(R/'preview/reference-data.json').write_text(json.dumps(D,ensure_ascii=False),encoding='utf-8');(R/'preview/heritage-home.html').write_text(home,encoding='utf-8')
def native(s):return re.sub(r'/assets/([^" ]+)',lambda m:"{{ '"+m[1]+"' | asset_url }}",s).replace('href="/category/','href="/collections/')
def section(name,s):return native(s)+'\n{% schema %}'+json.dumps({'name':name,'settings':[]})+'{% endschema %}'
(T/'sections/heritage-slider.liquid').write_text(section('Landing photo scenes',hero),encoding='utf-8')
(T/'sections/heritage-arrivals.liquid').write_text(section('Rotating display ads',new_ads),encoding='utf-8')
(T/'snippets/pantry-ads.liquid').write_text(native(new_ads),encoding='utf-8')
# All 18 campaigns remain in the pool; only placement slots are rendered at any time.
products=[{'handle':p['handle'],'title':p.get('studio_title') or p['title'],'price':p['price'],'available':p['available'],'images':p['images'][:1],'url':p['url'],'options':p['options']} for p in D['products']]
(T/'assets/pantry-campaigns.json').write_text(json.dumps({'products':products,'campaigns':D['campaigns']},ensure_ascii=False),encoding='utf-8')
p=R/'preview/preview.js';s=p.read_text(encoding='utf-8')
if 'initPantryCampaigns' not in s:s=s.replace('window.initShopping?.(data.products);','window.initShopping?.(data.products);window.initPantryCampaigns?.(data.products,data.campaigns);')
if 'product-side-offers' not in s:s=s.replace('</div></section><div class="reference-content container">','</div><aside class="product-side-offers" aria-label="More pantry ideas">'+slot(3)+slot(5)+'</aside></section><div class="reference-content container">')
p.write_text(s,encoding='utf-8')
# Native product-detail placements.
p=T/'sections/main-product.liquid';s=p.read_text(encoding='utf-8')
if 'product-side-offers' not in s:s=s.replace('</div></section><script','</div><aside class="product-side-offers" aria-label="More pantry ideas">'+slot(3)+slot(5)+'</aside></section><script')
p.write_text(s,encoding='utf-8')
for name in ['preview/index.html','scripts/build_preview.py']:
 p=R/name;s=p.read_text(encoding='utf-8')
 if '/assets/campaigns.js' not in s:s=s.replace('</head>','<link rel="stylesheet" href="/assets/campaigns.css"><script defer src="/assets/campaigns.js"></script></head>')
 p.write_text(s,encoding='utf-8')
for name in ['theme/layout/theme.liquid','scripts/build_theme.py']:
 p=R/name;s=p.read_text(encoding='utf-8')
 if "'campaigns.css'" not in s:s=s.replace('</head>',"{{ 'campaigns.css' | asset_url | stylesheet_tag }}<script>window.ammammasCampaignUrl={{ 'pantry-campaigns.json' | asset_url | json }};</script><script src=\"{{ 'campaigns.js' | asset_url }}\" defer></script></head>")
 p.write_text(s,encoding='utf-8')
print('Three single-scene banners and rotating display-ad placements created; 18-ad grid removed.')

path=T/'snippets/product-card.liquid';markup=path.read_text(encoding='utf-8')
if 'photo-quick' not in markup:
 markup=markup.replace("{% render 'icon', name: 'heart' %}</button></div>","{% render 'icon', name: 'heart' %}</button><div class=\"photo-quick\">{% if product.available %}<button type=\"button\" data-quick-add=\"{{ product.handle }}\">Add to bag +</button>{% else %}<a href=\"{{ product.url }}\">View product</a>{% endif %}</div></div>")
path.write_text(markup,encoding='utf-8')
