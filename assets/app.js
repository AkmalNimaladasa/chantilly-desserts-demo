const q=(s)=>document.querySelector(s);
const nav=q('.nbtn');nav?.addEventListener('click',()=>{const open=q('.links').classList.toggle('open');nav.setAttribute('aria-expanded',String(open));});
if('IntersectionObserver' in window){const fx=new IntersectionObserver((items)=>items.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');fx.unobserve(e.target);}}),{threshold:.13});document.querySelectorAll('.reveal').forEach(x=>fx.observe(x));}
const motion=q('.motion');motion?.addEventListener('click',()=>{let img=q('.hero-media img');let paused=img.style.animationPlayState==='paused';img.style.animationPlayState=paused?'running':'paused';motion.textContent=paused?'Pause motion':'Resume motion';});
const form=q('#request');if(form){
const f=form.elements;const today=new Date();f.date.min=new Date(today.getTime()-today.getTimezoneOffset()*60000).toISOString().slice(0,10);
const choice=new URLSearchParams(location.search).get('type');if([...f.type.options].some(o=>o.value===choice))f.type.value=choice;
const draft=q('#draft'), actual=q('#whatsapp');function reset(){draft.hidden=true;actual.hidden=true;actual.removeAttribute('href');}
form.addEventListener('input',reset);
form.addEventListener('submit',(e)=>{e.preventDefault();if(!form.reportValidity())return;const d=new FormData(form);const details=String(d.get('notes')||'').trim();const msg=['Hi Chantilly! Could you let me know availability for '+d.get('type')+'?','Name: '+String(d.get('name')).trim(),'Date: '+d.get('date'),'Servings / guests: '+d.get('guests'),details?'Details: '+details:null].filter(Boolean).join('\n');draft.textContent=msg;draft.hidden=false;actual.href='https://wa.me/94742053520?text='+encodeURIComponent(msg);actual.hidden=false;draft.focus();});
}
