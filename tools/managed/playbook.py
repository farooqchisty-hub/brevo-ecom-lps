from shared import *

TITLE = 'The store email flow playbook: 5 flows, 16 emails | Brevo'
DESC = 'The five automated email flows that earn the most per send, written out: every trigger, delay and subject line, with benchmarks to grade your own. Free.'

FAQS = [
    ('Is the playbook really free?', 'Yes. Enter your email and it is sent to you. No card and no trial.'),
    ('Will it work with my email tool?', 'Yes. The flows are written as triggers, delays and emails, so you can build them in Klaviyo, Mailchimp, Omnisend, Shopify Email, Brevo or anything else that can send an automated email.'),
    ('How long does it take to build?', 'A focused weekend for the cart and welcome flows if you already have an email tool connected to your store. The other three can follow one a week.'),
    ('Why give this away?', 'Because knowing what to build is not the hard part. Writing, designing and testing 16 emails is. Some stores read the playbook and ask us to build it for them. That service starts at $1,000 a month. Most build it themselves. Both are fine.'),
    ('Will you email me afterwards?', 'You get the playbook, then five short emails over two weeks, one per flow, each with one thing to build that day. Unsubscribe in one click whenever you like.'),
    ('Where do the benchmark numbers come from?', 'The Klaviyo 2026 benchmark report (110,000+ customers), the Omnisend 2026 ecommerce report (150,000 brands) and the Baymard Institute cart abandonment average. Klaviyo and Omnisend figures are vendor platform data. Every number in the playbook carries its source.'),
]


def subj(rows):
    return '<div class="subj">' + ''.join(f'<div>{a}<span>{b}</span></div>' for a, b in rows) + '</div>'


def flow(nodes, dark=False):
    return '<div class="flow">' + ''.join(f'<div class="n"><small>{a}</small>{b}</div>' for a, b in nodes) + '</div>'


OPTIN = f'''<form class="optin" id="optin" novalidate><label for="pb-em">Where should we send it?</label><div class="rowf"><input id="pb-em" type="email" autocomplete="email" placeholder="you@yourstore.com"><button class="btn" type="submit">Send me the playbook {ARROW}</button></div><p class="msg" role="alert"></p></form>'''

HERO = f'''<section class="hero" id="top"><div class="container grid">
<div>
<p class="pill"><b>Free playbook</b>5 flows · 16 emails · 1 real teardown</p>
<h1>Copy the 5 email flows that make stores money <em>while they sleep</em>.</h1>
<p class="sub">Every trigger, delay and subject line, <b>written out</b>. Plus the benchmarks to grade your own. Build the first two in a weekend, in any email tool.</p>
<div data-anchor>{OPTIN}</div>
{capnote(['Sent to your inbox in a minute', 'Works with any email tool', 'Unsubscribe in one click'])}
{RATED}
</div>
<div class="book" aria-hidden="true"><div class="cv"><span class="yr">Brevo · 2026 edition</span><h3>The store email <em>flow playbook</em></h3><p>5 flows. 16 emails. Every trigger, delay and subject line.</p><div class="bars"><i style="height:100%"></i><i style="height:85%"></i><i style="height:31%"></i><i style="height:27%"></i><i style="height:12%"></i></div><div class="ft2"><span>Cart · Welcome · Browse · Post-purchase · Win-back</span></div></div></div>
</div></section>
'''

WHY = f'''<section class="sec" id="why"><div class="container">
<div class="head rv"><p class="eyebrow">Why these five</p><h2 class="h2">Flows are 5% of what stores send. <em>They bring 41% of the email money.</em></h2><p class="lead">You write them once. They send every day. This is what each one earns per email, across 110,000+ stores.</p></div>
<div class="bento">
<div class="cell s4 rv"><p class="k">Revenue per email, by flow</p><h3>Start at the top. Work down.</h3><div class="viz">{rpr_chart()}</div></div>
<div class="cell s2 dark rv" style="--d:.1s"><p class="k">The short version</p><h3>Two flows do most of the work.</h3><div class="vs"><div><b class="num" data-count="76" data-suf="%">76%</b><span>of automation orders come from cart and welcome</span></div><div><b class="num" data-count="16" data-suf="x">16x</b><span>revenue per send against a campaign</span></div></div><p>So the playbook starts with those two, and you can stop there and still be ahead of most stores.</p><p class="cite">Source: <a href="https://www.omnisend.com/2026-ecommerce-marketing-report/" target="_blank" rel="noopener">Omnisend 2026 report</a>, 150,000 brands. Vendor data.</p></div>
</div>
</div></section>
'''

