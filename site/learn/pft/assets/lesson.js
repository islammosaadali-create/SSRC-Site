/* SSRC lesson engine: bilingual player, quiz, matching, flashcards, progress.
   Each lesson page sets window.LESSON before loading this file. */
{
const LS=window.LESSON;
const $=id=>document.getElementById(id);
const LANGS=window.LANGS||['ar','en'];
const B=o=>LANGS.map(k=>`<span class="${k}">${o[k]??o.en}</span>`).join('');
const L2=window.L2||((a,e)=>({ar:a,en:e}));
/* fr/es/de copies of every static English span */
if(window.TR)document.querySelectorAll('span.en,p.en,ul.en,div.en').forEach(el=>{let at=el;for(const l of ['fr','es','de']){const c=el.cloneNode(false);c.className=c.className.replace(/\ben\b/,l);const t=TR[l][TRN(el.innerHTML)];c.innerHTML=t??el.innerHTML;if(t==null)c.dataset.untr='1';at.after(c);at=c}});
const N=(f)=>({ar:f('ar'),en:f('en'),fr:f('fr'),es:f('es'),de:f('de')});
const store={get(k,d){try{const v=localStorage.getItem('ssrc-'+LS.id+'-'+k);return v==null?d:JSON.parse(v)}catch(e){return d}},set(k,v){try{localStorage.setItem('ssrc-'+LS.id+'-'+k,JSON.stringify(v))}catch(e){}}};
let lang=(()=>{try{return localStorage.getItem('ssrc-lang')||'ar'}catch(e){return 'ar'}})();
const H=window.SSRC;H.B=B;H.store=store;H.lang=()=>lang;

/* ---------- player ---------- */
const S=LS.scenes,TOTAL=S.reduce((a,s)=>a+s.dur,0);
let cur=0,playing=false,t0=0,elapsed=0,raf=0,voice=(()=>{try{return localStorage.getItem('ssrc-voice')!=='0'}catch(e){return true}})(),watched=store.get('watched',false);
const stage=$('stage'),dots=$('dots');
function renderStage(){
  stage.className='stage'+(lang=='ar'?' arab':'');
  stage.innerHTML=S.map((s,i)=>`<div class="scene" data-i="${i}">${s.art(lang)}<div class="cap"><span></span></div></div>`).join('')+'<div class="cap" id="capm" aria-hidden="true" style="visibility:hidden;white-space:nowrap"><span></span></div>';
  dots.innerHTML=S.map((s,i)=>`<button aria-label="Scene ${i+1}" data-i="${i}"></button>`).join('');
  chunkCaps();show(cur);
}
/* captions: one line at a time, no diacritics, synced to narration */
const strip=t=>t.replace(/[\u064B-\u065F\u0670\u0640]/g,'');
let CH=[];
function chunkCaps(){
  const m=$('capm'),ms=m.querySelector('span'),W=m.clientWidth*0.96;
  const fits=t=>{ms.textContent=t;return ms.offsetWidth<=W};
  CH=S.map(s=>{const words=strip(s.cap[lang]).split(/\s+/).filter(Boolean),out=[];let line='';
    for(const w of words){const t=line?line+' '+w:w;if(line&&!fits(t)){out.push(line);line=w}else line=t;if(/[.؟?!]$/.test(w)||(/[،,:]$/.test(w)&&(ms.textContent=line,ms.offsetWidth>W*0.55))){out.push(line);line=''}}
    if(line)out.push(line);
    const tot=out.reduce((a,c)=>a+c.length,0);let acc=0;
    return out.map(c=>{const st=acc/tot;acc+=c.length;return{t:c,st}})});
  stage.querySelectorAll('.scene').forEach((sc,i)=>{sc._ci=-1});
  setCap(0);
}
function setCap(p){
  const sc=stage.querySelector(`.scene[data-i="${cur}"]`);if(!sc||!CH[cur])return;
  let k=0;CH[cur].forEach((c,j)=>{if(p>=c.st)k=j});
  if(sc._ci!==k){sc._ci=k;sc.querySelector('.cap span').textContent=CH[cur][k].t}
}
let rzT;window.addEventListener('resize',()=>{clearTimeout(rzT);rzT=setTimeout(()=>{chunkCaps();setCap(0)},200)});
function count(el){const n=+el.dataset.count,st=performance.now();const f=t=>{const p=Math.min(1,(t-st)/1600);el.textContent=Math.round(n*(1-(1-p)**3));if(p<1&&el.isConnected)requestAnimationFrame(f)};setTimeout(()=>requestAnimationFrame(f),1200)}
function show(i){
  cur=i;
  stage.querySelectorAll('.scene').forEach(s=>s.classList.remove('on'));
  const sc=stage.querySelector(`.scene[data-i="${i}"]`);
  void sc.offsetWidth;sc.classList.add('on');sc._ci=-1;setCap(0);
  sc.querySelectorAll('[data-count]').forEach(c=>{c.textContent='0';count(c)});
  dots.querySelectorAll('button').forEach((d,k)=>{d.classList.toggle('done',k<i);d.classList.toggle('cur',k==i);d.style.setProperty('--p','0%')});
  if(playing&&voice)speak();
}
const AUD=new Audio();let audOk=true,narrating=false;
AUD.addEventListener('ended',()=>narrating=false);
AUD.addEventListener('error',()=>{narrating=false;if(audOk){audOk=false;if(playing&&voice)tts(S[cur].cap[lang])}});
function speak(){
  narrating=false;try{speechSynthesis.cancel()}catch(e){}
  if(audOk){AUD.src=`audio/${LS.id}/en-${cur}.mp3`;narrating=true;AUD.play().catch(()=>{narrating=false;audOk=false;tts(S[cur].cap[lang])});return}
  tts(S[cur].cap[lang]);
}
function tts(text){
  try{const ss=window.speechSynthesis;if(!ss)return note();ss.cancel();
    const v=ss.getVoices().find(v=>v.lang.toLowerCase().startsWith(lang));
    if(!v&&ss.getVoices().length)note();
    const u=new SpeechSynthesisUtterance(text);u.lang=lang=='ar'?'ar-SA':'en-US';if(v)u.voice=v;
    narrating=true;u.onend=u.onerror=()=>narrating=false;ss.speak(u)}catch(e){note()}
}
function note(){$('vnote').hidden=false}
const fmt=s=>Math.floor(s/60)+':'+String(Math.floor(s%60)).padStart(2,'0');
function tick(t){
  if(!playing)return;
  const e=elapsed+(t-t0)/1000,d=S[cur].dur,hold=voice&&narrating&&e<d+10;
  setCap(narrating&&audOk&&AUD.duration?AUD.currentTime/AUD.duration:e/(d-1));
  dots.querySelector('.cur')?.style.setProperty('--p',Math.min(100,e/d*100)+'%');
  $('time').textContent=fmt(S.slice(0,cur).reduce((a,s)=>a+s.dur,0)+Math.min(e,d))+' / '+fmt(TOTAL);
  if(e>=d&&!hold){
    if(cur<S.length-1){elapsed=0;t0=t;show(cur+1)}
    else{pause();elapsed=S[cur].dur;watched=true;store.set('watched',true);prog()}
  }
  raf=requestAnimationFrame(tick);
}
function play(){if(cur==S.length-1&&elapsed>=S[cur].dur){cur=0;elapsed=0}playing=true;t0=performance.now();setBtn();show(cur);raf=requestAnimationFrame(tick)}
function pause(){if(playing)elapsed+=(performance.now()-t0)/1000;playing=false;cancelAnimationFrame(raf);AUD.pause();narrating=false;try{speechSynthesis.cancel()}catch(e){}setBtn()}
function setBtn(){$('play').innerHTML=playing?B(L2('❚❚ إيقاف','❚❚ Pause')):B(L2('▶ تشغيل','▶ Play'))}
$('play').addEventListener('click',()=>playing?pause():play());
dots.addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;elapsed=0;t0=performance.now();show(+b.dataset.i)});
$('voice').addEventListener('click',()=>{voice=!voice;try{localStorage.setItem('ssrc-voice',voice?'1':'0')}catch(e){}$('voice').setAttribute('aria-pressed',voice);if(!voice){AUD.pause();narrating=false;try{speechSynthesis.cancel()}catch(e){}}else if(playing)speak()});
$('voice').setAttribute('aria-pressed',voice);
try{speechSynthesis.getVoices()}catch(e){}

