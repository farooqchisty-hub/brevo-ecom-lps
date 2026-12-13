from shared import *

TITLE = 'Free email revenue audit for online stores | Brevo'
DESC = 'A Brevo strategist shops your store, grades six parts of your email program and sends you every leak with a price tag and a fix. Free, in 2 working days.'

FAQS = [
    ('Is it really free?', 'Yes. No card, no trial, no invoice later. You get the full report whether or not you ever speak to us again.'),
    ('Do you need a login to my store or my email tool?', 'No. We do the audit from the outside, the way a customer sees your store: we sign up, browse, leave a cart and read what arrives. If you want us to check numbers inside your account later, you can share read-only access. That part is optional.'),
    ('How fast do I get it?', 'Within 2 working days. We keep the test inbox open for 14 days, so if one of your emails arrives late we send you an update.'),
    ('Which platforms and email tools do you cover?', 'Shopify, WooCommerce, BigCommerce and most other store platforms. Any email tool: Klaviyo, Mailchimp, Omnisend, Shopify Email, Brevo or none at all.'),
    ('Will you try to sell me something?', 'On the call, only if you ask. Here is the whole pitch so there are no surprises: if you want the fixes built and run for you, our managed service starts at $1,000 a month. Most stores just take the report. That is fine.'),
    ('Who does the audit?', 'A Brevo ecommerce strategist. A person, not a script. That is why we can only take a limited number each week.'),
    ('My store does less than $30k a month. Can I still get one?', 'The hands-on audit is for stores doing $30k a month or more, because that is where a done-for-you team pays for itself. Below that we send you our flow playbook and point you to the free Brevo plan, which covers the same flows.'),
]

HERO = f'''<section class="hero" id="top"><div class="container grid">
<div>
<p class="pill"><b>Free</b>For online stores doing $30k+ a month</p>
<h1>Find the sales your emails are <em>losing</em>. Free. In 2 working days.</h1>
<p class="sub">A Brevo strategist shops your store like a customer, grades <b>6 parts of your email program</b>, and sends you every leak with a <b>price tag and a fix</b>. You keep the report. Use it with us or without us.</p>
{capform('Get my free audit')}
{capnote(['No store login needed', 'No credit card', 'Done by a person, not a bot'])}
{RATED}
</div>
<div class="stage" aria-hidden="true">
<div class="float f1 bob"><span class="ic" style="background:var(--red-bg)"><svg width="18" height="18" viewBox="0 0 24 24" fill="none"><path d="M12 8v5m0 3.5v.5M3.5 19h17L12 4 3.5 19z" stroke="#D9304F" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg></span><span><b>0 of 3</b><small>SPF, DKIM, DMARC found</small></span></div>
{vv_report_card()}
<div class="float f2 bob b2"><span class="ic" style="background:var(--mint)"><svg width="18" height="18" viewBox="0 0 24 24" fill="none"><path d="M4 17l5-5 4 4 7-8" stroke="#004227" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg></span><span><b>₹7.7 lakh a month</b><small>recoverable in the scenario</small></span></div>
</div>
</div></section>
'''

WHY = f'''<section class="sec" id="why"><div class="container">
<div class="head rv"><p class="eyebrow">Why this matters</p><h2 class="h2">5% of your sends should make <em>41% of your email money</em>.</h2><p class="lead">Those 5% are flows: welcome, cart, browse, post-purchase. Set up once. Paid every day. Most stores we open run one. Some run none.</p></div>
<div class="bento">
<div class="cell s4 rv"><p class="k">What each flow email earns</p><h3>One cart email is worth $6.77. A good one, $13.70.</h3><div class="viz">{rpr_chart()}</div></div>
<div class="cell s2 dark rv" style="--d:.1s"><p class="k">Flows against campaigns</p><h3>Same list. 18x the money per email.</h3><div class="vs"><div><b class="num" data-count="5.3" data-dec="1" data-suf="%">5.3%</b><span>of all emails sent are flows</span></div><div><b class="num" data-count="41" data-suf="%">41%</b><span>of email revenue comes from them</span></div></div><p>So if your flows are missing or weak, you are doing the hard 95% and skipping the part that pays.</p><p class="cite">Source: <a href="https://www.klaviyo.com/products/email-marketing/benchmarks" target="_blank" rel="noopener">Klaviyo 2026 benchmarks</a>, 183,000+ customers. Vendor data.</p></div>
</div>
</div></section>
'''

