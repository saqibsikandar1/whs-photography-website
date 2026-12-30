"""Builds the static multi-page site into the repo root.
Run from the repo root:  python tools/build.py
Edit copy/stories in tools/content.py, shared layout here."""
import json, os, html
from content import STORIES

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAN = json.load(open(os.path.join(ROOT, "tools", "img_manifest.json")))
E = html.escape
PHONE, PHONE_TEL, EMAIL = "+1 469-234-1819", "+14692341819", "wajahearts@gmail.com"
IG = "https://www.instagram.com/wajahearts"
# Link previews (WhatsApp etc.) need an absolute URL. Rename the file when the picture changes: apps cache it.
SHARE_IMG = "https://wajahearts.com/img/share-logo.jpg"
NAV = [("/portfolio", "Photography"), ("/films", "Films"), ("/services", "Services"), ("/about", "About"), ("/contact", "Contact Us")]
IG_SVG = '<svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.6" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.4" cy="6.6" r="1" fill="currentColor" stroke="none"/></svg>'


def src(key, big=False):
    """URL for a photo. Hi-res photos have a -sm variant for thumbnails."""
    m = MAN[key]
    if m["hi"] and not big:
        return f"/img/p/{key}-sm.webp"
    return f"/img/p/{key}.webp"


def full(key):
    return f"/img/p/{key}.webp"


def story(slug):
    return next(s for s in STORIES if s["slug"] == slug)


def page(path, title, desc, body, active="", og="mwu04459", body_class=""):
    nav = "\n    ".join(
        f'<a href="{h}"{" aria-current=\"page\"" if h == active else ""}>{t}</a>' for h, t in NAV)
    mnav = "\n  ".join(f'<a href="{h}">{t}</a>' for h, t in NAV)
    fnav = "\n      ".join(f'<a href="{h}">{t}</a>' for h, t in NAV)
    doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="WHS Photography &amp; Films">
<meta property="og:image" content="{SHARE_IMG}">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="WHS Photography &amp; Films logo">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SHARE_IMG}">
<link rel="icon" href="/favicon.png">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Bodoni+Moda:ital,opsz,wght@0,6..96,400;0,6..96,500;1,6..96,400&family=EB+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Playfair+Display:ital,wght@0,400;1,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/styles.css">
</head>
<body class="{body_class}">
<div class="curtain" aria-hidden="true"></div>

<header class="site-header">
  <a href="/" class="brand" aria-label="WHS Photography and Films, home">
    <img src="/img/logo.png" alt="WHS Photography &amp; Films" width="652" height="345">
  </a>
  <nav class="nav" aria-label="Main">
    {nav}
    <a href="{IG}" target="_blank" rel="noopener" class="ig" aria-label="Instagram">{IG_SVG}</a>
    <a href="/contact" class="btn btn-sm">Get In Touch</a>
  </nav>
  <button class="burger" aria-label="Open menu" aria-expanded="false"><span></span><span></span></button>
</header>

<div class="mobile-menu" aria-hidden="true">
  <a href="/">Home</a>
  {mnav}
  <a href="/contact" class="btn">Get In Touch</a>
</div>

<main>
{body}
</main>

<footer class="footer">
  <div class="f-brand">
    <a href="/" aria-label="Home"><img src="/img/logo.png" alt="WHS Photography &amp; Films" loading="lazy"></a>
    <a href="{IG}" target="_blank" rel="noopener" class="ig" aria-label="Instagram @wajahearts">{IG_SVG}<span>@wajahearts</span></a>
  </div>
  <nav class="f-col" aria-label="Footer">
      {fnav}
  </nav>
  <div class="f-col">
    <p>Frisco, TX 75036</p>
    <p>Weddings anywhere</p>
    <a href="tel:{PHONE_TEL}">{PHONE}</a>
    <a href="mailto:{EMAIL}">{EMAIL}</a>
  </div>
  <div class="copy"><span>© <span data-year>2026</span> Wajahearts Photography &amp; Films. All rights reserved.</span><span>Website made by <a href="https://deveters.com" target="_blank" rel="noopener">Deveters LLC</a></span></div>
</footer>

<div class="lightbox" aria-hidden="true" role="dialog" aria-label="Image viewer">
  <button class="lb-close" aria-label="Close">×</button>
  <button class="lb-prev" aria-label="Previous">‹</button>
  <img alt="">
  <button class="lb-next" aria-label="Next">›</button>
  <p class="lb-count" aria-live="polite"></p>
</div>