/* ---------- quiz ---------- */
const Q=LS.quiz,PASS=Math.ceil(Q.length*0.7);
let ans=store.get('quiz',{});
function renderQuiz(){
  $('quiz').innerHTML=Q.map((q,i)=>{const a=ans[i];return `<div class="q"><h3>${i+1}. ${B(q.q)}</h3>${q.o.map((o,j)=>`<button class="opt ${a!=null?(j==q.a?'right':(j==a?'wrong':'')):''}" data-q="${i}" data-o="${j}" ${a!=null?'disabled':''}>${B(o)}</button>`).join('')}${a!=null?`<p class="why"><b>${a==q.a?B(L2('إجابة صحيحة.','Correct.')):B(L2('ليست هذه.','Not quite.'))}</b> ${B(q.w)}</p>`:''}</div>`}).join('');
  const done=Object.keys(ans).length,sc=Q.filter((q,i)=>ans[i]==q.a).length;
  $('qscore').textContent=sc+'/'+Q.length;
  $('qmsg').innerHTML=done<Q.length?B(N(l=>({ar:`أجبت على ${done} من ${Q.length}`,en:`${done} of ${Q.length} answered`,fr:`${done} sur ${Q.length} répondues`,es:`${done} de ${Q.length} respondidas`,de:`${done} von ${Q.length} beantwortet`})[l])):sc>=PASS?B(L2('ممتاز، اجتزت الكويز.','Great, you passed the quiz.')):B(N(l=>({ar:`تحتاج ${PASS} إجابات صحيحة على الأقل. راجع الفيديو وحاول مرة أخرى.`,en:`You need at least ${PASS} correct. Rewatch the video and try again.`,fr:`Il faut au moins ${PASS} bonnes réponses. Revoyez la vidéo et réessayez.`,es:`Necesitas al menos ${PASS} respuestas correctas. Vuelve a ver el vídeo e inténtalo de nuevo.`,de:`Du brauchst mindestens ${PASS} richtige Antworten. Sieh dir das Video noch einmal an und versuche es erneut.`})[l]));
  prog();
}
$('quiz').addEventListener('click',e=>{const b=e.target.closest('.opt');if(!b||b.disabled)return;ans[b.dataset.q]=+b.dataset.o;store.set('quiz',ans);renderQuiz()});
$('qreset').addEventListener('click',()=>{ans={};store.set('quiz',ans);renderQuiz()});

