from shared import *
import json

TITLE = 'Email revenue leak scorecard for online stores | Brevo'
DESC = 'Ten quick questions. Get your store email score out of 100, a grade for five areas and an estimate of what the gap costs each month. Free and instant.'

FAQS = [
    ('Do I need to give my email to see my score?', 'No. Your score, your five area grades and the estimate show on the page as soon as you answer the last question. We only ask for an email if you want the full fix plan and a strategist to check your answers against your live store.'),
    ('How is the score worked out?', 'Ten questions, ten points each, grouped into five areas: capture, welcome, recovery, repeat purchase, and campaigns and deliverability. Each question maps to a practice that the Klaviyo and Omnisend benchmark reports tie to revenue.'),
    ('How do you estimate the money?', 'We take your monthly sales, assume a store that ticks every box earns 25% of sales from email, and scale that by the points you are missing. The 25% sits inside the 20% to 40% range an agency founder quotes on the Klaviyo blog. It is an opinion, not a study, so treat the figure as a rough size of the gap and not a forecast.'),
    ('What do I get if I ask for the fix plan?', 'Your top three fixes written out step by step, plus a Brevo strategist who visits your store, signs up and leaves a cart to check what really happens. Free. It arrives within 2 working days.'),
    ('Will someone call me?', 'Only if you book a slot. Stores doing $30k a month or more are offered a 20-minute walkthrough. Everyone else gets the plan by email.'),
    ('I do not use Brevo. Does that matter?', 'No. The scorecard works for any email tool: Klaviyo, Mailchimp, Omnisend, Shopify Email or none.'),
]

# question bank: area, question, hint, options [(label, points)], fix title, fix body, priority (lower = fix first)
Q = [
    ('Capture', 'Does a signup popup show to new visitors?', 'Average popups turn 2.1% of visitors into subscribers. Good ones pass 5%.',
     [('Yes, with an offer', 10), ('Yes, but no offer', 5), ('No', 0), ('Not sure', 0)],
     'Launch a popup with one clear offer', 'Show it after 8 seconds or on exit. One field. One offer. Aim for 5% of visitors.', 4),
    ('Capture', 'Do you collect phone numbers for SMS or WhatsApp?', 'A second channel reaches the shoppers who never open email.',
     [('Yes', 10), ('No', 0), ('Not sure', 0)],
     'Add a phone field with clear consent', 'Put it on step two of the popup and at checkout. Use it for cart recovery first.', 10),
    ('Welcome', 'What does a new subscriber get from you?', 'A welcome email earns $5.75 per recipient on average. Top stores make $13.27.',
     [('A series of 3 or more emails', 10), ('One welcome email', 5), ('Nothing automatic', 0), ('Not sure', 0)],
     'Build a 4-email welcome flow', 'Offer, story, best sellers, last call. Spread over 7 days. Stop it the moment they buy.', 3),
    ('Recovery', 'A shopper leaves a full cart. What do you send?', 'Cart emails earn the most of any flow: $6.77 each on average.',
     [('3 or more messages', 10), ('1 or 2 emails', 6), ('Just the platform default', 3), ('Nothing', 0)],
     'Build a 3-touch cart recovery flow', 'First message inside the hour, second at 24 hours, last call on day 3. Add SMS or WhatsApp on touch two.', 2),
    ('Recovery', 'Someone views a product and leaves. Any follow-up?', 'Browse emails earn $2.08 each, from people who never reached the cart.',
     [('Yes, automatically', 10), ('No', 0), ('Not sure', 0)],
     'Switch on a browse abandonment flow', 'Two emails. The product they viewed, then the best sellers around it.', 6),
    ('Repeat', 'After a first order, do buyers get more than the receipt?', 'The second order is where a store starts making real profit.',
     [('Yes, a post-purchase series', 10), ('One thank-you or review ask', 5), ('No', 0), ('Not sure', 0)],
     'Add a post-purchase flow', 'How to use it, a review ask, then the next product. Four emails over 30 days.', 5),
    ('Repeat', 'Do you email customers who have gone quiet for 60 to 90 days?', 'Win-back emails are small earners each, but they go to people who already trust you.',
     [('Yes, automatically', 10), ('Sometimes, by hand', 4), ('No', 0)],
     'Set a win-back flow at day 60', 'Three emails: we miss you, what is new, last offer. Then stop mailing the ones who stay silent.', 7),
    ('Campaigns', 'How often do you send a campaign to your list?', 'Flows earn more per email. Campaigns still keep the list warm between them.',
     [('Weekly or more', 10), ('2 or 3 times a month', 6), ('Monthly or less', 2), ('Never', 0)],
     'Commit to one campaign a week', 'Plan 12 weeks at once: launches, best sellers, stories, offers. One send a week beats four in a panic.', 9),
    ('Campaigns', 'Do buyers and non-buyers get different emails?', 'Sending everyone the same email is the fastest way to the spam folder.',
     [('Yes', 10), ('No, everyone gets the same', 0), ('Not sure', 0)],
     'Split your list into buyers and non-buyers', 'Two segments is enough to start. Offers to non-buyers, new products and care to buyers.', 8),
    ('Campaigns', 'Is your sending domain set up with SPF, DKIM and DMARC?', 'Gmail and Yahoo require all three from bulk senders.',
     [('Yes, all three', 10), ('Some of them', 5), ('No or not sure', 0)],
     'Authenticate your sending domain', 'Publish SPF and DKIM for your email tool, then DMARC. Half a day. Everything else depends on it.', 1),
]
QDATA = [{'a': a, 'q': q, 'h': h, 'o': o, 'ft': ft, 'fb': fb, 'p': p} for a, q, h, o, ft, fb, p in Q]

