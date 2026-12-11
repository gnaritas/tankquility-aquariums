#!/usr/bin/env python3
# Tankquility Aquariums (Great Bend KS) — page generator, template-v2, 2026-12-10 (t_9521c673)
# Facts ONLY from card t_9521c673 verified-facts + the two greatbendpost.com press pieces.
import os

ORIGIN = "https://tankquility-aquariums-demo.up.railway.app"
NAME = "Tankquility Aquariums"
ADDR = "1207 Main Street, Great Bend, KS 67530"
PHONE = "785-760-4303"
PHONE_HREF = "tel:+17857604303"
FB = "https://www.facebook.com/p/Tankquility-Aquariums-61579770239787/"
GEO = "38.3634913,-98.7652372"
MAP = "https://www.google.com/maps?q=" + "1207+Main+Street,+Great+Bend,+KS&output=embed"
BUILT = "<!-- BUILT-2026-12-10 -->"

HOURS = [
    ("Monday", "Closed"),
    ("Tuesday", "12:00 PM – 6:00 PM"),
    ("Wednesday", "12:00 PM – 6:00 PM"),
    ("Thursday", "12:00 PM – 6:00 PM"),
    ("Friday", "12:00 PM – 6:00 PM"),
    ("Saturday", "10:00 AM – 6:00 PM"),
    ("Sunday", "1:00 PM – 5:00 PM"),
]
OPENING_LD = ",".join([
    '{"@type":"OpeningHoursSpecification","dayOfWeek":["Tuesday","Wednesday","Thursday","Friday"],"opens":"12:00","closes":"18:00"}',
    '{"@type":"OpeningHoursSpecification","dayOfWeek":"Saturday","opens":"10:00","closes":"18:00"}',
    '{"@type":"OpeningHoursSpecification","dayOfWeek":"Sunday","opens":"13:00","closes":"17:00"}',
])

def head(title, desc, path, extra_ld=""):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="noindex, nofollow">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="{ORIGIN}{path}">
<meta property="og:image" content="{ORIGIN}/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{ORIGIN}{path}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/style.css">
{extra_ld}</head>
'''

def nav(active):
    items = [("Home","/"),("Our Story","/about"),("Fish &amp; Supplies","/shop"),("Services","/services"),("Visit","/contact")]
    parts = []
    for t, h in items:
        attrs = ' aria-current="page" class="on"' if h == active else ""
        parts.append('<a href="' + h + '"' + attrs + '>' + t + '</a>')
    links = "".join(parts)
    return f'''<header class="top">
<div class="wrap topwrap">
  <a class="brand" href="/"><span class="brandmark" aria-hidden="true">◍</span> Tankquility <em>Aquariums</em></a>
  <nav class="nav" aria-label="Main">{links}</nav>
  <a class="btn btn-call" href="{PHONE_HREF}">Call {PHONE}</a>
</div>
</header>
'''

FOOT = f'''<footer class="foot">
<div class="wrap footgrid">
  <div>
    <p class="footbrand">Tankquility Aquariums</p>
    <p class="footline">Aquarium pet store · 1207 Main Street<br>Great Bend, KS 67530</p>
    <p class="footline"><a href="{PHONE_HREF}">{PHONE}</a> · <a href="{FB}">Facebook</a></p>
  </div>
  <div>
    <p class="foothead">Hours</p>
    <p class="footline">Tue–Fri 12–6 · Sat 10–6 · Sun 1–5<br>Monday: closed</p>
  </div>
  <div>
    <p class="foothead">On this site</p>
    <p class="footline"><a href="/shop">Fish &amp; supplies</a><br><a href="/services">Installation &amp; care</a><br><a href="/contact">Visit or call</a><br><a href="/privacy">Privacy</a></p>
  </div>