<script src="/main.js" defer></script>
</body>
</html>
"""
    out = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w").write(doc)
    print("wrote", path)


def page_head(kicker, title_html, lede, extra=""):
    return f"""
<section class="page-head">
  <p class="kicker" data-reveal>{kicker}</p>
  <h1 class="display page-title" data-split>{title_html}</h1>
  <p class="page-lede" data-reveal>{lede}</p>{extra}
</section>"""


def band(key, pos="50% 35%", tone="mono", inner=""):
    return f"""
<section class="band band-{tone}">
  <div class="band-bg" data-bgparallax style="--img:url({full(key)});--pos:{pos}"></div>
  <div class="grain" aria-hidden="true"></div>{inner}
</section>"""


def cta(title_html, text, btn="Get In Touch", href="/contact", key="img-1103", pos="50% 30%"):
    return f"""
<section class="finale">
  <div class="finale-bg" data-bgparallax style="--img:url({full(key)});background-position:{pos}"></div>
  <div class="finale-inner" data-reveal>
    <h2 class="display light finale-title">{title_html}</h2>
    <p>{text}</p>
    <a href="{href}" class="btn">{btn}</a>
  </div>
</section>"""


def story_card(s, i):
    return f"""
    <a class="story" href="/stories/{s['slug']}" data-reveal>
      <span class="story-img"><img src="{src(s['cover'])}" alt="{E(s['title'])}, {E(s['cat'])}" loading="lazy"></span>
      <span class="meta">{E(s['cat'])}</span>
      <span class="story-name">{E(s['title'])}</span>
    </a>"""


FAQ = [
    ("How many photos will we receive?", "On average, you’ll receive between 400 and 800 edited images, depending on the length and coverage of your wedding day."),
    ("Do you offer engagement sessions?", "Yes! Engagement sessions are available as an add-on. It’s a great way to get comfortable in front of the camera before the big day."),
    ("Will all the photos be edited?", "Absolutely. Every image you receive is professionally edited to match our signature style, including color correction, lighting adjustments, and minor retouching."),
    ("Do you travel for destination weddings?", "We love to travel! We’re available for weddings anywhere. Travel fees may apply depending on the location. Contact us for a custom quote."),
    ("What happens if it rains on our wedding day?", "No worries! We’re experienced in working in all weather conditions. We always have backup plans and creative ideas to capture beautiful images, rain or shine."),
]


def faq_html():
    items = "\n    ".join(f"<details data-reveal><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQ)
    return f"""
<section class="faq" id="faq">
  <h2 class="pf" data-reveal>YOUR QUESTIONS, ANSWERED</h2>
  <div class="faq-list">
    {items}
  </div>
</section>"""


SERVICES = ["Wedding Photography", "Wedding Videography", "Photo Editing", "Studio Session"]


# (value used in the form and emails, title, crew, hours, price or None for "ask us", what's included, photo, focus)
PACKAGES = [
    ("Couple Shoot", "Couple <em>shoot</em>", "One photographer, one videographer", 2, "$1,200",
     ["Couple shoot", "All edited photos", "Couple teaser", "One album"], "dsc08568", "50% 85%"),
    ("Couple Shoot + Event", "Couple shoot <em>+ event</em>", "One photographer, one videographer", 4, "$2,000",
     ["Couple shoot", "Event coverage", "All edited photos", "Couple teaser", "Event highlight"], "dsc08723", "50% 30%"),
    ("Complete Coverage", "Complete <em>coverage</em>", "Two photographers, two videographers", 6, "$4,000",
     ["Couple shoot", "Event coverage", "All edited photos", "Couple teaser", "Event highlight", "Full video", "Couple album", "Family album"],
     "tashfeen-dawar", "50% 30%"),
]


def packages_html():
    """Package cards. The button picks the package in the inquiry form (main.js) and scrolls to it."""
    out = []
    for value, title, crew, hours, price, items, key, pos in PACKAGES:
        cost = f"<strong>{price}</strong>" if price else '<strong class="ask">Ask for price</strong>'
        lis = "".join(f"<li>{E(x)}</li>" for x in items)
        out.append(f"""<article class="pkg" data-reveal>
      <div class="pkg-photo"><img src="{src(key)}" srcset="{src(key)} 600w, {full(key)} 1333w" sizes="(max-width:900px) 92vw, 400px" alt="" loading="lazy" style="object-position:{pos}"></div>
      <div class="pkg-body">
        <p class="pkg-hours">{hours} hours</p>
        <h3>{title}</h3>
        <p class="pkg-crew">{crew}</p>
        <ul>{lis}</ul>
        <p class="pkg-price">{cost}</p>
        <a href="#contact" class="btn" data-package="{E(value)}" aria-label="Choose {E(value)}">Choose this package</a>
      </div>
    </article>""")
    return '<div class="pkgs">\n    ' + "\n    ".join(out) + "\n  </div>"


def package_picker():
    opts = "".join(
        f'<label class="pick"><input type="radio" name="package" value="{E(v)}"><span><b>{E(v)}</b><small>{h} hours</small><i>{price or "Ask for price"}</i></span></label>'
        for v, _, _, h, price, *_ in PACKAGES)
    return f"""      <fieldset class="picks">
        <legend>Package</legend>
        {opts}
        <label class="pick"><input type="radio" name="package" value="" checked><span><b>Not sure yet</b><small>Help me choose</small></span></label>
      </fieldset>
