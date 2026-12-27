from pathlib import Path
from html import escape
from urllib.parse import quote
out=Path(__file__).resolve().parent
icons={
'chat':'M21 11a9 9 0 0 1-13 8l-5 1 1.4-4A9 9 0 1 1 21 11ZM8 11h.01M12 11h.01M16 11h.01',
'wa':'M21 12a9 9 0 0 1-13 8l-5 1 1.4-4A9 9 0 1 1 21 12ZM8 8q-1 1 1 4t5 4q2 1 3-1l-2-1.3-1 1Q10 13 9.5 10l1-1-1-2z',
'grid':'M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h7v7h-7z',
'left':'M15 5l-7 7 7 7','right':'M9 5l7 7-7 7','pause':'M8 6v12M16 6v12','play':'M7 5v14l11-7z',
'screen':'M4 3h16q2 0 2 2v11q0 2-2 2H4q-2 0-2-2V5q0-2 2-2ZM9 21h6M12 18v3',
'case':'M4 7h16q2 0 2 2v9q0 2-2 2H4q-2 0-2-2V9q0-2 2-2ZM8 7V4h8v3M2 12q10 4 20 0M12 12v3',
'book':'M12 6Q6 3 2 5v14q5-2 10 1 5-3 10-1V5q-5-2-10 1v14M5 9l4 .5M5 13l4 .5M15 9l4-.5M15 13l4-.5',
'stack':'M2 7l10-5 10 5-10 5zM2 12l10 5 10-5M2 17l10 5 10-5',
'web':'M4 3h16q2 0 2 2v11q0 2-2 2H4q-2 0-2-2V5q0-2 2-2ZM9 21h6M12 18v3M10 8l-3 3 3 3M14 8l3 3-3 3',
'qr':'M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h3v3h-3v4M21 14v2M18 21h3v-2',
'fix':'M21 7a6 6 0 0 1-8 7l-7 7a2 2 0 1 1-3-3l7-7a6 6 0 0 1 8-8l-4 4 3 3z',
'phone':'M7 2h10q2 0 2 2v16q0 2-2 2H7q-2 0-2-2V4q0-2 2-2ZM11 19h2',
'compass':'M22 12a10 10 0 1 1-20 0 10 10 0 1 1 20 0ZM8 16l3-6 6-3-3 6z',
'mail':'M2 5h20v14H2zM2 5l10 8L22 5','plus':'M5 12h14M12 5v14','x':'M5 5l14 14M19 5 5 19','menu':'M3 8h18M3 16h18',
'copy':'M8 8h13v13H8zM5 16H3V3h13v2',
'spark':'M12 0Q14 10 24 12 14 14 12 24 10 14 0 12 10 10 12 0'}
def ic(name):
 return f'<svg class="ico i-{name}" aria-hidden="true" viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round"><path d="{icons[name]}"/></svg>'
def logo():return '<a href="#inicio" class="brand" aria-label="PULFROX, inicio"><img src="assets/mascot/pulfrox-favicon-r3.png" alt="" width="40" height="40">PULFROX</a>'
mountain='<svg viewBox="0 0 46 28"><path fill="none" stroke="white" stroke-width="2" d="M2 26 16 4l15 22ZM15 26 30 2l14 24Z"/></svg>'
demos=[
 ('altura','Altura','Web de turismo','Una agencia de viajes presenta sus rutas por los Andes y ayuda a elegir una experiencia según el tipo de viaje.', 'Página web básica','andes.webp'),
 ('burgers','PULFROX Burgers','Carta interactiva','Explora una carta de hamburguesas con animación 2.5D de ingredientes y carrito simulado. Las funciones avanzadas se cotizan según alcance.', 'Carta web interactiva','burger-principal.webp'),
 ('web','Estudio Horizonte','Web empresarial','Un estudio de interiores reúne sus servicios, proyectos y contacto en un solo recorrido.', 'Página web empresarial','foto-7534216.webp'),
 ('catalogo','Tienda Nube','Catálogo digital','Una colección de productos con filtros, fotos, precios y fichas de detalle.', 'Catálogo digital','foto-7960485.webp'),
 ('basica','Taller Aurora','Web básica','Una página con los servicios del taller y un acceso directo para consultas.', 'Página web básica','foto-3747073.webp'),
 ('menu-qr','Mesa & Sabor','Menú con QR','Una carta en PDF pensada para consultar desde el celular mediante un código QR. Puedes abrirla o descargarla.', 'Menú digital PDF con QR','foto-4748542.webp')]