</div>
<p class="footline copy">© 2026 Tankquility Aquariums · Great Bend, Kansas</p>
</footer>
</body>
</html>
'''

def hours_table():
    rows = "".join(f'<tr><th scope="row">{d}</th><td>{h}</td></tr>' for d, h in HOURS)
    return f'<table class="hours"><caption>Store hours</caption><tbody>{rows}</tbody></table>'

def mapbox(title):
    return f'<div class="mapbox"><iframe title="{title}" src="{MAP}" loading="eager" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe></div>'

# ---------- JSON-LD ----------
LD_STORE = f'''<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"PetStore","@id":"{ORIGIN}/#store",
"name":"Tankquility Aquariums","description":"Aquarium pet store in Great Bend, Kansas — live freshwater fish, tanks and aquarium supplies, custom installations and maintenance.",
"telephone":"{PHONE}","address":{{"@type":"PostalAddress","streetAddress":"1207 Main Street","addressLocality":"Great Bend","addressRegion":"KS","postalCode":"67530","addressCountry":"US"}},
"geo":{{"@type":"GeoCoordinates","latitude":38.3634913,"longitude":-98.7652372}},
"url":"{ORIGIN}/","openingHoursSpecification":[{OPENING_LD}],"priceRange":"$$"}}
</script>'''

def ld_service(name, desc):
    return f'''<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"Service","name":"{name}","description":"{desc}",
"provider":{{"@id":"{ORIGIN}/#store"}},"areaServed":{{"@type":"City","name":"Great Bend","in":"KS"}}}}
</script>'''

def ld_breadcrumb(crumb_list):
    items = "".join(f',{{"@type":"ListItem","position":{i},"name":"{n}","item":"{ORIGIN}{u}"}}' for i,(n,u) in enumerate(crumb_list,1))
    return f'''<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{items[1:]}]}}
</script>'''

def ld_faq(pairs):
    qa = ",".join('{"@type":"Question","name":"%s","acceptedAnswer":{"@type":"Answer","text":"%s"}}' % (q.replace('"','\\"'), a.replace('"','\\"')) for q,a in pairs)
    return f'''<script type="application/ld+json">
{{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{qa}]}}
</script>'''

P = {}

# ================= HOME =================
P["index.html"] = (head(
    "Aquarium Shop &amp; Pet Store — Tankquility Aquariums, Great Bend KS",
    "Tankquility Aquariums is Great Bend's aquarium pet store: about 80 tanks with nearly 100 species of fish, plus tanks, lights, heaters, filters, pumps and water conditioners on 1207 Main Street.",
    "/", LD_STORE + ld_breadcrumb([("Home","/")]))
+ f'''<body>
<a class="skip" href="#main">Skip to content</a>
{nav("/")}
<main id="main">
<section class="hero">
  <div class="wrap herogrid">
    <div>
      <p class="kicker">Great Bend, Kansas · opened August 2026</p>
      <h1>Eighty tanks.<br>Nearly a hundred species.<br>One Main Street shopfront.</h1>
      <p class="lede">Tankquility Aquariums is a specialty aquarium shop for Great Bend — familiar aquarium favorites and species you won't usually find around here, plus everything you need to build a complete setup, from your first tank to your fiftieth.</p>
      <p class="ctas"><a class="btn" href="/shop">See the fish &amp; supplies</a> <a class="btn btn-ghost" href="/contact">Plan a visit</a></p>
    </div>
    <div class="tankglass" aria-hidden="true">
      <span class="bub b1"></span><span class="bub b2"></span><span class="bub b3"></span><span class="bub b4"></span>
      <svg viewBox="0 0 200 120" class="fishart" role="img" aria-label="Stylized aquarium fish">
        <ellipse cx="95" cy="60" rx="52" ry="26" fill="#46b3a6"/>
        <path d="M147 60 L185 38 L178 60 L185 82 Z" fill="#2e8d84"/>
        <circle cx="62" cy="54" r="5" fill="#0c2f36"/>
        <path d="M85 36 q14 -14 30 -6 q-8 12 -30 6z" fill="#e2725b" opacity=".85"/>
        <path d="M92 88 q10 12 24 8 q-4 -12 -24 -8z" fill="#e2725b" opacity=".7"/>
      </svg>
    </div>
  </div>
</section>

<section class="strip"><div class="wrap stats">
  <div><b>~80</b><span>tanks in the shop</span></div>
  <div><b>~100</b><span>species of fish</span></div>
  <div><b>2026</b><span>opened August, on Main Street</span></div>
