import html, re, sys, os
sys.path.insert(0, os.path.dirname(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
import concepts as C, shared
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), '../../site/managed/ads/index.html')
MATCH = dict(re.findall(r"(\w\d):\['\w+','(.*?)'", open(os.path.join(os.path.dirname(OUT), '../ms.js')).read()))
FW = [
 ('The number', 'One hard number, set huge.', 'A specific figure stops the thumb faster than a promise. The landing page opens on the same number, so the click feels like one sentence continuing.'),
 ('Native surface', 'The ad looks like something already on their phone.', 'An inbox, a note, a quiz card. It reads as content, not an advert. The page then hands them the real thing: the form, the quiz, the opt-in.'),
 ('Show the deliverable', 'They see what they get before they ask for it.', 'The audit card, the report card, the flow drawing. Desire comes from seeing the thing. The page shows the full version one scroll down.'),
 ('The gap', 'Two states side by side: where they are, where they could be.', 'The gap is the itch. The call to action is the scratch. On the page the calculator, the quiz or the chart puts their own number in the gap.'),
 ('Offer and the catch', 'Say the price, then admit the catch.', 'Cold traffic distrusts free. Naming the catch first removes the objection and makes the offer believable. The page repeats the same admission.'),
]
FUN = [('audit', 'Funnel 1: Free store email audit', 'Asks for a store URL. Button on the page: Get my free audit.'),
       ('scorecard', 'Funnel 2: Store email scorecard', 'A 10 question quiz that starts in the hero. Score shows before any email is asked for.'),
       ('playbook', 'Funnel 3: The 5 flow playbook', 'Asks for an email only. The call is offered after the download to stores that qualify.')]
e = html.escape
def url(a): return f"{C.BASE}{a['funnel']}/?utm_source=meta&utm_medium=paid_social&utm_campaign=ms_{a['funnel']}&utm_content={a['id']}"
def fld(label, text, pre=False):
    return (f'<div class="f"><div class="fl"><span>{label}</span><button type="button" class="cp">Copy</button></div>'
            f'<div class="fv{" pre" if pre else ""}">{e(text)}</div></div>')
def card(a):
    return f'''<article class="ad" id="{a['id']}">
<div class="pic"><img src="img/{a['id']}.jpg" width="1080" height="1080" loading="lazy" alt="Ad {a['id'].upper()}: {e(a['hook'])}"><a class="dl" href="img/{a['id']}.jpg" download>Download 1080 px</a></div>
<div class="copy"><p class="tag"><b>{a['id'].upper()}</b>{e(a['fw'])}</p><h3>{e(a['hook'])}</h3>
{fld('Primary text', a['primary'], True)}{fld('Headline', a['headline'])}{fld('Description', a['desc'])}
<div class="f"><div class="fl"><span>Meta button</span></div><div class="fv">{e(a['button'])}</div></div>
<div class="f match"><div class="fl"><span>Landing page headline for this ad</span></div><div class="fv">{re.sub(r"</?em>", "", MATCH.get(a['id'], ''))}</div></div>
{fld('Destination link', url(a))}
<a class="open" href="{e(url(a))}" target="_blank" rel="noopener">Open the matched page</a></div></article>'''
secs = ''
for k, t, d in FUN:
    secs += f'<section class="fs"><div class="wrap"><h2>{t}</h2><p class="lead">{d}</p>' + ''.join(card(a) for a in C.ADS if a['funnel'] == k) + '</div></section>'