services=[
('web','Web básica','Página web básica','Desde S/200 por creación. Presentación, servicios, horarios, ubicación y contacto por WhatsApp.',4),
('case','Web empresarial','Página web empresarial','Desde S/300 por creación. Presentación, servicios, galería y contacto; secciones según alcance.',2),
('book','Carta interactiva','Carta web interactiva','Desde S/120 por creación. Platos, fotos, categorías, precios, acceso QR y contacto por WhatsApp; sin pagos en línea.',1),
('stack','Catálogo digital','Catálogo digital','Desde S/150 por creación, hasta 10 productos. Fotos, categorías, precios y consultas por WhatsApp; más productos o funciones se cotizan.',3),
('qr','Menú con QR','Menú digital PDF con QR','S/50 pago único (S/25 de adelanto y S/25 al entregar). Menú + carta PDF interactivos: S/70. QR estático y enlace con permisos acordados.',5),
('fix','Mantenimiento','Mantenimiento web','A cotizar: actualizaciones de contenido y revisión de funcionamiento en PC y celular.',None)]
def demo_url(n):return 'demos/ejemplos/burgers/index.html' if n==1 else 'demos/ejemplos/'+demos[n][0]+'.html'
def demo_image(n):return 'demos/ejemplos/burgers/assets/burger-principal.webp' if n==1 else 'img/demos/'+demos[n][-1]
def tab(n):return '<a href="#servicios" data-tab="'+str(n)+'">'+ic(services[n][0])+'<span>'+services[n][1]+'</span></a>'
def front(n):
 brand=[mountain+' ALTURA','PULFROX BURGERS','Horizonte','Tienda Nube','Taller Aurora','Mesa &amp; Sabor'][n]
 head=['Explora los<br><em>Andes.</em>','DOBLE<br><em>SABOR.</em>','Espacios<br><em>para vivir.</em>','Encuentra tu<br><em>favorito.</em>','Objetos con<br><em>historia.</em>','Nuestra<br><em>carta.</em>'][n]
 cta=['Ver expediciones','Ver menú','Ver proyectos','Ver productos','Conoce el taller','Abrir menú'][n]
 nav=['Expediciones &emsp; Nosotros &emsp; Contacto','Inicio &emsp; Menú &emsp; Nosotros','Estudio &emsp; Proyectos &emsp; Contacto','Colección &emsp; Tienda &emsp; Contacto','Taller &emsp; Servicios &emsp; Contacto','Carta &emsp; Nosotros &emsp; Contacto'][n]
 return f'''<div class="composition pic-{n}{" burger-preview" if n==1 else ""}"><img src="{demo_image(n)}" alt="" draggable="false" {"fetchpriority='high'" if n==0 else "loading='lazy'"}>
 <div class="artbar"><b>{brand}</b><span>{nav}</span><i></i></div>
 <div class="arttitle">{head}<small>{cta}</small></div><div class="artfoot"><span></span><span></span><span></span></div></div>'''
hero_scenes=[(0,"Páginas web"),(1,"Cartas digitales"),(3,"Catálogos digitales"),(2,"Webs empresariales")]
def scenes():
 return ''.join(f'<a class="piece" href="{demo_url(n)}" aria-label="{escape(category)}: abrir demostración de {escape(demos[n][1])}" {"" if n==hero_scenes[0][0] else "hidden"}><span class="scene-category">{escape(category)} <span aria-hidden="true">·</span> <small>Demo</small></span><div class="motion" aria-hidden="true"><div class="pane back"></div><div class="pane middle"></div><div class="monitor"><div class="bar"><div></div><span></span><i></i></div><div class="desktop">{front(n)}</div></div><div class="handset"><div class="glass"><div class="notch"></div>{front(n)}<i class="swipe"></i></div></div></div></a>' for n,category in hero_scenes)
def kicker(title):return '<p class="kicker">'+ic('spark')+title+'</p>'
def quote_link(service='',title='Cotizar proyecto',mode='',custom='secondary'):
 return '<a href="#contacto" class="btn '+custom+'" data-service="'+service+'" data-mode="'+mode+'">'+title+'</a>'
