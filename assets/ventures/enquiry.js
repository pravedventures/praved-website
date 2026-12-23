/* Turns the enquiry form into an email. Nothing is stored or sent by the site itself. */
(function(){
 const f=document.getElementById('enq'),err=f.querySelector('.err'),out=f.querySelector('.out');
 f.addEventListener('submit',e=>{
  e.preventDefault();
  const d=Object.fromEntries(new FormData(f)),t=k=>String(d[k]||'').trim();
  err.textContent=!t('name')?'Please add your name.':!t('reach')?'Please add a phone number or an email so we can reply.':'';
  if(err.textContent){f.elements[t('name')?'reach':'name'].focus();return}
  const extra=[...f.querySelectorAll('[data-extra]')].filter(x=>x.value.trim()).map(x=>x.name+': '+x.value.trim()+'\n').join('');
  const brand=f.dataset.brand,body='Hello '+brand+',\n\nI\'m interested in: '+t('topic')+'\n'+extra+(t('msg')?'\n'+t('msg')+'\n':'')+'\nName: '+t('name')+'\nReach me at: '+t('reach');
  const url='mailto:info@praved.co.in?subject='+encodeURIComponent(brand+' enquiry: '+t('topic'))+'&body='+encodeURIComponent(body);
  out.querySelector('.again').href=url;out.hidden=false;
  location.href=url;
 });
})();