CALC = '''<section class="sec cream" id="number"><div class="container">
<div class="head rv"><p class="eyebrow">Your number</p><h2 class="h2">Drag the slider. See what walks out of your checkout.</h2><p class="lead">7 in 10 carts never become orders. Here is what that is in your money.</p></div>
<div class="calc rv">
<div class="in"><label for="rev">Your monthly online sales</label><div class="rev num" id="rev-out">$50,000</div><input type="range" id="rev" min="0" max="100" value="35" aria-label="Monthly online sales"><div class="ticks"><span>$10k</span><span>$100k</span><span>$1M</span></div>
<p class="how"><b style="color:var(--ink)">The math:</b> 70.22% of carts are abandoned (Baymard Institute, average of 50 studies). So your completed sales are the other 29.78%. We scale up from there. Nothing else assumed.</p></div>
<div class="out"><small>Left in abandoned carts every month</small><div class="big num" id="lost">$117,900</div><p>That is carts started and not finished. You already paid to get those shoppers there.</p>
<div class="pair"><div><b class="num" id="one">$1,179</b><span>a month for each 1% you win back</span></div><div><b class="num" id="yr">$14,148</b><span>a year for that same 1%</span></div></div>
<p class="cite">Arithmetic on a published average, not a forecast for your store. <a href="https://baymard.com/lists/cart-abandonment-rate" target="_blank" rel="noopener">Baymard Institute</a>.</p></div>
</div>
<div class="after rv"><a class="btn" href="#top" data-open>Show me my leaks ''' + ARROW + '''</a><small>Free. 2 working days. You keep the report.</small></div>
</div></section>
'''

MAILB = '''<div class="two" style="gap:10px"><div><span class="lbl b">Before</span><div class="mail before"><div class="hd2"><b>You left something behind</b><span>Sent 26 hours later</span></div><div class="bd">Hi, you have items in your cart. Click here to complete your purchase.</div></div></div><div><span class="lbl a">After</span><div class="mail"><div class="hd2"><b>Still yours, Priya. Sizes are going.</b><span>Sent 45 minutes later</span></div><div class="bd"><b>Your Shaper Shorts are saved.</b> Free delivery, pay on arrival.<span class="cta">Finish my order</span></div></div></div></div>'''

GET = f'''<section class="sec" id="inside"><div class="container">
<div class="head rv"><p class="eyebrow">What is inside the audit</p><h2 class="h2">Seven things land in your inbox. <em>You pay for none of them.</em></h2><p class="lead">No fluff, no 40-page PDF nobody reads. Every page is a number, a leak or a fix.</p></div>
<div class="bento">
<div class="cell s3 rv"><span class="worth">Included</span><p class="k">01 · The score</p><h3>Your email program, scored out of 100</h3><p>Six areas, one number. You see where you stand in ten seconds, and which area is dragging you down.</p><div class="viz">{areas()}</div></div>
<div class="cell s3 mint rv" style="--d:.08s"><span class="worth">Included</span><p class="k">02 · The leaks</p><h3>Every leak, with a price tag</h3><p>Not "improve your welcome series". This leak, this much a month, here is the math. So you know what to fix first.</p><div class="viz"><div class="row"><span class="sev hi">High</span><span class="g">No cart recovery sequence<small>Carts are leaving with no follow-up</small></span><span class="amt num">$4,900/mo</span></div><div class="row"><span class="sev hi">High</span><span class="g">No welcome offer<small>New visitors leave without a reason to return</small></span><span class="amt num">$1,700/mo</span></div><div class="row"><span class="sev md">Medium</span><span class="g">No post-purchase flow<small>First-time buyers never hear from you again</small></span><span class="amt num">$2,500/mo</span></div><p class="cite">Example rows from a sample report. Yours carry your numbers.</p></div></div>
<div class="cell s2 rv"><span class="worth">Included</span><p class="k">03 · The plan</p><h3>Your top 3 fixes, ranked by money</h3><p>Do the first one this week. Each comes with the how, the time it takes and what it should move.</p></div>
<div class="cell s4 cream rv" style="--d:.08s"><span class="worth">Included</span><p class="k">04 · Done for you</p><h3>Your weakest email, rewritten</h3><p>We take the email that is costing you most and write the better version. Subject line, copy, timing. Paste it in and send.</p><div class="viz">{MAILB}</div></div>
<div class="cell s2 dark rv"><span class="worth">Included</span><p class="k">05 · Deliverability</p><h3>Are you even reaching the inbox?</h3><p>We check SPF, DKIM and DMARC on your domain. If Gmail cannot verify you, the best email in the world lands in spam.</p></div>
<div class="cell s2 rv" style="--d:.08s"><span class="worth">Included</span><p class="k">06 · The calendar</p><h3>A 90-day send plan</h3><p>What to send, to whom, in which week. Twelve weeks mapped, so nobody stares at a blank screen on Monday.</p></div>
<div class="cell s2 mint rv" style="--d:.16s"><span class="worth">Optional</span><p class="k">07 · The walkthrough</p><h3>20 minutes with the strategist</h3><p>They walk you through it and answer anything. Skip it if you like. The report is yours either way.</p></div>
</div>
</div></section>
'''


