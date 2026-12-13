/* Brevo managed services funnels: shared behaviour.
   Review draft. Nothing is stored or sent anywhere.
   PRODUCTION WIRING points are marked below. */
(function(){
  var d=document, root=d.documentElement;
  root.classList.add('js');

  /* ---- config: each page sets window.MS before this script ---- */
  var C=Object.assign({
    offer:'audit',
    floor:2,                 /* index into BANDS: first band that qualifies for a call */
    calendlyUrl:'',          /* PRODUCTION WIRING: paste the team round-robin Calendly link to replace the mock slots */
    s1:{stp:'Step 1 of 3',h:'Where do we send your audit?',d:'A strategist reviews your store by hand. You get the report by email within 2 working days.',cta:'Continue'},
    s2:{stp:'Step 2 of 3',h:'Two quick questions',d:'So the right strategist picks up your store.',cta:'Get my free audit'},
    okQ:{h:'You qualify for a walkthrough',d:'Pick a 20-minute slot. A strategist walks you through your audit live and answers anything. No pitch unless you ask.'},
    okU:{h:'Here is what happens next',d:'Hands-on audits are for stores doing $30k a month or more. So you do not leave empty-handed, we are sending you our flow playbook: the same five flows we check, written out for you to build.',note:'When you pass $30k a month, come back and we will run the full audit.'},
    booked:{h:'You are booked',d:'A calendar invite is on its way.'}
  }, window.MS||{});
  var BANDS=['Under $10k','$10k to $30k','$30k to $100k','$100k to $500k','$500k+'];
  var TOOLS=['Klaviyo','Brevo','Omnisend','Mailchimp','Shopify Email','Other or none'];
  var PLATS=['Shopify','WooCommerce','BigCommerce','Other'];

  /* ---- tracking stub ---- */
  function track(ev,p){
    /* PRODUCTION WIRING: fbq('track',ev,p) plus the same event through Conversions API with a shared event_id.
       Events fired: ViewContent, Lead, QualifiedLead (custom), Schedule. */
    (window.dataLayer=window.dataLayer||[]).push(Object.assign({event:ev},p||{}));
  }
  window.msTrack=track;

  /* ---- reveal on scroll, meters, rings, counters ---- */
  function count(el){
    var to=parseFloat(el.getAttribute('data-count')), dec=+(el.getAttribute('data-dec')||0), pre=el.getAttribute('data-pre')||'', suf=el.getAttribute('data-suf')||'';
    var t0=null, dur=1300;
    if(matchMedia('(prefers-reduced-motion:reduce)').matches){ el.textContent=pre+to.toLocaleString('en-US',{minimumFractionDigits:dec,maximumFractionDigits:dec})+suf; return; }
    function f(t){ if(!t0) t0=t; var p=Math.min((t-t0)/dur,1), e=1-Math.pow(1-p,3);
      el.textContent=pre+(to*e).toLocaleString('en-US',{minimumFractionDigits:dec,maximumFractionDigits:dec})+suf;
      if(p<1) requestAnimationFrame(f); }
    requestAnimationFrame(f);
  }
  function play(el){
    el.classList.add('in');
    el.querySelectorAll('[data-count]').forEach(function(c){ if(!c._d){ c._d=1; count(c); } });
    if(el.hasAttribute('data-count') && !el._d){ el._d=1; count(el); }
  }
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){ es.forEach(function(e){ if(e.isIntersecting){ play(e.target); io.unobserve(e.target); } }); },{threshold:.18,rootMargin:'0px 0px -6% 0px'});
    d.querySelectorAll('.rv,[data-play]').forEach(function(el){ io.observe(el); });
  } else { d.querySelectorAll('.rv,[data-play]').forEach(play); }
  window.msPlay=play;

  /* ---- keep ad parameters on outbound CTAs ---- */
  var keep=/^(utm_|gclid$|fbclid$|gad_|msclkid$)/, q=new URLSearchParams(location.search), pass=[];
  q.forEach(function(v,k){ if(keep.test(k)) pass.push([k,v]); });

  /* ---- sticky mobile CTA ---- */
  var st=d.getElementById('sticky'), hc=d.querySelector('.hero .cap, .hero [data-anchor]');
  if(st && hc && 'IntersectionObserver' in window){
    new IntersectionObserver(function(es){ es.forEach(function(e){ st.classList.toggle('on', !e.isIntersecting && e.boundingClientRect.top<0); }); }).observe(hc);
  }

  /* ---- lead modal ---- */
  var ov=d.getElementById('ov'); if(!ov) return;
  var body=ov.querySelector('.in'), prog=ov.querySelector('.prog i'), S={url:'',email:'',name:'',band:-1,tool:'',plat:'',extra:{}}, lastFocus=null;
  function esc(s){ return String(s).replace(/[&<>"]/g,function(c){ return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }
  function cleanUrl(v){ v=(v||'').trim().toLowerCase().replace(/^https?:\/\//,'').replace(/\/.*$/,''); return /^[a-z0-9-]+(\.[a-z0-9-]+)+$/.test(v)?v:''; }
  function okEmail(v){ return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v||''); }
  function setProg(p){ prog.style.width=p+'%'; }
  function opts(list,key,cls){ return '<div class="opts '+(cls||'')+'" data-key="'+key+'">'+list.map(function(t,i){ return '<button type="button" data-i="'+i+'" aria-pressed="'+(S[key]===(key==='band'?i:t))+'">'+t+'</button>'; }).join('')+'</div>'; }

  function step1(){
    setProg(33);
    body.innerHTML='<p class="stp">'+C.s1.stp+'</p><h3>'+C.s1.h+'</h3><p class="d">'+C.s1.d+'</p>'+
      '<form novalidate><label for="f-url">Store URL</label><input id="f-url" type="text" inputmode="url" autocomplete="url" placeholder="yourstore.com" value="'+esc(S.url)+'">'+
      '<label for="f-em">Work email</label><input id="f-em" type="email" autocomplete="email" placeholder="you@yourstore.com" value="'+esc(S.email)+'">'+
      '<p class="msg" role="alert"></p><button class="btn block" type="submit">'+C.s1.cta+'</button>'+
      '<p class="fine">No credit card. No login to your store needed. We never share your details.</p></form>';
    var f=body.querySelector('form'), msg=body.querySelector('.msg');
    f.addEventListener('submit',function(e){ e.preventDefault();
      var u=cleanUrl(f.querySelector('#f-url').value), em=f.querySelector('#f-em').value.trim();
      if(!u){ msg.textContent='Enter your store address, like yourstore.com'; f.querySelector('#f-url').focus(); return; }
      if(!okEmail(em)){ msg.textContent='Enter an email we can send the report to'; f.querySelector('#f-em').focus(); return; }
      S.url=u; S.email=em; track('Lead',{offer:C.offer}); step2();
    });
    setTimeout(function(){ (S.url?f.querySelector('#f-em'):f.querySelector('#f-url')).focus(); },60);
  }
  function step2(){
    setProg(66);
    body.innerHTML='<p class="stp">'+C.s2.stp+'</p><h3>'+C.s2.h+'</h3><p class="d">'+C.s2.d+'</p>'+
      (C.askUrl&&!S.url?'<label for="f-url2">Store URL</label><input id="f-url2" type="text" inputmode="url" placeholder="yourstore.com">':'')+
      '<label>Monthly online sales</label>'+opts(BANDS,'band')+
      '<label>Email tool you use today</label>'+opts(TOOLS,'tool')+
      '<p class="msg" role="alert"></p><button class="btn block" type="button" data-go>'+C.s2.cta+'</button>';
    body.querySelectorAll('.opts').forEach(function(g){ g.addEventListener('click',function(e){ var b=e.target.closest('button'); if(!b) return;
      var k=g.getAttribute('data-key'); S[k]=k==='band'?+b.getAttribute('data-i'):b.textContent;
      g.querySelectorAll('button').forEach(function(x){ x.setAttribute('aria-pressed',x===b); }); }); });
    body.querySelector('[data-go]').addEventListener('click',function(){
      var u2=body.querySelector('#f-url2'); if(u2){ S.url=cleanUrl(u2.value); if(!S.url){ body.querySelector('.msg').textContent='Enter your store address, like yourstore.com'; u2.focus(); return; } }
      if(S.band<0||!S.tool){ body.querySelector('.msg').textContent='Pick one of each so we can route you'; return; }
      /* PRODUCTION WIRING: POST {url,email,band,tool,offer,utm...} to the Brevo form endpoint here. Never put an API key in this page. */
      if(S.band>=C.floor){ track('QualifiedLead',{offer:C.offer,band:BANDS[S.band]}); cal(); } else { doneU(); }
    });
  }
  function nextDays(n){ var out=[], dt=new Date(); while(out.length<n){ dt.setDate(dt.getDate()+1); var w=dt.getDay(); if(w!==0&&w!==6) out.push(new Date(dt)); } return out; }
  function cal(){
    setProg(88);
    if(C.calendlyUrl){
      body.innerHTML='<p class="stp">Last step</p><h3>'+C.okQ.h+'</h3><p class="d">'+C.okQ.d+'</p><iframe title="Pick a time" src="'+esc(C.calendlyUrl)+'?hide_gdpr_banner=1&email='+encodeURIComponent(S.email)+'" style="width:100%;height:560px;border:0;border-radius:16px"></iframe>';
      return;
    }
    var days=nextDays(5), di=0, slot='';
    var times=['9:30 AM','11:00 AM','1:30 PM','3:00 PM','4:30 PM','6:00 PM'];
    body.innerHTML='<p class="stp">Last step</p><h3>'+C.okQ.h+'</h3><p class="d">'+C.okQ.d+'</p>'+
      '<div class="days">'+days.map(function(x,i){ return '<button type="button" data-i="'+i+'" aria-pressed="'+(i===0)+'">'+x.toLocaleDateString('en-US',{weekday:'short'})+'<small>'+x.toLocaleDateString('en-US',{month:'short',day:'numeric'})+'</small></button>'; }).join('')+'</div>'+
      '<div class="slots">'+times.map(function(t){ return '<button type="button" aria-pressed="false">'+t+'</button>'; }).join('')+'</div>'+
      '<p class="msg" role="alert"></p><button class="btn block" type="button" data-book>Confirm my slot</button>'+
      '<p class="fine"><a href="#" data-skip>Skip the call, just email me the '+(C.offer==='playbook'?'playbook':'report')+'</a></p>';
    body.querySelector('.days').addEventListener('click',function(e){ var b=e.target.closest('button'); if(!b) return; di=+b.getAttribute('data-i'); this.querySelectorAll('button').forEach(function(x){ x.setAttribute('aria-pressed',x===b); }); });
    body.querySelector('.slots').addEventListener('click',function(e){ var b=e.target.closest('button'); if(!b) return; slot=b.textContent; this.querySelectorAll('button').forEach(function(x){ x.setAttribute('aria-pressed',x===b); }); });
    body.querySelector('[data-skip]').addEventListener('click',function(e){ e.preventDefault(); doneU(true); });
    body.querySelector('[data-book]').addEventListener('click',function(){
      if(!slot){ body.querySelector('.msg').textContent='Pick a time that works'; return; }
      track('Schedule',{offer:C.offer});
      setProg(100);
      body.innerHTML='<div class="done"><div class="big"><svg width="32" height="32" viewBox="0 0 24 24" fill="none"><path d="M5 12.5l4.5 4.5L19 7.5" stroke="#004227" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg></div>'+
        '<h3>'+C.booked.h+'</h3><p class="d">'+days[di].toLocaleDateString('en-US',{weekday:'long',month:'long',day:'numeric'})+' at '+slot+'. '+C.booked.d+'</p>'+
        '<ul class="nextl"><li><b>1</b><span>We review <strong>'+esc(S.url)+'</strong> by hand before the call.</span></li><li><b>2</b><span>'+(C.offer==='playbook'?'The playbook is already on its way to your inbox.':'You get the written report by email, whether you show up or not.')+'</span></li><li><b>3</b><span>On the call we walk through the top three fixes. You keep everything.</span></li></ul>'+
        '<button class="btn block outline" type="button" data-close>Back to the page</button></div>';
      body.querySelector('[data-close]').addEventListener('click',close);
    });
  }
  function doneU(q){
    setProg(100);
    body.innerHTML='<div class="done"><div class="big"><svg width="32" height="32" viewBox="0 0 24 24" fill="none"><path d="M5 12.5l4.5 4.5L19 7.5" stroke="#004227" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg></div>'+
      '<h3>'+(q?(C.skip&&C.skip.h||'It is on its way'):C.okU.h)+'</h3><p class="d">'+(q?(C.skip&&C.skip.d||'Watch your inbox. It arrives within 2 working days. You can book a walkthrough any time from that email.'):C.okU.d)+'</p>'+
      (q?'':'<ul class="nextl"><li><b>1</b><span>We will send it to <strong>'+esc(S.email)+'</strong>.</span></li><li><b>2</b><span>'+(C.okU.note||'Our done-for-you team works with stores from $30k a month. Until then, the free Brevo plan and our playbook cover the same flows.')+'</span></li></ul>')+
      '<button class="btn block outline" type="button" data-close>Back to the page</button></div>';
    body.querySelector('[data-close]').addEventListener('click',close);
  }
  function open(pref,extra,email){
    lastFocus=d.activeElement; if(pref) S.url=cleanUrl(pref)||S.url; if(extra) S.extra=extra;
    ov.classList.add('on'); d.body.style.overflow='hidden';
    if(email && okEmail(email)){ S.email=email; track('Lead',{offer:C.offer}); step2(); } else { step1(); }
  }
  function close(){ ov.classList.remove('on'); d.body.style.overflow=''; if(lastFocus&&lastFocus.focus) lastFocus.focus(); }
  window.msOpen=open;
  ov.addEventListener('click',function(e){ if(e.target===ov||e.target.closest('.x')) close(); });
  d.addEventListener('keydown',function(e){ if(e.key==='Escape'&&ov.classList.contains('on')) close(); });
  d.querySelectorAll('form.cap:not([data-own])').forEach(function(f){ f.addEventListener('submit',function(e){ e.preventDefault();
    var i=f.querySelector('input'), v=i?i.value:'';
    if(i && v && !cleanUrl(v)){ f.classList.add('err'); i.focus(); setTimeout(function(){ f.classList.remove('err'); },1600); return; }
    open(v);
  }); });
  d.querySelectorAll('[data-open]').forEach(function(b){ b.addEventListener('click',function(e){ e.preventDefault(); open(); }); });
  track('ViewContent',{offer:C.offer});
})();

/* Ad message match. An ad link carries ?ad=a1 (or utm_content=a1). The hero headline and button
   then repeat the ad's own words, so the visitor lands on the sentence they just clicked. */
(function(){
  var M={
    a1:['audit','7 in 10 carts leave without paying. See what <em>yours</em> cost you.','Find my lost sales'],
    a2:['audit','Your store audit, in your inbox in <em>2 working days</em>. Free.','Send me mine'],
    a3:['audit','That store scored 24 out of 100. What would <em>yours</em> score?','Audit my store'],
    a4:['audit','5% of the emails bring 41% of the money. Are <em>yours</em> switched on?','Check my flows'],
    a5:['audit','You pay <em>$0</em>. You keep the 3 fixes either way.','Claim my audit'],
    s1:['scorecard','10 questions. 2 minutes. <em>1 score</em> out of 100.'],
    s2:['scorecard','Question 1 of 10. Answer it to start your <em>score</em>.'],
    s3:['scorecard','What <em>grade</em> do your store emails get?'],
    s4:['scorecard','Stop guessing. Score your emails in <em>2 minutes</em>.'],
    s5:['scorecard','Your score first. Your email <em>after</em>.'],
    p1:['playbook','5 flows. 16 emails. <em>Copy them</em>.','Send me the playbook'],
    p2:['playbook','The emails your store should send <em>on its own</em>. All 16, written out.','Copy the list'],
    p3:['playbook','The 3 cart emails, drawn out. Plus <em>4 more flows</em>.','Get the blueprint'],
    p4:['playbook','$6.77 or $13.70 per cart email? See what <em>top stores</em> send.','Close the gap'],
    p5:['playbook','The whole plan, free. <em>Read it</em>. You owe us nothing.','Take the playbook']
  };
  var q=new URLSearchParams(location.search), id=(q.get('ad')||q.get('utm_content')||'').toLowerCase(), m=M[id];
  if(!m || location.pathname.indexOf('/'+m[0]+'/')<0) return;
  var h=document.querySelector('h1'); if(h) h.innerHTML=m[1];
  if(m[2]) document.querySelectorAll('form.cap button[type=submit], form.optin button[type=submit]').forEach(function(b){
    if(b.firstChild && b.firstChild.nodeType===3) b.firstChild.nodeValue=m[2]+' ';
  });
  if(window.msTrack) window.msTrack('AdMatch',{ad:id});
})();