</div></section>

<section class="sect"><div class="wrap">
  <h2>What you'll find inside</h2>
  <div class="cards3">
    <article class="card"><h3>Live fish</h3><p>Aquatic species kept on display across some eighty tanks — African cichlids among them, and species not commonly available in the area. Saltwater is planned for after the new year.</p><p><a class="more" href="/shop">Browse the shop →</a></p></article>
    <article class="card"><h3>Tanks &amp; equipment</h3><p>Tanks, lights, heaters, filters, pumps and water conditioners — the hardware a working aquarium runs on, picked out with you for the fish you actually want.</p><p><a class="more" href="/shop">See supplies →</a></p></article>
    <article class="card"><h3>Installations &amp; care</h3><p>Custom aquarium installations and ongoing maintenance for medical and dental offices and larger homes — we build it, stock it, and keep it running.</p><p><a class="more" href="/services">See services →</a></p></article>
  </div>
</div></section>

<section class="sect sect-alt"><div class="wrap split">
  <div>
    <h2>A lifelong hobby, opened up to the town</h2>
    <p>Brad Fanshier has kept fish for decades — he worked in a fish store and garden center while attending Kansas State University in the 1980s, long before it became the shop on Main Street. After renovating the building, Tankquility Aquariums opened its doors on August 20, 2026, and the Great Bend Chamber of Commerce joined the ribbon cutting on November 19.</p>
    <p><a class="btn btn-ghost" href="/about">Read the full story</a></p>
  </div>
  <div>{hours_table()}</div>
</div></section>

<section class="sect"><div class="wrap">
  <h2>Come see it in person</h2>
  <p class="lede">1207 Main Street, Great Bend. Open Tuesday through Friday noon to six, Saturday ten to six, Sunday one to five. Or call <a href="{PHONE_HREF}">{PHONE}</a> and we'll tell you what's swimming.</p>
  {mapbox("Map showing Tankquility Aquariums at 1207 Main Street, Great Bend, KS")}
</div></section>
</main>
{FOOT}''')

# ================= ABOUT =================
P["about.html"] = (head(
    "Our Story — Tankquility Aquariums, Great Bend KS",
    "How Brad and Danelle Fanshier turned a decades-long fishkeeping dream into Tankquility Aquariums on Main Street in Great Bend, Kansas — and why the shop's first Cookie Contest entry won first place.",
    "/about", ld_breadcrumb([("Home","/"),("Our Story","/about")]))
+ f'''<body>
<a class="skip" href="#main">Skip to content</a>
{nav("/about")}
<main id="main">
<section class="pagehead"><div class="wrap">
  <p class="kicker">Our story</p>
  <h1>From a Kansas State fish-counter dream to Main Street</h1>
</div></section>

<section class="sect"><div class="wrap prose">
  <p class="lede">Tankquility Aquariums is the work of Brad and Danelle Fanshier — and for Brad, owning a fish store had been a dream for decades.</p>
  <p>Back in the 1980s, Brad worked in a fish store and garden center while attending Kansas State University. Careers in journalism, newspaper technology, farming and seed sales followed — but the fish never really left. "It just felt like the time was right if I was ever going to take this opportunity," he says, about the decision to open the shop.</p>
  <p>The building on Main Street got renovated, and on <strong>August 20, 2026</strong>, Tankquility Aquariums opened. By November, the shop had about eighty tanks holding roughly a hundred species of fish — African cichlids among them — chosen to offer both familiar aquarium favorites and species not commonly available in the area, along with the supplies customers need to create complete aquarium setups. The Great Bend Chamber of Commerce joined the ribbon cutting on November 19, 2026.</p>
  <h2>First place, fish-shaped cookie</h2>
  <p>In the shop's first year it also entered — and won — the Great Bend Cookie Contest. Brad's fish-shaped soft sugar cookie took first place on November 28 with 36 votes, in a contest where 240 judges raised $1,200 for the Community Food Bank of Barton County. The shape came after experimentation: a couple of tablespoons of cornstarch in the dough, and custom 3D-printed fish cutters borrowed from friends. Nearly 250 cookies came out of the oven over the Thanksgiving holiday.</p>
  <blockquote>"Whatever you are doing, have fun with it. If you can make other people happy, make other people smile, then that's a bonus. I just want people to be happy, and fish make me happy. I hope they make my customers happy, too."</blockquote>
  <p class="sig">— Brad Fanshier, Tankquility Aquariums</p>
  <p><a class="btn" href="/contact">Come say hi on Main Street</a></p>
