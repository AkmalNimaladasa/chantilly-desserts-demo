from pathlib import Path
from html import escape as E
from urllib.parse import quote
root=Path(__file__).resolve().parent
ig='https://www.instagram.com/'
uber='https://www.ubereats.com/lk/store/chantilly-desserts-dehiwala/3pdT8ieaTeSPtUZQQLAUqQ'
wa='https://wa.me/94742053520'
map_url='https://www.google.com/maps/search/?api=1&amp;query=87%2F2+Thennakoon+Mawatha+Kalubowila+Dehiwala'
pages={'index':'Home','menu':'Desserts','events':'Events','gallery':'Gallery','order':'Enquire'}
media={
 'hero':('Strawberries and pistachio over a golden dessert','p/DfpchBEDkWu'),
 'weddings':('Chantilly’s wedding dessert collection','p/DcGd6vujTyU'),
 'knafeh':('Knafeh trays alongside the Knafeh on Wheels cart sign','reel/DVsgWfljGqQ'),
 'cups':('Cream-topped Levantine tres leches cups with pistachios','reel/DfCn0nqTi5p'),
 'cookies':('A warm chocolate chunk cookie with a soft centre','reel/DdgFCH8Omxk'),
 'tiramisu':('Coffee, cream and biscuits ready to layer for tiramisu','reel/DddhMqqusOP'),
 'signature':('A decorated Chantilly celebration cake','reel/Dciyq1EtMbE'),
 'layers':('A slice of Chantilly knafeh with pistachio and rose petals','reel/DX-wJTYtKcF'),
 'pudding':('Chocolate biscuit pudding for a wedding','reel/DXtIdOuiIn-'),
 'showcase':('Dessert wedges with pistachio drizzle and dried rose petals','reel/Da2HycJOhcy'),
 'cheesecake':('Two cheesecake cups from the build-your-own cart','reel/DcXbwEjIfxW')}
def img(k):return f'<img src="assets/{k}.webp" alt="{E(media[k][0],quote=True)}" loading="lazy" decoding="async">'
def btn(label,url='order.html',cls=''):return f'<a class="btn {cls}" href="{url}">{E(label)}</a>'
def head(tag,title,copy=''):return f'<div class="head reveal"><span class="eyebrow">{tag}</span><h2>{title}</h2><p>{copy}</p></div>'
def sub(tag,title,copy):return f'<section class="subhero"><span class="eyebrow">{tag}</span><h1>{title}</h1><p>{copy}</p></section>'
def card(k,title,copy,url,action='Ask about this'):
 return f'<article class="card reveal"><a class="visual" href="{url}" aria-label="{E(title,quote=True)}">{img(k)}</a><div class="cardtext"><h3>{title}</h3><p>{copy}</p><a class="textlink" href="{url}">{action}</a></div></article>'
def grid(cards):return '<div class="grid">'+''.join(card(*x) for x in cards)+'</div>'
def media_grid(keys):return '<div class="gallery">'+''.join(f'<a href="{ig+media[k][1]}/" target="_blank" rel="noopener noreferrer">{img(k)}</a>' for k in keys)+'</div>'
def reels(items):
 return '<div class="film-grid">'+''.join(f'<figure class="reel"><iframe src="{ig+key}/embed/" title="{label}" loading="lazy" allow="encrypted-media; picture-in-picture; fullscreen" allowfullscreen></iframe><figcaption><a class="textlink" href="{ig+key}/" target="_blank" rel="noopener">{label} on Instagram</a></figcaption></figure>' for key,label in items)+'</div>'
def doc(key,html):
 links=''.join(f'<a href="{k}.html" {("aria-current=page" if key==k else "")}>{name}</a>' for k,name in pages.items())
 out=f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex, nofollow"><meta name="description" content="An unofficial Chantilly Desserts website concept showcasing cheesecakes, knafeh carts, and wedding favours in Sri Lanka."><title>{pages[key]} | Chantilly Desserts</title><link rel="stylesheet" href="assets/atelier.css"><script src="assets/app.js" defer></script></head>
