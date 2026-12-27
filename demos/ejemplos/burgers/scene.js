'use strict';
(() => {
 const hero=document.querySelector('#hero-burger'),stage=document.querySelector('#burger-stage'), replay=document.querySelector('#replay-ingredients');
 const labelElements=[...stage.querySelectorAll('.ingredient-label')];
 const reduce=matchMedia('(prefers-reduced-motion: reduce)'), title=document.querySelector('#ingredient-name'), body=document.querySelector('#ingredient-description'), state=document.querySelector('#scene-state');
 const layers=[...hero.querySelectorAll('.ingredient-layer')].map(el=>{const clone=el.cloneNode(true);stage.insertBefore(clone,labelElements[0]);return clone});
 let observer=null, hasStarted=false, pending=0, finish=0, generation=0;
 function setOffsets(){
  const height=stage.clientHeight;
  layers.forEach(el=>{
   const start=parseFloat(el.style.getPropertyValue('--cy')),end=parseFloat(el.style.getPropertyValue('--ey'));
   el.style.setProperty('--offset',((end-start)*height/100).toFixed(2)+'px');
  });
 }
 function select(index){
  labelElements.forEach((b,i)=>b.setAttribute('aria-pressed',String(i===index)));
  layers.forEach((el,i)=>el.classList.toggle('selected',i===index));
  title.textContent=index<0?'Siete capas, mucho sabor.':labelElements[index].textContent;
  body.textContent=index<0?'Toca cualquier etiqueta para descubrir su aporte.':labelElements[index].dataset.detail;
 }
 function showLabels(visible){
  stage.classList.toggle('show-labels',visible);
  labelElements.forEach(b=>{b.tabIndex=visible?0:-1;b.setAttribute('aria-hidden',String(!visible));});
 }
 function complete(token){
  if(token!==generation)return;
  stage.classList.remove('is-animating');
  showLabels(true);select(-1);
  state.textContent='Ingredientes separados';
  replay.innerHTML='Repetir animación <span aria-hidden="true">↻</span>';
 }
 function play(isReplay=false){
  hasStarted=true;
  if(observer){observer.disconnect();observer=null}
  clearTimeout(pending);clearTimeout(finish);const token=++generation;
  stage.classList.remove('is-animating','is-exploded');showLabels(false);select(-1);setOffsets();
  state.textContent='Hamburguesa completa';
  body.textContent='Descubre sus ingredientes.';
  if(reduce.matches){stage.classList.add('is-exploded');complete(token);return}
  // The delay lets the fully assembled burger appear before automatic playback.
  pending=setTimeout(()=>{
   if(token!==generation)return;
   stage.classList.add('is-animating');
   // Read geometry before setting the target so the browser commits the initial transform.
   void stage.offsetWidth;
   state.textContent='Descubriendo sus capas';
   stage.classList.add('is-exploded');
   finish=setTimeout(()=>complete(token),1620);
  },isReplay?320:260);
 }
 labelElements.forEach((btn,i)=>btn.addEventListener('click',()=>select(i)));
 replay.addEventListener('click',()=>play(true));
 setOffsets();
 if(typeof ResizeObserver!=='undefined')new ResizeObserver(setOffsets).observe(stage);
 else window.addEventListener('resize',setOffsets);
 if(typeof IntersectionObserver!=='undefined'){
  const threshold=Math.min(.56,Math.max(.20,(window.innerHeight-120)/Math.max(1,stage.clientHeight)*.8));
  observer=new IntersectionObserver(entries=>{
   if(!hasStarted&&entries.some(e=>e.isIntersecting&&e.intersectionRatio>=threshold))play();
  },{threshold:[threshold],rootMargin:'-70px 0px 0px 0px'});
  observer.observe(stage);
 }else{
  // Older browsers still offer manual playback without scroll-dependent animation.
  state.textContent='Pulsa Ver animación';
 }
 reduce.addEventListener?.('change',()=>{if(reduce.matches&&hasStarted)play()});
})();
