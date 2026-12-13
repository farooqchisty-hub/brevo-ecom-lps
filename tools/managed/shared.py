# Shared fragments for the three managed-services funnel pages.
import json

LOGO = '<svg role="img" aria-label="Brevo" width="{w}" height="{h}" viewBox="0 0 82 24" fill="none" xmlns="http://www.w3.org/2000/svg"><path d="M66.5874 14.8605C66.5874 11.2271 68.8867 8.67158 72.1571 8.67158C75.4276 8.67158 77.7635 11.2256 77.7635 14.8605C77.7635 18.4955 75.4281 20.9048 72.1571 20.9048C68.8862 20.9048 66.5874 18.3855 66.5874 14.8605ZM63.1734 14.8605C63.1734 20.2218 66.9107 24 72.1566 24C77.4026 24 81.1765 20.2218 81.1765 14.8605C81.1765 9.49929 77.4392 5.57786 72.1566 5.57786C66.874 5.57786 63.1734 9.42843 63.1734 14.8605ZM45.7446 5.79345L52.7884 23.7834H56.095L63.1383 5.79345H59.5808L54.4778 19.6821H54.4056L49.3026 5.79345H45.7446ZM32.053 14.2122C32.2683 10.9014 34.4607 8.67158 37.4435 8.67158C40.0304 8.67158 41.9712 10.327 42.2588 12.8101H36.2931C34.1731 12.8101 33.0227 13.0619 32.1614 14.2138H32.053V14.2122ZM28.6395 14.752C28.6395 20.1132 32.4129 23.9985 37.6227 23.9985C41.1446 23.9985 44.2344 22.1999 45.5639 19.3564L42.6895 17.9166C41.6836 19.7876 39.7428 20.9033 37.6227 20.9033C35.0705 20.9033 32.7712 18.9599 32.7712 17.0889C32.7712 16.1179 33.4182 15.6852 34.3522 15.6852H45.7431V14.7143C45.7431 9.31686 42.2935 5.57484 37.3351 5.57484C32.3767 5.57484 28.639 9.42541 28.639 14.7505M18.8653 23.7814H22.0996V12.7372C22.0996 10.3627 23.5722 8.67108 25.6215 8.67108C26.4843 8.67108 27.3817 8.95904 27.8139 9.35405C28.1376 8.49016 28.6405 7.62778 29.3949 6.76388C28.5321 6.04473 27.0595 5.57584 25.6215 5.57584C21.669 5.57584 18.8653 8.52634 18.8653 12.7357V23.7824V23.7814ZM3.23431 11.8744V3.09373H8.55255C10.3489 3.09373 11.5354 4.13703 11.5354 5.72008C11.5354 7.51872 9.99052 8.88617 6.82849 9.92948C4.67228 10.6124 3.70259 11.1884 3.34272 11.8729L3.23431 11.8744ZM3.23431 20.6897V17.02C3.23431 15.4008 4.60001 13.8177 6.50476 13.2056C8.19419 12.6297 9.59452 12.0538 10.781 11.4432C12.362 12.3794 13.3317 13.9972 13.3317 15.6888C13.3317 18.5669 10.6003 20.6897 6.89926 20.6897H3.23431ZM0 23.7834H7.18685C12.6496 23.7834 16.7452 20.3655 16.7452 15.832C16.7452 13.3489 15.4879 11.119 13.2595 9.6792C14.4098 8.52735 14.9489 7.19608 14.9489 5.57685C14.9489 2.23134 12.5412 0 8.91242 0H0V23.7834Z" fill="#0B996E"/></svg>'

CK = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CKD = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5" stroke="#004227" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
XX = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18" stroke="#8D8D8D" stroke-width="2.2" stroke-linecap="round"/></svg>'
ARROW = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
GLOBE = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" aria-hidden="true"><circle cx="12" cy="12" r="9" stroke="currentColor" stroke-width="1.8"/><path d="M3 12h18M12 3c2.8 3 2.8 15 0 18M12 3c-2.8 3-2.8 15 0 18" stroke="currentColor" stroke-width="1.8"/></svg>'
STAR = '<svg width="16" height="16" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.5l2.9 6.1 6.6.8-4.9 4.6 1.3 6.6L12 17.3l-5.9 3.3 1.3-6.6-4.9-4.6 6.6-.8z" fill="currentColor"/></svg>'
CHEV = '<svg class="chev" width="24" height="24" viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M5 9l7 7 7-7" stroke="#1B1B1B" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
STARS = '<span class="stars">' + STAR * 5 + '</span>'