fw = ''.join(f'<div class="fw"><span>{i+1}</span><h3>{n}</h3><p class="one">{o}</p><p>{w}</p></div>' for i, (n, o, w) in enumerate(FW))
page = f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Meta ads: 15 statics for the managed services funnels | Brevo</title><meta name="robots" content="noindex,nofollow">
<link rel="stylesheet" href="../ms.css"><style>
body{{background:#fff;color:var(--ink);font-family:var(--in);margin:0}}
.wrap{{max-width:1180px;margin:0 auto;padding:0 24px}}
.top{{background:var(--mint);border-bottom-right-radius:120px;padding:28px 0 64px}}
.top h1{{font:600 clamp(34px,5vw,60px)/1.05 var(--tg);color:var(--forest);margin:36px 0 14px;max-width:880px;letter-spacing:-.02em}}
.top p{{font-size:19px;line-height:1.5;max-width:760px;color:var(--forest);margin:0}}
.nav{{display:flex;gap:10px;flex-wrap:wrap;margin-top:26px}}
.nav a{{background:var(--ink);color:#fff;text-decoration:none;font-weight:600;padding:12px 18px;border-radius:14px;font-size:15px}}
.nav a.alt{{background:#fff;color:var(--ink)}}
h2{{font:600 clamp(26px,3.4vw,40px)/1.1 var(--tg);color:var(--forest);margin:0 0 8px;letter-spacing:-.01em}}
.lead{{color:var(--muted);font-size:17px;margin:0 0 28px}}
.fws{{padding:64px 0 24px}}.grid{{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:14px}}
.fw{{background:var(--mint-25);border:1px solid var(--track);border-radius:20px;padding:20px}}
.fw span{{display:inline-grid;place-items:center;width:30px;height:30px;border-radius:50%;background:var(--forest);color:#fff;font-weight:700;font-size:14px}}
.fw h3{{font:600 19px/1.2 var(--tg);margin:14px 0 6px;color:var(--forest)}}.fw p{{font-size:14px;line-height:1.5;margin:0;color:var(--muted)}}.fw .one{{color:var(--ink);font-weight:600;margin-bottom:8px}}
.sheet{{margin:28px 0 0;border-radius:20px;border:1px solid var(--gray-100);width:100%;height:auto;display:block}}
.fs{{padding:56px 0}}.fs:nth-of-type(even){{background:var(--foot)}}
.ad{{display:grid;grid-template-columns:minmax(0,460px) minmax(0,1fr);gap:32px;padding:28px;border:1px solid var(--gray-100);border-radius:24px;background:#fff;margin-bottom:24px}}
.pic img{{width:100%;height:auto;border-radius:16px;display:block;box-shadow:0 10px 30px -12px rgba(0,66,39,.35)}}
.dl{{display:inline-block;margin-top:12px;font-size:14px;font-weight:600;color:var(--green)}}
.tag{{margin:0;font-size:13px;font-weight:600;letter-spacing:.06em;text-transform:uppercase;color:var(--green)}}.tag b{{background:var(--forest);color:#fff;border-radius:8px;padding:3px 8px;margin-right:8px}}
.copy h3{{font:600 26px/1.15 var(--tg);margin:10px 0 16px;color:var(--forest)}}
.f{{margin-bottom:12px}}.fl{{display:flex;justify-content:space-between;align-items:center;font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);margin-bottom:4px}}
.cp{{font:600 12px var(--in);border:1px solid var(--gray);background:#fff;border-radius:8px;padding:4px 10px;cursor:pointer}}.cp.ok{{background:var(--mint);border-color:var(--mint)}}
.fv{{background:var(--gray-100);border-radius:12px;padding:12px 14px;font-size:15px;line-height:1.5;overflow-wrap:anywhere}}.fv.pre{{white-space:pre-wrap}}
.match .fv{{background:var(--mint-50);color:var(--forest);font-weight:600}}
.open{{display:inline-block;background:var(--ink);color:#fff;text-decoration:none;font-weight:600;padding:12px 18px;border-radius:14px;margin-top:4px}}
.notes{{padding:56px 0 80px}}.notes li{{margin-bottom:10px;line-height:1.55;font-size:16px}}
@media(max-width:900px){{.grid{{grid-template-columns:1fr 1fr}}.ad{{grid-template-columns:1fr;padding:18px}}.top{{border-bottom-right-radius:60px}}}}
@media(max-width:520px){{.grid{{grid-template-columns:1fr}}}}
</style></head><body>
<header class="top"><div class="wrap">{shared.LOGO.format(w=96, h=28)}
<h1>15 Meta ads. Five frameworks. Each one lands on its own headline.</h1>
<p>Five static ads for each of the three managed services funnels. Every ad uses one of five frameworks, and every ad link opens a landing page whose headline and button repeat the words of that ad. Review draft, not live.</p>
<div class="nav"><a href="#audit">Audit ads</a><a href="#scorecard">Scorecard ads</a><a href="#playbook">Playbook ads</a><a class="alt" href="../">The three landing pages</a></div></div></header>
<section class="fws"><div class="wrap"><h2>The five frameworks</h2><p class="lead">Each funnel gets one ad per framework, so a test tells you which idea wins, not just which picture.</p>
<div class="grid">{fw}</div><img class="sheet" src="img/sheet.jpg" width="2096" height="1264" alt="All 15 ads on one sheet"></div></section>
{secs.replace('<section class="fs"><div class="wrap"><h2>Funnel 1','<section class="fs" id="audit"><div class="wrap"><h2>Funnel 1').replace('<section class="fs"><div class="wrap"><h2>Funnel 2','<section class="fs" id="scorecard"><div class="wrap"><h2>Funnel 2').replace('<section class="fs"><div class="wrap"><h2>Funnel 3','<section class="fs" id="playbook"><div class="wrap"><h2>Funnel 3')}
<section class="notes"><div class="wrap"><h2>How to run them</h2><p class="lead">A simple first test, and what still needs sign-off.</p><ul>
<li>One campaign per funnel, one ad set, all five ads in it. Let Meta spread the budget. Judge on cost per qualified lead, not on clicks.</li>
<li>Keep the destination link exactly as written. The part after utm_content tells the page which headline to show.</li>
<li>Images are 1:1 at 1080 px. Stories and Reels sizes (9:16) are not made yet.</li>
<li>Numbers in the ads come from the Baymard Institute cart abandonment average and the Klaviyo and Omnisend 2026 benchmark reports. Brevo legal should clear the use of competitor benchmark data in paid ads.</li>
<li>The inbox ad shows a sample of the audit email, and the score of 24 is from one sample audit. No customer results are claimed anywhere.</li>
<li>The playbook ads promise a document that is not written yet. Do not run them until it exists.</li>
</ul></div></section>
<script>document.addEventListener('click',function(e){{var b=e.target.closest('.cp');if(!b)return;var t=b.closest('.f').querySelector('.fv').textContent;navigator.clipboard.writeText(t).then(function(){{b.textContent='Copied';b.classList.add('ok');setTimeout(function(){{b.textContent='Copy';b.classList.remove('ok')}},1400)}})}});</script>
</body></html>'''
assert '—' not in page and '–' not in page, 'long dash found'
assert len(MATCH) == 15
open(OUT, 'w').write(page); print('wrote', OUT, len(page))