</div></section>
</main>
{FOOT}''')

# ================= SHOP =================
P["shop.html"] = (head(
    "Fish, Tanks &amp; Aquarium Supplies — Tankquility Aquariums, Great Bend KS",
    "Live freshwater fish including African cichlids, plus tanks, lights, heaters, filters, pumps and water conditioners at Tankquility Aquariums in Great Bend, Kansas. Saltwater planned after the new year.",
    "/shop", ld_breadcrumb([("Home","/"),("Fish &amp; Supplies","/shop")]))
+ f'''<body>
<a class="skip" href="#main">Skip to content</a>
{nav("/shop")}
<main id="main">
<section class="pagehead"><div class="wrap">
  <p class="kicker">Fish &amp; supplies</p>
  <h1>Everything a working aquarium runs on</h1>
  <p class="lede">Live fish on display across about eighty tanks, and the hardware to take them home — picked out with you, for the tank you're actually building.</p>
</div></section>

<section class="sect"><div class="wrap">
  <div class="cards2">
    <article class="card wide">
      <h2>Live fish</h2>
      <p>Roughly a hundred species of freshwater fish share the shop's tanks — <strong>African cichlids</strong> among them — chosen to offer both familiar aquarium favorites and species not commonly available in the area. Whether you're a family considering a first tank or a collector looking for a particular fish, the display walls are worth an afternoon.</p>
      <p class="note">Saltwater is planned for after the new year — ask what's coming.</p>
    </article>
    <article class="card">
      <h2>Tanks</h2>
      <p>Tanks for the first setup on a desk or the big room-filler you've been sketching. Tell Brad what you're dreaming of; he'll point you at the right glass.</p>
    </article>
    <article class="card">
      <h2>Lights &amp; heaters</h2>
      <p>The two most-asked-for upgrades in any tank: light that makes the fish color pop, and heat that holds steady.</p>
    </article>
    <article class="card">
      <h2>Filters &amp; pumps</h2>
      <p>Water moves, water lives. Filtration and pump hardware matched to the tank, not guessed.</p>
    </article>
    <article class="card">
      <h2>Water conditioners</h2>
      <p>The unglamorous essential — prepared water is happy water. Stocked for every tank size.</p>
    </article>
  </div>
  <p class="cta-line">Not sure what your tank needs? <a href="/contact">Call {PHONE}</a> or stop in — that's what the counter is for.</p>
</div></section>
</main>
{FOOT}''')

# ================= SERVICES =================
P["services.html"] = (head(
    "Aquarium Installation &amp; Care — Tankquility Aquariums, Great Bend KS",
    "Custom aquarium installations and ongoing maintenance from Tankquility Aquariums in Great Bend, Kansas — for medical and dental offices, larger homes, and serious hobbyists.",
    "/services", ld_breadcrumb([("Home","/"),("Services","/services")])
    + ld_service("Custom aquarium installations", "Custom aquarium installation and maintenance for medical and dental offices and larger homes, by Tankquility Aquariums of Great Bend, Kansas.")
    + ld_service("Aquarium maintenance", "Ongoing aquarium maintenance and care visits from Tankquility Aquariums in Great Bend, Kansas.")
    + ld_faq([
        ("Do you install aquariums in offices?", "Yes — Tankquility Aquariums does custom installations for medical and dental offices and larger homes, and can keep them maintained after the install."),
        ("Do you carry saltwater fish?", "Saltwater is planned for after the new year; today's shop is freshwater across roughly eighty tanks."),
      ]))
+ f'''<body>
<a class="skip" href="#main">Skip to content</a>
{nav("/services")}
<main id="main">
<section class="pagehead"><div class="wrap">
  <p class="kicker">Services</p>
  <h1>We build it. We stock it. We keep it running.</h1>
  <p class="lede">An aquarium is a piece of equipment with a heartbeat. Tankquility handles the whole lifecycle — from the first tank on a reception desk to the maintenance visit that keeps it clear.</p>
