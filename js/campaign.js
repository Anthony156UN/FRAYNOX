/* PULFROX · Campaña de lanzamiento 2027. Horario de Lima. */
(() => {
  'use strict';
  const config = {
    enabled: true,
    starts: '2027-01-01T00:00:00-05:00',
    ends: '2027-01-16T00:00:00-05:00',
    available: true,
    totalSlots: 10,
    wa: '51902707751'
  };
  const now = Date.now();
  const live = config.enabled && config.available && now >= Date.parse(config.starts) && now < Date.parse(config.ends);
  const preview = !live && new URLSearchParams(location.search).get('campana') === '2027';
  const active = live || preview;
  const offers = [
    {id:'menu', name:'Menú PDF + QR', old:'S/50', price:'S/40', img:'foto-4748542.webp', desc:'Menú individual y QR estático.', service:4},
    {id:'pdf', name:'PDF interactivo + QR', old:'S/70', price:'S/55', img:'foto-34110265.webp', desc:'Menú + carta PDF interactivos.', service:4},
    {id:'carta', name:'Carta digital web', old:'Desde S/120', price:'Desde S/90', img:'foto-34110265.webp', desc:'Platos, fotos, categorías y precios.', service:2},
    {id:'landing', name:'Landing page', old:'Desde S/200', price:'Desde S/120', img:'foto-3747073.webp', desc:'Presentación y contacto comercial.', service:0},
    {id:'catalogo', name:'Catálogo web', old:'Desde S/150', price:'Desde S/120', img:'foto-7960485.webp', desc:'Hasta 10 productos.', service:3}
  ];
  const find = id => offers.find(x => x.id === id);
  const whatsapp = offer => 'https://wa.me/' + config.wa + '?text=' + encodeURIComponent(
    preview ? 'Hola, PULFROX. Vi la vista previa de la campaña de lanzamiento 2027 y quisiera consultar si estará disponible ' + offer.name + ' (' + offer.price + ').'
      : 'Hola, PULFROX. Me interesa la campaña de lanzamiento 2027: ' + offer.name + ' (' + offer.price + ', pago único). ¿Hay cupos disponibles?');
  const estimate = (s,m,pdf,count) => {
    if (!active || m === 'Plan mensual') return null;
    const note = ' Adelanto y saldo se acuerdan antes de contratar; sujeto a disponibilidad.';
    if (s === 'Menú digital PDF con QR') return (pdf === 'double' ? 'Oferta: S/55 (antes S/70) · menú + carta PDF interactivos.' : 'Oferta: S/40 (antes S/50) · menú PDF individual + QR.') + ' Pago único.' + note;
    if (s === 'Página web básica') return 'Oferta: landing básica desde S/120 (antes desde S/200). Pago único por diseño; dominio y hosting aparte.' + note;
    if (s === 'Carta web interactiva') return 'Oferta: carta digital web desde S/90 (antes desde S/120). Pago único por diseño; dominio y hosting aparte.' + note;
    if (s === 'Catálogo digital') return Number(count)>10 ? 'Más de 10 productos: cotización personalizada. La oferta desde S/120 aplica al catálogo básico de hasta 10 productos.' : 'Oferta: catálogo web desde S/120 (antes desde S/150) hasta 10 productos. Pago único por diseño; dominio y hosting aparte.' + note;
    return null;
  };
  window.pulfroxLaunch = {active,live,preview,estimate};
  if (!active) return;
  document.documentElement?.classList.add('launch-active');
  const $ = s => document.querySelector(s);
  const priceMarkup = x => '<span class="launch-prices"><del>'+x.old+'</del><strong>'+x.price+'</strong></span>';
  const action = x => '<a class="launch-cta" href="'+whatsapp(x)+'" target="_blank" rel="noopener noreferrer">Me interesa <span aria-hidden="true">↗</span></a>';
  const cards = () => offers.map(x => '<article class="launch-card"><a class="launch-card-link" href="'+whatsapp(x)+'" target="_blank" rel="noopener noreferrer" aria-label="Consultar '+x.name+', '+x.price+' por WhatsApp"><div class="launch-thumb launch-thumb-'+x.id+'"><img src="img/campana/facebook-2027.webp" alt="" loading="lazy" width="1122" height="1402"></div><div class="launch-card-body"><h3>'+x.name+'</h3><p>'+x.desc+'</p>'+priceMarkup(x)+'<span class="launch-cta">Me interesa <span aria-hidden="true">↗</span></span></div></a></article>').join('');
  const terms = '10 cupos compartidos entre las cinco ofertas · Del 1 al 15 de enero de 2027 o hasta agotar cupos. Pago único por diseño. Hosting y dominio aparte en servicios web. Precios desde según alcance.';
  const label = preview ? '<span class="launch-preview">Vista previa · promoción no vigente en este momento</span>' : '';
  const headline = '<span class="launch-kicker">Campaña de lanzamiento 2027</span><h2>¡Ofertas imperdibles!</h2>';
  const nav = $('#nav');
  if(nav) (nav.querySelector('a[href="#servicios"]') || nav).insertAdjacentHTML('beforebegin','<a href="#novedades">Novedades</a>');
  const hero = $('#inicio');
  if(hero) hero.insertAdjacentHTML('beforebegin','<aside class="launch-strip"><a href="#novedades">Ofertas imperdibles · Campaña 2027 <span>Ver ofertas ↗</span></a></aside>');
  const services = $('#servicios');
  if(services) services.insertAdjacentHTML('beforebegin','<section id="novedades" class="section shell launch-section" aria-labelledby="launch-title"><div class="launch-section-head">'+label+'<div><span class="launch-kicker">Campaña de lanzamiento 2027</span><h2 id="launch-title">¡Ofertas imperdibles!</h2><p>Soluciones digitales para emprendedores y negocios de Abancay.</p></div><button type="button" class="btn secondary launch-reopen">Ver promoción</button></div><img class="launch-banner" src="img/campana/lanzamiento-2027.webp" alt="Mascota PULFROX entre una laptop y un celular" width="2048" height="768" loading="lazy"><div class="launch-grid">'+cards()+'</div><p class="launch-terms">'+terms+'</p></section>');
  document.body.insertAdjacentHTML('beforeend','<dialog id="launch-dialog" aria-labelledby="launch-dialog-title"><div class="launch-dialog-top"><div><span class="launch-kicker">Campaña de lanzamiento 2027 · 10 cupos</span><h2 id="launch-dialog-title">¡Ofertas imperdibles!</h2></div><button class="launch-close" type="button" aria-label="Cerrar promoción" autofocus>×</button></div><div class="launch-dialog-content">'+label+'<img class="launch-banner" src="img/campana/lanzamiento-2027.webp" alt="Mascota PULFROX entre una laptop y un celular" width="2048" height="768"><div class="launch-grid">'+cards()+'</div><p class="launch-terms">'+terms+'</p></div><div class="launch-dialog-footer"><button class="btn secondary launch-dismiss" type="button">Continuar explorando</button><a class="btn primary launch-all" href="#novedades">Ver todas las ofertas</a></div></dialog>');
  const dialog = $('#launch-dialog');
  const key = 'pulfrox:launch2027:closed';
  function remember(){try{localStorage.setItem(key,String(Date.now()))}catch(e){}}
  function closedRecently(){try{return Date.now()-Number(localStorage.getItem(key)||0)<86400000}catch(e){return false}}
  function open(){if(!dialog.open)dialog.showModal();}
  dialog.querySelector('.launch-close').onclick=()=>dialog.close();
  dialog.querySelector('.launch-dismiss').onclick=()=>dialog.close();
  dialog.querySelector('.launch-all').addEventListener('click',()=>dialog.close());
  dialog.addEventListener('close',remember);
  document.querySelectorAll('.launch-reopen').forEach(b=>b.addEventListener('click',open));
  if(preview || (!closedRecently() && (!location.hash || location.hash==='#inicio'))) open();
  // Maintain the existing service cards, monthly subscription and contact flow.
  const descriptions = {
    0:'Presentación, servicios, horarios, ubicación y contacto por WhatsApp.',
    2:'Platos, fotos, categorías, precios, acceso QR y contacto por WhatsApp; sin pagos en línea.',
    3:'Hasta 10 productos. Más productos o funciones se cotizan.'
  };
  [find('landing'),find('carta'),find('catalogo')].forEach(x=>{
    const el=$('[data-service-card="'+x.service+'"]');if(!el)return;
    const p=el.querySelector('p'); if(p)p.innerHTML=priceMarkup(x)+'<span class="launch-inline-note">Oferta de pago único por creación. '+descriptions[x.service]+' Hosting y dominio aparte.</span>';
    el.querySelector('.row')?.insertAdjacentHTML('afterbegin',action(x));
  });
  const pdfCard=$('[data-service-card="4"]');
  if(pdfCard){
    pdfCard.querySelector('p').innerHTML=priceMarkup(find('menu'))+'<span class="launch-inline-note">Menú PDF individual con QR estático.</span>'+priceMarkup(find('pdf'))+'<span class="launch-inline-note">Menú + carta PDF interactivos. Pago único; adelanto y saldo a acordar.</span>';
    pdfCard.querySelector('.row')?.insertAdjacentHTML('afterbegin',action(find('menu')).replace('Me interesa','Consultar menú PDF')+action(find('pdf')).replace('Me interesa','Consultar PDF interactivo'));
  }
  const tier=$('#planes .tier .tier-price');
  if(tier)tier.innerHTML=priceMarkup(find('landing'))+'<span>Oferta de pago único · Adelanto y saldo a acordar antes de contratar.</span>';
  [...document.querySelectorAll('#preguntas details')].forEach(d=>{
    const title=d.querySelector('summary')?.textContent||'';
    const p=d.querySelector('p');if(!p)return;
    if(title.includes('¿Cuánto cuesta mi web?'))p.textContent='Oferta de lanzamiento: menú PDF + QR S/40 (antes S/50), menú + carta PDF interactivos S/55 (antes S/70), carta web desde S/90 (antes desde S/120), catálogo web desde S/120 hasta 10 productos (antes desde S/150), landing desde S/120 (antes desde S/200). Web empresarial desde S/300 sin descuento. Los precios desde se confirman según alcance. Hosting y dominio aparte en servicios web de pago único.';
    if(title.includes('¿El adelanto y el pago inicial son lo mismo?'))p.textContent='En pago único promocional se acuerdan adelanto y saldo antes de contratar. El adelanto se descuenta del precio total. Plan mensual: S/120 de configuración + S/50 por mes. Primer pago S/170, mínimo 4 mensualidades (S/320). Primer año S/720; segundo S/600 si se mantiene alcance y tarifa.';
  });
})();