"""


def form_html():
    opts = "".join(f"<option>{x}</option>" for x in SERVICES)
    return f"""    <form class="contact-form" id="inquiry" data-reveal novalidate>
      <div class="row">
        <label>Your names<input name="names" required autocomplete="name" placeholder="Your names"></label>
        <label>Email<input name="email" type="email" required autocomplete="email" placeholder="you@email.com"></label>
      </div>
      <div class="row">
        <label>Phone<input name="phone" type="tel" autocomplete="tel" placeholder="(000) 000-0000"></label>
        <label>Wedding date<input name="date" type="date"></label>
      </div>
      <div class="row">
        <label>Venue / city<input name="venue" placeholder="Dallas, TX"></label>
        <label>Service<select name="service"><option value="">Not sure yet</option>{opts}</select></label>
      </div>
{package_picker()}      <label>Tell us about your day<textarea name="message" rows="4" placeholder="Events, guest count, the moments that matter most to you…"></textarea></label>
      <input name="_honey" type="text" tabindex="-1" autocomplete="off" aria-hidden="true" hidden>
      <button class="btn" type="submit">Send Inquiry</button>
      <p class="form-note" role="status" aria-live="polite"></p>
    </form>
"""


OFFER = [  # (title, copy, link text, link, photo effect, photos)
    ("Wedding<br>Photography", "Capturing and documenting every chapter, the complete story of your love in a natural and heart-touching way.",
     "See the photography", "/portfolio", "still", ["dsc07872"]),
    ("Wedding<br>Videography", "We live for the unscripted moments: the happy tears, the uncontrollable laughter, the quiet glances that say everything without a word.",
     "See our films", "/films", "film", ["dsc02145", "dsc02146", "dsc02155", "dsc02165"]),
    ("Photo<br>Editing", "We hand-edit each image to highlight the emotion and beauty of your day, including color correction, lighting adjustments, and minor retouching.",
     "Ask about editing", "/contact?service=Photo+Editing", "edit", ["dsc04186", "dsc04186"]),
    ("Studio<br>Sessions", "Studio sessions and fashion shoots are styled with the same eye for detail.",
     "See fashion shoots", "/stories/fashion-shoots", "glow", ["dsc06691"]),
]


def offer_html():
    """Arched photo panels: one is open at a time on desktop, all are open on phones."""
    out = []
    for i, (title, copy, link, href, fx, pics) in enumerate(OFFER):
        imgs = "".join(
            f'<img src="{full(k)}" srcset="{src(k)} 700w, {full(k)} 1333w" sizes="(max-width:900px) 92vw, 620px" alt="" loading="lazy" decoding="async">'
            for k in pics)
        out.append(f"""<article class="arch arch-{fx}{' on' if i == 0 else ''}" style="--i:{i}">
      <div class="arch-media" aria-hidden="true">{imgs}</div>
      <div class="arch-text">
        <h3><button type="button" aria-expanded="{'true' if i == 0 else 'false'}">{title}</button></h3>
        <div class="arch-more"><div><p>{copy}</p><a href="{href}">{link}</a></div></div>
      </div>
    </article>""")
    return '<div class="arches" data-reveal>\n    ' + "\n    ".join(out) + "\n  </div>"


def home_cards():
    """Selected-wedding cards. Big Drive photos fill a card; small ones are shown as a strip of three."""
    out = []
    for slug, key, pos, trio, name, cat in [
            ("maryam-and-taimur", "dsc08723", "50% 36%", None, None, "Wedding"),
            ("real-weddings", "bakhtbano", "50% 30%", None, "BAKHTBANO", "Fashion Shoot"),
            ("old-school-charm", "dsc08363", "50% 46%", None, None, None),
            ("real-weddings", "tashfeen-dawar", "50% 30%", None, "TASHFEEN&amp;DAWAR", "Cocktail Night"),
            ("fashion-shoots", "dsc05789", "50% 22%", None, None, None),
            ("bride-solos", "dsc08649", "50% 42%", None, None, None),
            ("aidas-shoot", None, None, ["dsc04527", "dsc04540", "dsc04701"], None, None),
            ("real-weddings", "dsc09187", "50% 38%", None, None, None),
            ("mahnum-and-karam", None, None, ["dsc08568", "dsc08708", "dsc08926"], None, None)]:
        st = story(slug)
        if key:
            media = f'<img src="{src(key, True)}" alt="{E(st["alt"])}" loading="lazy" style="object-position:{pos}">'
        else:
            media = '<span class="card-trio">' + "".join(f'<img src="{src(k)}" alt="" loading="lazy">' for k in trio) + "</span>"
        name = name or E(st["title"]).upper().replace(" &amp; ", "&amp;")
        cat = cat or E(st["cat"])
        out.append(f"""<a class="card" href="/stories/{slug}" data-reveal>
      {media}
      <span class="card-title"><small>WHS PHOTOGRAPHY &amp; FILMS</small><strong>{name}</strong><em>{cat}</em></span>
    </a>""")
    return "\n    ".join(out)


# ---------------------------------------------------------------- HOME
def home():
    hero_frames = [("couple-silver", "50% 22%"), ("dsc08178", "50% 62%"), ("dsc08967", "50% 42%"), ("yashal-numair", "50% 55%"), ("mwu04459", "50% 30%"), ("dsc09493", "50% 45%")]
    frames = "\n    ".join(
        f'<div class="frame{" is-on" if i == 0 else ""}" style="--img:url({full(k)});--pos:{p}"></div>' for i, (k, p) in enumerate(hero_frames))
    mosaic_keys = ["dsc05427", "dsc01860", "dsc07928", "dsc07519", "iqra-haider", "dsc04701", "dsc08631",
                   None, "dsc08654", "dsc07340", "dsc02823", "dsc08363", "dsc05675", "tashfeen-dawar", "dsc09020"]
    tiles = []
    for k in mosaic_keys:
        if k is None:
            tiles.append('<a class="tile tile-text" href="/portfolio"><span class="t-small">some of our most</span><span class="t-big">“TIMELESS”</span><span class="t-small">wedding moments</span></a>')
        else:
            tiles.append(f'<button class="tile" data-full="{full(k)}"><img src="{src(k)}" alt="Wedding photograph by WHS" loading="lazy"></button>')
    featured = [story(s) for s in ["maryam-and-taimur", "old-school-charm", "bride-solos", "fashion-shoots"]]
    body = f"""