def info(n):
 if n==6:
  return f'''<article class="service-tile" data-service-card="6"><div class="service-thumb"><img src="img/demos/foto-34110265.webp" alt="" loading="lazy"></div><div class="service-tile-body"><h3>PDF interactivo + QR</h3><p><strong>S/70</strong> · Menú + carta PDF interactivos, pago único.</p><div class="row"><a href="#contacto" class="btn primary small" data-service="Menú digital PDF con QR" data-mode="Pago único" data-pdf="double">Cotizar servicio</a><a href="{demo_url(5)}" class="textlink">Ver ejemplo</a></div></div></article>'''
 icon,short,name,txt,idx=services[n]
 titles={0:'Landing page',1:'Web empresarial',2:'Carta digital web',3:'Catálogo web',4:'Menú PDF + QR',5:'Mantenimiento web'}
 descriptions={0:'<strong>Desde S/200</strong> · Presentación, servicios, horarios, ubicación y WhatsApp.',1:'<strong>Desde S/300</strong> · Presentación, servicios, galería y contacto según alcance.',2:'<strong>Desde S/120</strong> · Platos, fotos, categorías y precios; sin pagos en línea.',3:'<strong>Desde S/150</strong> · Hasta 10 productos, fotos, categorías y consultas por WhatsApp.',4:'<strong>S/50</strong> · Pago único. Menú individual, QR estático (S/25 de adelanto y S/25 al entregar).',5:'Actualizaciones de contenido y revisión de funcionamiento en PC y celular. A cotizar.'}
 thumbnail=f'<div class="service-thumb"><img src="{demo_image(idx)}" alt="" loading="lazy"></div>' if idx is not None else ''
 cta=quote_link(name,"Cotizar servicio",custom="primary small")
 if n==4: cta=cta.replace('data-mode=""','data-mode="Pago único" data-pdf="simple"')
 return f'''<article class="service-tile {'service-support' if n==5 else ''}" data-service-card="{n}">{thumbnail}<div class="service-tile-body"><h3>{titles[n]}</h3><p>{descriptions[n]}</p><div class="row">{cta}{f'<a href="{demo_url(idx)}" class="textlink">Ver ejemplo</a>' if idx!=None else ''}</div></div></article>'''
def project(n):
 code,name,service,desc,option,_=demos[n]
 return f'''<article class="work"><div class="mini" aria-hidden="true">{front(n)}</div><div class="desc"><span class="micro">{service}</span><h3>{escape(name)}</h3><p>{desc}</p><div class="row"><a class="btn primary small" href="{demo_url(n)}">Abrir demo</a>{quote_link(option,"Quiero algo similar",custom="textlink")}{'<a class="textlink" href="demos/ejemplos/carta.html">Ver carta clásica</a>' if n==1 else ""}</div></div></article>'''