INSIDE = f'''<section class="sec cream" id="inside"><div class="container">
<div class="head rv"><p class="eyebrow">What is inside</p><h2 class="h2">Six chapters. <em>Nothing to figure out.</em></h2><p class="lead">Each chapter is one flow: when it fires, what each email says, and the number to beat.</p></div>
<div class="chap">
<div class="pg rv"><span class="no">Chapter 1 · Cart recovery · 3 emails</span><h3>Win back the cart before it goes cold</h3><p>The highest-earning email you can send. Timing matters more than the discount.</p><div class="mini">{flow([('45 min', 'Still yours'), ('24 hrs', 'Questions?'), ('Day 3', 'Last call')])}</div></div>
<div class="pg rv" style="--d:.06s"><span class="no">Chapter 2 · Welcome · 4 emails</span><h3>Turn a signup into a first order</h3><p>Offer, story, best sellers, last call. Stops the moment they buy.</p><div class="mini">{subj([('Here is your 10%, as promised', 'Minute 0'), ('Why we started this', 'Day 2'), ('What everyone buys first', 'Day 4')])}</div></div>
<div class="pg rv" style="--d:.12s"><span class="no">Chapter 3 · Browse abandonment · 2 emails</span><h3>Follow up the ones who only looked</h3><p>They never reached the cart. You can still bring them back with the product they viewed.</p><div class="mini">{flow([('2 hrs', 'Saw this?'), ('Day 2', 'Best sellers')])}</div></div>
<div class="pg rv"><span class="no">Chapter 4 · Post-purchase · 4 emails</span><h3>Make the second order happen</h3><p>How to use it, care tips, a review ask, then the next product. Thirty days, four touches.</p><div class="mini">{flow([('Day 2', 'How to use'), ('Day 10', 'Review'), ('Day 21', 'Next buy')])}</div></div>
<div class="pg rv" style="--d:.06s"><span class="no">Chapter 5 · Win-back · 3 emails</span><h3>Wake up the buyers who went quiet</h3><p>Three emails at day 60. Then stop mailing the ones who stay silent, and protect your sender score.</p><div class="mini">{subj([('It has been a while', 'Day 60'), ('Here is what is new', 'Day 67'), ('One last offer', 'Day 75')])}</div></div>
<div class="pg rv" style="--d:.12s"><span class="no">Chapter 6 · The setup · checklists</span><h3>Capture and deliverability</h3><p>The popup that feeds the flows, and the SPF, DKIM and DMARC records that get them delivered.</p><div class="mini"><div class="row"><span class="sev ok">Do</span><span class="g">Popup with one offer<small>Target 5% of visitors</small></span></div><div class="row"><span class="sev ok">Do</span><span class="g">SPF, DKIM, DMARC<small>Half a day, once</small></span></div></div></div>
</div>
<div class="bento" style="margin-top:16px">
<div class="cell s2 mint rv"><p class="k">Bonus 1</p><h3>The 90-day send calendar</h3><p>Twelve weeks of campaigns to run between the flows. So you never start Monday with a blank screen.</p></div>
<div class="cell s2 rv" style="--d:.08s"><p class="k">Bonus 2</p><h3>The benchmark sheet</h3><p>Average and top 10% numbers for every flow, with sources. Hold your own report next to it.</p></div>
<div class="cell s2 dark rv" style="--d:.16s"><p class="k">Bonus 3</p><h3>A real store, torn down</h3><p>We audited a live shapewear store from the outside and scored it 24 out of 100. Every finding, every fix.</p></div>
</div>
<div class="after rv"><a class="btn" href="#top">Send me the playbook {ARROW}</a><small>Free. In your inbox in a minute.</small></div>
</div></section>
'''

SAMPLE = f'''<section class="sec mint25 round" id="sample"><div class="container">
<div class="head rv"><p class="eyebrow">From bonus 3</p><h2 class="h2">The teardown: one real store, <em>nine leaks, three things done well</em>.</h2><p class="lead">VitalVogue sells shapewear on Shopify. We looked only at what any visitor can see. Here is the first page of it.</p></div>
<div class="two rv" style="align-items:start;max-width:1080px;margin:0 auto">
{vv_report_card()}
<div>
<div class="two" style="gap:12px;align-items:start"><div><span class="lbl b">What we found</span><div class="mail before"><div class="hd2"><b>Subscribe to our emails</b><span>Footer of the store, the only signup</span></div><div class="bd">Join our email list for exclusive offers and the latest news.</div></div></div>
<div><span class="lbl a">What chapter 6 builds</span><div class="mail"><div class="hd2"><b>Your first order: 10% off</b><span>Popup, 8 seconds in</span></div><div class="bd"><img src="../img/vv-shorts.jpg" alt="" loading="lazy"><h5>Look two sizes sleeker. Pay 10% less.</h5>Email or WhatsApp number.<span class="cta">Send my code</span></div></div></div></div>
<p class="cite">Left: the store's live footer form, 13 Dec 2026. Right: our illustration of a fix, using the store's public product photo. Not something the store runs.</p>
<a class="btn outline" href="../audit/#sample" style="margin-top:16px">Open the full sample audit {ARROW}</a>
</div>
</div>
</div></section>
'''

