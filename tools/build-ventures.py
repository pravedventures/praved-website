#!/usr/bin/env python3
"""Builds the five venture pages (pick-and-go/, rally-turf/, a-nest/, the-eatery/, diner-on-wheels/).
Edit the text below, then run:  python3 tools/build-ventures.py

Each business also has its own website, in its own repository: pickandgo, rallyturf, anest, eatery and
diner (.praved.co.in). To build those five, give a folder that holds the five repositories:
    python3 tools/build-ventures.py /path/to/folder
A business listed in MOVED lives at its own address, and its old folder here only leads there."""
import hashlib, html, os, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from art import svg
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e = html.escape

# The six moving shops are drawn once, on the home page street (index.html). Read them, and their movement, from there.
import re
HOME = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
STREET = HOME[HOME.index('<div class="street mv">'):HOME.index('<!-- ABOUT -->')]
SHOPS = dict(zip('praved', (re.sub(r'<path d="M100 [^"]*" stroke="#0F3D47" stroke-width="7"/>', '', x, count=1).replace('M18 180V70M182 180V70', 'M18 176V70M182 176V70') for x in re.findall(r'<svg viewBox="-12 -84 224 272" aria-hidden="true">(.*?)</svg>', STREET, re.S))))
assert len(SHOPS) == 6
MOVE = HOME[HOME.index('/* the street comes alive'):HOME.index('/* end of the street */')].split('\n', 1)[1].replace('.mv ', '.live ')
with open(os.path.join(ROOT, 'assets/ventures/moving.css'), 'w', encoding='utf-8') as f:
    f.write('/* Written by tools/build-ventures.py from the street on the home page. Do not edit here. */\n' + MOVE.strip() + '\n')
# All six in one picture, moving, for the top of the footer. The extra space above is for the chimney smoke. The Vedzo shop uses a copy (img/street.svg).
with open(os.path.join(ROOT, 'assets/ventures/street.svg'), 'w', encoding='utf-8') as f:
    f.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 -44 1644 178"><style>' + MOVE.strip().replace('.live ', '') + '</style>' + ''.join(f'<g transform="translate({i*284+12} -46)">{x}</g>' for i, x in enumerate(SHOPS.values())) + '</svg>\n')
ICONS = {'p': '<path d="M6.5 3.5h3l1.5 4-2 1.6a12 12 0 0 0 5.9 5.9l1.6-2 4 1.5v3a2 2 0 0 1-2.2 2A16.5 16.5 0 0 1 4.5 5.7a2 2 0 0 1 2-2.2z"/>', 'm': '<rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="M4 7l8 6 8-6"/>', 'i': '<rect x="4" y="4" width="16" height="16" rx="5"/><circle cx="12" cy="12" r="3.6"/><path d="M16.6 7.4h.01"/>', 'y': '<rect x="2.5" y="5.5" width="19" height="13" rx="4"/><path d="M10.3 9.3l4.6 2.7-4.6 2.7z" fill="currentColor"/>'}
def icon(k): return f'<svg viewBox="0 0 24 24" aria-hidden="true">{ICONS[k]}</svg>'

# Company phone number, the same for every business: digits with country code
PHONE = '919035444964'
PHONE_TEXT = f'+{PHONE[:2]} {PHONE[2:7]} {PHONE[7:]}'