</div></section>

<section class="sect"><div class="wrap">
  <div class="cards2">
    <article class="card">
      <h2>Office aquarium installations</h2>
      <p>Custom installations for <strong>medical and dental offices</strong> — a waiting-room tank that calms the room and gives everyone something peaceful to watch. Sized, planted, stocked and delivered as a complete setup.</p>
      <p><a class="more" href="/office-aquarium-installation-great-bend">How it works →</a></p>
    </article>
    <article class="card">
      <h2>Larger-home installations</h2>
      <p>The big one — the room-filler, the wall, the statement piece. Custom installations for larger homes, planned around the space and the species you want in it.</p>
      <p><a class="more" href="/office-aquarium-installation-great-bend">Talk it through →</a></p>
    </article>
    <article class="card">
      <h2>Ongoing maintenance</h2>
      <p>Tanks need care the same way cars need oil changes. Scheduled maintenance keeps water clear, hardware healthy and fish thriving — for offices and homes alike.</p>
      <p><a class="more" href="/aquarium-maintenance-great-bend">Care plans →</a></p>
    </article>
    <article class="card">
      <h2>Complete setups &amp; advice</h2>
      <p>First tank? fiftieth? The counter stocks tanks, lights, heaters, filters, pumps and water conditioners — and years of keeping fish behind every recommendation.</p>
      <p><a class="more" href="/shop">Browse supplies →</a></p>
    </article>
  </div>
</div></section>

<section class="sect sect-alt"><div class="wrap">
  <h2>Saltwater, on the horizon</h2>
  <p class="lede">Tankquility is a freshwater shop today — roughly a hundred species across eighty tanks — with <strong>saltwater planned for after the new year</strong>. Ask at the counter what's on the way.</p>
  <p><a class="btn" href="/contact">Start the conversation</a></p>
</div></section>
</main>
{FOOT}''')

# ================= DETAIL: OFFICE INSTALL =================
P["office-aquarium-installation-great-bend.html"] = (head(
    "Office Aquarium Installation — Tankquility Aquariums, Great Bend KS",
    "Custom aquarium installation for medical and dental offices and larger homes in Great Bend, Kansas — sized, stocked, delivered and kept running by Tankquility Aquariums.",
    "/office-aquarium-installation-great-bend", ld_breadcrumb([("Home","/"),("Services","/services"),("Office &amp; home installations","/office-aquarium-installation-great-bend")])
    + ld_service("Office & home aquarium installation", "Custom aquarium installation for medical and dental offices and larger homes in Great Bend, Kansas, by Tankquility Aquariums."))
+ f'''<body>
<a class="skip" href="#main">Skip to content</a>
{nav("/services")}
<main id="main">
<section class="pagehead"><div class="wrap">
  <p class="kicker">Service detail</p>
  <h1>Office &amp; home aquarium installations, Great Bend</h1>
  <p class="lede">Tankquility Aquariums builds custom aquariums for <strong>medical and dental offices</strong> and <strong>larger homes</strong> — complete setups, installed and stocked, with maintenance available after.</p>
</div></section>

<section class="sect"><div class="wrap prose">
  <h2>Why a tank in the waiting room</h2>
  <p>A waiting room with moving water in it is a different room. Patients settle, kids stop asking "how much longer," and the aquarium becomes the thing everybody comments on. It's the oldest trick in the calming room, and it still works.</p>
  <h2>How an installation works</h2>
  <ol class="steps">
    <li><strong>Talk it through.</strong> Call <a href="{PHONE_HREF}">{PHONE}</a> or stop in at 1207 Main Street. Office or home, size, species, look — Brad has installed enough to ask the right questions fast.</li>
    <li><strong>Get the spec.</strong> Tank, stand, light, filtration, pump, stock — a complete setup planned as one system, not a parts pile.</li>
    <li><strong>We build and stock it.</strong> Installation done by the shop that keeps the fish, the water and the hardware under one roof.</li>
    <li><strong>Keep it running.</strong> Ongoing maintenance is available after install — see <a href="/aquarium-maintenance-great-bend">care service</a>.</li>
  </ol>
  <h2>What we stock for it</h2>
  <p>Tanks, lights, heaters, filters, pumps and water conditioners, plus live freshwater fish across roughly a hundred species — African cichlids among them. Saltwater is planned for after the new year.</p>
  <p><a class="btn" href="/contact">Ask about an installation</a></p>
