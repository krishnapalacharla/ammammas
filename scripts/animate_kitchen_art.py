"""Animate the existing vector scenes without changing their illustration style."""
from pathlib import Path
import re,shutil,xml.etree.ElementTree as E
R=Path(__file__).resolve().parents[1];A=R/'theme/assets';S=R/'brand-assets/line-art-originals';S.mkdir(exist_ok=True)
NS='http://www.w3.org/2000/svg';E.register_namespace('',NS)
def tag(name):return '{'+NS+'}'+name
CSS='''
.hearth-smoke{transform-box:fill-box;transform-origin:50% 100%;animation:hearth-rise 9s ease-in-out infinite;animation-delay:var(--delay,0s)}
.smoke-ribbon-core{animation:ribbon-curl 9s ease-in-out infinite;animation-delay:var(--delay,0s)}
.kitchen-steam{opacity:.6;animation:steam-rise 6s ease-out infinite;animation-delay:var(--delay,0s)}
.tree-crown{transform-origin:773px 158px;animation:leaf-breeze 9s ease-in-out infinite}
.palm-breeze{transform-origin:1330px 270px;animation:leaf-breeze 11s ease-in-out infinite reverse}
.stove-flame{transform-box:fill-box;transform-origin:50% 100%;animation:stove-flicker 1.7s ease-in-out infinite;animation-delay:var(--delay,0s)}
.phone-ring{animation:phone-warmth 8s ease-in-out infinite}
.working-pestle{transform-origin:94px 65px;animation:pestle-work 4.5s ease-in-out infinite}
@keyframes hearth-rise{0%,100%{transform:skewX(-4deg)}50%{transform:skewX(5deg)}}
@keyframes ribbon-curl{0%,100%{d:path("M0 0C8 -14 12 -22 -4 -31C-35 -48 -35 -60 9 -70C45 -78 46 -96 19 -108C59 -92 53 -72 14 -63C-20 -54 -20 -46 0 -36C20 -22 6 -11 0 0Z")}50%{d:path("M0 0C-4 -12 17 -22 0 -34C-24 -52 -23 -61 16 -72C54 -82 41 -99 14 -110C58 -92 60 -74 21 -64C-11 -53 -13 -48 5 -37C26 -22 4 -10 0 0Z")}}
@keyframes steam-rise{0%{opacity:0;transform:translate(0,3px)}25%{opacity:.8}65%{opacity:.5}100%{opacity:0;transform:translate(3px,-13px)}}
@keyframes leaf-breeze{0%,100%{transform:rotate(-.4deg)}50%{transform:rotate(.5deg)}}
@keyframes stove-flicker{0%,100%{opacity:.6;transform:scaleY(.85)}35%{opacity:1;transform:scaleY(1.12)}65%{opacity:.7;transform:scaleY(.95)}}
@keyframes phone-warmth{0%,72%,100%{opacity:.28}77%,87%{opacity:1}82%,92%{opacity:.4}}
@keyframes pestle-work{0%,50%,100%{transform:rotate(0deg)}15%,65%{transform:rotate(-5deg)}30%,80%{transform:rotate(3deg)}}
@media(prefers-reduced-motion:reduce){.hearth-smoke,.smoke-ribbon-core,.kitchen-steam,.tree-crown,.palm-breeze,.stove-flame,.phone-ring,.working-pestle{animation:none;transform:none}}
'''
def path(parent,d,cls,delay=0,**attrs):return E.SubElement(parent,tag('path'),{'d':d,'class':cls,'style':'--delay:'+str(delay)+'s','fill':'none','stroke':'#77290d','stroke-width':parent.get('stroke-width','2'),'stroke-linecap':'round',**attrs})
def extract(root,starts,cls):
    for i,start in enumerate(starts):
        for node in list(root.iter(tag('path'))):
            d=node.get('d','');m=re.search(re.escape(start)+r'.*?(?=M|$)',d)
            if m:
                node.set('d',d[:m.start()]+d[m.end():])
                if cls=='kitchen-steam':
                    x,y=map(float,re.match(r'M([0-9.]+) ([0-9.]+)',start).groups());smoke(root,x,y+12,.7,cls,2)
                else:path(root,m[0],cls,-i*1.2)
                break
