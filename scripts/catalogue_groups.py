"""Purpose-based catalogue aisles, preserving legacy category routes."""
CATEGORIES=[('batters','Idli & Dosa Batter','category-batters.svg'),('flatbreads','Chapatis & Parotas','category-flatbreads.svg'),('pickles','Pickles','category-pickles.svg'),('podis','Podis','category-podis.svg'),('blended-masalas','Blended Masalas','mortar.svg'),('everyday-spices','Everyday Spice Powders','category-everyday-spices.svg'),('snacks','Savoury Snacks','category-snacks.svg'),('chutneys','Chutneys','coconut.svg'),('ghee','Ghee','category-ghee.svg'),('papads','Papads & Sun-dried Sides','category-papads.svg'),('fryums','Fryums','category-fryum-factory.svg'),('traditional-treats','Traditional Sweets & Treats','category-retro.svg')]
ALIASES={'spices':['podis','blended-masalas','everyday-spices'],'ready-to-cook':['batters','flatbreads','chutneys'],'fryum-factory':['papads','fryums'],'retro':['traditional-treats']}
def classify(p):
 h=p['handle'];old=p.setdefault('original_category',p['category'])
 if old=='pickles':return 'pickles'
 if 'batter' in h:return 'batters'
 if any(x in h for x in ['chapati','parota','poori']):return 'flatbreads'
 if 'chutney' in h:return 'chutneys'
 if any(x in h for x in ['podi','karam']):return 'podis'
 if 'masala' in h and old=='spices':return 'blended-masalas'
 if old=='spices':return 'everyday-spices'
 if old=='retro' or 'gavvalu' in h:return 'traditional-treats'
 if any(x in h for x in ['fryum','frym','wheels','spring-papad']):return 'fryums'
 if old=='fryum-factory':return 'papads'
 return old or 'traditional-treats'
def apply_categories(data):
 for p in data['products']:p['category']=classify(p)
 data['categories']=[{'slug':h,'label':n,'icon':i} for h,n,i in CATEGORIES];data['categoryAliases']=ALIASES
 for h,n,_ in CATEGORIES:
  if not any(x['path']=='/category/'+h for x in data['pages']):data['pages'].append({'path':'/category/'+h,'title':n+" | Ammamma's",'content':''})