<section class="hero" aria-label="WHS Photography and Films">
  <div class="hero-frames">
    {frames}
  </div>
  <div class="grain" aria-hidden="true"></div>
  <div class="hero-shade"></div>
  <a href="#approach" class="scroll-cue" aria-label="Scroll down"><span>Scroll</span><i></i></a>
</section>

<section class="approach" id="approach">
  <div class="approach-grid">
    <h2 class="display approach-title" data-reveal>
      <span class="line">TELLING YOUR STORY</span>
      <span class="line"><em>through</em> OUR LENS</span>
    </h2>
    <figure class="ap-img ap-left" data-reveal data-parallax="-0.08"><img src="{src('dsc04832')}" alt="Bride in a sheer veil" loading="lazy"></figure>
    <div class="ap-copy" data-reveal>
      <p>At Wajahearts Photography and Films, we don’t just take photographs. We capture stories, emotions, and the once-in-a-lifetime magic that unfolds on your wedding day. With a deep passion for storytelling and a keen eye for detail, we create timeless, elegant, and heartfelt imagery that reflects the true essence of your love.</p>
      <p>We take the time to get to know you (your personalities, your love story, and your vision) so we can tailor our work to reflect what matters most to you.</p>
      <a href="/about" class="link-arrow">More about us <span>→</span></a>
    </div>
    <figure class="ap-img ap-right" data-reveal data-parallax="0.06"><img src="{src('dsc08139')}" alt="Couple sitting under white stone arches" loading="lazy"></figure>
  </div>
  <ul class="occasions" data-reveal>
    <li>Haldi</li><li>Nikkah</li><li>Baraat</li><li>Reception</li><li>Cocktail Night</li><li>Fashion</li>
  </ul>