<body><a class="sr" href="#main">Skip to content</a><header class="nav"><div class="wrap"><a class="brand" href="index.html">Chantilly</a><button class="nbtn" aria-expanded="false" aria-controls="navlinks">Menu</button><nav class="links" id="navlinks" aria-label="Main">{links}</nav>{btn('Order & book','order.html','gold')}</div></header>
<div class="announce">Cheesecakes · Dessert carts · Wedding favours</div><main id="main">{html}</main>
<footer class="footer"><div class="wrap"><p><a class="brand" href="index.html">Chantilly</a><br>Unofficial website concept. Not operated by Chantilly Desserts.</p><p><a href="{ig}chantilly_desserts/">Instagram & photo credits</a><a href="{wa}">WhatsApp</a><a href="{uber}">Uber Eats</a></p></div></footer>{'' if key=='order' else '<a class="btn dock" href="order.html">WhatsApp enquiry</a>'}</body></html>'''
 (root/f'{key}.html').write_text(out)
def order(value):return 'order.html?type='+quote(value)
desserts=[
 ('cheesecake','Cheesecakes','For a dessert table, a celebration, or a cheesecake just for you.',order('Dessert order')),
 ('knafeh','Knafeh','A crisp golden top and soft centre. Ask about trays and servings.',order('Dessert order')),
 ('cups','Levantine tres leches','A milk-soaked sponge with cardamom and blossom notes.',order('Dessert order')),
 ('cookies','Chocolate chunk cookies','Warm chocolate chunk cookies, baked to order.',order('Dessert order')),
 ('tiramisu','Tiramisu','Layers of coffee, soft biscuits, and cream. Ask about availability.',order('Dessert order')),
 ('signature','Celebration cakes','Discuss flavours, servings, and the occasion with Chantilly.',order('Dessert order')),
]
events=[
 ('knafeh','Knafeh on Wheels','Bring Chantilly’s signature knafeh cart to your wedding, party, or event.',order('Knafeh cart'),'Enquire about the cart'),
 ('cheesecake','Build your own cheesecake','Let guests choose their own combinations at a live dessert station.',order('Cheesecake cart'),'Enquire about the cart'),
 ('cups','Wedding favours','Send guests home with a dessert, or serve Levantine tres leches cups at the event.',order('Wedding favours'),'Ask about favours')]
home=f'''<section class="hero"><picture class="hero-media"><source media="(max-width: 640px)" srcset="assets/hero-mobile.webp"><img src="assets/hero.webp" alt="{media['hero'][0]}" fetchpriority="high" width="2100" height="1193"></picture><div class="copy"><div class="eyebrow">Desserts & celebrations · Sri Lanka</div><h1>Not your average<br><em>dessert.</em></h1><p>Cheesecakes, golden knafeh, and interactive dessert carts for the moments worth celebrating.</p><div class="actions">{btn('Explore desserts','menu.html','gold')}{btn('Book a cart','events.html','ghost')}</div></div><button class="motion" type="button">Pause motion</button></section>
<div class="ticker caps"><span>Golden knafeh</span><span>Build your own cheesecake</span><span>Wedding favours</span><span>Dessert carts</span></div>
<section class="section"><div class="wrap">{head('The dessert table','Start with something sweet.','Chantilly’s knafeh, cheesecakes and milk-soaked sponge, all in one place.')}{grid(desserts[:3])}</div></section>
<section class="section dark"><div class="wrap split reveal">{img('weddings')}<div><div class="eyebrow">The Chantilly cart</div><h2>Let dessert be part of the party.</h2><p>A live dessert cart turns the sweet course into something guests can do together. Explore knafeh, build-your-own cheesecake, and wedding favours.</p>{btn('Explore events','events.html','gold')}</div></div></section>
<section class="section"><div class="wrap">{head('From @chantilly_desserts','A closer look.','Desserts, cart setups, and a little of what goes on behind the scenes.')}{media_grid(['layers','cookies','tiramisu','signature','pudding','showcase'])}<p style="text-align:center">{btn('See the full gallery','gallery.html')}</p></div></section>
<section class="section paper"><div class="wrap">{head('From the reels','The cart in action.')}{reels([('reel/DVsgWfljGqQ','Knafeh on Wheels'),('reel/DfCn0nqTi5p','A pre-wedding dessert table')])}</div></section>'''
doc('index',home)
doc('menu',sub('The dessert menu','Something sweet.','Explore a selection from Chantilly. For availability, flavours, and quotes, ask on WhatsApp.')+f'<section class="section"><div class="wrap">{grid(desserts)}<p style="text-align:center"><a class="textlink" href="{uber}">See the Dehiwala menu on Uber Eats</a></p></div></section>')
doc('events',sub('Weddings & private events','Dessert, served live.','Interactive dessert carts and individually portioned favours for weddings, engagements, and private celebrations.')+f'<section class="section"><div class="wrap">{grid(events)}</div></section><section class="section dark"><div class="wrap split reveal">{img("weddings")}<div><div class="eyebrow">Planning a celebration?</div><h2>Start with a date and a guest count.</h2><p>Tell Chantilly where you’re celebrating and which dessert experience you’d like. They can confirm availability and talk through your options.</p>{btn("Check your date",order("Event enquiry"),"gold")}</div></div></section>')
doc('gallery',sub('The Chantilly edit','From the dessert table.','Photos and reels from Chantilly’s public Instagram.')+f'<section class="section"><div class="wrap">{media_grid(list(media))}</div></section><section class="section paper"><div class="wrap">{head("In motion","Go behind the cart.")}{reels([("reel/DcXbwEjIfxW","Build your own cheesecake"),("reel/DfCn0nqTi5p","Pre-wedding dessert carts")])}</div></section>')
doc('order',sub('Order & book','Tell us what you’re planning.','Prepare an enquiry, then send it directly to Chantilly on WhatsApp.')+f'''<section class="section"><div class="wrap form-wrap"><div class="panel"><h2>Your enquiry</h2><form id="request"><div class="fields">
<label>Name<input name="name" required maxlength="80" autocomplete="name" pattern=".*[^ ].*"></label>
<label>What are you looking for?<select name="type" required><option value="">Choose one</option>{''.join(f'<option>{x}</option>' for x in ['Dessert order','Knafeh cart','Cheesecake cart','Wedding favours','Event enquiry'])}</select></label>
<label>Order or event date<input type="date" name="date" required></label>
<label>Servings or guests<input type="number" name="guests" required min="1" max="9999" step="1" inputmode="numeric"></label>
<label class="wide">Venue, flavour, or other details<textarea maxlength="500" rows="4" name="notes"></textarea></label></div>
<div class="form-submit"><button class="btn" type="submit">Preview enquiry</button></div><p>Nothing is sent automatically. Chantilly confirms availability and pricing directly.</p>
<pre class="draft" id="draft" hidden tabindex="-1" aria-live="polite"></pre><a class="btn" id="whatsapp" target="_blank" rel="noopener noreferrer" hidden>Open WhatsApp</a></form></div>
<aside class="panel"><h3>Find Chantilly</h3><p>Kalubowila, Dehiwala<br><a class="textlink" href="{wa}">074 205 3520 on WhatsApp</a></p><iframe class="map" loading="lazy" title="Map of the Chantilly Desserts Dehiwala listing" src="https://maps.google.com/maps?q=87%2F2%20Thennakoon%20Mawatha%2C%20Kalubowila%2C%20Dehiwala%2C%20Sri%20Lanka&amp;z=15&amp;output=embed"></iframe><p><a class="textlink" href="{map_url}">Open in Google Maps</a></p><small>Listing address only. Confirm pickup directly before visiting.</small></aside></div></section>''')
