from shared import logo, ARROW

def page():
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Managed services funnels: review drafts | Brevo</title><meta name="robots" content="noindex,nofollow"><meta name="theme-color" content="#C0FFA5">
<link rel="stylesheet" href="ms.css"></head><body>
<header class="hd"><div class="container"><a class="brand" href="https://www.brevo.com/">{logo()}<span>Managed services for online stores · review drafts</span></a></div></header>
<section class="hero" style="padding-bottom:64px"><div class="container"><p class="pill"><b>Draft</b>Three lead funnels, one offer ladder</p>
<h1 style="max-width:900px">Three ways into the same sales call.</h1><p class="sub" style="max-width:720px">Each page is built for cold Meta traffic, asks for one thing, and offers the call only to stores doing $30k a month or more. Nothing here stores or sends data yet.</p></div></section>
<section class="sec"><div class="container"><div class="hub">
<a class="cell mint" href="audit/"><p class="k">Funnel 1 · highest intent</p><h3>Free email revenue audit</h3><p>URL first. A strategist audits the store by hand. Full sample audit of a real store on the page.</p><p style="margin-top:auto;font-weight:600;color:var(--forest);display:flex;gap:8px;align-items:center">Open the page {ARROW}</p></a>
<a class="cell cream" href="scorecard/"><p class="k">Funnel 2 · widest reach</p><h3>Revenue leak scorecard</h3><p>10 questions in the hero. Score, five grades and a gap estimate with no email. The fix plan is the gate.</p><p style="margin-top:auto;font-weight:600;color:var(--forest);display:flex;gap:8px;align-items:center">Open the page {ARROW}</p></a>
<a class="cell" href="playbook/"><p class="k">Funnel 3 · lowest cost per lead</p><h3>Flow playbook download</h3><p>Email only. Five flows, sixteen emails. Qualified stores are offered the call on the thank-you step.</p><p style="margin-top:auto;font-weight:600;color:var(--forest);display:flex;gap:8px;align-items:center">Open the page {ARROW}</p></a>
</div></div></section>
</body></html>
'''