</section>

<section class="grid-section" aria-label="Gallery">
  <div class="mosaic">
    {chr(10).join('    ' + t for t in tiles)}
  </div>
</section>

<section class="stories">
  <div class="sec-head" data-reveal><h2 class="pf">FEATURED STORIES</h2><a href="/portfolio" class="link-arrow">View all <span>→</span></a></div>
  <div class="story-row">{''.join(story_card(s, i) for i, s in enumerate(featured))}
  </div>
</section>

<section class="cinema">
  <div class="cinema-bg" data-bgparallax style="--img:url({full('dsc09493')})"></div>
  <div class="grain" aria-hidden="true"></div>
  <div class="cinema-inner" data-reveal>
    <h2 class="display light">SOUL<span class="plus">+</span>CINEMA</h2>
    <p>Every wedding is unique and so are our films. WHS films capture and document every chapter: the complete story of your love, told in a natural and heart-touching way, from the excitement of getting ready to your final dance.</p>
    <a href="/films" class="btn btn-ghost">Our Films</a>
  </div>
</section>

<section class="offer" id="services">
  <h2 class="pf" data-reveal>WHAT WE OFFER</h2>
  <p class="lede" data-reveal>Whether you’re planning a grand wedding, an intimate elopement, or something in between, we provide tailored photography services to match your vision.</p>
  {offer_html()}
  <div class="center"><a href="#contact" class="btn">Book Your Date</a></div>

  <div class="manifesto" data-reveal>
    <p>We believe the best photos come from a real connection. Getting to know you helps us create images that feel true to who you are. We work together with trust, communication, and a shared vision, so you can stay in the moment, knowing every detail is captured beautifully.</p>
    <p>Here are some selected weddings, timeless moments beautifully preserved.</p>
  </div>

  <div class="cards">
    {home_cards()}
  </div>
</section>

<section class="packages" id="packages">
  <h2 class="display small" data-reveal>CHOOSE <em>your</em> PACKAGE</h2>
  <p class="lede" data-reveal>Pick the one that fits your day and we’ll add it to your inquiry.</p>
  {packages_html()}
</section>
<section class="process">
  <h2 class="display small" data-reveal>HOW WE <em>work</em></h2>
  <ol class="steps">
    <li data-reveal><span class="num">I</span><h3>Inquiry &amp; Connection</h3><p>Reach out through our contact form, and we’ll schedule a friendly consultation.</p></li>
    <li data-reveal><span class="num">II</span><h3>Pre-Wedding Planning</h3><p>We work closely with you to create a stress-free photo timeline.</p></li>
    <li data-reveal><span class="num">III</span><h3>Editing &amp; Delivery</h3><p>We hand-edit each image to highlight the emotion and beauty of your day.</p></li>
  </ol>
  <blockquote class="quote" data-reveal>
    <p>“Professional, organized, and incredibly talented. Wajahearts Photography and Films exceeded all our expectations. They captured every little detail and moment without ever feeling intrusive.”</p>
    <cite>Linda &amp; Charles</cite>
  </blockquote>
</section>
{faq_html()}
{cta('<em>Timeless</em><br>KEEPSAKES', 'Let’s make your wedding memories unforgettable. From the first consultation to the final gallery, we make it seamless, joyful, and stress-free.', 'Get Started', '#contact', 'img-1103', '50% 40%')}
<section class="contact" id="contact">
  <div class="contact-intro" data-reveal>
    <h2 class="display small">LET’S TELL <em>your</em> STORY</h2>
    <p>Tell us about your day and we’ll get back to you to schedule a friendly consultation.</p>
    <ul class="contact-lines">
      <li><span>Phone</span><a href="tel:{PHONE_TEL}">{PHONE}</a></li>
      <li><span>Email</span><a href="mailto:{EMAIL}">{EMAIL}</a></li>
      <li><span>Studio</span>Frisco, TX 75036</li>
    </ul>
  </div>
{form_html()}</section>
"""
    page("index.html", "WHS Photography & Films | Wajahearts Wedding Photography, Frisco TX",
         "Wajahearts Photography and Films (WHS). Timeless, elegant wedding photography and films from Frisco, Texas, for weddings anywhere.",
         body, "", "mwu04459", "is-home")


# ---------------------------------------------------------------- PORTFOLIO
def portfolio():
    cats = []
    for s in STORIES:
        if s["cat"] not in cats:
            cats.append(s["cat"])
    chips = '<button class="chip is-on" data-filter="all">All</button>' + "".join(
        f'<button class="chip" data-filter="{E(c)}">{E(c)}</button>' for c in cats)
    rows = []
    for i, s in enumerate(STORIES):
        trio = s.get("trio") or [s["cover"]] + [p for p in s["photos"] if p != s["cover"]][:2]
        imgs = "".join(
            f'<span class="trio-img" data-parallax="{sp}"><img src="{src(k)}" alt="{E(s["alt"])}" loading="lazy"></span>'
            for k, sp in zip(trio, ["0", "-0.06", "0.05"]))
        rows.append(f"""
  <article class="pf-row{' flip' if i % 2 else ''}" data-cat="{E(s['cat'])}">
    <a href="/stories/{s['slug']}" class="trio" aria-label="{E(s['title'])}" data-reveal>{imgs}</a>
    <div class="pf-copy" data-reveal>
      <p class="kicker">{E(s['cat'])}</p>
      <h2 class="display"><a href="/stories/{s['slug']}">{E(s['title'])}</a></h2>
      <p>{E(s['blurb'])}</p>
      <a href="/stories/{s['slug']}" class="link-arrow">Read more <span>→</span></a>
    </div>
  </article>""")
    body = page_head("Portfolio", '<span class="line">PHOTO<em>graphy</em></span>',
                     "Every story is different. Browse weddings, portraits and editorials, then open one to see the full gallery.",
                     f'\n  <div class="chips" data-reveal>{chips}</div>')
    body += f"""
