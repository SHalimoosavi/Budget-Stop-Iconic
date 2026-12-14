(()=>{const $=(s,r=document)=>r.querySelector(s),$$=(s,r=document)=>[...r.querySelectorAll(s)];
const rm=matchMedia('(prefers-reduced-motion:reduce)').matches;
const b=$('.burger'),n=$('#nav');
const tog=o=>{n.classList.toggle('open',o);b.setAttribute('aria-expanded',o);b.setAttribute('aria-label',o?'Close menu':'Open menu')};
b.onclick=()=>tog(!n.classList.contains('open'));n.onclick=e=>{if(e.target.closest('a'))tog(false)};
addEventListener('keydown',e=>{if(e.key==='Escape')tog(false)});
const io='IntersectionObserver'in window?new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12}):null;
$$('.rv').forEach(el=>io?io.observe(el):el.classList.add('in'));
const hv=$('#heroVid'),sv=navigator.connection&&navigator.connection.saveData;
if(hv&&!rm&&!sv){hv.play().catch(()=>{})}
$$('.pl button').forEach(btn=>btn.onclick=()=>{const w=btn.parentElement,v=document.createElement('video');
 v.src=btn.dataset.src;v.poster=w.querySelector('img').src;v.controls=true;v.playsInline=true;v.preload='metadata';v.setAttribute('aria-label',btn.dataset.label);
 $$('.pl video').forEach(o=>o.pause());w.replaceChildren(v);v.play().catch(()=>{});v.focus()});
const d=$('#dlg');
$$('[data-open]').forEach(el=>el.addEventListener('click',e=>{if(!d.showModal)return;e.preventDefault();const c=el.closest('.card');
 $('#dI').src=c.dataset.img;$('#dI').alt=c.dataset.alt;$('#dT').textContent=c.dataset.name;$('#dC').textContent=c.dataset.cat;$('#dD').textContent=c.dataset.desc;$('#dW').href=c.dataset.wa;d.showModal()}));
$('.x',d).onclick=()=>d.close();d.addEventListener('click',e=>{if(e.target===d)d.close()});
})();