SITES = [
dict(slug='pick-and-go', mail='pickandgo@praved.co.in', k='p', name='Pick & Go', tag='Tap. Pick. Go.', status='Coming next, in Bengaluru',
  v='#E07A5F', hero='#B04C34', deep='#5E2A1E', tint='#F6DDD2', soft='#FBE7DE', on='#fff', cta='#E0A458', oncta='#0F3D47',
  h1='Tap. Pick. Go.<br>Snacks, sorted.', lede='Vending machines and smart fridges for offices, co-working spaces, apartments and gyms. Pay with UPI and get on with your day.',
  btn='Get a machine', short='Get a machine',
  trust=[('Pay by UPI','Scan, pay and pick'),('Snacks and drinks','Something for every break'),('Restocked by us','We fill and look after it'),('Bengaluru first','Tell us about your space')],
  ot='What Pick & Go will bring', os='We start with one machine at a time. The rest follows as we grow.',
  offers=[('vending','Vending machines','Snacks and cold drinks, ready whenever you are.'),('fridge','Smart fridges','Unlock with UPI, take what you want, pay for what you take.'),('snacks','Snacks and drinks','Chips, biscuits, chocolates, water, juices and more.'),('daily','Daily needs','Milk, bread, eggs and other basics for apartments.'),('ministore','Mini stores','A small self-checkout corner for big offices and communities.'),('kiosk','Self-service kiosks','Handy everyday items beyond food.')],
  steps=[('Tell us','Share where the space is and how many people use it each day.'),('We plan it','We visit, agree the spot with you and choose the right machine.'),('Tap. Pick. Go.','We install it, fill it and keep it running.')],
  at='Want a machine at your place?', asub='We are choosing our first locations in Bengaluru now.',
  topics=['A machine for my office','A machine for my co-working space','A machine for my apartment','A machine for my gym','Supplying products or machines','Something else'], ph='Where the machine could go, opening hours, and what people like to snack on',
  extra='<label class="h">Area in Bengaluru (optional)<input name="Area" data-extra placeholder="For example, Whitefield"></label><label class="h">People there each day<select name="People each day" data-extra><option>Not sure</option><option>Under 50</option><option>50 to 200</option><option>200 to 500</option><option>Over 500</option></select></label>'),
dict(slug='rally-turf', mail='rallyturf@praved.co.in', k='r', name='Rally Turf', tag='Your game. Your ground.', status='Coming later',
  v='#5EB480', hero='#2F7048', deep='#173F28', tint='#D5E8DA', soft='#E2F1E7', on='#fff', cta='#E0A458', oncta='#0F3D47',
  h1='Your game.<br>Your ground.', lede='A floodlit turf for football, box cricket and more, booked by the hour. Bring your team, pick a slot and play.',
  btn='Tell me when it opens', short='Keep me posted',
  trust=[('Book by the hour','Pick a slot that suits you'),('Play at night','Floodlights planned'),('All kinds of teams','Friends, offices and colleges'),('More than one game','Football, cricket and more')],
  ot='What you will be able to play', os='Our plan for the ground, from the first kick-off to full tournaments.',
  offers=[('football','Football','Quick, small-sided games with your friends.'),('cricket','Box cricket','Netted all round, so every shot stays in play.'),('badminton','Badminton','Indoor courts, planned for later.'),('coaching','Coaching','Football and cricket sessions for children.'),('trophy','Tournaments','Weekend cups and office leagues.'),('jersey','Team wear and gear','Jerseys, balls and kit for your team.')],
  steps=[('Pick a slot','Choose the day and hour that works for your team.'),('Bring your team','Friends, colleagues or classmates. Everyone is welcome.'),('Play','Turn up, warm up and enjoy the game.')],
  at='Want to play first?', asub='Tell us what you would like to play. It helps us plan the ground.',
  topics=['Playing regularly with my team','An office league or team event','Coaching','Land for a turf','Something else'], ph='What you play, how many of you, and your area'),
dict(slug='a-nest', mail='anest@praved.co.in', k='a', name='A Nest', tag='Built for belonging.', status='Coming later',
  v='#6F93C9', hero='#3F6296', deep='#1F3556', tint='#D8E2F0', soft='#E5ECF6', on='#fff', cta='#E0A458', oncta='#0F3D47',
  h1='Built for<br>belonging.', lede='Homes to rent, co-living, PG and short stays, all made to feel like home from the day you move in.',
  btn='Tell me when it opens', short='Keep me posted',
  trust=[('Only for rent','We do not sell property'),('Long or short','Stay for years or a few nights'),('Looked after','Housekeeping and meals planned'),('For everyone','Students, professionals and families')],
  ot='The kinds of stay we are planning', os='One name for every way of living, from a single bed to a whole house.',
  offers=[('house','Houses and flats','A place of your own for you and your family.'),('coliving','Co-living','Your own room, shared spaces and good company.'),('pg','PG and hostels','Simple, comfortable rooms for students and working people.'),('serviced','Serviced apartments','Furnished and ready, for weeks or months.'),('homestay','Homestays and holiday homes','Short stays that feel like visiting family.'),('office','Shops and offices','Space to rent for your business.')],
  steps=[('Tell us what you need','A room, a flat or a short stay, and when you need it.'),('See the place','Visit it, ask questions and check that it feels right.'),('Move in','Settle in and feel at home from day one.')],
  at='Looking for a place?', asub='We are not taking bookings yet. Tell us what you need, so we can plan for it.',
  topics=['A home or flat to rent','Co-living, PG or hostel','A short stay','A shop or office to rent','I have a building to lease','Something else'], ph='Where, when and for how many people'),
dict(slug='the-eatery', mail='eatery@praved.co.in', k='e', name='The Eatery', tag='Come hungry, leave happy.', status='Coming later',
  v='#C98A5E', hero='#7A4B30', deep='#42271A', tint='#EBD8C6', soft='#F4E6D8', on='#fff', cta='#E0A458', oncta='#0F3D47',
  h1='Come hungry,<br>leave happy.', lede='A neighbourhood cafe for coffee, chai and good food. A friendly place to meet, work or just slow down.',
  btn='Tell me when it opens', short='Keep me posted',
  trust=[('Good food','Meals, snacks and bakes'),('Coffee and chai','Made fresh, all day'),('Eat in or take away','Delivery planned too'),('Room for everyone','Friends, family and laptops')],
  ot='What we are cooking up', os='We are still working on the menu. Here is what we plan to serve.',
  offers=[('coffee','Coffee and chai','Hot, cold and just the way you like it.'),('meal','Hearty meals','Proper main courses, made with care.'),('bakes','Bakes and snacks','Something sweet or savoury with your cup.'),('takeaway','Takeaway and delivery','The same food, at your desk or your door.'),('catering','Catering','Office lunches and family functions.'),('party','Parties and workshops','Birthdays and small get-togethers at the cafe.')],
  steps=[('Drop in or order','Find a table, take away or order to your door.'),('Eat well','Fresh food and a good cup of coffee.'),('Leave happy','And come back soon.')],
  at='Save a seat for later', asub='Tell us what you would love to see on the menu, or ask about food for an event.',
  topics=['Tell me when it opens','A dish I would love to see','Catering for an event','Supplies or a space for the cafe','Something else'], ph='Your favourite dish, or the date and number of guests'),
dict(slug='diner-on-wheels', mail='diner@praved.co.in', k='d', name='Diner on Wheels', tag='Flavour that finds you.', status='Coming later, in Bengaluru',
  v='#D4A017', hero='#E0AE2B', deep='#4A3705', tint='#F3E3B3', soft='#F9EFCF', on='#0F3D47', cta='#0F3D47', oncta='#F4EBDD',
  h1='Flavour that<br>finds you.', lede='A food truck that brings hot, fresh food to apartments, campuses and events in Bengaluru.',
  btn='Invite the truck', short='Invite the truck',
  trust=[('We come to you','Apartments, offices and events'),('Cooked fresh','Made in the truck, served hot'),('Morning to evening','Breakfast, lunch and snacks'),('Pay by UPI','Quick and easy')],
  ot='What rolls up with the truck', os='We are still working on the menu. This is the plan.',
  offers=[('bowl','Hot meals','Filling food for lunch and dinner.'),('roll','Snacks and bites','Easy to eat, wherever you are standing.'),('chai','Chai, coffee and coolers','Something hot or cold with your food.'),('spots','Apartments and campuses','Regular stops, so you know when to find us.'),('event','Events and festivals','Food stalls and markets, with our own kitchen.'),('truck','Private bookings','The whole truck, just for your party.')],
  steps=[('Invite us','Tell us the place, the day and how many people.'),('We roll up','We agree the time and spot, then park and start cooking.'),('Everyone eats','Hot food, a short queue and happy people.')],
  at='Where should we stop first?', asub='Tell us about your place. It helps us plan our first stops in Bengaluru.',
  topics=['A stop at my apartment','A stop at my office or campus','An event or festival','A private booking','Something else'], ph='Area, date and number of people'),
]