<section class="pf-list">{''.join(rows)}
</section>
{cta('YOUR STORY<br><em>is next</em>', 'Tell us about your day and we’ll schedule a friendly consultation.', 'Book Your Date', '/contact', 'mwu04718', '50% 30%')}
"""
    page("portfolio.html", "Photography | WHS Photography & Films",
         "Wedding stories, bridal portraits and editorials by Wajahearts Photography and Films.", body, "/portfolio", "dsc09493")


# ---------------------------------------------------------------- STORY PAGES
def story_pages():
    n = len(STORIES)
    for i, s in enumerate(STORIES):
        prev_s, next_s = STORIES[(i - 1) % n], STORIES[(i + 1) % n]
        hi = all(MAN[k]["hi"] for k in s["photos"])
        items = "\n    ".join(
            f'<button class="g-item" data-full="{full(k)}" data-reveal><img src="{src(k)}" alt="{E(s["alt"])}, photo {j + 1}" loading="lazy" width="{MAN[k]["w"]}" height="{MAN[k]["h"]}"></button>'
            for j, k in enumerate(s["photos"]))
        band_html = band(s["band"], s.get("band_pos", "50% 30%")) if s.get("band") else ""
        body = page_head(f'<a href="/portfolio">Photography</a> <span>/</span> {E(s["cat"])}',
                         f'<span class="line">{E(s["title"]).upper()}</span>', E(s["blurb"]),
                         f"""
  <dl class="facts" data-reveal>
    <div><dt>Story</dt><dd>{E(s['cat'])}</dd></div>
    <div><dt>Photos</dt><dd>{len(s['photos'])}</dd></div>
    <div><dt>By</dt><dd>WHS Photography &amp; Films</dd></div>
  </dl>""")
        body += band_html
        body += f"""
<section class="gallery {'g-3' if hi else 'g-4'}">
  <div class="g-cols">
    {items}
  </div>
</section>

<nav class="pager" aria-label="More stories">
  <a href="/stories/{prev_s['slug']}" class="pg pg-prev">
    <span class="pg-img"><img src="{src(prev_s['cover'])}" alt="" loading="lazy"></span>
    <span><small>← Previous</small><strong>{E(prev_s['title'])}</strong></span>
  </a>
  <a href="/stories/{next_s['slug']}" class="pg pg-next">
    <span><small>Next →</small><strong>{E(next_s['title'])}</strong></span>
    <span class="pg-img"><img src="{src(next_s['cover'])}" alt="" loading="lazy"></span>
  </a>