HERO = f'''<section class="hero" id="top"><div class="container grid">
<div>
<p class="pill"><b>3 minutes</b>10 questions. No email needed to see your score.</p>
<h1>Score your store's email out of 100. See what the gap <em>costs</em>.</h1>
<p class="sub">Answer 10 questions about what your store sends today. Get <b>your score</b>, a grade for <b>5 areas</b>, and a <b>dollar estimate</b> of what is slipping through each month. Free. Instant.</p>
{capnote(['Works with any email tool', 'No login, no card', 'Built on benchmarks from 110,000+ stores'])}
{RATED}
</div>
<div data-anchor>
<div class="quiz" id="quiz" aria-live="polite">
<div class="qp"><i id="qp"></i></div>
<div id="qbody"><p class="qn"><span>Question 1 of 10</span><span>Capture</span></p><h3>Does a signup popup show to new visitors?</h3><p class="hint">Average popups turn 2.1% of visitors into subscribers. Good ones pass 5%.</p><div class="ans"><button type="button"><kbd>1</kbd>Yes, with an offer</button><button type="button"><kbd>2</kbd>Yes, but no offer</button><button type="button"><kbd>3</kbd>No</button><button type="button"><kbd>4</kbd>Not sure</button></div></div>
</div>
</div>
</div></section>
'''

RESULT = f'''<section class="sec result" id="result"><div class="container">
<div class="head"><p class="eyebrow">Your result</p><h2 class="h2" id="r-h">Your store scores <em id="r-s">0</em> out of 100.</h2><p class="lead" id="r-l"></p></div>
<div class="resgrid">
<div class="card"><div class="grade"><div class="ring"><svg viewBox="0 0 132 132"><circle class="bg" cx="66" cy="66" r="52"/><circle class="fg" id="r-ring" cx="66" cy="66" r="52"/></svg><div class="v"><div><b class="num" id="r-n">0</b><br><span>out of 100</span></div></div></div><div><h3 id="r-g">Grade</h3><p id="r-gt" style="color:#3a3a3a;font-size:15px;line-height:23px"></p></div></div>
<div class="areas" id="r-areas" style="margin-top:22px"></div>
<div class="leak"><small>Estimated gap, each month</small><b class="num" id="r-leak">$0</b><p id="r-leakp"></p></div></div>
<div class="card"><p class="eyebrow">Your top 3 fixes, in order</p><div class="fixes" id="r-fixes"></div>
<div class="gate"><div><b>Get the full fix plan, checked by a human.</b><span>Step-by-step for all three, plus a strategist who tests your live store. Free. 2 working days.</span></div><button class="btn" type="button" id="r-cta">Send me the plan {ARROW}</button></div>
<p class="cite">The estimate is a rough size of the gap, not a forecast. <a href="#faq">How we work it out</a>. <button type="button" class="back" id="r-again" style="margin:0">Retake the scorecard</button></p></div>
</div>
</div></section>
'''