</div></section>
</main>
{FOOT}''')

# ================= DETAIL: MAINTENANCE =================
P["aquarium-maintenance-great-bend.html"] = (head(
    "Aquarium Maintenance &amp; Care — Tankquility Aquariums, Great Bend KS",
    "Ongoing aquarium maintenance for offices and homes in Great Bend, Kansas — water care, hardware checks and stocked supplies from Tankquility Aquariums.",
    "/aquarium-maintenance-great-bend", ld_breadcrumb([("Home","/"),("Services","/services"),("Maintenance &amp; care","/aquarium-maintenance-great-bend")])
    + ld_service("Aquarium maintenance & care", "Scheduled aquarium maintenance for medical and dental offices and larger homes in Great Bend, Kansas, by Tankquility Aquariums."))
+ f'''<body>
<a class="skip" href="#main">Skip to content</a>
{nav("/services")}
<main id="main">
<section class="pagehead"><div class="wrap">
  <p class="kicker">Service detail</p>
  <h1>Aquarium maintenance &amp; care, Great Bend</h1>
  <p class="lede">An installed tank is a commitment with fins. Tankquility Aquariums keeps office and home aquariums healthy — water, hardware, fish — on a schedule that fits the space.</p>
</div></section>

<section class="sect"><div class="wrap prose">
  <h2>What a maintenance visit covers</h2>
  <ul class="ticks">
    <li>Water care — testing, conditioning and the chemistry a tank actually runs on</li>
    <li>Hardware checks — filters, pumps, lights and heaters doing their jobs</li>
    <li>Fish health — what's thriving, what needs a look, what's coming next</li>
    <li>Stock-ups — supplies replenished while we're there</li>
  </ul>
  <h2>Who it's for</h2>
  <p><strong>Medical and dental offices</strong> that installed a waiting-room tank and want it to stay picture-perfect between visits. <strong>Larger homes</strong> with a statement aquarium that deserves more than a weekend warrior. And hobbyists who'd rather spend their Saturday watching fish than scrubbing glass.</p>
  <h2>One shop, whole lifecycle</h2>
  <p>Installations and maintenance come from the same crew at 1207 Main Street — the shop that stocked your tank also keeps it running. No hand-offs, no guessing who did what.</p>
  <p><a class="btn" href="/contact">Set up a care schedule</a></p>
</div></section>
</main>
{FOOT}''')

# ================= CONTACT =================
P["contact.html"] = (head(
    "Visit, Call or Write — Tankquility Aquariums, Great Bend KS",
    "Visit Tankquility Aquariums at 1207 Main Street, Great Bend, KS. Call 785-760-4303 or send a note — hours, map and contact form.",
    "/contact", ld_breadcrumb([("Home","/"),("Visit","/contact")]))
+ f'''<body>
<a class="skip" href="#main">Skip to content</a>
{nav("/contact")}
<main id="main">
<section class="pagehead"><div class="wrap">
  <p class="kicker">Visit</p>
  <h1>1207 Main Street. Come see what's swimming.</h1>
</div></section>

<section class="sect"><div class="wrap split">
  <div>
    <h2>Find us</h2>
    <p class="lede">Tankquility Aquariums<br>1207 Main Street<br>Great Bend, KS 67530</p>
    <p><a class="btn btn-call" href="{PHONE_HREF}">Call {PHONE}</a></p>
    {hours_table()}
    <p class="note">Also on <a href="{FB}">Facebook</a> — that's where the shop posts, and where we'll keep pointing new arrivals.</p>
  </div>
  <div>
    <h2>Send a note</h2>
    <form class="cform" method="post" action="/contact">
      <label>Name <input type="text" name="name" required maxlength="120"></label>
      <label>Phone <input type="tel" name="phone" maxlength="60"></label>
      <label>Email <input type="email" name="email" maxlength="120"></label>
      <label>What can we help you with? <textarea name="message" rows="5" required maxlength="4000" placeholder="First tank, office installation, maintenance, a specific fish…"></textarea></label>
      <button class="btn" type="submit">Send it</button>
      <p class="tiny">Your note goes straight to the shop. No newsletters, no runaround.</p>
    </form>
  </div>