def version():
    # Changes whenever the shared files change, so phones never mix an old saved copy with a new page
    h = hashlib.md5()
    for n in ('style.css', 'moving.css', 'street.svg', 'enquiry.js'):
        with open(os.path.join(ROOT, 'assets', 'ventures', n), 'rb') as f: h.update(f.read())
    return h.hexdigest()[:8]

VER = version()

# Businesses whose own address is open (slugs). Their folder on praved.co.in then only leads to it.
MOVED = ['pick-and-go', 'rally-turf', 'a-nest', 'the-eatery', 'diner-on-wheels']
sub = lambda s: s['mail'].split('@')[0]

def page(s, own=False):
    n, S = e(s['name']), s
    full = n + ' by PraVed'
    url = f"https://{sub(s)}.praved.co.in/" if own else f"https://praved.co.in/{S['slug']}/"
    A, UP = ('assets/', 'https://praved.co.in/') if own else ('../assets/ventures/', '../')
    # Always in the order of the letters in PraVed
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{full} · {e(S['tag'])}</title>
<meta name="description" content="{full}. {e(S['lede'])}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="{S['hero']}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{full}">
<meta property="og:title" content="{full} · {e(S['tag'])}">
<meta property="og:description" content="{e(S['lede'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{url}share.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/webp" href="{A}logo-{S['k']}.webp">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@500;600;700&family=Nunito:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{A}style.css?v={VER}">
<link rel="stylesheet" href="{A}moving.css?v={VER}">
</head>
<body style="--v:{S['v']};--hero:{S['hero']};--deep:{S['deep']};--tint:{S['tint']};--soft:{S['soft']};--on:{S['on']};--cta:{S['cta']};--on-cta:{S['oncta']}">
<a class="skip" href="#main">Skip to content</a>
<div class="fam-bar"><div class="w">
 <a href="{UP}"><img src="{A}praved-light.svg" alt="">A PraVed Ventures brand · Visit praved.co.in</a>
 <span>{e(S['tag'])}</span>
