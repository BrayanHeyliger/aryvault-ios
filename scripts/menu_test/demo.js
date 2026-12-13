/* Solo para la prueba en simulador: llena una bóveda de ejemplo y abre el menú, luego baja hasta el final. No va en la app publicada. */
(function(){
function foto(i){const c=document.createElement('canvas');c.width=c.height=300;const x=c.getContext('2d');
 const p=[['#F7A072','#8E5BA6','#3B2A5A'],['#7FC8F8','#3A7CA5','#1D3557'],['#B8E0A0','#5A9E6F','#24493A']][i%3];
 const g=x.createLinearGradient(0,0,0,300);g.addColorStop(0,p[0]);g.addColorStop(.6,p[1]);g.addColorStop(1,p[2]);x.fillStyle=g;x.fillRect(0,0,300,300);
 x.fillStyle='rgba(255,240,210,.85)';x.beginPath();x.arc(200,100,36,0,7);x.fill();
 x.fillStyle=p[2];x.beginPath();x.moveTo(0,230);x.quadraticCurveTo(120,170,300,220);x.lineTo(300,300);x.lineTo(0,300);x.fill();
 return c.toDataURL('image/jpeg',.8)}
function go(){
 if(typeof render!=='function'||typeof view==='undefined'||view==='boot')return setTimeout(go,300);
 try{localStorage.setItem('av_bk',String(Date.now()-9*864e5))}catch(e){}
 S={name:'Brayan',dz:false,vault:{id:'demo',ipub:true,bio:false}};
 const t=Date.now();let k=0;const f=(name,mime,x)=>Object.assign({id:'d'+(k++),kind:'file',name,mime,ts:t-k*60000},x||{});
 const L=[];for(let i=0;i<24;i++)L.push(f('Foto '+i+'.jpg','image/jpeg'));
 L.push(f('Pasaporte.pdf','application/pdf',{exp:t+12*864e5}));for(let i=0;i<5;i++)L.push(f('Documento '+i+'.pdf','application/pdf'));
 for(let i=0;i<8;i++)L.push(f('Clave '+i,'text/plain',{pw:true}));
 L.push(f('Lista del viaje','text/plain',{ts:t}));for(let i=0;i<4;i++)L.push(f('Nota '+i,'text/plain'));
 for(let i=0;i<3;i++)L.push(f('Voz '+i+'.m4a','audio/mp4'));
 items=L;thumbURL=async it=>foto(parseInt(it.id.slice(1))||0);
 document.querySelectorAll('.gd,.ov').forEach(n=>n.remove());
 view='vault';sect=null;folder=null;render();
 setTimeout(()=>document.querySelectorAll('.gd,.ov').forEach(n=>n.remove()),1500);
 setTimeout(()=>{const s=document.querySelector('.scr');if(s)s.scrollTop=1e5},9000);
}
go();
})();