/* ---------- matching ---------- */
const MT=LS.match.left,MR=LS.match.right,order=LS.match.order;
let msel=null,mdone=store.get('match',[]);
function renderMatch(){
  const isDone=k=>MT.every((m,i)=>m.c!=k||mdone.includes(i));
  $('mleft').innerHTML=MT.map((m,i)=>`<button class="mi ${mdone.includes(i)?'ok':''} ${msel===i?'sel':''}" data-t="${i}" ${mdone.includes(i)?'disabled':''}>${B(m.t)}</button>`).join('');
  $('mright').innerHTML=order.map(k=>`<button class="mi ${isDone(k)?'ok':''}" data-c="${k}" ${isDone(k)?'disabled':''}>${B(MR[k])}</button>`).join('');
  $('mmsg').innerHTML=mdone.length==MT.length?B(LS.match.doneMsg):B(N(l=>({ar:`${mdone.length} من ${MT.length}`,en:`${mdone.length} of ${MT.length} matched`,fr:`${mdone.length} sur ${MT.length} associés`,es:`${mdone.length} de ${MT.length} emparejados`,de:`${mdone.length} von ${MT.length} zugeordnet`})[l]));
  prog();
}
document.querySelector('.match').addEventListener('click',e=>{const b=e.target.closest('.mi');if(!b||b.disabled)return;
  if(b.dataset.t!=null){msel=+b.dataset.t;renderMatch();return}
  if(msel==null)return;
  if(MT[msel].c==+b.dataset.c){mdone.push(msel);store.set('match',mdone);msel=null;renderMatch()}
  else{b.classList.remove('no');void b.offsetWidth;b.classList.add('no')}
});
$('mprompt').innerHTML=B(LS.match.prompt);