def smoke(root,x,y,size=1,cls='hearth-smoke',count=3):
    outer=E.SubElement(root,tag('g'),{'transform':f'translate({x} {y}) scale({size})','stroke':'none'})
    if cls=='hearth-smoke':
        group=E.SubElement(outer,tag('g'),{'class':cls,'style':f'--delay:{-x/180}s'})
        ribbons=[
            ('M0 0C13 -13 18 -24 -4 -36C-41 -55 -26 -72 15 -79C43 -84 42 -98 25 -111C67 -88 49 -68 18 -67C-22 -63 -29 -54 -1 -40C29 -25 13 -12 0 0Z','#c5aa70','.26',''),
            ('M0 0C-7 -11 12 -22 -9 -34C-41 -51 -34 -65 2 -76C35 -86 37 -94 15 -106C52 -90 42 -74 8 -68C-23 -62 -23 -51 -5 -41C18 -26 -1 -12 0 0Z','#cb8c68','.22',''),
            ('M0 0C8 -14 12 -22 -4 -31C-35 -48 -35 -60 9 -70C45 -78 46 -96 19 -108C59 -92 53 -72 14 -63C-20 -54 -20 -46 0 -36C20 -22 6 -11 0 0Z','#996d50','.4','smoke-ribbon-core')]
        for d,colour,opacity,extra in ribbons:E.SubElement(group,tag('path'),{'d':d,'fill':colour,'fill-opacity':opacity,'class':extra,'style':f'--delay:{-x/180}s'})
    else:
        for i in range(count):
            group=E.SubElement(outer,tag('g'),{'class':'kitchen-steam','filter':'url(#soft-kitchen-steam)','style':f'--delay:{-i*3}s'})
            d='M0 0C-4 -7 7 -12 1 -20C-7 -28 -1 -36 2 -43C-4 -32 -2 -29 3 -23C10 -13 -1 -7 0 0Z'
            E.SubElement(group,tag('path'),{'d':d,'fill':'#d7c5a2','fill-opacity':'.22','transform':'translate(2 0)'})
            E.SubElement(group,tag('path'),{'d':d,'fill':'#fffdf6','fill-opacity':'.9'})
files=['village-street.svg','recipe-cooking.svg','kitchen-table.svg','contact-kitchen.svg','pantry-pot.svg','category-ready-to-cook.svg','mortar.svg']
for name in files:
    source=S/name
    if not source.exists():shutil.copy2(A/name,source)
    root=E.fromstring(source.read_text(encoding='utf-8'));root.set('id','kitchen-still');style=E.Element(tag('style'));style.text=CSS+'\n:root:target :is(.hearth-smoke,.smoke-ribbon-core,.kitchen-steam,.tree-crown,.palm-breeze,.stove-flame,.phone-ring,.working-pestle){animation:none;transform:none}\n';root.insert(0,style)
    defs=E.SubElement(root,tag('defs'));soft=E.SubElement(defs,tag('filter'),{'id':'soft-kitchen-steam','x':'-100%','y':'-40%','width':'300%','height':'180%'});E.SubElement(soft,tag('feGaussianBlur'),{'stdDeviation':'1.1'})
    if name=='village-street.svg':
        smoke(root,568,123,.78);smoke(root,1240,105,.72)
        crown=E.SubElement(root,tag('g'),{'class':'tree-crown','opacity':'.8'})
        for parent in list(root.iter()):
            for node in list(parent):
                d=node.get('d','')
                if d.startswith(('M701 154','M701 53')):parent.remove(node);crown.append(node)
                elif d.startswith('M1330 270'):node.set('class','palm-breeze')
    elif name=='recipe-cooking.svg':
        extract(root,['M245 127','M287 118','M333 121','M365 128'],'kitchen-steam')
        for i,x in enumerate([250,295,340]):path(root,f'M{x} 225q-6-4 0-10q7 7 0 10Z','stove-flame',-i*.5,stroke='#bb6b2b',fill='#fdbb5b55')
    elif name=='kitchen-table.svg':extract(root,['M150 96','M176 91','M201 96','M479 110','M492 108'],'kitchen-steam')
    elif name=='contact-kitchen.svg':
        extract(root,['M463 198','M481 197'],'kitchen-steam');extract(root,['M327 89','M330 103','M321 75'],'phone-ring')
    elif name=='pantry-pot.svg':
        smoke(root,146,57,.45,'kitchen-steam',2)
    elif name=='category-ready-to-cook.svg':extract(root,['M63 65','M88 62','M113 67'],'kitchen-steam')
    elif name=='mortar.svg':extract(root,['M83 61'],'working-pestle')
    (A/name).write_text(E.tostring(root,encoding='unicode')+'\n',encoding='utf-8')
print('Animated village chimneys, cooking steam, stove flames, foliage and mortar; reduced motion supported.')