</nav>
{cta('LOVE WHAT<br><em>you see?</em>', 'Let’s talk about your day. We’ll tailor the coverage to the moments that matter most to you.', 'Get In Touch', '/contact', 'dsc09187', '50% 35%')}
"""
        page(f"stories/{s['slug']}.html", f"{s['title']} | WHS Photography & Films", s["blurb"], body, "/portfolio", s["cover"])


# ---------------------------------------------------------------- FILMS
def films():
    strip_a = ["dsc05201", "dsc07386", "dsc04621", "dsc02859", "dsc05458", "dsc07755", "dsc04600", "dsc05390", "dsc02950", "dsc07827"]
    strip_b = ["dsc05733", "dsc04657", "dsc07592", "dsc02697", "dsc05517", "dsc04694", "dsc07400", "dsc05416", "dsc02667", "dsc07360"]

    def strip(keys, d):
        fr = "".join(f'<span class="fs-frame"><img src="{src(k)}" alt="" loading="lazy"></span>' for k in keys * 2)
        return f'<div class="filmstrip" data-strip="{d}"><div class="fs-track">{fr}</div></div>'

    chapters = [("I", "Getting Ready", "The nerves, the laughter, the final touches. Where the story starts."),
                ("II", "The Ceremony", "Vows, rituals and the quiet glances that say everything without a word."),
                ("III", "The Final Dance", "The celebration, the people who matter, and the last song of the night.")]
    ch = "".join(f'<li data-reveal><span class="num">{n}</span><h3>{t}</h3><p>{p}</p></li>' for n, t, p in chapters)
    body = page_head("Films", '<span class="line">INSPIRED BY</span><span class="line"><em>cinema.</em></span>',
                     "Every wedding is unique and so are our films. We capture and document every chapter: the complete story of your love, told in a natural and heart-touching way.")
    body += f"""
<section class="cinema">
  <div class="cinema-bg" data-bgparallax style="--img:url({full('mwu04718')});background-position:50% 30%"></div>
  <div class="grain" aria-hidden="true"></div>
  <div class="cinema-inner" data-reveal>
    <h2 class="display light">SOUL<span class="plus">+</span>CINEMA</h2>
    <p>We live for the unscripted moments: the happy tears, the uncontrollable laughter, the quiet glances. Our films keep them moving.</p>
  </div>
</section>

<section class="reel" aria-label="Frames from our weddings">
  {strip(strip_a, 'left')}
  {strip(strip_b, 'right')}
</section>

<section class="process">
  <h2 class="display small" data-reveal>EVERY <em>chapter</em></h2>
  <ol class="steps">{ch}</ol>
  <div class="center" data-reveal><a href="{IG}" target="_blank" rel="noopener" class="btn">Watch On Instagram</a></div>
</section>
{cta('ROLL<br><em>the film</em>', 'Add wedding videography to your day. Tell us about your day and we’ll build the coverage around it.', 'Ask About Films', '/contact?service=Wedding+Videography', 'dsc05820', '50% 25%')}
"""
    page("films.html", "Films | WHS Photography & Films",
         "Wedding films by Wajahearts Photography and Films: every chapter, from getting ready to your final dance.", body, "/films", "mwu04718")


# ---------------------------------------------------------------- SERVICES
def services_page():
    body = page_head("Services", '<span class="line">WHAT WE <em>offer</em></span>',
                     "Whether you’re planning a grand wedding, an intimate elopement, or something in between, we provide tailored photography services to match your vision.")
    body += f"""
<section class="offer offer-top">
  {offer_html()}
</section>
<section class="process">
  <h2 class="display small" data-reveal>HOW WE <em>work</em></h2>
  <ol class="steps">
    <li data-reveal><span class="num">I</span><h3>Inquiry &amp; Connection</h3><p>Reach out through our contact form, and we’ll schedule a friendly consultation.</p></li>
    <li data-reveal><span class="num">II</span><h3>Pre-Wedding Planning</h3><p>We work closely with you to create a stress-free photo timeline.</p></li>
    <li data-reveal><span class="num">III</span><h3>Editing &amp; Delivery</h3><p>We hand-edit each image to highlight the emotion and beauty of your day.</p></li>
  </ol>
</section>
{faq_html()}
{cta('BOOK<br><em>your date</em>', 'Limited dates available. Tell us about your day and we’ll get back to you with availability.', 'Get In Touch', '/contact', 'dsc05789', '50% 20%')}
"""
    page("services.html", "Services | WHS Photography & Films",
         "Wedding photography, videography, photo editing and studio sessions by Wajahearts Photography and Films.", body, "/services", "dsc05789")


# ---------------------------------------------------------------- ABOUT
def about():
    body = page_head("Who We Are", '<span class="line">REAL EMOTIONS.</span><span class="line"><em>True love.</em></span><span class="line">STUNNING PHOTOS.</span>',
                     "We don’t just take photographs. We capture stories, emotions, and the once-in-a-lifetime magic that unfolds on your wedding day.")
    body += f"""