def find(sev, lab, title, body, ev=None, fix=None):
    out = f'<div class="find"><span class="sev {sev}">{lab}</span><h4>{title}</h4><p>{body}</p>'
    if ev:
        out += f'<div class="ev">{ev}</div>'
    if fix:
        out += f'<div class="fix">{ARROW}<span>{fix}</span></div>'
    return out + '</div>'


P_OVER = f'''<div class="apanel on" id="p-over" role="tabpanel">
<div class="two"><div><div class="rep-top">{ring(VV_SCORE)}<div class="meta"><div class="s"><img src="../img/vv-logo.jpg" alt="" width="36" height="36" loading="lazy"><b>VitalVogue</b></div><p>vitalvogue.in · Shopify · 14 products · ₹649 to ₹1,099<br>Site claims 1 lakh+ customers in its first year</p></div></div>{areas()}</div>
<div><p class="eyebrow">Top 3 fixes, in money order</p><div class="fixes"><div class="fx"><i>1</i><div><b>Turn on cart recovery: email plus WhatsApp, 3 touches</b><span>Nothing chases an abandoned cart today that we could detect. Biggest line in the scenario.</span></div></div><div class="fx"><i>2</i><div><b>Add a welcome offer and a 4-email welcome flow</b><span>There is no popup and no reason to subscribe. Paid traffic leaves with nothing captured.</span></div></div><div class="fx"><i>3</i><div><b>Authenticate the domain before sending anything</b><span>No SPF, DKIM or DMARC. Half a day of work. Without it the first two fixes land in spam.</span></div></div></div>
<div class="leak" style="margin-top:14px"><small>Scenario: recoverable each month</small><b class="num">₹7.7 lakh</b><p>About 11% on top of the sales implied by the store's own customer claim. See the Money tab for every assumption.</p></div></div></div></div>'''

P_CAP = f'''<div class="apanel" id="p-cap" role="tabpanel"><div class="ahead"><div><h3>Signup capture</h3><p>How visitors become subscribers you can market to for free.</p></div><div class="bigsc num" style="color:var(--red)">15<small>/100</small></div></div><div class="finds">
{find('hi','High','No signup popup','A popup app is installed, but no popup is configured. New visitors are never asked for an email.','homepage config: "popups": []','Launch one popup with one offer. Average popups convert 2.1% of visitors; 5% or more is excellent (Omnisend, 1.24 billion displays).')}
{find('hi','High','No reason to subscribe','The only capture is a footer form with no incentive.','"Subscribe to our emails. Join our email list for exclusive offers and the latest news."','Trade something real: first-order discount, size guide, or early access to bundles.')}
{find('md','Medium','No SMS or WhatsApp opt-in','In a market where most orders are cash on delivery and phone-first, no phone number is collected for marketing anywhere on the homepage or cart.',None,'Add a phone field with clear consent to the popup and the checkout.')}
{find('md','Low','Chat widget still shows the vendor demo text','The chat campaign copy mentions a "Black Friday coupon" valid for "summer clothing". It reads as unconfigured.',None,'Rewrite it or switch the campaign off.')}
</div></div>'''

