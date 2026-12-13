"""15 static Meta ads for the three managed-services funnels. One dict per ad:
image prompt parts (pal, layout) and the Meta copy that ships with it."""

BASE = 'https://farooqchisty-hub.github.io/brevo-ecom-lps/managed/'

MINT = 'mint green #C0FFA5'
FOREST = 'deep forest green #004227'
INK = 'near black #1B1B1B'
CREAM = 'warm cream #FFFAEB'
GREEN = 'brand green #0B996E'
WHITE = 'white #FFFFFF'

TOP = ('TOP 10 PERCENT: an empty strip of the plain ground colour with nothing in it at all, '
       'no text, no logo, no icon. It stays blank.')


def band(ground, text_col, offer, btn_col, label_col, cta):
    return (f'BOTTOM 15 PERCENT: a {ground} band across the full width. Left, in {text_col} medium sans at 110 pixels '
            f'reading: {offer} Right, a {btn_col} button with 40 pixel rounded corners, height 170, '
            f'{label_col} bold label at 110 pixels reading: {cta} followed by a small right arrow.')


ADS = [
    # ------------------------------------------------------------------ AUDIT
    dict(id='a1', funnel='audit', fw='The number', hook='7 in 10 carts leave without paying.',
         pal=f'{MINT} ground, {FOREST} type, {INK} button, {WHITE} cards.',
         layout=f'''{TOP}
NEXT 8 PERCENT, left aligned: in {GREEN} letter spaced caps at 100 pixels reading: FOR SHOPIFY STORE OWNERS
NEXT 34 PERCENT, left aligned: the hook in heavy {FOREST} modern grotesque sans, sentence case, tight tracking, cap height about 230 pixels, two lines, the first line reading "7 in 10 carts" and the second line reading "leave without paying."
NEXT 24 PERCENT: one row of exactly ten identical simple flat shopping cart icons, evenly spaced across the width. The first three carts on the left are solid {FOREST}. The other seven carts are pale outlines in a lighter green, each tilted slightly as if rolling away to the right. Clean flat vector, no shadow clutter.
NEXT 9 PERCENT, left aligned: in {FOREST} medium sans at 120 pixels reading: We show you how many you can win back.
{band(FOREST, 'white', 'Free audit. 2 working days.', MINT, INK, 'Find my lost sales')}
No example advertisement and no product photograph appears anywhere in this layout.''',
         primary='''7 in 10 shoppers who add to cart leave without paying.

That is the average across 50 studies. Your store is in there somewhere.

Paste your store URL. In 2 working days a Brevo strategist sends back:

• Where your signup, cart and checkout emails leak
• What each leak likely costs a month
• 3 fixes, ranked by money

Cost: $0. No login needed. No card.

If we cannot find 3 fixes you can use, we tell you so in writing.''',
         headline='Find the sales your emails are losing', desc='Free audit in 2 working days', button='Learn more'),

    dict(id='a2', funnel='audit', fw='Native surface', hook='This email lands in 2 working days.',
         pal=f'{CREAM} ground, {FOREST} type, {INK} button. The phone screen keeps the real light mode mail app colours.',
         layout=f'''{TOP}
The hook must start below that empty strip, at least 220 pixels down from the top edge of the canvas.
NEXT 20 PERCENT, left aligned: the hook in heavy {FOREST} modern grotesque sans, sentence case, cap height about 160 pixels, two lines, the first line reading "This email lands" and the second line reading "in 2 working days."
NEXT 53 PERCENT: a large front facing smartphone screen crop, almost full width, with a thin dark bezel and rounded corners, showing an exact light mode phone mail app inbox reproduced as a true screenshot. Status bar with time 9:41, signal, wifi and battery only, no carrier name. A large bold title reading: Inbox. Below it exactly two message rows. The first row is unread with a blue dot, sender in bold black at 105 pixels reading: Brevo strategist, time at right reading: 9:02, subject line in black at 100 pixels reading: Your store audit: 3 fixes, in order, preview in grey at 95 pixels reading: Fix 1. You have no welcome email. Here is what that costs you. The second row is read, sender reading: Your store, subject reading: New order received, preview in grey reading: Order confirmed. Nothing else on the screen, no app logo, no brand mark.
{band(FOREST, 'white', 'Free. No login needed.', MINT, INK, 'Send me mine')}
No example advertisement and no product photograph appears anywhere in this layout.''',
         primary='''This is the email you get 2 working days after you paste your store URL.

Inside:

• Your store scored across 6 areas
• Every leak we found, with the evidence
• What each one likely costs you a month
• 3 fixes, ranked by money. Fix 1 first.

A real person at Brevo writes it. Not a bot report.

It costs $0. We need your URL, not your password.

Use the fixes yourself. Or ask us to do them. Your call.''',
         headline='Your store audit: 3 fixes, in order', desc='Free. Sent in 2 working days.', button='Learn more'),

    dict(id='a3', funnel='audit', fw='Show the deliverable', hook='This store scored 24 out of 100.',
         pal=f'{FOREST} ground, {MINT} and white type, {MINT} button with {INK} label, a {WHITE} report card.',
         layout=f'''{TOP}
LEFT 48 PERCENT of the middle area, left aligned: first in {MINT} letter spaced caps at 95 pixels reading: A REAL STORE AUDIT. Then the hook in heavy white modern grotesque sans, sentence case, cap height about 170 pixels, three lines, the first line reading "This store", the second line reading "scored 24", the third line reading "out of 100." Then in {MINT} medium sans at 125 pixels reading: What would yours score?
RIGHT 46 PERCENT of the middle area: one white report card with 48 pixel rounded corners and a true soft shadow, rotated 3 degrees, shown whole. At its top a small {GREEN} pill at 80 pixels reading: SAMPLE AUDIT. Below it a large circular score ring, thick stroke, about one quarter filled in red orange on a pale grey track, with the number 24 in heavy {INK} at 230 pixels in the centre and small grey text under it reading: out of 100. Below the ring exactly three rows, each a label in {INK} at 85 pixels, a horizontal meter bar, and a number: first row reading Automated flows with a short red bar and the number 10, second row reading Deliverability with an empty bar and the number 0, third row reading Cart and checkout with a half filled amber bar and the number 55.
{band(INK, 'white', '6 areas checked. 3 fixes ranked. Free.', MINT, INK, 'Audit my store')}
No example advertisement and no product photograph appears anywhere in this layout.''',
         primary='''We audited a real online store from the outside. No login. No access.

It scored 24 out of 100.

• Automated flows: 10
• Deliverability: 0
• Cart and checkout: 55

The store sells well. Its emails do not. That gap is money.

We will do the same for your store. Free. In 2 working days.

You get the score, the evidence behind each finding, and 3 fixes ranked by what they are worth.

Paste your URL. That is the whole form.''',
         headline='What would your store score?', desc='Free audit. 6 areas. 3 ranked fixes.', button='Learn more'),

    dict(id='a4', funnel='audit', fw='The gap', hook='5% of the emails. 41% of the money.',
         pal=f'{CREAM} ground, {FOREST} type, {MINT} and {FOREST} bars, {INK} button.',
         layout=f'''{TOP}
NEXT 8 PERCENT, left aligned: in {GREEN} letter spaced caps at 95 pixels reading: AUTOMATED EMAILS, 2026 BENCHMARK
LEFT 56 PERCENT of the middle area, left aligned: the hook in heavy {FOREST} modern grotesque sans, sentence case, cap height about 190 pixels, four lines, the first line reading "5% of", the second line reading "the emails.", the third line reading "41% of", the fourth line reading "the money." Below it in {FOREST} medium sans at 125 pixels reading: Are yours switched on?
RIGHT 38 PERCENT of the middle area: a simple flat two bar chart standing on a thin baseline. The left bar is very short, {MINT} with a {FOREST} outline, with a label above it in {FOREST} bold at 110 pixels reading: 5% and a label below it at 80 pixels reading: of sends. The right bar is about eight times taller, solid {FOREST}, with a label above it in {FOREST} bold at 110 pixels reading: 41% and a label below it at 80 pixels reading: of email revenue. Rounded bar tops, no gridlines, no other numbers.
{band(FOREST, 'white', 'A free audit tells you in 2 days.', MINT, INK, 'Check my flows')}
No example advertisement and no product photograph appears anywhere in this layout.''',
         primary='''Automated emails are about 5% of what stores send.

They bring in nearly 41% of email revenue. (Klaviyo 2026 benchmark.)

Welcome. Cart recovery. Post-purchase. Win-back. They run while you sleep.

Plenty of stores have one or two switched on. Some have none.

Want to know which of yours are missing, and what that costs?

Paste your store URL. A Brevo strategist checks 6 areas and sends back 3 fixes, ranked by money.

Free. 2 working days. No login.''',
         headline='Which of your flows are missing?', desc='Free store email audit', button='Learn more'),

    dict(id='a5', funnel='audit', fw='Offer and the catch', hook='You pay $0. Here is the catch.',
         pal=f'{INK} ground, {MINT} hook, white body type, a white paper receipt, {MINT} button with {INK} label.',
         layout=f'''{TOP}
LEFT 50 PERCENT of the middle area, left aligned: the hook in heavy {MINT} modern grotesque sans, sentence case, cap height about 200 pixels, two lines, the first line reading "You pay" and the second line reading "$0." Below it in white letter spaced caps at 95 pixels reading: THE CATCH. Below that in white medium sans at 110 pixels, three lines, the first line reading "We hope you hire us after.", the second line reading "You do not have to.", the third line reading "Keep the fixes either way."
RIGHT 42 PERCENT of the middle area: one tall white paper till receipt with a zigzag torn bottom edge and a soft shadow, rotated 2 degrees, shown whole, printed in a plain black monospace at 78 pixels. Top line centred reading: STORE EMAIL AUDIT. A dashed rule. Then exactly six item lines each ending in a tick mark, reading in order: Signup capture, Automated flows, Deliverability, Cart and checkout, The money map, 3 ranked fixes. A dashed rule. Then a bold line at 110 pixels reading: TOTAL $0.00. No barcode numbers, no shop name, no date.
{band(FOREST, 'white', 'Free. 2 working days. No card.', MINT, INK, 'Claim my audit')}
No example advertisement and no product photograph appears anywhere in this layout.''',
         primary='''Here is what you get for $0:

• Signup capture check
• Automated flows check
• Deliverability check
• Cart and checkout check
• A money map: what each leak likely costs a month
• 3 fixes, ranked

Here is the catch.

We run email for online stores, from $1,000 a month. We hope you like the audit enough to hire us.

You do not have to. Keep the fixes. Hand them to your own team.

And if we cannot find 3 fixes you can use, we say so in writing.

Paste your store URL. It takes 30 seconds.''',
         headline='Free email audit. Here is the catch.', desc='3 ranked fixes in 2 working days', button='Learn more'),

    # -------------------------------------------------------------- SCORECARD
    dict(id='s1', funnel='scorecard', fw='The number', hook='10 questions. 2 minutes. 1 score.',
         pal=f'{CREAM} ground, {FOREST} type, a gauge in red, amber and {GREEN}, {INK} button.',
         layout=f'''{TOP}
NEXT 8 PERCENT, centred: in {GREEN} letter spaced caps at 95 pixels reading: FOR ECOMMERCE FOUNDERS
NEXT 30 PERCENT, centred: the hook in heavy {FOREST} modern grotesque sans, sentence case, cap height about 180 pixels, three lines, the first line reading "10 questions.", the second line reading "2 minutes.", the third line reading "1 score."
NEXT 33 PERCENT, centred: one large flat half circle gauge, thick rounded arc in three segments, red at left, amber in the middle, {GREEN} at right, with a slim {INK} needle pointing a little left of centre. Under the needle in heavy {FOREST} at 190 pixels reading: ? and beside it smaller at 100 pixels reading: out of 100. No other numbers on the gauge.
{band(FOREST, 'white', 'See your score before you type an email.', MINT, INK, 'Start the quiz')}
No example advertisement and no product photograph appears anywhere in this layout.''',
         primary='''Score your store's email out of 100.

10 questions. About 2 minutes. No email needed to see your score.

You get:

• Your score out of 100
• A grade for 5 areas: capture, welcome, recovery, repeat purchase, campaigns
• A dollar estimate of what the gap costs each month
• Your first fix

Most owners guess where email is weak. This tells you.

Question 1 is a yes or no. Start there.''',
         headline='Score your store email out of 100', desc='10 questions. 2 minutes. Free.', button='Learn more'),

    dict(id='s2', funnel='scorecard', fw='Native surface', hook='Does a signup popup show to new visitors?',
         pal=f'{MINT} ground, a {WHITE} quiz card, {FOREST} type, {INK} button.',
         layout=f'''{TOP}
NEXT 74 PERCENT: one large white quiz card with 56 pixel rounded corners and a true soft shadow, front facing, nearly full width. Inside the card, top row: at left in {GREEN} letter spaced caps at 90 pixels reading: QUESTION 1 OF 10 and at right a slim progress bar one tenth filled in {GREEN}. Below it the question in heavy {FOREST} modern grotesque sans, sentence case, cap height about 150 pixels, three lines, the first line reading "Does a signup", the second line reading "popup show to", the third line reading "new visitors?" Below the question exactly four answer buttons in a two by two grid, each a rounded rectangle with a thin {FOREST} outline, height 190, label in {FOREST} medium sans at 95 pixels. Top left reading: Yes, with an offer. Top right reading: Yes, but no offer. Bottom left reading: No. Bottom right reading: Not sure. The top left button is filled {MINT} as if being tapped.
{band(FOREST, 'white', '9 more. Then your score out of 100.', MINT, INK, 'Answer question 1')}
No example advertisement and no product photograph appears anywhere in this layout.''',
         primary='''Question 1 of 10:

Does a signup popup show to new visitors on your store?

• Yes, with an offer
• Yes, but no offer
• No
• Not sure

An average popup turns 2.1% of visitors into subscribers. A good one passes 5%. (Omnisend data.)

Answer 9 more like this and you get your store's email score out of 100, a grade for 5 areas, and what the gap likely costs a month.

2 minutes. Free. You see the score before we ask for an email.''',
         headline='Question 1 of 10. Tap to answer.', desc='Get your store email score', button='Learn more'),

    dict(id='s3', funnel='scorecard', fw='Show the deliverable', hook='What grade do your emails get?',
         pal=f'{FOREST} ground, white and {MINT} type, an off white paper report card with red pen grades, {MINT} button with {INK} label.',
         layout=f'''{TOP}
LEFT 46 PERCENT of the middle area, left aligned: in {MINT} letter spaced caps at 95 pixels reading: DTC BRANDS. Below it the hook in heavy white modern grotesque sans, sentence case, cap height about 180 pixels, four lines, the first line reading "What grade", the second line reading "do your", the third line reading "emails", the fourth line reading "get?"
RIGHT 48 PERCENT of the middle area: one off white paper school report card with a soft shadow, rotated 3 degrees, shown whole. Printed heading in {INK} serif at 100 pixels reading: Email report card. Below it exactly five ruled rows, each with a subject in {INK} at 82 pixels on the left and one large handwritten red pen letter grade on the right. Rows in order: Capture with grade C, Welcome with grade D, Recovery with grade F, Repeat purchase with grade D, Campaigns with grade B. The F is circled in red pen. No school name, no pupil name, no date.
{band(INK, 'white', 'Graded in 5 areas. Free. 2 minutes.', MINT, INK, 'Grade my emails')}
No example advertisement and no product photograph appears anywhere in this layout.''',
         primary='''If your store's emails got a report card, what would it say?

Capture. Welcome. Recovery. Repeat purchase. Campaigns.

One grade each. One score out of 100.

Answer 10 questions about what your store sends today. In 2 minutes you see:

• Your score
• Your weakest area
• What the gap likely costs each month, in dollars
• The first fix to make

No email needed to see the score. Free.

Recovery is where 7 in 10 carts go missing. Find out how yours grades.''',
         headline='Get your store email report card', desc='5 grades. 1 score. 2 minutes.', button='Learn more'),

    dict(id='s4', funnel='scorecard', fw='The gap', hook='Guessing vs scoring it in 2 minutes.',
         pal=f'{WHITE} ground, {INK} type, one {CREAM} panel and one {MINT} panel, {FOREST} label chips, {INK} button.',
         layout=f'''{TOP}
NEXT 74 PERCENT: the two panel approve and disapprove meme format recreated as a clean modern flat illustration of one anonymous faceless figure in a plain green hoodie, no real face, no third party character. Two stacked rows of equal height with a small gap. TOP ROW on a {CREAM} panel with rounded corners: at left the figure turning away with one hand raised in refusal; at right a solid {FOREST} label chip with white medium sans at 115 pixels, two lines, the first line reading "Guessing why email" and the second line reading "sales are flat". BOTTOM ROW on a {MINT} panel with rounded corners: at left the same figure smiling posture, pointing with approval; at right a solid {FOREST} label chip with white heavy sans at 125 pixels, two lines, the first line reading "Scoring it" and the second line reading "in 2 minutes".
{band(INK, 'white', '10 questions. Free score out of 100.', MINT, INK, 'Stop guessing')}
No example advertisement and no product photograph appears anywhere in this layout.''',
         primary='''Email sales flat? You can guess why.

Or you can score it.

10 questions about what your store sends today. 2 minutes.

You get a score out of 100, a grade for 5 areas, and a dollar estimate of what the gap costs each month.

Then your top fix. Free.

You see the score before we ask for an email. If the score is good, great. You just saved yourself a worry.''',
         headline='Stop guessing. Score your emails.', desc='Free. 2 minutes. Out of 100.', button='Learn more'),

    dict(id='s5', funnel='scorecard', fw='Offer and the catch', hook='Your score first. Your email after.',
         pal=f'{INK} ground, {MINT} hook, white body type, a {GREEN} and {MINT} score ring, {MINT} button with {INK} label.',
         layout=f'''{TOP}
LEFT 54 PERCENT of the middle area, left aligned: the hook in heavy {MINT} modern grotesque sans, sentence case, cap height about 170 pixels, four lines, the first line reading "Your score", the second line reading "first.", the third line reading "Your email", the fourth line reading "after." Below it in white medium sans at 105 pixels, two lines, the first line reading "Most quizzes hide the answer" and the second line reading "behind a form. Not this one."
RIGHT 38 PERCENT of the middle area: one large circular score ring with a thick stroke, three quarters filled in {MINT} on a dark grey track, with a heavy white question mark at 260 pixels in the centre and small white text under it at 85 pixels reading: out of 100. Pinned over the top right of the ring a small {MINT} pill with {INK} caps at 80 pixels reading: NO EMAIL NEEDED.
{band(FOREST, 'white', '10 questions. 2 minutes. Free.', MINT, INK, 'Show my score')}
No example advertisement and no product photograph appears anywhere in this layout.''',
         primary='''Most quizzes make you fill a form before they show you anything.

This one shows you first.

Answer 10 questions about your store's emails. You see, right away:

• Your score out of 100
• Your grade in 5 areas
• What the gap likely costs a month
• Your number one fix

No email. No signup.

Want fixes 2 and 3 and the full plan? Then we ask where to send it.

Fair trade. 2 minutes.''',
         headline='See your score. No email needed.', desc='Store email scorecard. Free.', button='Learn more'),

    # --------------------------------------------------------------- PLAYBOOK
    dict(id='p1', funnel='playbook', fw='The number', hook='5 flows. 16 emails. Copy them.',
         pal=f'{MINT} ground, {FOREST} type, a {FOREST} hardback book with {MINT} lettering, {INK} button.',
         layout=f'''{TOP}
LEFT 50 PERCENT of the middle area, left aligned: in {GREEN} letter spaced caps at 90 pixels reading: FREE PLAYBOOK FOR ONLINE STORES. Below it the hook in heavy {FOREST} modern grotesque sans, sentence case, cap height about 190 pixels, three lines, the first line reading "5 flows.", the second line reading "16 emails.", the third line reading "Copy them."
RIGHT 44 PERCENT of the middle area: one hardback book standing upright at a slight three quarter angle, clean product render, matte {FOREST} cover, soft studio shadow on the mint ground. On the cover in {MINT} heavy sans at 120 pixels, three lines, the first line reading "The store", the second line reading "email flow", the third line reading "playbook". Under it on the cover a row of five small {MINT} rounded bars of falling height. No author name, no publisher mark.
{band(FOREST, 'white', 'Every trigger, delay and subject line.', MINT, INK, 'Send me the playbook')}
No example advertisement appears anywhere in this layout.''',
         primary='''The 5 email flows every online store should have running:

1. Cart recovery. 3 emails.
2. Welcome. 4 emails.
3. Browse abandonment. 2 emails.
4. Post-purchase. 4 emails.
5. Win-back. 3 emails.

16 emails. Every trigger, every delay, every subject line. Written out so you can copy them.

Flows are about 5% of sends and nearly 41% of email revenue. (Klaviyo 2026 benchmark.)

The playbook is free. Enter your email, it is in your inbox in a minute.

Build it yourself. Or ask us to build it. Both are fine.''',
         headline='Copy the 5 flows. 16 emails. Free.', desc='The store email flow playbook', button='Download'),

    dict(id='p2', funnel='playbook', fw='Native surface', hook='Emails my store should send on its own',
         pal=f'{FOREST} ground behind a phone, the phone screen in the real light mode notes app colours with yellow accents, {MINT} button with {INK} label.',
         layout=f'''{TOP}
NEXT 74 PERCENT: a large front facing smartphone screen crop, almost full width, thin dark bezel, rounded corners, showing an exact light mode phone notes app reproduced as a true screenshot. Status bar with time 9:41, signal, wifi and battery only, no carrier name. Top left a yellow back chevron with the word Notes in yellow. The note title in heavy black system sans at 120 pixels, two lines, the first line reading "Emails my store should" and the second line reading "send on its own". Below it exactly five checklist rows, each with an empty round checkbox outlined in yellow and text in black system sans at 100 pixels, one flow per row. Row one reads exactly "Cart recovery (3 emails)". Row two reads exactly "Welcome (4 emails)". Row three reads exactly "Browse abandonment (2 emails)". Row four reads exactly "Post-purchase (4 emails)". Row five reads exactly "Win-back (3 emails)". Each row is a single line that starts with the flow name. Nothing else on the screen, no app logo.
{band(INK, 'white', 'All 16, written out. Free.', MINT, INK, 'Copy the list')}
No example advertisement and no product photograph appears anywhere in this layout.''',
         primary='''Every store owner has this note somewhere.

"Emails my store should send on its own."

• Cart recovery
• Welcome
• Browse abandonment
• Post-purchase
• Win-back

It stays a note because writing 16 emails is a week of work.

So we wrote the plan out. Every trigger. Every delay. Every subject line. Plus the one setup step most stores skip.

Free. Enter your email and it lands in a minute.

Tick the boxes this month instead of next year.''',
         headline='The list, finished for you. Free.', desc='5 flows. 16 emails. Copy them.', button='Download'),

    dict(id='p3', funnel='playbook', fw='Show the deliverable', hook='The 3 cart emails, drawn out.',
         pal=f'{FOREST} ground with a faint lighter green blueprint grid, white and {MINT} type, {WHITE} flow cards, {MINT} button with {INK} label.',
         layout=f'''{TOP}
NEXT 8 PERCENT, left aligned: in {MINT} letter spaced caps at 90 pixels reading: CHAPTER 1 OF THE FREE PLAYBOOK
NEXT 24 PERCENT, left aligned: the hook in heavy white modern grotesque sans, sentence case, cap height about 190 pixels, two lines, the first line reading "The 3 cart emails," and the second line reading "drawn out."
NEXT 42 PERCENT: a clean flow diagram reading left to right, four nodes joined by thin {MINT} arrows. Node one is a {MINT} circle with a simple cart icon and under it in white at 85 pixels reading: Cart left. Nodes two, three and four are white rounded cards of equal size, each with a small {GREEN} pill on top and a subject line under it in {INK} bold at 90 pixels. Card two pill reading: 45 min, subject reading: Still yours. Card three pill reading: 24 hrs, subject reading: Questions? Card four pill reading: Day 3, subject reading: Last call. Nothing else in the diagram.
{band(INK, 'white', '4 more flows inside. Free.', MINT, INK, 'Get the blueprint')}
No example advertisement and no product photograph appears anywhere in this layout.''',
         primary='''Here is chapter 1 of the playbook. Take it.

Cart recovery, 3 emails:

• 45 minutes after they leave: "Still yours"
• 24 hours: "Questions?"
• Day 3: "Last call"

Timing matters more than the discount.

7 in 10 carts are abandoned. This is the flow that goes and gets them.

The other 4 flows are drawn out the same way: welcome, browse abandonment, post-purchase, win-back. 16 emails in all.

Free. Enter your email, it arrives in a minute.''',
         headline='The cart flow, drawn out. 4 more inside.', desc='Free playbook for online stores', button='Download'),

    dict(id='p4', funnel='playbook', fw='The gap', hook='$6.77 or $13.70?',
         pal=f'{WHITE} ground, {INK} hook, {FOREST} and {MINT} bars, {GREEN} accents, {INK} button.',
         layout=f'''{TOP}
NEXT 8 PERCENT, left aligned: in {GREEN} letter spaced caps at 90 pixels reading: CART EMAILS, REVENUE PER RECIPIENT
NEXT 20 PERCENT, left aligned: the hook in heavy {INK} modern grotesque sans, cap height about 250 pixels, one line reading "$6.77 or $13.70?"
NEXT 38 PERCENT: two thick horizontal bars stacked, with rounded ends. The upper bar is {MINT} with a {FOREST} outline, about half the width, with a label inside in {FOREST} bold at 100 pixels reading: Average store $6.77. The lower bar is solid {FOREST}, almost full width, with a label inside in white bold at 100 pixels reading: Top 10% of stores $13.70. No axis, no gridlines, no other numbers.
NEXT 8 PERCENT, left aligned: in {INK} medium sans at 110 pixels reading: Same flow. Different emails.
{band(FOREST, 'white', 'See how the flow is built. Free.', MINT, INK, 'Close the gap')}
No example advertisement and no product photograph appears anywhere in this layout.''',
         primary='''An average store makes $6.77 for every person who gets its cart emails.

The top 10% make $13.70. (Klaviyo 2026 benchmark.)

Same flow. Same shoppers. Double the money.

The difference is small things. When email 1 goes out. What the subject line says. Whether email 3 exists.

We wrote all of it down. 5 flows, 16 emails, every trigger, delay and subject line.

Free playbook. Enter your email, it arrives in a minute.

No promise you hit $13.70. But you will know what the top stores send.''',
         headline='What top stores send. Copy it.', desc='Free 5 flow playbook', button='Download'),

    dict(id='p5', funnel='playbook', fw='Offer and the catch', hook='Why give it away free?',
         pal=f'{CREAM} ground, {FOREST} type, one {MINT} highlight block, {INK} button.',
         layout=f'''{TOP}
NEXT 8 PERCENT, left aligned: in {GREEN} letter spaced caps at 90 pixels reading: THE 5 FLOW EMAIL PLAYBOOK
NEXT 26 PERCENT, left aligned: the hook in heavy {FOREST} modern grotesque sans, sentence case, cap height about 220 pixels, two lines, the first line reading "Why give it" and the second line reading "away free?"
NEXT 40 PERCENT, left aligned: three short statements in {FOREST} medium sans at 125 pixels, each on its own line with generous spacing, the first line reading "Some stores build it themselves.", the second line reading "Some ask us to build it.", and the third line set on a {MINT} rounded highlight block reading "Both start with the playbook." A plain typographic poster, lots of air, no icons, no illustration.
{band(FOREST, 'white', '5 flows. 16 emails. $0.', MINT, INK, 'Take the playbook')}
No example advertisement and no product photograph appears anywhere in this layout.''',
         primary='''We are giving away the full plan. 5 flows. 16 emails. Every trigger, delay and subject line.

Why free?

Because knowing what to build was never the hard part. Writing, designing and testing 16 emails is.

Some stores read it and build it themselves. Good.

Some read it and ask us to build it. That service starts at $1,000 a month.

Both start with the same playbook.

Read it. Use it. You owe us nothing.

Enter your email. It is in your inbox in a minute.''',
         headline='The whole plan. Free. No strings.', desc='5 flows. 16 emails. Copy them.', button='Download'),
]

