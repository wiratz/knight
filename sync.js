// Sends finished practice to the family's own Google Sheet. Does nothing until a link code is added on this device.
window.makeSync = h => {
 const CK='white-knight-link', CAT={chess:'Chess',maths:'Maths',english:'English',school:'School review'};
 const OK=/^https:\/\/script\.google\.com\/macros\/s\/[\w-]{20,}\/exec$/;
 let busy=false, again=false, state='';
 const cfg=()=>{try{const c=JSON.parse(localStorage.getItem(CK));return c&&OK.test(c.u)&&c.k?c:null}catch{return null}};
 const uid=()=>Date.now().toString(36)+Math.random().toString(36).slice(2,8);
 const en=t=>(h.names.find(n=>n[0]===t)||[])[1]||t;
 function link(text){try{const t=String(text).trim().replace(/^.*#link=/,''),c=JSON.parse(atob(t));if(!OK.test(c.u)||!c.k)return false;localStorage.setItem(CK,JSON.stringify({u:c.u,k:c.k}));h.changed();send();return true}catch{return false}}
 const kind=r=>{const t=en(r.topic);return t==='Mock exam'?'Mock '+CAT[r.cat]:t==='Interview'?'Interview':t==='Game against computer'?'Chess game':CAT[r.cat]||r.cat};
 function pack(){const S=h.state(),rounds=[],misses=[],essays=[];
  for(const r of S.rounds){if(r.s)continue;if(!r.id)r.id=uid();if(rounds.length<100)rounds.push({id:r.id,d:r.d,t:r.t||0,cat:kind(r),topic:en(r.topic),ok:r.ok,n:r.n,det:r.det||''})}
  for(const k in S.miss){const m=S.miss[k];if(m.s)continue;if(!m.sid)m.sid=uid();if(misses.length<60)misses.push({id:m.sid,d:h.day(),cat:CAT[m.it.cat]||m.it.cat||'',topic:en(m.it.topic||''),q:String(m.it.q||'').slice(0,600),a:String(m.it.opts?m.it.opts[0]:m.it.ans??'').slice(0,300)})}
  for(const e of S.essays||[]){if(!e.s&&essays.length<5)essays.push({id:e.id,d:e.d,paper:e.p,words:e.w,text:e.x})}
  return{rounds,misses,essays}}
 async function send(){const c=cfg();if(!c)return;if(busy){again=true;return}const p=pack();if(!p.rounds.length&&!p.misses.length&&!p.essays.length){state='ok';h.changed();return}
  busy=true;again=false;h.keep();let good=false;
  try{const r=await fetch(c.u,{method:'POST',credentials:'omit',headers:{'Content-Type':'text/plain;charset=utf-8'},body:JSON.stringify({k:c.k,...p})}),j=await r.json();
   if(j.ok){const S=h.state(),done=new Set(j.ids);S.rounds.forEach(x=>{if(done.has(x.id))x.s=1});Object.values(S.miss).forEach(x=>{if(done.has(x.sid))x.s=1});S.essays=(S.essays||[]).filter(x=>!done.has(x.id));h.keep();good=done.size>0;state='ok'}else state='bad'}
  catch{state='wait'}
  busy=false;h.changed();if(good||again)setTimeout(send,500)}
 const waiting=()=>{const S=h.state();return S.rounds.filter(r=>!r.s).length};
 if(location.hash.startsWith('#link=')){const ok=link(location.hash);history.replaceState(null,'',location.pathname+location.search+(ok?'#report':''))}
 addEventListener('online',send);document.addEventListener('visibilitychange',()=>{if(!document.hidden)send()});
 return{send,link,on:()=>!!cfg(),off:()=>{localStorage.removeItem(CK);state='';h.changed()},status:()=>({state,waiting:waiting()})}};