AREAS5 = f'''<section class="sec" id="areas"><div class="container">
<div class="head rv"><p class="eyebrow">What the score checks</p><h2 class="h2">Five places stores lose email money. <em>You get a grade for each.</em></h2><p class="lead">Every question maps to a practice that the big benchmark reports tie to revenue. Nothing is there for show.</p></div>
<div class="bento">
<div class="cell s2 rv"><p class="k">01 · Capture</p><h3>Are visitors becoming subscribers?</h3><p>You paid for the visit. A popup with an offer keeps 2 to 5 of every 100 in your reach for free.</p><div class="viz"><div class="vs" style="margin:0"><div style="background:var(--mint-50)"><b style="color:var(--forest)">2.1%</b><span style="color:#3a3a3a">average popup</span></div><div style="background:var(--mint-50)"><b style="color:var(--forest)">5%+</b><span style="color:#3a3a3a">excellent popup</span></div></div></div></div>
<div class="cell s4 rv" style="--d:.08s"><p class="k">02 and 03 · Welcome and recovery</p><h3>The three flows that carry the money</h3><p>Cart, welcome and browse emails earn more per send than anything else you can build.</p><div class="viz">{rpr_chart()}</div></div>
<div class="cell s3 cream rv"><p class="k">04 · Repeat purchase</p><h3>Does the first order lead to a second?</h3><p>Post-purchase and win-back flows talk to people who already bought. Cheapest sale you will ever make.</p><div class="viz"><div class="flow"><div class="n"><small>Day 2</small>How to use it</div><div class="n"><small>Day 10</small>Review ask</div><div class="n"><small>Day 21</small>Next product</div><div class="n"><small>Day 60</small>Win-back</div></div></div></div>
<div class="cell s3 dark rv" style="--d:.08s"><p class="k">05 · Campaigns and deliverability</p><h3>Do your emails even arrive?</h3><p>SPF, DKIM and DMARC decide if Gmail trusts you. Segments and a steady rhythm decide if people keep opening.</p><div class="vs"><div><b>16x</b><span>revenue per send, automations against campaigns</span></div><div><b>76%</b><span>of automation orders come from cart and welcome</span></div></div><p class="cite">Source: <a href="https://www.omnisend.com/2026-ecommerce-marketing-report/" target="_blank" rel="noopener">Omnisend 2026 report</a>, 150,000 brands. Vendor data.</p></div>
</div>
<div class="after rv"><a class="btn" href="#top">Take the scorecard {ARROW}</a><small>10 questions. About 3 minutes.</small></div>
</div></section>
'''

SAMPLE = f'''<section class="sec mint25 round" id="sample"><div class="container">
<div class="head rv"><p class="eyebrow">A real example</p><h2 class="h2">We scored a real store from the outside. <em>It got 24.</em></h2><p class="lead">VitalVogue sells shapewear on Shopify. This is what the human check adds to your scorecard: evidence from your live store, not just your answers.</p></div>
<div class="two rv" style="align-items:start;max-width:1080px;margin:0 auto">
{vv_report_card()}
<div class="finds">
<div class="find" style="background:#fff;border-color:transparent"><span class="sev hi">High</span><h4>No signup popup</h4><p>A popup app is installed with zero popups configured. Paid visitors leave with nothing captured.</p></div>
<div class="find" style="background:#fff;border-color:transparent"><span class="sev hi">High</span><h4>No email platform detected</h4><p>We checked for nine. Found none. So no welcome, browse or win-back flow can exist.</p></div>
<div class="find" style="background:#fff;border-color:transparent"><span class="sev hi">High</span><h4>0 of 3 authentication records</h4><p>No SPF, no DKIM, no DMARC in public DNS. Anything sent from the domain would struggle to reach an inbox.</p></div>
<div class="find" style="background:#fff;border-color:transparent"><span class="sev ok">Done well</span><h4>Cart drawer with a timed upsell</h4><p>Good average-order play. Free shipping on every order too.</p></div>
<a class="btn outline" href="../audit/#sample">Open the full sample audit {ARROW}</a>
</div>
</div>
</div></section>
'''