P_FLOW = f'''<div class="apanel" id="p-flow" role="tabpanel"><div class="ahead"><div><h3>Automated flows</h3><p>Welcome, cart, browse, post-purchase, win-back.</p></div><div class="bigsc num" style="color:var(--red)">10<small>/100</small></div></div><div class="finds">
{find('hi','High','No email or SMS platform detected','We looked for nine marketing platforms in the homepage, cart and product page code and found none. With no platform, there is nothing to send a welcome, browse or win-back flow.','checked: Klaviyo, Omnisend, Brevo, Mailchimp, Postscript, Attentive, Privy, Justuno, web push · found: 0','Connect one platform and build the five core flows. Cart and welcome alone drive 76% of automation orders (Omnisend 2026 report).')}
{find('na','Not visible','Platform default cart email','Shopify and the checkout provider can each send a basic recovery message from the server. That cannot be seen from outside.',None,'In a full audit we sign up and abandon a real cart, then report exactly what arrives and when.')}
{find('hi','High','No post-purchase follow-up detected','A store claiming 1 lakh+ customers has a large buyer list and no visible way of selling to it a second time.',None,'A 4-email post-purchase flow: how to wear it, care, review ask, then the next product.')}
</div><div style="margin-top:18px">{rpr_chart()}</div></div>'''

P_DELIV = f'''<div class="apanel" id="p-deliv" role="tabpanel"><div class="ahead"><div><h3>Deliverability</h3><p>Whether inboxes can verify the sender. Checked in public DNS.</p></div><div class="bigsc num" style="color:var(--red)">0<small>/100</small></div></div>
<div class="dns"><span class="c"># public DNS for vitalvogue.in, 13 Dec 2026</span><br>$ dig +short TXT vitalvogue.in<br>"google-site-verification=Ts0p4vJ0..."<br>"google-site-verification=EB1tKMlM..."<br><span class="bad">SPF record: none</span><br><br>$ dig +short TXT _dmarc.vitalvogue.in<br><span class="bad">DMARC record: none</span><br><br>$ dig _domainkey.vitalvogue.in<br><span class="bad">NXDOMAIN · no DKIM key under any selector</span><br><br>$ dig +short MX vitalvogue.in<br>1 smtp.google.com.</div>
<div class="finds" style="margin-top:14px">
{find('hi','High','0 of 3 authentication records in place','No sender is authorised to send as @vitalvogue.in. Gmail and Yahoo require SPF, DKIM and DMARC from bulk senders, so marketing email from this domain would be filtered or rejected.',None,'Publish SPF and DKIM for the sending platform, then DMARC at p=none and tighten over 4 weeks. About half a day of work.')}
</div></div>'''

P_CART = f'''<div class="apanel" id="p-cart" role="tabpanel"><div class="ahead"><div><h3>Cart and checkout</h3><p>The last step before the money. Read from the live cart configuration.</p></div><div class="bigsc num" style="color:#B7791F">55<small>/100</small></div></div><div class="finds">
{find('ok','Done well','Cart drawer with an in-cart upsell','Add to cart opens a drawer with a timed offer on five related products. Good average-order-value play.','"Your Exclusive Deal: 40% OFF for the Next 3 Minutes"')}
{find('ok','Done well','Free shipping on every order, and bundles on product pages','No threshold to explain. Bundle tiers were running as an A/B test in the January archive.')}
{find('md','Medium','A cart timer that never ends','The 3-minute cart timer restarts on every cart update and does not clear the cart. Shoppers who notice stop believing every other deadline on the site.','"Your cart will expire in {{{{timer}}}}" · resets on update · cart not cleared','Keep real deadlines only: a dated sale, a true stock count.')}
{find('md','Medium','A spend-more reward bar is built but switched off','Tiers of ₹100, ₹150 and ₹250 off at ₹1,000, ₹1,500 and ₹2,000 exist in the cart settings and are disabled.',None,'Test it on. It is already built.')}
{find('md','Medium','Policy pages contradict each other','Returns say value comes back as a discount code only, then say refunds go to the original payment method. Delivery is 3 to 5 days in one place and 5 to 10 in another.',None,'One answer everywhere. Then use it in the cart email.')}
{find('md','Low','Two app blocks fail to load on the homepage','A web push block and a shoppable video block point to apps that are no longer installed.','"Failed to render app block"','Remove both from the theme.')}
</div></div>'''

