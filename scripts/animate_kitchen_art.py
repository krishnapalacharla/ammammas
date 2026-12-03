"""Animate the existing vector scenes without changing their illustration style."""
from pathlib import Path
import re,shutil,xml.etree.ElementTree as E
R=Path(__file__).resolve().parents[1];A=R/'theme/assets';S=R/'brand-assets/line-art-originals';S.mkdir(exist_ok=True)
NS='http://www.w3.org/2000/svg';E.register_namespace('',NS)
def tag(name):return '{'+NS+'}'+name
CSS='''
.hearth-smoke{opacity:.24;transform-origin:var(--origin-x) var(--origin-y);animation:hearth-rise 8s ease-out infinite;animation-delay:var(--delay,0s)}
.kitchen-steam{opacity:.2;transform-origin:var(--origin-x) var(--origin-y);animation:steam-rise 6s ease-out infinite;animation-delay:var(--delay,0s)}
.tree-crown{transform-origin:773px 158px;animation:leaf-breeze 9s ease-in-out infinite}
.palm-breeze{transform-origin:1330px 270px;animation:leaf-breeze 11s ease-in-out infinite reverse}
.stove-flame{transform-box:fill-box;transform-origin:50% 100%;animation:stove-flicker 1.7s ease-in-out infinite;animation-delay:var(--delay,0s)}
.phone-ring{animation:phone-warmth 8s ease-in-out infinite}
.working-pestle{transform-origin:94px 65px;animation:pestle-work 4.5s ease-in-out infinite}
@keyframes hearth-rise{0%{opacity:0;transform:translate(0,6px) scale(.7,.75)}20%{opacity:.34}55%{opacity:.25;transform:translate(6px,-12px) scale(1.05,1)}100%{opacity:0;transform:translate(18px,-38px) scale(1.45,1.15)}}
@keyframes steam-rise{0%{opacity:0;transform:translate(0,3px) scale(.8)}25%{opacity:.28}65%{opacity:.17}100%{opacity:0;transform:translate(5px,-17px) scale(1.25)}}
@keyframes leaf-breeze{0%,100%{transform:rotate(-.4deg)}50%{transform:rotate(.5deg)}}
@keyframes stove-flicker{0%,100%{opacity:.6;transform:scaleY(.85)}35%{opacity:1;transform:scaleY(1.12)}65%{opacity:.7;transform:scaleY(.95)}}
@keyframes phone-warmth{0%,72%,100%{opacity:.28}77%,87%{opacity:1}82%,92%{opacity:.4}}
@keyframes pestle-work{0%,50%,100%{transform:rotate(0deg)}15%,65%{transform:rotate(-5deg)}30%,80%{transform:rotate(3deg)}}
@media(prefers-reduced-motion:reduce){.hearth-smoke,.kitchen-steam,.tree-crown,.palm-breeze,.stove-flame,.phone-ring,.working-pestle{animation:none;transform:none}}
'''
def path(parent,d,cls,delay=0,**attrs):return E.SubElement(parent,tag('path'),{'d':d,'class':cls,'style':'--delay:'+str(delay)+'s','fill':'none','stroke':'#77290d','stroke-width':parent.get('stroke-width','2'),'stroke-linecap':'round',**attrs})
def extract(root,starts,cls):
    for i,start in enumerate(starts):
        for node in list(root.iter(tag('path'))):
            d=node.get('d','');m=re.search(re.escape(start)+r'.*?(?=M|$)',d)
            if m:
                node.set('d',d[:m.start()]+d[m.end():])
                if cls=='kitchen-steam':
                    x,y=map(float,re.match(r'M([0-9.]+) ([0-9.]+)',start).groups());smoke(root,x,y+12,.52,cls,2)
                else:path(root,m[0],cls,-i*1.2)
                break
def smoke(root,x,y,size=1,cls='hearth-smoke',count=3):
    for i in range(count):
        group=E.SubElement(root,tag('g'),{'class':cls,'fill':'#958c7b','stroke':'none','filter':'url(#soft-kitchen-smoke)','style':f'--delay:{-i*2.65}s;--origin-x:{x}px;--origin-y:{y}px'})
        for dx,dy,rx,ry,opacity in [(0,-3,2.5,5,.95),(-1,-12,5,8,.85),(2,-24,8,11,.7),(-3,-38,11,13,.5),(3,-53,14,16,.3)]:
            E.SubElement(group,tag('ellipse'),{'cx':str(x+dx*size),'cy':str(y+dy*size),'rx':str(rx*size),'ry':str(ry*size),'fill-opacity':str(opacity)})
files=['village-street.svg','recipe-cooking.svg','kitchen-table.svg','contact-kitchen.svg','pantry-pot.svg','category-ready-to-cook.svg','mortar.svg']
for name in files:
    source=S/name
    if not source.exists():shutil.copy2(A/name,source)
    root=E.fromstring(source.read_text(encoding='utf-8'));root.set('id','kitchen-still');style=E.Element(tag('style'));style.text=CSS+'\n:root:target :is(.hearth-smoke,.kitchen-steam,.tree-crown,.palm-breeze,.stove-flame,.phone-ring,.working-pestle){animation:none;transform:none}\n';root.insert(0,style)
    defs=E.SubElement(root,tag('defs'));soft=E.SubElement(defs,tag('filter'),{'id':'soft-kitchen-smoke','x':'-100%','y':'-60%','width':'300%','height':'220%','color-interpolation-filters':'sRGB'});E.SubElement(soft,tag('feTurbulence'),{'type':'fractalNoise','baseFrequency':'.045','numOctaves':'2','seed':'7','result':'noise'});E.SubElement(soft,tag('feDisplacementMap'),{'in':'SourceGraphic','in2':'noise','scale':'7','xChannelSelector':'R','yChannelSelector':'G','result':'billow'});E.SubElement(soft,tag('feGaussianBlur'),{'in':'billow','stdDeviation':'2.2'})
    if name=='village-street.svg':
        smoke(root,568,119);smoke(root,1240,101)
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