RULES = '''TYPE, MEASURED ON THIS 2048 CANVAS
- The hook is the largest thing in frame by a wide margin. Nothing below 75 pixels anywhere. At most 7 words on a line.
- All type is a clean modern grotesque sans serif with tight tracking unless the layout names another face. Sentence case as written. Reproduce every quoted line exactly, word for word, with the same punctuation.
- No wordmark, no brand name and no logo anywhere outside the words given in the layout. The top strip stays empty.

PICTURE
- A designed poster advertisement, flat and graphic, not a photograph of a room. Generous spacing, crisp edges, modern software brand aesthetic.
- Named zones tile the whole canvas with no dead areas except the empty top strip. 6 percent safe border: no text, button or card touches the frame edge.
- Sizes written in the layout are instructions and are never printed as text.

CRAFT
- Type set with intent. No stock icon rows, no glow, no lens flare, no gradients, no generic 3D blobs, no emoji.
- Every word real English, correctly spelled. Never render a long dash. No extra numbers, percentages, star ratings, reviews, testimonials or logos beyond what the layout states.'''


def prompt(a):
    return (f"Designed poster advertisement for the Meta feed, 2048 by 2048.\nCONCEPT: {a['fw']}: {a['hook']}\n"
            f"PALETTE: {a['pal']} Use exactly this palette.\n\nLAYOUT, top to bottom\n{a['layout']}\n\n{RULES}")