P_MONEY = '''<div class="apanel" id="p-money" role="tabpanel"><div class="ahead"><div><h3>The money</h3><p>What the three biggest fixes could be worth. Every assumption shown.</p></div><div class="bigsc num" style="color:var(--forest)">₹7.7 lakh<small> a month</small></div></div>
<table class="money"><thead><tr><th>Fix</th><th>How we get there</th><th>Per month</th></tr></thead><tbody>
<tr><td><b>Cart recovery</b><small>Email plus WhatsApp, 3 touches</small></td><td>8,333 orders means about 19,650 abandoned carts at 70.22%. Reach half of them. Win back 1 in 20 of those. 491 orders.</td><td><b>₹4.2 lakh</b></td></tr>
<tr><td><b>Welcome offer and flow</b><small>Popup plus 4 emails</small></td><td>About 416,000 visits at a 2% store conversion rate. Popup at the 2.1% average: 8,750 new subscribers. Flow order rate 1.9%. 166 orders.</td><td><b>₹1.4 lakh</b></td></tr>
<tr><td><b>Post-purchase flow</b><small>4 emails to first-time buyers</small></td><td>8,333 new buyers a month. 3 in 100 come back for a second order within the flow. 250 orders.</td><td><b>₹2.1 lakh</b></td></tr>
<tr class="tot"><td>Total</td><td>907 extra orders at a ₹850 average order</td><td>₹7.7 lakh</td></tr>
</tbody></table>
<p class="disc"><b>Read this before you quote it.</b> Base: the store's own claim of 1 lakh+ customers in a year, so 8,333 orders a month. Published inputs: 70.22% cart abandonment (Baymard), 2.1% popup conversion (Omnisend), 1.62% to 2.17% flow order rate (Klaviyo). Our assumptions: ₹850 average order, 2% store conversion, half of abandoners reachable, 5% recovered, 3% second orders. This is a scenario, not a forecast. In your audit we use your real numbers.</p></div>'''

SAMPLE = f'''<section class="sec mint25 round" id="sample"><div class="container">
<div class="head rv"><p class="eyebrow">Sample audit</p><h2 class="h2">Here is one we ran from the outside. <em>Real store. Real findings.</em></h2><p class="lead">VitalVogue sells shapewear on Shopify. We had no login and no inside data. This is only what a shopper, or anyone with a browser, can see. Yours goes deeper: we sign up, leave a cart and read what arrives.</p></div>
<div class="audit rv">
<div class="atabs" role="tablist" aria-label="Sample audit sections">
<button role="tab" aria-selected="true" data-p="p-over">Overview<span class="sc r num">24</span></button>
<button role="tab" aria-selected="false" data-p="p-cap">Signup capture<span class="sc r num">15</span></button>
<button role="tab" aria-selected="false" data-p="p-flow">Automated flows<span class="sc r num">10</span></button>
<button role="tab" aria-selected="false" data-p="p-deliv">Deliverability<span class="sc r num">0</span></button>
<button role="tab" aria-selected="false" data-p="p-cart">Cart and checkout<span class="sc a num">55</span></button>
<button role="tab" aria-selected="false" data-p="p-money">The money<span class="sc g">₹</span></button>
</div>
<div class="win" style="box-shadow:var(--card-shadow)"><div class="bar"><i></i><i></i><i></i><span class="t">Email revenue audit · vitalvogue.in · 13 Dec 2026</span><span class="tag">Sample</span></div><div class="pad" style="padding:28px">
{P_OVER}{P_CAP}{P_FLOW}{P_DELIV}{P_CART}{P_MONEY}
</div></div>
</div>
<div class="after rv"><a class="btn" href="#top" data-open>Run this on my store {ARROW}</a><small>Yours uses your real numbers. Free.</small></div>
</div></section>
'''