/* ---------- flashcards ---------- */
const FC=LS.cards,flip=B(L2('اضغط للقلب','Tap to flip'));
$('cards').innerHTML=FC.map((c,i)=>`<button class="fc" data-i="${i}" aria-pressed="false"><b>${B(c.f)}</b><small>${flip}</small></button>`).join('');
$('cards').addEventListener('click',e=>{const b=e.target.closest('.fc');if(!b)return;const i=+b.dataset.i,f=b.classList.toggle('flip');b.setAttribute('aria-pressed',f);b.innerHTML=f?`<span>${B(FC[i].b)}</span>`:`<b>${B(FC[i].f)}</b><small>${flip}</small>`});

/* ---------- tabs ---------- */
const TABS=[['quiz',L2('كويز','Quiz')],['match',L2('توصيل','Matching')],['cards',L2('بطاقات','Flashcards')],['act',LS.activity.tab]];
$('tabs').innerHTML=TABS.map(([k,t],i)=>`<button role="tab" id="t-${k}" aria-selected="${i==0}" aria-controls="p-${k}">${B(t)}</button>`).join('');
$('tabs').addEventListener('click',e=>{const b=e.target.closest('button');if(!b)return;TABS.forEach(([k])=>{const on='t-'+k==b.id;$('t-'+k).setAttribute('aria-selected',on);$('p-'+k).hidden=!on})});

/* ---------- progress ---------- */
let actDone=store.get('act',false);
H.done=()=>{if(!actDone){actDone=true;store.set('act',true);prog()}};
function prog(){
  const sc=Q.filter((q,i)=>ans[i]==q.a).length;
  const items=[[watched,L2('شاهدت الفيديو','Video watched')],[sc>=PASS,L2('اجتزت الكويز','Quiz passed')],[mdone.length==MT.length,L2('أكملت التوصيل','Matching done')],[actDone,LS.activity.doneLabel]];
  const all=items.every(x=>x[0]);
  $('prog').innerHTML=items.map(([y,t])=>`<span class="${y?'y':''}">${y?'✓ ':''}${B(t)}</span>`).join('')+(all?`<span class="y">${B(L2('اكتمل الدرس','Lesson complete'))}</span>`:'');
  try{const m=JSON.parse(localStorage.getItem('ssrc-done')||'{}');m[LS.id]=all;localStorage.setItem('ssrc-done',JSON.stringify(m))}catch(e){}
}

/* ---------- language ---------- */
function setLang(l){
  lang=l;try{localStorage.setItem('ssrc-lang',l)}catch(e){}const r=document.documentElement;
  r.lang=l;r.dir=l=='ar'?'rtl':'ltr';r.dataset.lang=l;
  document.querySelectorAll('.lang button[data-l]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.l==l));
  const was=playing;pause();renderStage();LS.activity.onLang?.(H);if(was)play();
}
document.querySelectorAll('.lang button[data-l]').forEach(b=>b.addEventListener('click',()=>setLang(b.dataset.l)));
if(!LANGS.includes(lang))lang='en';
LS.activity.init(H);
setLang(lang);renderQuiz();renderMatch();prog();
window.addEventListener('claude:export',e=>e.detail?.setRows?.('#quiz',Q.map((q,i)=>({Question:q.q.en,Answer:q.o[q.a].en,'Your answer':ans[i]!=null?q.o[ans[i]].en:''}))));
}
