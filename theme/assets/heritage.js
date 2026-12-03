'use strict';
const kitchenMotionPreference=matchMedia('(prefers-reduced-motion: reduce)');
window.initKitchenMotion=function(root=document){
 root.querySelectorAll('img[src*=".svg"]').forEach(img=>{
  const url=new URL(img.getAttribute('src'),document.baseURI);
  if(!/\/(village-street|recipe-cooking|kitchen-table|contact-kitchen|pantry-pot|category-ready-to-cook|mortar)\.svg$/.test(url.pathname))return;
  const hash=kitchenMotionPreference.matches?'#kitchen-still':'';
  if(url.hash!==hash){url.hash=hash;img.src=url.href}
 });
};
kitchenMotionPreference.addEventListener('change',()=>window.initKitchenMotion());
window.initRecipePages=function(root=document){
 root.querySelectorAll('.recipe-index').forEach(index=>{
  if(index.dataset.filtersReady)return;index.dataset.filtersReady='true';
  const cards=[...index.querySelectorAll('[data-recipe-tags]')],buttons=[...index.querySelectorAll('[data-recipe-filter]')],count=index.querySelector('.recipe-count');
  function filter(category){let shown=0;cards.forEach(card=>{const active=category==='All'||card.dataset.recipeTags.split('|').includes(category);card.hidden=!active;if(active)shown++});buttons.forEach(button=>button.setAttribute('aria-pressed',String(button.dataset.recipeFilter===category)));if(count)count.textContent=shown+' recipe'+(shown===1?'':'s')}
  buttons.forEach(button=>button.addEventListener('click',()=>filter(button.dataset.recipeFilter)));
  filter('All');
 });
 root.querySelectorAll('[data-print-recipe]').forEach(button=>{if(button.dataset.printReady)return;button.dataset.printReady='true';button.addEventListener('click',()=>window.print())});
};
window.initHeritage=function(root=document){
 window.initKitchenMotion(root);
 window.initRecipePages(root);
 window.initGrannyVisit?.();
 const reduced=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
 root.querySelectorAll('[data-heritage-slider]').forEach(slider=>{
  if(slider.dataset.initialized)return;slider.dataset.initialized='true';
  const slides=[...slider.querySelectorAll('[data-slide]')],dots=[...slider.querySelectorAll('[data-slide-to]')];
  let index=0,paused=reduced,timer,hover=false,touchStart=null;
  const pauseButton=slider.querySelector('[data-slide-pause]');
  function show(next){index=(next+slides.length)%slides.length;slides.forEach((slide,i)=>{const active=i===index;slide.classList.toggle('is-active',active);slide.setAttribute('aria-hidden',String(!active));slide.inert=!active});dots.forEach((dot,i)=>dot.setAttribute('aria-pressed',String(i===index)));}
  function schedule(){clearInterval(timer);if(!paused&&!hover&&!document.hidden)timer=setInterval(()=>show(index+1),6500)}
  function manual(next){show(next);schedule()}
  slider.querySelector('[data-slide-next]').onclick=()=>manual(index+1);
  slider.querySelector('[data-slide-prev]').onclick=()=>manual(index-1);
  dots.forEach(dot=>dot.onclick=()=>manual(Number(dot.dataset.slideTo)));
  pauseButton.onclick=()=>{paused=!paused;pauseButton.textContent=paused?'\u25b6':'\u23f8';pauseButton.setAttribute('aria-label',paused?'Play slideshow':'Pause slideshow');pauseButton.setAttribute('aria-pressed',String(paused));schedule()};
  slider.addEventListener('pointerenter',()=>{hover=true;schedule()});slider.addEventListener('pointerleave',()=>{hover=false;schedule()});
  slider.addEventListener('focusin',()=>{hover=true;schedule()});slider.addEventListener('focusout',e=>{if(!slider.contains(e.relatedTarget)){hover=false;schedule()}});
  slider.addEventListener('keydown',e=>{if(e.key==='ArrowRight'){e.preventDefault();manual(index+1)}if(e.key==='ArrowLeft'){e.preventDefault();manual(index-1)}});
  slider.addEventListener('touchstart',e=>{touchStart=e.changedTouches[0].clientX},{passive:true});slider.addEventListener('touchend',e=>{if(touchStart!==null){const delta=e.changedTouches[0].clientX-touchStart;if(Math.abs(delta)>50)manual(index+(delta<0?1:-1));touchStart=null}},{passive:true});
  document.addEventListener('visibilitychange',schedule);
  show(0);schedule();if(reduced){pauseButton.textContent=String.fromCharCode(9654);pauseButton.setAttribute('aria-label','Play slideshow');pauseButton.setAttribute('aria-pressed','true');slider.querySelectorAll('animate').forEach(a=>a.remove())}
 });
 document.body.classList.add('motion-ready');
 if(reduced||!('IntersectionObserver'in window)){root.querySelectorAll('[data-reveal]').forEach(n=>n.classList.add('is-revealed'))}else{
  const observer=new IntersectionObserver(entries=>{entries.forEach(entry=>{if(entry.isIntersecting){entry.target.classList.add('is-revealed');observer.unobserve(entry.target)}})},{threshold:.07});
  root.querySelectorAll('[data-reveal]:not(.is-revealed)').forEach(n=>observer.observe(n));
 }
};
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',()=>window.initHeritage());else window.initHeritage();
document.addEventListener('shopify:section:load',event=>window.initHeritage(event.target));

document.addEventListener('click',e=>document.querySelectorAll('.nav-shop[open]').forEach(menu=>{if(!menu.contains(e.target))menu.open=false}));
document.addEventListener('keydown',e=>{if(e.key==='Escape')document.querySelectorAll('.nav-shop[open]').forEach(menu=>{menu.open=false;menu.querySelector('summary').focus()})});
