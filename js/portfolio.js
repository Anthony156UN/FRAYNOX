/* Portfolio: only approved, delivered client projects are rendered. */
(() => {
  'use strict';
  const main=document.querySelector('#real-projects');
  const full=document.querySelector('#portfolio-full');
  if(!main&&!full)return;
  const root=new URL(full?'../':'./',location.href);
  const el=(tag,cls,text)=>{const n=document.createElement(tag);if(cls)n.className=cls;if(text)n.textContent=text;return n};
  const validLink=value=>{try{const u=new URL(value);return ['https:','http:'].includes(u.protocol)?u.href:null}catch(e){return null}};
  function approved(raw){
    if(!Array.isArray(raw))return [];
    const seen=new Set();
    return raw.filter(p=>{
      if(!p||p.authorized!==true||p.status!=='entregado'||typeof p.id!=='string'||seen.has(p.id))return false;
      if(!['name','service','description','image','delivered'].every(k=>typeof p[k]==='string'&&p[k].trim()))return false;
      if(!/^img\/proyectos\/[A-Za-z0-9_.-]+\.(webp|jpg|jpeg|png)$/i.test(p.image)||!/^\d{4}-\d{2}-\d{2}$/.test(p.delivered)||Number.isNaN(Date.parse(p.delivered)))return false;
      seen.add(p.id);return true;
    }).sort((a,b)=>b.delivered.localeCompare(a.delivered));
  }
  function card(p){
    const article=el('article','real-card'),img=el('img');img.src=new URL(p.image,root).href;img.alt='Captura de '+p.name;img.loading='lazy';
    const body=el('div','real-card-body');body.append(el('span','micro',p.service),el('h3','',p.name),el('p','',p.description));
    const link=validLink(p.link);
    if(link){const a=el('a','btn secondary small','Ver proyecto ↗');a.href=link;a.target='_blank';a.rel='noopener noreferrer';body.append(a)}
    article.append(img,body);return article;
  }
  function grid(items){const n=el('div','real-grid');n.dataset.count=String(Math.min(items.length,3));items.forEach(p=>n.append(card(p)));return n}
  function showMain(items){
    if(!items.length)return;
    const head=el('div','real-heading'),copy=el('div');
    copy.append(el('p','kicker','Trabajos realizados'),el('h2','','Proyectos de nuestros clientes.'));head.append(copy);
    if(items.length>3){const a=el('a','btn secondary small','Ver todos los proyectos');a.href=new URL('proyectos/',root).href;head.append(a)}
    main.append(head,grid(items.slice(0,3)));main.hidden=false;
    const demos=document.querySelector('.portfolio-intro h2');if(demos)demos.textContent='Demostraciones interactivas.';
  }
  function showFull(items){
    if(!items.length){full.append(el('p','','Aún no hay proyectos publicados. Puedes explorar nuestras demostraciones.'));return}
    const filters=el('div','portfolio-filters');filters.setAttribute('role','group');filters.setAttribute('aria-label','Filtrar por servicio');const output=el('div');
    function filter(value){
      [...filters.children].forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.value===value)));
      output.replaceChildren(grid(value==='Todos'?items:items.filter(p=>p.service===value)));
    }
    ['Todos',...new Set(items.map(p=>p.service))].forEach(v=>{const b=el('button','',v);b.type='button';b.dataset.value=v;b.addEventListener('click',()=>filter(v));filters.append(b)});
    full.append(filters,output);filter('Todos');
  }
  fetch(new URL('data/proyectos.json',root),{cache:'no-store'}).then(r=>{if(!r.ok)throw Error('portfolio');return r.json()}).then(approved).then(items=>{if(main)showMain(items);if(full)showFull(items)}).catch(()=>{if(full)full.append(el('p','','No se pudo cargar el portafolio. Vuelve a intentarlo.'))});
})();