<section class="approach about-split">
  <div class="approach-grid">
    <figure class="ap-img ap-left" data-reveal data-parallax="-0.08"><img src="{src('img-1089')}" alt="Bride in red framed by a carved doorway" loading="lazy"></figure>
    <div class="ap-copy" data-reveal>
      <p>At Wajahearts Photography and Films, we specialize in creating timeless, elegant, and heartfelt imagery that reflects the true essence of your love. With a deep passion for storytelling and a keen eye for detail, we tell your story through our lens.</p>
      <p>We are committed to providing a seamless, joyful, and stress-free experience. We take the time to get to know you (your personalities, your love story, and your vision) so we can tailor our work to reflect what matters most to you.</p>
    </div>
    <figure class="ap-img ap-right" data-reveal data-parallax="0.06"><img src="{src('mwu04459')}" alt="Bride in ivory under a chandelier" loading="lazy"></figure>
  </div>
</section>

<section class="values">
  <article data-reveal><span class="num">I</span><h3>The Passion</h3><p>We live for the unscripted moments: the happy tears, the uncontrollable laughter, the quiet glances that say everything without a word.</p></article>
  <article data-reveal><span class="num">II</span><h3>Team Work</h3><p>We work together with trust, communication, and a shared vision, so you can stay in the moment, knowing every detail is captured beautifully.</p></article>
  <article data-reveal><span class="num">III</span><h3>Connection</h3><p>We believe the best photos come from a real connection. Getting to know you helps us create images that feel true to who you are.</p></article>
</section>
{band('dsc09187', '50% 35%', 'mono', '<div class="band-inner" data-reveal><h2 class="display light">BECAUSE YOUR LOVE STORY<br><em>deserves the best</em></h2></div>')}
<section class="benefits">
  <ul>
    <li data-reveal>High-Quality Equipment</li>
    <li data-reveal>Personalized Services</li>
    <li data-reveal>Stress-Free Experience</li>
    <li data-reveal>Timeless Keepsakes</li>
  </ul>
  <blockquote class="quote" data-reveal>
    <p>“Professional, organized, and incredibly talented. Wajahearts Photography and Films exceeded all our expectations. They captured every little detail and moment without ever feeling intrusive.”</p>
    <cite>Linda &amp; Charles</cite>
  </blockquote>
</section>
{cta('LET’S MAKE IT<br><em>unforgettable</em>', 'Let’s make your wedding memories unforgettable.', 'Get Started', '/contact', 'dsc08139', '50% 40%')}
"""
    page("about.html", "About | WHS Photography & Films",
         "Real emotions. True love. Stunning photos. Meet Wajahearts Photography and Films, Frisco TX.", body, "/about", "img-1089")


# ---------------------------------------------------------------- CONTACT
def contact():
    FORM = form_html()
    body = f"""
<section class="contact-page">
  <figure class="contact-img" data-reveal><img src="{src('dsc07519')}" alt="Bride in a blush lehenga" ></figure>
  <div class="contact-main">
    <p class="kicker" data-reveal>Contact Us</p>
    <h1 class="display page-title" data-split><span class="line">LET’S TELL</span><span class="line"><em>your</em> STORY</span></h1>
    <p class="page-lede left" data-reveal>Please fill in the form below with as many details as possible to help us create an accurate quote. Give us a call if it’s a last-minute inquiry, and see our <a href="/services#faq" class="u">FAQ</a> for common questions.</p>
    <ul class="contact-lines" data-reveal>
      <li><span>Phone</span><a href="tel:{PHONE_TEL}">{PHONE}</a></li>
      <li><span>Email</span><a href="mailto:{EMAIL}">{EMAIL}</a></li>
      <li><span>Studio</span>Frisco, TX 75036</li>
      <li><span>Social</span><a href="{IG}" target="_blank" rel="noopener">@wajahearts</a></li>
    </ul>
{FORM}  </div>
</section>
"""
    page("contact.html", "Contact | WHS Photography & Films",
         "Book Wajahearts Photography and Films. Call +1 469-234-1819 or email wajahearts@gmail.com.", body, "/contact", "dsc07519", "is-contact")


def not_found():
    body = page_head("404", '<span class="line">LOST THE <em>plot</em></span>', "This page doesn’t exist. The stories do, though.",
                     '\n  <div class="center" data-reveal style="margin-top:30px"><a href="/portfolio" class="btn">See Our Stories</a></div>')
    page("404.html", "Page not found | WHS Photography & Films", "Page not found.", body)


if __name__ == "__main__":
    home(); portfolio(); story_pages(); films(); services_page(); about(); contact(); not_found()
