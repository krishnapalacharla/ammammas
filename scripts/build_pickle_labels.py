"""Apply the supplied eleven-label range across native and offline browsing."""
from pathlib import Path
import json,re
R=Path(__file__).resolve().parents[1];T=R/'theme';C=json.loads((R/'brand-assets/pickle-label-catalogue.json').read_text(encoding='utf-8'))
hidden=C['hidden'];approved=C['products']
definition='window.ammammasHiddenPickles='+json.dumps(hidden)+';window.ammammasApprovedPickles='+json.dumps(approved)+';'
# Shopping search has the same curated range and studio photography as the cards.
p=T/'assets/shopping.js';s=p.read_text(encoding='utf-8')
s=re.sub(r'/\* APPROVED PICKLE RANGE \*/.*?/\* END PICKLE RANGE \*/\n?','',s,flags=re.S)
s='/* APPROVED PICKLE RANGE */'+definition+'/* END PICKLE RANGE */\n'+s
if 'list=list.filter(p=>!window.ammammasHiddenPickles' not in s:
 s=s.replace('if(id!==request)return;keyboardIndex=-1;',"list=list.filter(p=>!window.ammammasHiddenPickles.includes(p.handle)).map(p=>{const label=window.ammammasApprovedPickles[p.handle];return label?{...p,studio_title:label.title,studio_pack:'300 g',options:[],images:[preview()?'/assets/'+label.asset:new URL(label.asset,window.ammammasCampaignUrl).href]}:p});if(id!==request)return;keyboardIndex=-1;")
if 'if(window.ammammasHiddenPickles.includes(handle))return;' not in s:
 s=s.replace('async function add(handle,option,button){',"async function add(handle,option,button){if(window.ammammasHiddenPickles.includes(handle))return;if(!preview()&&window.ammammasApprovedPickles[handle])option='';")
p.write_text(s,encoding='utf-8')
guard="{% assign hidden_pickle_handles = '"+','.join(hidden)+"' | split: ',' %}{% assign approved_pickle_handles = '"+','.join(approved)+"' | split: ',' %}{% assign is_labelled_pickle = false %}{% if approved_pickle_handles contains product.handle %}{% assign is_labelled_pickle = true %}{% endif %}"
label_case="{% assign pickle_label_asset = '' %}{% case product.handle %}"+''.join("{% when '"+h+"' %}{% assign pickle_label_asset = '"+v['label']+"' %}" for h,v in approved.items())+'{% endcase %}'
p=T/'snippets/product-card.liquid';s=p.read_text(encoding='utf-8');s=guard+'{% unless hidden_pickle_handles contains product.handle %}'+s+'{% endunless %}';s=s.replace('{% if product.variants.size > 1 %}',"{% if product.variants.size > 1 and is_labelled_pickle == false %}");p.write_text(s,encoding='utf-8')
p=T/'sections/main-product.liquid';s=p.read_text(encoding='utf-8')
s=label_case+s
pattern=r'{% for image in product.images %}.*?{% endfor %}'
match=re.search(pattern,s,re.S)
if match:
 label="{% if pickle_label_asset != blank %}<button type=\"button\" data-photo=\"{{ pickle_label_asset | asset_url }}\" aria-label=\"View supplied label\" aria-pressed=\"false\"><img src=\"{{ pickle_label_asset | asset_url }}\" alt=\"{{ studio_title | escape }} supplied 300 g label\" loading=\"lazy\"></button>{% else %}"+match[0]+'{% endif %}'
 s=s[:match.start()]+label+s[match.end():]
s=s.replace('{% for variant in product.variants %}',"{% assign variant_limit = product.variants.size %}{% if pickle_label_asset != blank %}{% assign variant_limit = 1 %}{% endif %}{% for variant in product.variants limit: variant_limit %}")
s=s.replace('<h1>{{ product.title | escape }}</h1>',"<h1>{% if pickle_label_asset != blank %}{{ studio_title | escape }} {{ studio_pack | escape }}{% else %}{{ product.title | escape }}{% endif %}</h1>")
s=s.replace('{{ variant.title | escape }}',"{% if pickle_label_asset != blank %}300 g{% else %}{{ variant.title | escape }}{% endif %}")
schema=s.index('{% schema %}');s=guard+'{% if hidden_pickle_handles contains product.handle %}<section class="container page-heading"><h1>This pickle is taking a little break.</h1><a class="button" href="/collections/pickles">Explore our current pickles</a></section>{% else %}'+s[:schema]+'{% endif %}'+s[schema:]
p.write_text(s,encoding='utf-8')
# Previously saved carts/favourites must not revive hidden products in local review.
p=R/'preview/preview.js';s=p.read_text(encoding='utf-8')
marker="data=await(await fetch('/reference-data.json')).json();"
addition="const visibleHandles=new Set(data.products.map(p=>p.handle));cart=cart.filter(line=>visibleHandles.has(line.handle));saved=saved.filter(handle=>visibleHandles.has(handle));"
if addition not in s:s=s.replace(marker,marker+addition)
p.write_text(s,encoding='utf-8')
print('Eleven supplied pickle labels applied; four unlabelled varieties hidden.')
