/* Solo para la prueba en simulador: dos botones arriba que abren la ventana del nombre como era antes y como queda ahora. No va en la app publicada. */
(function(){
function askTextAntes(title,sub,val,ph){return new Promise(res=>{
 const o=overlay(`<div class="sheet"><div class="grab"></div><h2>${esc(title)}</h2><p class="mu" style="margin:8px 0 18px;font-size:16px">${esc(sub||'')}</p><input class="inp" id="tx" maxlength="40" placeholder="${esc(ph||'')}" value="${esc(val||'')}"><div class="sp"></div><button class="btn pri" id="ok">Guardar</button><button class="link" id="no" style="width:100%">Cancelar</button></div>`);
 const i=$('#tx',o);setTimeout(()=>i.focus(),120);
 const done=v=>{o.remove();res(v)};
 $('#ok',o).onclick=()=>done(i.value.trim()||null);$('#no',o).onclick=()=>done(null);
 i.onkeydown=e=>{if(e.key==='Enter')done(i.value.trim()||null)};
 o.addEventListener('click',e=>{if(e.target===o)done(null)});
})}

function barra(){if(document.getElementById('tbar')||!window.app)return;
 const b=document.createElement('div');b.id='tbar';
 b.style.cssText='position:fixed;left:0;right:0;top:calc(env(safe-area-inset-top) + 6px);z-index:2147483000;display:flex;gap:10px;justify-content:center';
 const st='padding:10px 16px;border-radius:12px;background:#2a2f4a;color:#fff;font:600 15px -apple-system,sans-serif';
 b.innerHTML='<button id="tA" style="'+st+'">Probar antes</button><button id="tD" style="'+st+'">Probar despues</button>';
 document.body.appendChild(b);
 document.getElementById('tA').onclick=()=>askTextAntes('Nombre de la bóveda','Solo tú lo verás.','Mi bóveda','Mi bóveda');
 document.getElementById('tD').onclick=()=>askText('Nombre de la bóveda','Solo tú lo verás.','Mi bóveda','Mi bóveda');
}
setInterval(barra,500);
})();