</div></div>
<header><div class="w">
 <a class="logo" href="#main" aria-label="{full}"><img src="{A}logo-{S['k']}.webp" alt="" width="320" height="320"><span class="wm"><b>{n}</b><small>BY PRAVED</small></span></a>
 <nav aria-label="Main"><a href="#offer">What we plan</a><a href="#how">How it works</a><a href="#ask">Contact</a></nav>
 <a class="btn cta-h" href="#ask">{e(S['short'])}</a>
</div></header>

<main id="main">
<div class="hero"><div class="w">
 <div class="txt">
  <p class="pill">{e(S['status'])}</p>
  <h1>{S['h1']}</h1>
  <p>{e(S['lede'])}</p>
  <div class="row"><a class="btn cta" href="#ask">{e(S['btn'])}</a><a class="btn ghost" href="#offer">See what we plan</a></div>
 </div>
 <div class="live"><svg viewBox="-18 38 236 142" aria-hidden="true">{SHOPS[S['k']]}</svg></div>
</div></div>

<div class="trust"><ul class="w">{''.join(f'<li><b>{e(a)}</b>{e(b)}</li>' for a,b in S['trust'])}</ul></div>

<section id="offer"><div class="w">
 <h2>{e(S['ot'])}</h2>
 <p class="sub">{e(S['os'])}</p>
 <div class="grid">{''.join(f'<div class="p"><div class="pic">{svg(a)}</div><div class="tx"><h3>{e(b)}</h3><p>{e(c)}</p></div></div>' for a,b,c in S['offers'])}</div>