</div></section>

<section class="sect sect-alt"><div class="wrap">
  {mapbox("Map showing Tankquility Aquariums at 1207 Main Street, Great Bend, KS")}
</div></section>
</main>
{FOOT}''')

# ================= PRIVACY =================
P["privacy.html"] = (head(
    "Privacy — Tankquility Aquariums, Great Bend KS",
    "How Tankquility Aquariums handles the information you send through this site's contact form.",
    "/privacy", ld_breadcrumb([("Home","/"),("Privacy","/privacy")]))
+ f'''<body>
<a class="skip" href="#main">Skip to content</a>
{nav("/privacy")}
<main id="main">
<section class="pagehead"><div class="wrap"><h1>Privacy, plainly</h1></div></section>
<section class="sect"><div class="wrap prose">
  <p>This site has one form. If you use it, we receive the fields you fill in: your name, phone number (optional), email address (optional), and your message. That information goes to the shop so Tankquility can answer you — nothing else is collected, and it isn't sold or shared.</p>
  <p>This site sets no cookies and runs no third-party advertising trackers. Email addresses you provide are used to reply to you and are not added to any mailing list.</p>
  <p>Questions? Call <a href="{PHONE_HREF}">{PHONE}</a> or ask at the counter at 1207 Main Street, Great Bend, KS.</p>
</div></section>
</main>
{FOOT}''')

# ================= THANKS =================
P["thanks.html"] = (head(
    "Thank You — Tankquility Aquariums",
    "Your note is on its way to Tankquility Aquariums in Great Bend, Kansas.",
    "/thanks")
+ f'''<body>
<a class="skip" href="#main">Skip to content</a>
{nav("/")}
<main id="main">
<section class="sect"><div class="wrap prose center">
  <h1>Thank you — your note is in.</h1>
  <p class="lede">It goes straight to the shop at 1207 Main Street. If it's urgent, call <a href="{PHONE_HREF}">{PHONE}</a> — the phone gets answered faster than the inbox on busy days.</p>
  <p><a class="btn" href="/">Back to the shop</a></p>
</div></section>
</main>
{FOOT}''')

# ================= 404 =================
P["404.html"] = (head(
    "Page Not Found — Tankquility Aquariums",
    "That page isn't here — head back to Tankquility Aquariums in Great Bend, Kansas.",
    "/404")
+ f'''<body>
<a class="skip" href="#main">Skip to content</a>
{nav("/")}
<main id="main">
<section class="sect"><div class="wrap prose center">
  <h1>This page went school.</h1>
  <p class="lede">We couldn't find what you were looking for. The fish, though, are exactly where they always are.</p>
  <p><a class="btn" href="/">Back to Tankquility Aquariums</a></p>
</div></section>
</main>
{FOOT}''')

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "public")
os.makedirs(out, exist_ok=True)
for fn, body in P.items():
    with open(os.path.join(out, fn), "w") as f:
        f.write(BUILT + "\n" + body)
    print("wrote", fn, len(body))

# sitemap
urls = ["/", "/about", "/shop", "/services", "/office-aquarium-installation-great-bend",
        "/aquarium-maintenance-great-bend", "/contact", "/privacy"]
sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
for u in urls:
    sm += f"  <url><loc>{ORIGIN}{u}</loc></url>\n"
sm += "</urlset>\n"
open(os.path.join(out, "sitemap.xml"), "w").write(sm)
print("wrote sitemap.xml")

open(os.path.join(out, "robots.txt"), "w").write(
    "User-agent: *\nAllow: /\nSitemap: " + ORIGIN + "/sitemap.xml\n")
print("wrote robots.txt")
print("DONE", len(P), "pages")