HOW = f'''<section class="sec" id="how"><div class="container">
<div class="head rv"><p class="eyebrow">How we do it</p><h2 class="h2">Four steps. <em>You do the first one.</em></h2></div>
<div class="steps">
<div class="step rv"><span class="t">30 seconds</span><h3>Paste your store URL</h3><p>That is all we need. No login, no export, no homework.</p></div>
<div class="step rv" style="--d:.08s"><span class="t">Day 1</span><h3>We become your customer</h3><p>We sign up, browse, add to cart and leave. Then we watch what your store sends, and when.</p></div>
<div class="step rv" style="--d:.16s"><span class="t">Day 2</span><h3>We grade and price every leak</h3><p>Six areas scored against benchmarks from 110,000+ stores. Each leak gets a number and a fix.</p></div>
<div class="step rv" style="--d:.24s"><span class="t">Day 2</span><h3>The report hits your inbox</h3><p>Read it in ten minutes. Want it walked through? Book 20 minutes. Want it built? Ask.</p></div>
</div>
</div></section>
'''

STACK = f'''<section class="sec cream" id="stack"><div class="container">
<div class="head rv"><p class="eyebrow">The whole offer</p><h2 class="h2">Everything you get. <em>What you pay.</em></h2></div>
<div class="stack rv">
<div class="li"><span class="ck">{CKD}</span><div class="g"><b>Your score out of 100, across 6 areas</b><small>So you know where you stand</small></div></div>
<div class="li"><span class="ck">{CKD}</span><div class="g"><b>Every leak, priced in your currency</b><small>So you know what to fix first</small></div></div>
<div class="li"><span class="ck">{CKD}</span><div class="g"><b>Top 3 fixes, ranked by money</b><small>So you can start this week</small></div></div>
<div class="li"><span class="ck">{CKD}</span><div class="g"><b>Your weakest email, rewritten</b><small>So one fix is already done</small></div></div>
<div class="li"><span class="ck">{CKD}</span><div class="g"><b>SPF, DKIM and DMARC check</b><small>So your emails reach the inbox</small></div></div>
<div class="li"><span class="ck">{CKD}</span><div class="g"><b>90-day send plan</b><small>So you know what to send next</small></div></div>
<div class="li"><span class="ck">{CKD}</span><div class="g"><b>20-minute walkthrough with a strategist</b><small>Optional. So nothing is left unclear</small></div></div>
<div class="tot"><span>You pay</span><b>$0</b></div>
</div>
<div class="after rv"><a class="btn" href="#top" data-open>Get my free audit {ARROW}</a><small>A person does every audit, so we take a limited number each week.</small></div>
</div></section>
'''

GUAR = '''<section class="sec dark" id="promise"><div class="container"><div class="guar rv">
<div class="seal"><div><b>3</b>fixes or<br>we say so</div></div>
<div><h2>Three fixes you can use, or we tell you so in writing.</h2><p>If we cannot find three fixes worth making, you get one email that says "your program is in great shape" and why. No call. No follow-up. You will know it for free.</p><p><b style="color:var(--mint)">Why is it free?</b> Because some stores ask us to build what we find. That service starts at $1,000 a month. Most stores just take the report. Both are fine with us.</p></div>
</div></div></section>
'''

FIT = f'''<section class="sec tight" id="fit"><div class="container">
<div class="head rv"><h2 class="h2">Who this is for. And who it is not.</h2></div>
<div class="fit rv"><div class="y"><h3>Get the audit if</h3><ul><li>{CK}You run an online store doing $30k a month or more</li><li>{CK}You pay for traffic and want more of it to buy</li><li>{CK}Email is "set up" but nobody owns it</li><li>{CK}You would rather approve work than do it</li></ul></div>
<div class="n"><h3>Skip it if</h3><ul><li>{XX}You have not launched yet</li><li>{XX}You do not sell online</li><li>{XX}You have a full-time email team that audits every quarter</li><li>{XX}You want a tool demo. This is a review of your store.</li></ul></div></div>
</div></section>
'''