def question(title,txt):return f'<details><summary>{title}{ic("plus")}</summary><p>{txt}</p></details>'
WA='https://wa.me/51902707751?text='+quote('Hola, PULFROX. Quisiera cotizar un proyecto para mi negocio.')
mail='anthonylayme201@gmail.com'
primary=f'<a href="{WA}" target="_blank" rel="noopener noreferrer" class="btn primary fast">{ic("wa")}Cotizar ahora</a>'
html=f'''<!DOCTYPE html>
<html lang="es-PE"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><meta name="referrer" content="no-referrer"><meta name="theme-color" content="#09080d">
<title>PULFROX Estudio Digital · Diseño web en Perú</title><meta name="description" content="Diseñamos páginas web, cartas y catálogos digitales en Perú. Explora las demos de PULFROX y cotiza tu proyecto.">
<link rel="canonical" href="https://anthony156un.github.io/FRAYNOX/"><meta property="og:type" content="website"><meta property="og:locale" content="es_PE"><meta property="og:site_name" content="PULFROX Estudio Digital"><meta property="og:title" content="PULFROX Estudio Digital"><meta property="og:description" content="Páginas web, cartas digitales y catálogos para que tu negocio tenga presencia digital."><meta property="og:url" content="https://anthony156un.github.io/FRAYNOX/"><meta property="og:image" content="https://anthony156un.github.io/FRAYNOX/assets/mascot/pulfrox-preview-r4.jpg"><meta property="og:image:secure_url" content="https://anthony156un.github.io/FRAYNOX/assets/mascot/pulfrox-preview-r4.jpg"><meta property="og:image:type" content="image/jpeg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="675"><meta property="og:image:alt" content="Logotipo de PULFROX: pulpo pixelado morado con ojos blancos"><meta name="twitter:card" content="summary"><meta name="twitter:title" content="PULFROX Estudio Digital"><meta name="twitter:description" content="Páginas web, cartas digitales y catálogos para tu negocio."><meta name="twitter:image" content="https://anthony156un.github.io/FRAYNOX/assets/mascot/pulfrox-preview-r4.jpg"><meta name="twitter:image:alt" content="Pulpo pixelado morado de PULFROX">
<link rel="icon" type="image/svg+xml" sizes="any" href="assets/mascot/pulfrox-favicon-r4.svg"><link rel="preload" as="font" type="font/woff2" href="fonts/dm-sans-latin-wght-normal.woff2" crossorigin><link rel="preload" as="image" href="img/demos/andes.webp">
<link rel="stylesheet" href="css/studio.css?v=burgers21"><link rel="stylesheet" href="css/campaign.css"><link rel="stylesheet" href="css/refinement.css?v=2"><script defer src="js/campaign.js?v=refinement1"></script><script defer src="js/studio.js?v=3"></script><script defer src="js/portfolio.js"></script>
</head><body>
<a class="skip" href="#servicios">Saltar a servicios</a>
<header><div class="shell top">{logo()}<nav id="nav" aria-label="Principal"><a href="#inicio">Inicio</a><a href="#servicios">Servicios</a><a href="#portafolio">Portafolio</a><a href="#planes">Planes</a><a href="#estudio">Nosotros</a></nav><div class="top-actions"><a class="talk" href="#contacto">{ic('chat')}Hablemos</a><button id="menu" aria-expanded="false" aria-controls="nav" aria-label="Abrir menú">{ic('menu')}{ic('x')}</button></div></div></header>
<main>
<section id="inicio" aria-label="Inicio"><canvas aria-hidden="true" id="aurora"></canvas><div class="shell intro"><div class="intro-copy">
{kicker("Ideas que nunca duermen")}<h1><span>Tu negocio</span> <span>en otra</span> <strong>dimensión.</strong></h1>
<p class="lead">Diseñamos páginas web, cartas digitales y catálogos que acercan tu negocio a más clientes.</p>
<div class="actions">{primary}<a class="btn secondary" href="#portafolio">{ic('grid')}Ver proyectos</a></div></div>
<div class="exhibit" role="group" aria-label="Demostraciones destacadas"><div class="stage">{scenes()}</div>
<div class="controls js-only"><button aria-label="Proyecto anterior" data-step="-1">{ic("left")}</button>
<div class="dots">{''.join(f'<button data-to="{i}" aria-pressed="{"false" if i else "true"}" aria-label="Mostrar {escape(category)}"><span></span></button>' for i,(_,category) in enumerate(hero_scenes))}</div>
<button aria-label="Proyecto siguiente" data-step="1">{ic("right")}</button>
<button id="motion" aria-label="Pausar animaciones" aria-pressed="false" title="Pausar animaciones">{ic('pause')}{ic('play')}</button></div><span id="playing" class="sr" aria-live="polite"></span></div></div></section>
<section id="servicios" class="section shell service-section" aria-labelledby="services-title"><div id="novedades" class="service-anchor"></div><div class="service-heading"><div>{kicker('Servicios y ofertas')}<h2 id="services-title">¿Qué necesita <em>tu negocio?</em></h2><p>Elige el servicio que mejor se adapta a ti.</p></div><button id="help" class="btn secondary small js-only">{ic('compass')}Ayúdame a elegir</button></div>
<div class="services service-catalog">{''.join(info(n) for n in (4,6,2,0,3,1,5))}</div><p class="service-terms">Precios de creación. Hosting y dominio de servicios web de pago único se cotizan por separado. Los alcances se confirman antes de contratar.</p></section>
<section id="portafolio" class="surface section"><div class="shell">
<div id="real-projects" hidden></div><div class="split portfolio-intro"><div>{kicker('Portafolio')}<h2>Explora nuestras <em>demostraciones.</em></h2></div><p>Prueba nuestros diseños en PC y móvil. Estos negocios y contenidos son ejemplos ilustrativos.</p></div>
<div class="filters js-only" role="group" aria-label="Selecciona un proyecto">{''.join(f'<button data-project="{n}" aria-pressed="{"true" if n==0 else "false"}">{demos[n][2]}</button>' for n in range(6))}</div>
<div class="workout"><div class="tools js-only" role="group" aria-label="Formato de vista previa"><button data-format="desktop" aria-pressed="true" aria-label="PC, vista de computadora">{ic('screen')}PC</button><button data-format="mobile" aria-pressed="false" aria-label="Móvil, vista de celular">{ic('phone')}Móvil</button></div>
<div class="live js-only"><div class="viewer" id="viewer"></div></div><div class="projects" aria-live="polite">{''.join(project(n) for n in range(6))}</div></div></div></section>
<section id="planes" class="section shell">
<div class="split"><div><p class="kicker">Planes PULFROX</p><h2>Tu negocio, <em>tu próximo nivel.</em></h2></div><p>Comienza con lo esencial o solicita una propuesta para tus necesidades. Conocerás los costos y condiciones antes de contratar.</p></div>
<div class="plans fraynox-tiers">
<article class="tier">
<div class="tier-number">01 / PAGO ÚNICO <span aria-hidden="true">✦</span></div>
<h3>Pago único</h3><p>Tu landing básica, sin mensualidad de desarrollo.</p>
<div class="tier-price"><strong>Desde S/200</strong><span>Ejemplo: S/120 de adelanto + S/80 al entregar</span></div>
<ul><li>Landing básica y archivos incluidos</li><li>Hosting y dominio aparte; infraestructura propia compatible</li><li>Cambios posteriores a cotizar</li></ul>
<a href="#contacto" class="btn secondary" data-service="Página web básica" data-mode="Pago único" data-plan="Landing pago único">Cotizar pago único</a>
</article>
<article class="tier featured">
<div class="tier-number">02 / PLAN MENSUAL <span aria-hidden="true">◈</span></div>
<h3>Mensual</h3><p>Landing básica administrada por PULFROX.</p>
<div class="tier-price"><strong>Desde S/50 <small>/mes</small></strong><span>Configuración inicial desde S/120 + S/50 al mes.<br>Ejemplo: S/170 al contratar (incluye el primer mes).</span></div>
<ul><li>Mínimo 4 pagos mensuales: S/320 total de ejemplo</li><li>Dominio .com estándar, hosting y mantenimiento básico incluidos</li><li>Dominio a tu nombre</li><li>Archivos: S/80 entre meses 4 y 11; sin costo extra tras 12 pagos</li></ul>
<a href="#contacto" class="btn primary" data-service="Página web básica" data-mode="Plan mensual" data-plan="Landing mensual">Cotizar plan mensual</a>
</article>
<article class="tier">
<div class="tier-number">03 / A MEDIDA <span aria-hidden="true">✧</span></div>
<h3>A medida</h3><p>Carta web, catálogo, web empresarial y otros proyectos.</p>
<div class="tier-price"><strong>A cotizar</strong><span>Funciones y soporte definidos en la propuesta</span></div>
<ul><li>Configuración, modalidad y soporte según alcance</li><li>Servicios web informativos según alcance</li><li>Presupuesto y condiciones antes de contratar</li></ul>
<a href="#contacto" class="btn secondary" data-service="Proyecto personalizado" data-mode="" data-plan="A medida">Cotizar proyecto</a>
</article>
</div>
<details class="tier-bottom"><summary>¿Qué pasa si termino mi plan mensual? {ic("plus")}</summary><div><p><b>Antes de 4 mensualidades:</b> debes completar el compromiso mínimo.</p><p><b>De 4 a 11 mensualidades pagadas:</b> puedes cancelar y adquirir los archivos de tu web por S/80 adicionales. Sin ese pago, PULFROX conserva los archivos y no los entrega.</p><p><b>Desde 12 mensualidades pagadas:</b> los archivos son tuyos sin pago adicional.</p><p><b>Si continúas con el plan:</b> S/50 al mes incluyen alojamiento, dominio .com estándar y mantenimiento básico, sin anualidad aparte. Si cancelas, conservas tu dominio y gestionas sus futuras renovaciones.</p></div><a href="#contacto" class="btn secondary" data-service="Página web básica" data-mode="Plan mensual" data-plan="Landing mensual">Cotizar plan mensual</a></details>
<p class="tier-terms">Condiciones del ejemplo de landing básica con alcance original. Para otros proyectos, precio, capacidad y condiciones se confirman antes de contratar.</p>
</section>
<section id="estudio" class="section surface studio-section"><div class="shell about studio-about"><div class="mascot"><img src="assets/mascot/pulfrox.jpeg" loading="lazy" alt="Pulpo morado pixelado de PULFROX"></div><div>
{kicker('El estudio')}<h2>Detrás de PULFROX.</h2>
<p>Soy Anthony Frank Ochupe Layme. Estudio Desarrollo de Sistemas de Información en Perú y diseño sitios para que cada negocio tenga un espacio propio en internet.</p>
<p>PULFROX nació para crear soluciones digitales que ayuden a los negocios a crecer, con creatividad y rapidez.</p><strong class="signature">Frank Layme</strong></div></div>
<div id="proceso" class="shell steps studio-process">
<div><h3 class="studio-process-title">Cómo trabajamos</h3><div class="phases">
{''.join(f'<article><h3>{title}</h3><p>{txt}</p></article>' for title,txt in [('Definimos el objetivo','Acordamos qué debe poder hacer tu cliente, qué contenidos necesitas y cuánto costará el proyecto.'),('Diseñamos contigo','Revisas una propuesta visual antes de cerrar el diseño para computadora y celular.'),('Damos vida al diseño','Programamos las interacciones y probamos contigo el recorrido de tus visitantes.'),('Publicamos','Con tu aprobación, conectamos el dominio y te explicamos cómo solicitar cambios y soporte.')])}
</div></div><div class="sequence" aria-hidden="true"><div class="sketch"><b></b><b></b><b></b><b></b></div><div class="model">{front(0)}</div><div class="pocket">{front(0)}</div></div></div>
</section>
<section id="preguntas" class="shell section faq"><h2>Preguntas frecuentes.</h2><div>
{question('¿Cuánto cuesta mi web?', 'Menú PDF con QR S/50 (menú + carta S/70); carta web desde S/120; catálogo web desde S/150 hasta 10 productos; landing desde S/200; web empresarial desde S/300. Los precios desde se confirman según alcance.')}
{question('¿El adelanto y el pago inicial son lo mismo?', 'Landing de ejemplo: pago único S/120 de adelanto + S/80 al entregar = S/200. Plan mensual: S/120 de configuración + S/50 por mes. Primer pago S/170, mínimo 4 mensualidades (S/320). Primer año S/720; segundo S/600 si se mantiene alcance y tarifa.')}
{question('¿Qué incluye el dominio y el alojamiento?', 'En pago único, dominio y hosting se cotizan y renuevan aparte si los gestionamos; puedes usar infraestructura compatible propia. En mensual, dominio .com estándar, hosting y mantenimiento básico incluidos mientras esté activo, sin anualidad separada. El dominio queda a nombre del cliente.')}
{question('¿Qué pasa si cancelo el plan mensual?', 'Debes completar el mínimo de 4 mensualidades. De 4 a 11 mensualidades pagadas, los archivos de la landing básica se entregan solo si pagas S/80 adicionales y mantienes el alcance original. Desde 12 mensualidades pagadas, los archivos se entregan sin costo extra. Si cancelas, conservas tu dominio y gestionas las futuras renovaciones de dominio y hosting.')}
{question('¿Puedo pedir algo diferente?', 'Actualmente creamos menús digitales, catálogos y páginas web informativas. Próximamente incorporaremos funciones avanzadas como inicio de sesión, carrito, pagos en línea y paneles; aún no están disponibles. Dominios premium y cambios adicionales se cotizan por separado.')}
</div></section>
<section id="contacto" class="section surface"><div class="shell reach"><div>{kicker('Contacto')}<h2>Hablemos de<br><em>tu proyecto.</em></h2><p>Escríbenos directamente o prepara tu consulta antes de elegir el canal.</p><div class="row">{primary.replace("Cotizar ahora","WhatsApp")}<a class="btn secondary" target="_blank" rel="noopener noreferrer" id="gmail-direct" href="https://mail.google.com/mail/?view=cm&amp;fs=1&amp;to={mail}&amp;su=Consulta%20PULFROX&amp;body=Hola%2C%20PULFROX.%20Quisiera%20cotizar%20un%20proyecto%20para%20mi%20negocio.">{ic('mail')}Gmail</a></div><a class="mail" id="mail-direct" href="mailto:{mail}">{mail}</a><br>{quote_link('Soporte o renovación','Solicitar soporte o renovación',custom='textlink')}</div>
<form id="quote" class="js-only"><h3>Cotizador inteligente</h3><div class="group"><label>Servicio<select id="service"><option value="">Consulta general</option>{''.join('<option>'+s[2]+'</option>' for s in services)}<option>Proyecto personalizado</option><option>Soporte o renovación</option></select></label>
<label>Modalidad<select id="mode"><option value="">Por definir</option><option>Pago único</option><option>Plan mensual</option></select></label></div>
<div class="pulfrox-fields"><label>Tipo de negocio<select id="quote-business"><option value="">Selecciona</option><option>Restaurante o cafetería</option><option>Tienda</option><option>Empresa de servicios</option><option>Profesional independiente</option><option>Otro</option></select></label><label id="quote-pdf-label" hidden>Formato PDF<select id="quote-pdf"><option value="simple">Menú o carta individual</option><option value="double">Menú + carta interactivos</option></select></label><label id="quote-count-label" hidden>¿Cuántos productos tendrá tu catálogo?<select id="quote-count"><option value="">Todavía no lo sé</option><option value="10">Hasta 10 productos</option><option value="11">Más de 10 productos</option></select></label><label>Contenido disponible<select id="quote-content"><option>Por definir</option><option>Tengo textos y fotos</option><option>Necesito ayuda con el contenido</option></select></label><label id="quote-domain-label">¿Tienes dominio?<select id="quote-domain"><option>Por definir</option><option>Sí, tengo dominio</option><option>No, necesito dominio</option></select></label></div><div id="quote-estimate" class="pulfrox-estimate" aria-live="polite">Elige un servicio para estimar el costo.</div><p class="note">Estimado orientativo, sujeto a validación. No se envían ni guardan datos automáticamente.</p><label>Sobre tu negocio<textarea id="details" placeholder="Cuéntanos qué necesitas…" rows="3" maxlength="550"></textarea></label><div class="row"><button class="btn primary" type="submit">Preparar cotización</button><button class="btn secondary" type="reset">Reiniciar</button></div><p class="note">Podrás editar el mensaje antes de abrir la aplicación y enviarlo.</p></form>
</div></section></main>
<footer class="shell">{logo()}<div><a href="https://www.instagram.com/fraxel156/" target="_blank" rel="noopener noreferrer">Instagram</a><a href="https://www.facebook.com/profile.php?id=61596882193093" target="_blank" rel="noopener noreferrer">Facebook</a><a href="legal/privacidad.html">Privacidad</a></div></footer>
<a href="{WA}" class="floating" aria-label="Consultar por WhatsApp" target="_blank" rel="noopener noreferrer" hidden>{ic('wa')}</a>
<dialog id="guide" aria-labelledby="gt"><div><button class="x" aria-label="Cerrar">{ic('x')}</button>{kicker('Orientación')}<h3 id="gt">Encuentra tu servicio</h3>
<label>¿Qué negocio tienes?<select id="type"><option>Restaurante o cafetería</option><option>Tienda</option><option>Empresa</option><option>Negocio independiente</option></select></label>
<label>¿Qué quieres hacer?<select id="goal"></select></label>
<section aria-live="polite"><h3 id="recommend"></h3><p id="reason"></p><div class="row"><a id="suggestion" class="btn primary small" href="#contacto">Cotizar servicio</a><a class="textlink" id="suggested-demo">Ver demo</a></div></section></div></dialog>
<dialog id="compose" aria-labelledby="ct"><div><button class="x" aria-label="Cerrar">{ic('x')}</button>{kicker('Contacto')}<h3 id="ct">Tu consulta</h3>
<label>Mensaje editable<textarea id="message" rows="6" maxlength="850"></textarea></label>
<p id="send-status" class="note" role="status"></p><div class="row"><a id="send-wa" class="btn small primary" target="_blank" rel="noopener noreferrer">{ic('wa')}WhatsApp</a>
<a id="send-gmail" class="btn small secondary" target="_blank" rel="noopener noreferrer">{ic('mail')}Gmail</a><a class="textlink" id="send-mail">Otro correo</a><button class="linkicon" id="copy">{ic('copy')}Copiar</button></div></div></dialog>
</body></html>'''
(out/'index.html').write_text(html)


