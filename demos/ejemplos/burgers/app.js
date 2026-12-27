'use strict';
const products={clasica:{name:'La Clásica',cents:1500,img:'assets/burger-clasica.webp'},doble:{name:'Doble Cheddar',cents:2000,img:'assets/burger-doble.webp'},bbq:{name:'BBQ Bacon',cents:2200,img:'assets/burger-bbq.webp'}};
const storageKey='pulfrox-burgers-demo-v1'; let cart={};
try {const stored=JSON.parse(localStorage.getItem(storageKey)||'{}');for(const key of Object.keys(products)){const qty=Number(stored?.[key]);if(Number.isInteger(qty)&&qty>0)cart[key]=Math.min(qty,99)}}catch{}
const cartDialog=document.getElementById('cart-dialog'), openCart=document.getElementById('open-cart'), items=document.getElementById('cart-items'), cartCount=document.getElementById('cart-count'), total=document.getElementById('cart-total'), clear=document.getElementById('clear-cart'), toast=document.getElementById('toast');
let toastTimer;
const money=cents=>'S/ '+(cents/100).toFixed(2);
function notify(message){toast.textContent=message;toast.classList.add('visible');clearTimeout(toastTimer);toastTimer=setTimeout(()=>toast.classList.remove('visible'),2200)}
function render(focusKey,focusAction){let count=0, sum=0;
 items.replaceChildren();
 for(const [key,p] of Object.entries(products)){const qty=cart[key]||0;if(!qty)continue; count+=qty;sum+=qty*p.cents;
 const row=document.createElement('div');row.className='cart-row';row.innerHTML='<img src="'+p.img+'" alt=""><div><strong>'+p.name+'</strong><p class="subtotal">'+money(qty*p.cents)+'</p><div class="qty"><button data-key="'+key+'" data-action="minus" aria-label="Quitar una unidad de '+p.name+'">−</button><span aria-label="Cantidad">'+qty+'</span><button data-key="'+key+'" data-action="plus" aria-label="Añadir una unidad de '+p.name+'">+</button><button class="remove" data-key="'+key+'" data-action="remove" aria-label="Eliminar '+p.name+'">Eliminar</button></div></div>';items.append(row);
 }
 if(!count){const empty=document.createElement('p');empty.className='empty';empty.textContent='Tu pedido está vacío. Elige una hamburguesa del menú.';items.append(empty)}
 cartCount.textContent=count;openCart.setAttribute('aria-label','Abrir pedido, '+count+' productos');total.textContent=money(sum);clear.disabled=!count;
 try{localStorage.setItem(storageKey,JSON.stringify(cart))}catch{}
 if(focusKey&&cartDialog.open){const target=items.querySelector('[data-key="'+focusKey+'"][data-action="'+focusAction+'"]');(target||document.getElementById('keep-shopping')).focus()}
}
function change(key,delta,action){if(!Object.hasOwn(products,key))return;const next=Math.min(99,Math.max(0,(cart[key]||0)+delta));if(next)cart[key]=next;else delete cart[key];render(key,action)}
document.querySelectorAll('[data-add]').forEach(button=>button.addEventListener('click',()=>{const key=button.dataset.add;if((cart[key]||0)>=99){notify('Límite de 99 unidades para esta demostración.');return}change(key,1);notify(products[key].name+' añadida al pedido')}));
openCart.addEventListener('click',()=>{cartDialog.showModal();document.getElementById('close-cart').focus()});
document.getElementById('close-cart').addEventListener('click',()=>cartDialog.close());
document.getElementById('keep-shopping').addEventListener('click',()=>{cartDialog.close();document.getElementById('menu').scrollIntoView()});
cartDialog.addEventListener('click',e=>{if(e.target===cartDialog&&e.clientX<cartDialog.getBoundingClientRect().left)cartDialog.close()});
cartDialog.addEventListener('close',()=>openCart.focus());
items.addEventListener('click',event=>{const button=event.target.closest('button[data-key]');if(!button)return;const key=button.dataset.key,action=button.dataset.action;change(key,action==='plus'?1:action==='minus'?-1:-(cart[key]||0),action)});
clear.addEventListener('click',()=>{cart={};render();document.getElementById('keep-shopping').focus()});
render();