DFY = f'''<section class="sec" id="dfy"><div class="container">
<div class="head rv"><p class="eyebrow">If you want it done for you</p><h2 class="h2">You approve. <em>We do the rest.</em></h2><p class="lead">The audit shows what to fix. If you would rather not build it yourself, our team runs your email for you.</p></div>
<div class="bento">
<div class="cell s2 rv"><p class="k">Flows</p><h3>Built and tuned</h3><p>Welcome, cart, browse, post-purchase, win-back. Written, designed, tested and kept working.</p><div class="viz"><div class="flow"><div class="n"><small>45 min</small>Cart email 1</div><div class="n"><small>24 hrs</small>Email 2</div><div class="n"><small>Day 3</small>Last call</div></div></div></div>
<div class="cell s2 mint rv" style="--d:.08s"><p class="k">Campaigns</p><h3>Sent every week</h3><p>A calendar agreed with you, then written, built and sent. Launches, drops, sales and the quiet weeks in between.</p></div>
<div class="cell s2 cream rv" style="--d:.16s"><p class="k">Control</p><h3>Nothing goes out without your yes</h3><p>You see every email before it sends. One named strategist. One monthly report in plain numbers.</p></div>
</div>
<p class="cite rv" style="text-align:center;margin-top:20px">Managed service from $1,000 a month, three-month minimum. Scope and price are confirmed in a written proposal after your audit.</p>
</div></section>
'''

FINAL = f'''<section class="final"><div class="container">
<h2>Your store is leaking right now. Find out <em>where</em>.</h2>
<p>Paste your URL. A strategist starts within one working day. The report is yours to keep.</p>
{capform('Get my free audit')}
{capnote(['Free', '2 working days', 'No login needed'])}
<p style="margin-top:28px;font-size:15px;line-height:24px"><b style="color:var(--mint)">P.S.</b> Worst case, you get three fixes for free and never hear from us again.</p>
</div></section>
'''

JS = '''<script>
(function(){
  var r=document.getElementById('rev'); if(r){
    function money(n){ return '$'+Math.round(n).toLocaleString('en-US'); }
    function upd(){ var v=+r.value, rev=10000*Math.pow(100,v/100); rev=rev<100000?Math.round(rev/1000)*1000:Math.round(rev/10000)*10000;
      var lost=Math.round(rev*70.22/29.78/100)*100;
      document.getElementById('rev-out').textContent=money(rev);
      document.getElementById('lost').textContent=money(lost);
      document.getElementById('one').textContent=money(lost/100);
      document.getElementById('yr').textContent=money(lost/100*12);
      r.setAttribute('aria-valuetext',money(rev));
      r.style.background='linear-gradient(90deg,#006A43 '+v+'%,#D8EFE8 '+v+'%)'; }
    r.addEventListener('input',upd); upd();
  }
  var tabs=document.querySelectorAll('.atabs button');
  tabs.forEach(function(b){ b.addEventListener('click',function(){
    tabs.forEach(function(x){ x.setAttribute('aria-selected',x===b); });
    document.querySelectorAll('.apanel').forEach(function(p){ p.classList.toggle('on',p.id===b.getAttribute('data-p')); });
    if(window.msTrack) msTrack('SampleTab',{tab:b.getAttribute('data-p')});
  }); });
})();
</script>'''

SOURCES = ('Benchmarks: <a href="https://baymard.com/lists/cart-abandonment-rate">Baymard Institute</a> (70.22% cart abandonment, 50 studies), '
           '<a href="https://www.klaviyo.com/products/email-marketing/benchmarks">Klaviyo 2026 benchmarks</a>, '
           '<a href="https://www.omnisend.com/2026-ecommerce-marketing-report/">Omnisend 2026 report</a>, '
           '<a href="https://www.omnisend.com/blog/email-popup-statistics/">Omnisend popup statistics</a>; Klaviyo and Omnisend figures are vendor platform data. ' + VV_DISCLAIMER)


def page():
    return (head(TITLE, DESC) + header('Get my free audit') + HERO + LOGOS + WHY + CALC + GET + SAMPLE + HOW + PROOF + STACK + GUAR + FIT + DFY
            + f'<section class="sec cream" id="faq"><div class="container"><div class="head rv"><h2 class="h2">Questions store owners ask first</h2></div>{faq(FAQS)}</div></section>\n'
            + FINAL + footer(SOURCES)
            + '<div class="sticky" id="sticky"><a class="btn" href="#top" data-open>Get my free audit</a></div>\n'
            + faq_ld(FAQS) + tail({'offer': 'audit'}, JS))