FINAL = f'''<section class="final"><div class="container">
<h2>Three minutes from now you will know your <em>number</em>.</h2>
<p>Ten questions. A score, five grades and the size of the gap. No email needed to see it.</p>
<a class="btn mint" href="#top">Take the scorecard {ARROW}</a>
<p style="margin-top:28px;font-size:15px;line-height:24px"><b style="color:var(--mint)">P.S.</b> If you score 80 or more, we will tell you to change nothing. That is worth knowing too.</p>
</div></section>
'''

JS = '<script>var QD=' + json.dumps(QDATA) + ''';
(function(){
  var d=document, i=0, ans=[], rev=50000, body=d.getElementById('qbody'), bar=d.getElementById('qp'), quiz=d.getElementById('quiz'), res=d.getElementById('result');
  function money(n){ return '$'+Math.round(n).toLocaleString('en-US'); }
  function draw(){
    bar.style.width=(i/(QD.length+1)*100)+'%';
    if(i<QD.length){ var q=QD[i];
      body.innerHTML='<p class="qn"><span>Question '+(i+1)+' of '+QD.length+'</span><span>'+q.a+'</span></p><h3>'+q.q+'</h3><p class="hint">'+q.h+'</p><div class="ans">'+q.o.map(function(o,k){ return '<button type="button" data-k="'+k+'"><kbd>'+(k+1)+'</kbd>'+o[0]+'</button>'; }).join('')+'</div>'+(i>0?'<button type="button" class="back">Back</button>':'');
    } else {
      body.innerHTML='<p class="qn"><span>Last one</span><span>Your store</span></p><h3>Roughly, what are your monthly online sales?</h3><p class="hint">Used only to size the gap in your money. It never leaves this page.</p><div class="revbox"><div class="rev num" id="q-rev">'+money(rev)+'</div><input type="range" id="q-r" min="0" max="100" value="35" aria-label="Monthly online sales"><button type="button" class="btn block" id="q-go">Show my score</button></div><button type="button" class="back">Back</button>';
      var r=d.getElementById('q-r'); r.addEventListener('input',function(){ var v=10000*Math.pow(100,r.value/100); rev=v<100000?Math.round(v/1000)*1000:Math.round(v/10000)*10000; d.getElementById('q-rev').textContent=money(rev); });
      d.getElementById('q-go').addEventListener('click',show);
    }
  }
  function pick(k){ if(i>=QD.length) return; var q=QD[i]; if(!q.o[k]) return; ans[i]=q.o[k][1]; if(i===0&&window.msTrack) msTrack('QuizStart',{}); i++; draw(); }
  quiz.addEventListener('click',function(e){ var b=e.target.closest('.ans button'); if(b){ pick(+b.getAttribute('data-k')||[].indexOf.call(b.parentNode.children,b)); return; } if(e.target.closest('.back')&&i>0){ i--; draw(); } });
  d.addEventListener('keydown',function(e){ if(/^[1-4]$/.test(e.key) && i<QD.length && !d.getElementById('ov').classList.contains('on') && !/INPUT|TEXTAREA/.test(d.activeElement.tagName)){ var r=quiz.getBoundingClientRect(); if(r.bottom>0&&r.top<innerHeight) pick(+e.key-1); } });
  function show(){
    var tot=0, by={}, order=[]; QD.forEach(function(q,k){ var v=ans[k]||0; tot+=v; if(!by[q.a]){ by[q.a]=[0,0]; order.push(q.a); } by[q.a][0]+=v; by[q.a][1]+=10; });
    var grade=tot>=80?['Strong','Your program covers the basics well. The fixes below are polish, not rescue.','#006A43']:tot>=55?['Leaking','The main pieces exist. A few gaps are costing you every single day.','#E0A526']:tot>=30?['Leaking badly','Some pieces are in place. The ones that pay the most are missing.','#D9304F']:['Wide open','Almost nothing automatic is running. The good news: every fix here pays.','#D9304F'];
    var leak=Math.round(rev*0.25*(1-tot/100)/100)*100;
    d.getElementById('r-s').textContent=tot; d.getElementById('r-n').textContent=tot;
    d.getElementById('r-l').textContent=tot>=80?'That is a strong score. Here is where the last points are.':'Here is where the points went, and what to fix first.';
    d.getElementById('r-g').textContent=grade[0]; d.getElementById('r-g').style.color=grade[2]; d.getElementById('r-gt').textContent=grade[1];
    var ring=d.getElementById('r-ring'); ring.style.stroke=grade[2]; ring.style.setProperty('--off',327);
    d.getElementById('r-areas').innerHTML=order.map(function(a){ var p=Math.round(by[a][0]/by[a][1]*100); return '<div class="area"><span>'+a+'</span><div class="meter '+(p>=70?'':p>=40?'amb':'red')+'"><i style="--w:'+Math.max(p,2)+'%"></i></div><b class="num">'+p+'</b></div>'; }).join('');
    d.getElementById('r-leak').textContent=tot>=100?'$0':'up to '+money(leak);
    d.getElementById('r-leakp').textContent='On '+money(rev)+' a month in sales. Assumes a store ticking every box earns 25% of sales from email. Rough size of the gap, not a forecast.';
    var fx=QD.map(function(q,k){ return {q:q,v:ans[k]||0}; }).filter(function(x){ return x.v<10; }).sort(function(a,b){ return a.q.p-b.q.p; }).slice(0,3);
    d.getElementById('r-fixes').innerHTML=fx.length?fx.map(function(x,k){ return '<div class="fx'+(k>0?' lock':'')+'"><i>'+(k+1)+'</i><div><b>'+x.q.ft+'</b><span>'+x.q.fb+'</span></div></div>'; }).join(''):'<div class="fx"><i>&#10003;</i><div><b>Nothing urgent</b><span>You ticked every box. Ask for the human check to confirm it on your live store.</span></div></div>';
    res.classList.add('on'); bar.style.width='100%';
    body.innerHTML='<p class="qn"><span>Done</span><span>'+tot+' / 100</span></p><h3>Your score is ready.</h3><p class="hint">Scroll down to see where the points went.</p><a class="btn block" href="#result">See my result</a><button type="button" class="back">Change my answers</button>';
    res.scrollIntoView({behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'auto':'smooth'});
    setTimeout(function(){ ring.style.setProperty('--off',327*(1-tot/100)); },120);
    if(window.msTrack) msTrack('QuizComplete',{score:tot});
    window._score={score:tot,rev:rev,leak:leak};
  }
  d.getElementById('r-cta').addEventListener('click',function(){ msOpen('',window._score); });
  d.getElementById('r-again').addEventListener('click',function(){ i=0; ans=[]; res.classList.remove('on'); draw(); d.getElementById('top').scrollIntoView(); });
  draw();
})();
</script>'''