</div></section>

<section class="how" id="how"><div class="w">
 <h2>How {n} will work</h2>
 <p class="sub">Three simple steps.</p>
 <ol>{''.join(f'<li><em>{i+1}</em><b>{e(a)}</b><span>{e(b)}</span></li>' for i,(a,b) in enumerate(S['steps']))}</ol>
</div></section>

<section class="ask" id="ask"><div class="w">
<div class="card">
 <form id="enq" data-brand="{n}" data-mail="{S['mail']}" novalidate>
  <div><h2>{e(S['at'])}</h2><p class="sub">{e(S['asub'])}</p></div>
  <label>I'm interested in<select name="topic">{''.join(f'<option>{e(x)}</option>' for x in S['topics'])}</select></label>
  <label class="h">Your name<input name="name" autocomplete="name"></label>
  <label class="h">Phone or email<input name="reach" autocomplete="email"></label>
{S.get('extra','') and '  '+S['extra']+chr(10)}  <label>Tell us more (optional)<textarea name="msg" placeholder="{e(S['ph'])}"></textarea></label>
  <p class="err" role="alert"></p>
  <div class="sd"><button class="btn" type="submit">Write the email</button><p>Your email app opens with the message filled in, and you press send.</p></div>
  <div class="out" hidden aria-live="polite"><p>Your message is ready. If your email app did not open, <a class="again" href="mailto:{S['mail']}">try again</a>, or copy the message and send it to <a href="mailto:{S['mail']}">{S['mail']}</a>.</p><button class="btn ghost copy" type="button">Copy message</button></div>
 </form>
 <div class="to">
  <div class="st" aria-hidden="true"><img src="{A}logo-{S['k']}.webp" alt="" width="320" height="320"></div>
  <div class="ad"><b>{n}</b><span>by PraVed Ventures</span><a href="mailto:{S['mail']}">{S['mail']} <span aria-hidden="true">→</span></a><a href="tel:+{PHONE}">{PHONE_TEXT} <span aria-hidden="true">→</span></a></div>
  <div class="live"><svg viewBox="-40 40 280 140" aria-hidden="true">{SHOPS[S['k']]}</svg></div>
 </div>
</div></div></section>

<section class="family"><div class="w">
 <a href="{UP}"><img src="{A}praved-dark.svg" alt="PraVed Ventures"></a>
 <div><h3>{n} is the {S['k'].upper()} in PraVed</h3><p>{n} is one of six businesses from PraVed Ventures.</p></div>
 <a class="btn ghost" href="{UP}#ventures">See all six businesses</a>
</div></section>
</main>

<div class="ground"><div class="w"><img src="{A}street.svg?v={VER}" alt="" width="1644" height="178"></div></div>
<footer><div class="w">
 <div class="f1">
  <a class="logo" href="#main" aria-label="{full}"><img src="{A}logo-{S['k']}.webp" alt="" width="320" height="320"><span class="wm"><b>{n}</b><small>BY PRAVED</small></span></a>
  <ul class="fn"><li><a href="#offer">What we plan</a></li><li><a href="#how">How it works</a></li><li><a href="#ask">Contact</a></li></ul>
  <ul class="sc"><li><a href="tel:+{PHONE}">{icon('p')}{PHONE_TEXT}</a></li><li><a href="mailto:{S['mail']}">{icon('m')}{S['mail']}</a></li><li><a href="https://www.instagram.com/praved_ventures/">{icon('i')}Instagram</a></li><li><a href="https://www.youtube.com/@pravedventures">{icon('y')}YouTube</a></li></ul>
 </div>
 <div class="fl"><span>© 2026 PraVed Ventures</span><span>{e(S['tag'])}</span></div>