GIVE = f'''<section class="sec dark" id="promise"><div class="container"><div class="guar rv">
<div class="seal"><div><b>16</b>emails,<br>written out</div></div>
<div><h2>Why give the whole thing away?</h2><p>Because knowing what to build was never the hard part. Writing, designing and testing 16 emails is. Read it. Build it yourself. You owe us nothing.</p><p><b style="color:var(--mint)">And if you would rather not build it?</b> That is what our team does, from $1,000 a month. You approve every email. We do the rest. Stores doing $30k a month or more can book a call right after they download.</p></div>
</div></div></section>
'''

FINAL = f'''<section class="final"><div class="container">
<h2>Five flows. Sixteen emails. <em>Yours in a minute.</em></h2>
<p>Enter your email. Build the cart flow this weekend. Hold your numbers up against the benchmark sheet next month.</p>
<a class="btn mint" href="#top">Send me the playbook {ARROW}</a>
<p style="margin-top:28px;font-size:15px;line-height:24px"><b style="color:var(--mint)">P.S.</b> If you only build one thing, build chapter 1. One cart email earns $6.77 on average.</p>
</div></section>
'''

JS = '''<script>
(function(){
  var f=document.getElementById('optin'); if(!f) return;
  f.addEventListener('submit',function(e){ e.preventDefault(); var i=f.querySelector('input'), v=i.value.trim(), m=f.querySelector('.msg');
    if(!/^[^\\s@]+@[^\\s@]+\\.[^\\s@]{2,}$/.test(v)){ m.textContent='Enter an email we can send it to'; i.focus(); return; }
    m.textContent=''; msOpen('',null,v); });
  document.querySelectorAll('a[href="#top"]').forEach(function(a){ a.addEventListener('click',function(){ setTimeout(function(){ f.querySelector('input').focus({preventScroll:true}); },500); }); });
})();
</script>'''

SOURCES = ('The playbook itself is still to be written; this page describes its planned contents. Benchmarks: <a href="https://www.klaviyo.com/blog/abandoned-cart-benchmarks">Klaviyo 2026 benchmark report</a>, '
           '<a href="https://www.klaviyo.com/products/email-marketing/benchmarks">Klaviyo 2026 benchmarks</a>, '
           '<a href="https://www.omnisend.com/2026-ecommerce-marketing-report/">Omnisend 2026 report</a>; all vendor platform data. ' + VV_DISCLAIMER)

CFG = {'offer': 'playbook', 'askUrl': True,
       's1': {'stp': 'Step 1 of 2', 'h': 'Where should we send it?', 'd': 'The playbook arrives in a minute.', 'cta': 'Continue'},
       's2': {'stp': 'Sent. One more thing', 'h': 'Your playbook is on its way.', 'd': 'Tell us about your store and we will add the benchmark sheet for your size. Takes 15 seconds.', 'cta': 'Add my benchmarks'},
       'okQ': {'h': 'Want us to build it for you?', 'd': 'Stores your size can book 20 minutes with a strategist. We look at your store before the call and tell you which flow to build first.'},
       'okU': {'h': 'All set', 'd': 'The playbook and your benchmark sheet are on their way to your inbox.'},
       'skip': {'h': 'All set', 'd': 'The playbook and your benchmark sheet are on their way to your inbox.'},
       'booked': {'h': 'You are booked', 'd': 'A calendar invite is on its way.'}}


def page():
    return (head(TITLE, DESC) + header('Get the playbook', anchor_open=False) + HERO + LOGOS + WHY + INSIDE + SAMPLE + PROOF + GIVE
            + f'<section class="sec cream" id="faq"><div class="container"><div class="head rv"><h2 class="h2">Before you download</h2></div>{faq(FAQS)}</div></section>\n'
            + FINAL + footer(SOURCES)
            + '<div class="sticky" id="sticky"><a class="btn" href="#top">Get the playbook</a></div>\n'
            + faq_ld(FAQS) + tail(CFG, JS))