SOURCES = ('Benchmarks: <a href="https://www.klaviyo.com/blog/abandoned-cart-benchmarks">Klaviyo 2026 benchmark report</a>, '
           '<a href="https://www.omnisend.com/2026-ecommerce-marketing-report/">Omnisend 2026 report</a>, '
           '<a href="https://www.omnisend.com/blog/email-popup-statistics/">Omnisend popup statistics</a>; all vendor platform data. '
           'The 25% email share used in the estimate is an assumption inside the 20% to 40% range quoted on the <a href="https://www.klaviyo.com/blog/email-marketing-benefits">Klaviyo blog</a>. ' + VV_DISCLAIMER)

CFG = {'offer': 'scorecard',
       's1': {'stp': 'Step 1 of 3', 'h': 'Where do we send your fix plan?', 'd': 'A strategist checks your answers against your live store and sends the full plan within 2 working days.', 'cta': 'Continue'},
       's2': {'stp': 'Step 2 of 3', 'h': 'Two quick questions', 'd': 'So the right strategist picks up your store.', 'cta': 'Send my fix plan'},
       'okQ': {'h': 'Want it walked through?', 'd': 'Pick a 20-minute slot. A strategist goes through your score and your top three fixes with you. No pitch unless you ask.'},
       'okU': {'h': 'Your fix plan is on its way', 'd': 'Watch your inbox. It arrives within 2 working days.'},
       'booked': {'h': 'You are booked', 'd': 'A calendar invite is on its way.'}}


def page():
    return (head(TITLE, DESC) + header('Take the scorecard', anchor_open=False) + HERO + RESULT + LOGOS + AREAS5 + SAMPLE + PROOF
            + f'<section class="sec cream" id="faq"><div class="container"><div class="head rv"><h2 class="h2">Fair questions</h2></div>{faq(FAQS)}</div></section>\n'
            + FINAL + footer(SOURCES)
            + '<div class="sticky" id="sticky"><a class="btn" href="#top">Take the scorecard</a></div>\n'
            + faq_ld(FAQS) + tail(CFG, JS))