</div></footer>
<script src="{A}enquiry.js?v={VER}"></script>
</body>
</html>
'''

def moved(s):
    u, n = f"{sub(s)}.praved.co.in", e(s['name'])
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{n} by PraVed has moved</title>
<link rel="canonical" href="https://{u}/">
<meta http-equiv="refresh" content="0; url=https://{u}/">
<script>location.replace('https://{u}/'+location.search+location.hash)</script>
</head>
<body><p>{n} is now at <a href="https://{u}/">{u}</a>.</p></body>
</html>
'''

def lost(s):
    n = e(s['name'])
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Page not found · {n} by PraVed</title>
<meta name="robots" content="noindex">
<meta name="theme-color" content="#0F3D47">
<link href="https://fonts.googleapis.com/css2?family=Fredoka:wght@600&family=Nunito:wght@400;700&display=swap" rel="stylesheet">
<style>
body{{margin:0;min-height:100vh;display:grid;place-items:center;background:#0F3D47;color:#F4EBDD;font:18px/1.6 Nunito,system-ui,sans-serif;text-align:center}}
main{{padding:32px 20px;max-width:560px}}img{{height:120px;width:auto}}
h1{{font:600 clamp(34px,8vw,52px)/1.1 Fredoka,Nunito,sans-serif;margin:28px 0 12px}}
div{{display:flex;flex-wrap:wrap;gap:12px;justify-content:center;margin-top:28px}}
a{{display:inline-flex;align-items:center;min-height:54px;padding:0 28px;border-radius:999px;font-weight:700;text-decoration:none;color:#F4EBDD;border:2px solid}}
a:first-child{{background:#E0A458;border-color:#E0A458;color:#0F3D47}}
</style>
</head>
<body><main>
<img src="/assets/logo-{s['k']}.webp" alt="{n} by PraVed">
<h1>We can't find that page</h1>
<p>The link may be old or typed wrongly. Try one of these instead.</p>
<div><a href="/">Go to {n}</a><a href="https://praved.co.in/#ventures">See all six businesses</a></div>
</main></body>
</html>
'''

def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f: f.write(text)

for s in SITES:
    write(os.path.join(ROOT, s['slug'], 'index.html'), moved(s) if s['slug'] in MOVED else page(s))
    print('built', s['slug'])

if len(sys.argv) > 1:
    for s in SITES:
        d, host = os.path.join(sys.argv[1], sub(s)), sub(s) + '.praved.co.in'
        write(os.path.join(d, 'index.html'), page(s, own=True))
        write(os.path.join(d, '404.html'), lost(s))
        write(os.path.join(d, 'CNAME'), host + '\n')
        write(os.path.join(d, '.nojekyll'), '')
        write(os.path.join(d, 'robots.txt'), f'User-agent: *\nAllow: /\nSitemap: https://{host}/sitemap.xml\n')
        write(os.path.join(d, 'sitemap.xml'), f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  <url><loc>https://{host}/</loc></url>\n</urlset>\n')
        write(os.path.join(d, 'README.md'), f"# {s['name']} by PraVed\n\nThe website at https://{host}\n\nThese files are written by `tools/build-ventures.py` in the `praved-website` repository. Change the text there, build again, and copy the result here.\n\nThe address comes from the `CNAME` file and a CNAME record at GoDaddy. Enforce HTTPS is set in Settings, Pages.\n")
        for n in ('style.css', 'moving.css', 'street.svg', 'enquiry.js', 'praved-light.svg', 'praved-dark.svg', f"logo-{s['k']}.webp"):
            os.makedirs(os.path.join(d, 'assets'), exist_ok=True)
            shutil.copy(os.path.join(ROOT, 'assets/ventures', n), os.path.join(d, 'assets', n))
        shutil.copy(os.path.join(ROOT, s['slug'], 'share.jpg'), os.path.join(d, 'share.jpg'))
        print('built', host)
