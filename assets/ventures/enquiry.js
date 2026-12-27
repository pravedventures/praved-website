/* Turns the enquiry form into an email. Nothing is stored or sent by the site itself. */
(function(){
 const f=document.getElementById('enq'),err=f.querySelector('.err'),out=f.querySelector('.out'),copy=f.querySelector('.copy');
 let text='';
 f.addEventListener('submit',e=>{
  e.preventDefault();
  const d=Object.fromEntries(new FormData(f)),t=k=>String(d[k]||'').trim();
  const r=t('reach'),okReach=/^\S+@\S+\.\S+$/.test(r)||(!r.includes('@')&&r.replace(/\D/g,'').length>=10);
  err.textContent=!t('name')?'Please add your name.':!r?'Please add a phone number or an email so we can reply.':!okReach?'Please check the phone number or email. It looks incomplete.':'';
  if(err.textContent){f.elements[t('name')?'reach':'name'].focus();return}
  const extra=[...f.querySelectorAll('[data-extra]')].filter(x=>x.value.trim()).map(x=>x.name+': '+x.value.trim()+'\n').join('');
  const brand=f.dataset.brand,body='Hello '+brand+',\n\nI\'m interested in: '+t('topic')+'\n'+extra+(t('msg')?'\n'+t('msg')+'\n':'')+'\nName: '+t('name')+'\nReach me at: '+t('reach');
  const url='mailto:'+f.dataset.mail+'?subject='+encodeURIComponent(brand+' enquiry: '+t('topic'))+'&body='+encodeURIComponent(body);
  out.querySelector('.again').href=url;out.hidden=false;
  text=body;copy.textContent='Copy message';
  location.href=url;
 });
 copy.addEventListener('click',async()=>{
  try{await navigator.clipboard.writeText(text);copy.textContent='Copied ✓'}
  catch(_){copy.textContent='Copy is blocked on this browser'}
 });
})();
