"""Animate the existing vector scenes without changing their illustration style."""
from pathlib import Path
import re,shutil,math,xml.etree.ElementTree as E
R=Path(__file__).resolve().parents[1];A=R/'theme/assets';S=R/'brand-assets/line-art-originals';S.mkdir(exist_ok=True)
NS='http://www.w3.org/2000/svg';E.register_namespace('',NS)
def tag(name):return '{'+NS+'}'+name
CSS='''
.hearth-smoke{opacity:1}
.smoke-ribbon{animation-duration:4.8s;animation-timing-function:linear;animation-iteration-count:infinite;animation-delay:var(--delay,0s)}
.kitchen-steam{opacity:.6;animation:steam-rise 6s ease-out infinite;animation-delay:var(--delay,0s)}
.tree-crown{transform-origin:773px 158px;animation:leaf-breeze 9s ease-in-out infinite}
.palm-breeze{transform-origin:1330px 270px;animation:leaf-breeze 11s ease-in-out infinite reverse}
.stove-flame{transform-box:fill-box;transform-origin:50% 100%;animation:stove-flicker 1.7s ease-in-out infinite;animation-delay:var(--delay,0s)}
.phone-ring{animation:phone-warmth 8s ease-in-out infinite}
.working-pestle{transform-origin:94px 65px;animation:pestle-work 4.5s ease-in-out infinite}
@keyframes steam-rise{0%{opacity:0;transform:translate(0,3px)}25%{opacity:.8}65%{opacity:.5}100%{opacity:0;transform:translate(3px,-13px)}}
@keyframes leaf-breeze{0%,100%{transform:rotate(-.4deg)}50%{transform:rotate(.5deg)}}
@keyframes stove-flicker{0%,100%{opacity:.6;transform:scaleY(.85)}35%{opacity:1;transform:scaleY(1.12)}65%{opacity:.7;transform:scaleY(.95)}}
@keyframes phone-warmth{0%,72%,100%{opacity:.28}77%,87%{opacity:1}82%,92%{opacity:.4}}
@keyframes pestle-work{0%,50%,100%{transform:rotate(0deg)}15%,65%{transform:rotate(-5deg)}30%,80%{transform:rotate(3deg)}}
@media(prefers-reduced-motion:reduce){.hearth-smoke,.smoke-ribbon,.kitchen-steam,.tree-crown,.palm-breeze,.stove-flame,.phone-ring,.working-pestle{animation:none;transform:none}}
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
def ripple_shape(phase,layer):
    left=[];right=[]
    for j in range(17):
        t=j/16
        x=28*(t**.9)*math.sin(t*math.tau*1.15-phase+layer*.28)+layer*3*t
        width=(5.6+layer*1.4)*(math.sin(math.pi*t)**.8)
        left.append((x-width,-110*t));right.append((x+width,-110*t))
    def curves(points,move):
        out=move+f'{points[0][0]:.2f} {points[0][1]:.2f}'
        for i in range(len(points)-1):
            before=points[max(0,i-1)];a=points[i];b=points[i+1];after=points[min(len(points)-1,i+2)]
            out+=f'C{a[0]+(b[0]-before[0])/6:.2f} {a[1]+(b[1]-before[1])/6:.2f} {b[0]-(after[0]-a[0])/6:.2f} {b[1]-(after[1]-a[1])/6:.2f} {b[0]:.2f} {b[1]:.2f}'
        return out
    return curves(left,'M')+curves(list(reversed(right)),'L')+'Z'
def ripple_css():
    return ''.join('@keyframes kitchen-ripple-'+str(layer)+'{'+''.join(str(j*12.5)+'%{d:path("'+ripple_shape(j*math.tau/8,layer)+'")}' for j in range(9))+'}' for layer in range(3))
def smoke(root,x,y,size=1,cls='hearth-smoke',count=3):
    outer=E.SubElement(root,tag('g'),{'transform':f'translate({x} {y}) scale({size})','stroke':'none'})
    if cls=='hearth-smoke':
        group=E.SubElement(outer,tag('g'),{'class':cls,'style':f'--delay:{-x/180}s'})
        for layer,colour,opacity in [(2,'#c5aa70','.26'),(1,'#cb8c68','.22'),(0,'#996d50','.4')]:
            E.SubElement(group,tag('path'),{'d':ripple_shape(0,layer),'fill':colour,'fill-opacity':opacity,'class':'smoke-ribbon','style':f'animation-name:kitchen-ripple-{layer};--delay:{-x/180}s'})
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
    root=E.fromstring(source.read_text(encoding='utf-8'));root.set('id','kitchen-still');style=E.Element(tag('style'));style.text=CSS+(ripple_css() if name=='village-street.svg' else '')+'\n:root:target :is(.hearth-smoke,.smoke-ribbon,.kitchen-steam,.tree-crown,.palm-breeze,.stove-flame,.phone-ring,.working-pestle){animation:none;transform:none}\n';root.insert(0,style)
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