def logo(w=82, h=24):
    return LOGO.format(w=w, h=h)


def head(title, desc):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex,nofollow">
<meta name="theme-color" content="#C0FFA5">
<link rel="preload" href="../../assets/fonts/TomatoGrotesk-SemiBold.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="../../assets/fonts/Inter-Regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="../ms.css">
</head>
<body>
'''


def header(cta, anchor_open=True):
    attr = 'data-open' if anchor_open else ''
    return f'''<header class="hd"><div class="container"><a class="brand" href="https://www.brevo.com/" aria-label="Brevo home">{logo()}<span>Managed services for online stores</span></a>
<div class="right"><span class="live"><i class="dot"></i>Strategists online today</span><a class="btn md" href="#top" {attr}>{cta}</a></div></div></header>
'''


def capform(btn, placeholder='yourstore.com', own=False):
    return f'''<form class="cap" novalidate {'data-own' if own else ''}><label class="fld"><span style="position:absolute;left:-9999px">Your store URL</span>{GLOBE}<input type="text" inputmode="url" autocomplete="url" placeholder="{placeholder}" aria-label="Your store URL"></label><button class="btn" type="submit">{btn} {ARROW}</button></form>'''


def capnote(items, color=''):
    return '<ul class="capnote">' + ''.join(f'<li>{CK}{i}</li>' for i in items) + '</ul>'


RATED = f'''<div class="rated"><span class="r"><img src="../../assets/img/rev-g2.svg" alt="G2">{STARS}<b>4.5</b> from 2,500+ reviews</span><span class="r"><img src="../img/pf-shopify-app.png" alt="" style="height:22px;border-radius:6px">{STARS}<b>4.8</b> from 2,334 Shopify ratings</span></div>'''

_cl = ['louisvuitton', 'ebay', 'montblanc', 'thekooples', 'hm', 'bodybuilding', 'feuvert', 'amnesty', 'bloomreach']
_track = ''.join(f'<img src="../../assets/img/cl-{c}.webp" alt="" width="152" height="112" loading="lazy">' for c in _cl)
LOGOS = f'''<section class="logos"><div class="container"><h2>Join 600,000+ customers around the world who trust Brevo</h2><div class="marq" aria-hidden="true"><div class="track">{_track}{_track}</div></div></div></section>
'''

# --- Vital Vogue sample data (observed from outside, 13 Dec 2026) ---
VV_AREAS = [('Signup capture', 15, 'red'), ('Automated flows', 10, 'red'), ('Deliverability', 0, 'red'),
            ('Cart and checkout', 55, 'amb'), ('Campaigns', 5, 'red'), ('Trust and proof', 60, 'amb')]
VV_SCORE = 24


def ring(score, color='var(--red)', label='out of 100', size=None):
    off = round(327 * (1 - score / 100), 1)
    st = f' style="width:{size}px;height:{size}px"' if size else ''
    return f'<div class="ring"{st}><svg viewBox="0 0 132 132"><circle class="bg" cx="66" cy="66" r="52"/><circle class="fg" cx="66" cy="66" r="52" style="--off:{off};stroke:{color}"/></svg><div class="v"><div><b class="num" data-count="{score}">{score}</b><br><span>{label}</span></div></div></div>'


def areas(lst=VV_AREAS):
    out = '<div class="areas">'
    for n, v, c in lst:
        out += f'<div class="area"><span>{n}</span><div class="meter {c}"><i style="--w:{max(v, 2)}%"></i></div><b class="num">{v}</b></div>'
    return out + '</div>'


def vv_report_card(extra=''):
    return f'''<div class="win"><div class="bar"><i></i><i></i><i></i><span class="t">Email revenue audit · vitalvogue.in</span><span class="tag">Sample</span></div><div class="pad">
<div class="rep-top">{ring(VV_SCORE)}<div class="meta"><div class="s"><img src="../img/vv-logo.jpg" alt="" width="36" height="36"><b>VitalVogue</b></div><p>Shapewear · Shopify · India<br>Audited from the outside, 13 Dec 2026</p><p style="margin-top:8px"><span class="sev hi">9 leaks found</span> <span class="sev ok">3 things done well</span></p></div></div>
{areas()}{extra}</div></div>'''


PROOF = f'''<section class="sec mint25" id="proof"><div class="container">
<div class="head rv"><p class="eyebrow">Who is behind this</p><h2 class="h2">600,000 businesses send with Brevo. <em>Your audit comes from the same team.</em></h2><p class="lead">We built the software. We see what works across thousands of stores. Now we will point it at yours.</p></div>
<div class="stats rv">
<div class="stat"><b class="num" data-count="600000" data-suf="+">600,000+</b><span>customers trust Brevo worldwide</span></div>
<div class="stat"><b class="num" data-count="4.8" data-dec="1" data-suf="/5">4.8/5</b><span>from 2,334 Shopify merchants rating Brevo PushOwl</span></div>
<div class="stat"><b class="num" data-count="4.5" data-dec="1" data-suf="/5">4.5/5</b><span>on G2, from 2,500+ reviews</span></div>
<div class="stat"><b class="num">2012</b><span>sending since. B Corp and ISO 27001 certified.</span></div>
</div>
<div class="pcards" style="margin-top:16px">
<div class="pcard rv"><p class="tagl">Home decor · Shopify · moved from Klaviyo</p><div class="nums"><div><b>186,000</b><span>contacts</span></div><div><b>830,000+</b><span>emails, Jul to Oct 2026</span></div><div><b>4</b><span>live automations</span></div></div><img class="grab" src="../img/t-bycharlot.webp" alt="Testimonial from Charles Senaux, Co-founder of By Charlot: What we love about Brevo is that it grows with us." width="1120" height="800" loading="lazy"><p class="src">Source: <a href="https://www.brevo.com/success-stories/by-charlot/" target="_blank" rel="noopener">brevo.com, By Charlot story</a></p></div>
<div class="pcard rv" style="--d:.08s"><p class="tagl">Sneakers and streetwear · 15+ countries</p><div class="nums"><div><b>95M</b><span>emails in 6 months</span></div><div><b>+211K</b><span>push subscribers</span></div><div><b>5+ hrs</b><span>saved a week</span></div></div><img class="grab" src="../img/t-footshop.webp" alt="Testimonial from Lenka Ryznarova, CRM Manager at Footshop: With Brevo, we've built a real revenue-driving channel across 15+ countries." width="1120" height="800" loading="lazy"><p class="src">Source: <a href="https://www.brevo.com/success-stories/footshop/" target="_blank" rel="noopener">brevo.com, Footshop story</a></p></div>
<div class="pcard rv" style="--d:.16s"><p class="tagl">Outdoor sports retail · 9 stores plus online</p><div class="nums"><div><b>2.2x</b><span>click-to-open rate</span></div><div><b>98.8%</b><span>deliverability</span></div><div><b>+42%</b><span>basket, loyalty members</span></div></div><img class="grab" src="../img/t-chullanka.webp" alt="Testimonial from Solene Alteyrac, Web Marketing and CRM Manager at Chullanka: Before Brevo, every campaign required a huge amount of manual work." width="1120" height="800" loading="lazy"><p class="src">Source: <a href="https://www.brevo.com/success-stories/chullanka-success-story/" target="_blank" rel="noopener">brevo.com, Chullanka story</a></p></div>
</div>
<div class="bento" style="margin-top:16px">
<div class="cell s4 rv" style="border-color:transparent"><p class="k">Fine food · online and stores in France, US, Norway</p><div class="nums" style="display:flex;gap:28px;flex-wrap:wrap"><div><b style="font:600 34px/1 var(--tg);color:var(--forest)">+14%</b><p>web revenue</p></div><div><b style="font:600 34px/1 var(--tg);color:var(--forest)">4%</b><p>of revenue from the abandoned cart flow</p></div><div><b style="font:600 34px/1 var(--tg);color:var(--forest)">60%</b><p>welcome flow open rate</p></div></div>
<div style="display:flex;gap:14px;align-items:center;margin-top:8px"><img src="../img/av-oliviers.webp" alt="" width="52" height="52" style="border-radius:50%" loading="lazy"><p style="font-size:16px;line-height:25px;color:var(--ink)">"We've made a huge step forward in customer knowledge and the way we engage with our customers thanks to Brevo and their support."<br><b style="font-weight:600">Charlotte Billot</b>, General Director, Oliviers&amp;Co · <a href="https://www.brevo.com/success-stories/oliviers-co/" target="_blank" rel="noopener" style="color:var(--muted);font-size:13px">source</a></p></div></div>
<div class="cell s2 dark rv" style="--d:.08s"><p class="k">Straight talk</p><h3>These are software results.</h3><p>The stores above run Brevo themselves. Our done-for-you service is newer. Ask for references on your call and we will connect you.</p></div>
</div>
<p class="eyebrow rv" style="text-align:center;margin:40px 0 0">Shopify merchants on PushOwl by Brevo · web push return on spend, from their case studies</p>
<div class="mlogos rv">
<div class="mlogo"><img src="../img/lg-culturekings.avif" alt="Culture Kings" loading="lazy"><div><b>1,543x</b><span>Culture Kings</span></div></div>
<div class="mlogo"><img src="../img/lg-bokksu.avif" alt="Bokksu" loading="lazy"><div><b>677x</b><span>Bokksu</span></div></div>
<div class="mlogo"><img src="../img/lg-maniology.avif" alt="Maniology" loading="lazy"><div><b>677x</b><span>Maniology</span></div></div>
<div class="mlogo"><img src="../img/lg-lowbrow.avif" alt="Lowbrow Customs" loading="lazy"><div><b>385x</b><span>Lowbrow Customs</span></div></div>
<div class="mlogo"><img src="../img/lg-vahdam.avif" alt="Vahdam India" loading="lazy"><div><b>91.7x</b><span>Vahdam India</span></div></div>
</div>
<p class="cite" style="text-align:center">Sources: <a href="https://www.brevo.com/" target="_blank" rel="noopener">brevo.com</a>, <a href="https://www.brevo.com/reviews/" target="_blank" rel="noopener">brevo.com/reviews</a>, <a href="https://apps.shopify.com/pushowl" target="_blank" rel="noopener">Shopify App Store listing</a> (checked 13 Dec 2026), <a href="https://www.pushowl.com/case-studies" target="_blank" rel="noopener">pushowl.com/case-studies</a>. Web push figures are for push campaigns, not email.</p>
</div></section>
'''

# Klaviyo 2026 revenue per recipient by flow: average, top 10%
RPR = [('Abandoned cart', 6.77, 13.70), ('Welcome', 5.75, 13.27), ('Browse abandonment', 2.08, 4.32), ('Post-purchase', 1.80, 2.77), ('Win-back', 0.82, 1.60)]


def rpr_chart():
    mx = 13.70
    rows = ''
    for n, a, t in RPR:
        rows += f'<div class="r"><span>{n}</span><div class="t"><i style="--w:{t / mx * 100:.1f}%"></i><i style="--w:{a / mx * 100:.1f}%"></i><span class="num">${a:.2f} · ${t:.2f}</span></div></div>'
    return f'<div class="hb">{rows}</div><div class="legend"><span><i></i>Average store</span><span><i class="l"></i>Top 10% of stores</span></div><p class="cite">Revenue per recipient, by email flow. Source: <a href="https://www.klaviyo.com/blog/abandoned-cart-benchmarks" target="_blank" rel="noopener">Klaviyo 2026 benchmark report</a>, 110,000+ customers. Vendor data.</p>'


def faq(items):
    out = '<div class="faq">'
    for q, a in items:
        out += f'<details><summary>{q}{CHEV}</summary><p>{a}</p></details>'
    return out + '</div>'


def faq_ld(items):
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in items]}) + '</script>'


MODAL = '''<div class="ov" id="ov" role="dialog" aria-modal="true" aria-label="Get started"><div class="dlg"><div class="prog"><i></i></div><button class="x" type="button" aria-label="Close">&#x2715;</button><div class="in"></div></div></div>
'''


def footer(sources):
    return f'''<footer class="ft"><div class="container"><div class="top">{logo(96, 28)}<span>Managed services for online stores, by Brevo and PushOwl</span></div>
<div class="legal"><a href="https://www.brevo.com/legal/privacypolicy/">Privacy</a><a href="https://www.brevo.com/legal/termsofuse/">Terms of service</a><a href="https://www.brevo.com/legal-notice/">Legal notice</a><span>© Brevo 2026. All rights reserved</span></div>
<p class="draft"><b>Review draft, not live.</b> The forms on this page store and send nothing, and the call slots are placeholders until the team calendar is connected. {sources}</p>
</div></footer>
'''


def tail(cfg, extra_js=''):
    return f'''{MODAL}<script>window.MS={json.dumps(cfg)};</script>
<script src="../ms.js"></script>
{extra_js}
</body>
</html>
'''


VV_DISCLAIMER = 'VitalVogue is not a Brevo managed-services client. The sample audit uses only what is publicly visible on vitalvogue.in and in public DNS on 13 Dec 2026, with one product page read from a January 2026 web archive. The money figures are a scenario built on the store\'s own public claims and published benchmarks, not measured results.'
