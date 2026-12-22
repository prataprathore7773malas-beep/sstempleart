"""Render the static catalogue from the photographs present in the checkout."""
import argparse
import hashlib
import json
import os
import shutil
from html import escape
from pathlib import Path
from urllib.parse import quote, urlencode, urlsplit
from xml.etree.ElementTree import Element, SubElement, tostring

from PIL import Image, ImageOps, UnidentifiedImageError
from catalogue import CATEGORIES, GENERAL_FAQS, EXTERIOR_STORY

ROOT = Path(__file__).resolve().parents[1]
def site_url():
    configured = os.environ.get("SITE_URL")
    if configured:
        return configured.rstrip("/") + "/"
    deployment = os.environ.get("CF_PAGES_URL")
    if deployment:
        host = urlsplit(deployment).hostname or ""
        if host.endswith(".pages.dev"):
            project_host = ".".join(host.split(".")[-3:])
            # Production uses the verified custom domain; all deployment aliases share one canonical URL.
            if project_host == "sstempleart.pages.dev":
                return "https://ssarttemple.com/"
            return f"https://{project_host}/"
        return deployment.rstrip("/") + "/"
    return "https://prataprathore7773malas-beep.github.io/sstempleart/"


BASE = site_url()
PHONE = "+91 63757 55651"
WA = "https://wa.me/916375755651"
ADDRESS = "Ghati Road, near Ganesh Colony, Makrana 341505, Rajasthan, India"
MAP = "https://www.google.com/maps/search/?" + urlencode({"api": 1, "query": "SS Art Temple, " + ADDRESS})
MAP_EMBED = "https://maps.google.com/maps?" + urlencode({"q": ADDRESS, "z": 15, "output": "embed"})
SITE_NAME = "SS Art Temple"
editorial = "assets/editorial/"
pages = []
collection_images = {}
_versioned_assets = {}

def versioned(name):
    """Use content-addressed filenames so new deploys cannot pair new HTML with stale mobile CSS/JS."""
    if name not in _versioned_assets:
        original = ROOT / name
        if not original.is_file():
            return name
        digest = hashlib.sha256(original.read_bytes()).hexdigest()[:12]
        path = Path(name)
        fingerprinted = path.with_name(f"{path.stem}.{digest}{path.suffix}").as_posix()
        dest = output / fingerprinted
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(original, dest)
        _versioned_assets[name] = fingerprinted
    return _versioned_assets[name]


def e(value):
    return escape(str(value), quote=True)

def write(name, content):
    file = output / name
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(content, encoding="utf-8")

def enquiry(message):
    return WA + "?text=" + quote(message)

def action(text, href, style="btn"):
    return f'<a class="{style}" href="{e(href)}">{e(text)}</a>'

def local(route):
    return route + "index.html"

def mark(root):
    return f'<img src="{root}assets/emblem.svg" alt="" width="39" height="43"><span>SS Art Temple<small>Makrana · Est. 1962</small></span>'

def header(root):
    return f'''<a class="skip" href="#main">Skip to content</a><header class="masthead"><div class="mast-inner">
    <button class="menu-toggle" aria-label="Open menu" aria-expanded="false" aria-controls="primary-nav"><i></i><i></i></button>
    <a class="brand" href="{root}index.html" aria-label="SS Art Temple home">{mark(root)}</a>
    <nav id="primary-nav" aria-label="Main navigation"><a href="{root}index.html#about">About</a><a href="{root}index.html#collections">Craftsmanship</a><a href="{root}index.html#the-art">The Art</a><a href="{root}index.html#reviews">Reviews</a><a class="mobile-contact" href="{root}contact/index.html">Contact</a></nav>
    <div class="mast-actions"><a class="nav-enquire" href="{root}contact/index.html#enquire">Enquire</a><a class="cart-link" href="{root}cart/index.html" aria-label="Shopping cart"><span class="cart-icon" aria-hidden="true"></span><span class="cart-label">Cart</span><span class="cart-count" data-cart-count>0</span></a></div></div></header>'''

def footer(root):
    return f'''<footer><div class="wrap footer-grid"><div><a class="brand foot-brand" href="{root}index.html">{mark(root)}</a>
    <p>Marble carving and inlay from<br>Makrana, Rajasthan.</p></div>
    <div><h2>Craftsmanship</h2>{''.join(action(c['name'],root+local(c['slug']+'/'),'foot-link') for c in CATEGORIES)}</div>
    <div><h2>Workshop</h2>{action('Our story',root+'about/index.html','foot-link')}{action('Visit & enquire',root+'contact/index.html','foot-link')}{action('Directions',root+'index.html#location','foot-link')}{action('Order questions',root+'index.html#questions','foot-link')}</div>
    <div><h2>Get in touch</h2>{action(PHONE,'tel:+916375755651','foot-link')}{action('WhatsApp',WA,'foot-link')}<p>Daily, 9 am – 9 pm IST</p></div></div>
    <div class="wrap foot-base"><span>© SS Art Temple</span><span>Makrana, Rajasthan, India</span></div></footer>'''

def chat_markup(root, route):
    choices = ''.join(f'<button type="button" class="chat-choice" data-chat-category="{e(c["name"])}">{e(c["name"])}</button>' for c in CATEGORIES)
    return f'''<aside class="chat-widget" data-auto-chat="true" aria-label="Customer enquiry">
    <div class="chat-panel" id="chat-panel" hidden role="region" aria-labelledby="chat-title">
      <header class="chat-head"><div class="chat-brand"><strong id="chat-title">SS Art Temple</strong><small>Enquiry assistant</small></div><button type="button" id="chat-close" class="chat-close" aria-label="Close chat">×</button></header>
      <div class="chat-body">
        <div class="chat-message" id="chat-greeting">Hi! Welcome to SS Art Temple. How can we help you today?</div>
        <div id="chat-stage-one"><p class="chat-question">What are you looking for?</p><div class="chat-options">{choices}<button type="button" class="chat-choice" data-chat-category="Custom commission">Something custom</button></div></div>
        <div id="chat-stage-two" hidden><p class="chat-answer" id="chat-category-answer"></p><p class="chat-message">Great choice. What would you like to know?</p><div class="chat-options chat-intents"><button class="chat-choice" type="button" data-chat-intent="Price and availability">Price &amp; availability</button><button class="chat-choice" type="button" data-chat-intent="Custom size or design">Custom size or design</button><button class="chat-choice" type="button" data-chat-intent="Delivery and installation">Delivery &amp; installation</button></div><button type="button" class="chat-back" data-chat-back="one">Change collection</button></div>
        <div id="chat-stage-three" hidden><p class="chat-answer" id="chat-intent-answer"></p><p class="chat-message" id="chat-ready-message">Our workshop can help you with this. Continue to WhatsApp to discuss your requirements.</p><a class="chat-send" id="chat-send" href="{WA}" target="_blank" rel="noopener noreferrer">Continue on WhatsApp</a><button class="chat-back" type="button" data-chat-back="two">Change requirement</button></div>
      </div>
    </div>
    <div class="chat-launchers"><button id="chat-toggle" type="button" class="chat-launch" aria-label="Open enquiry assistant" aria-controls="chat-panel" aria-expanded="false" hidden><span class="chat-bubble" aria-hidden="true"></span><span>Need help?</span></button><a class="whatsapp-float" href="{WA}" target="_blank" rel="noopener noreferrer" aria-label="Chat with SS Art Temple on WhatsApp"><svg class="wa-icon" width="29" height="29" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true" focusable="false"><path d="M12.04 2a9.9 9.9 0 0 0-8.55 14.9L2.08 22l5.22-1.37A9.91 9.91 0 1 0 12.04 2Zm0 18.11a8.22 8.22 0 0 1-4.19-1.15l-.31-.18-3.1.81.83-3.02-.2-.31a8.22 8.22 0 1 1 6.97 3.85Zm4.51-6.17c-.25-.12-1.46-.72-1.69-.8-.22-.08-.39-.12-.55.12-.17.25-.64.81-.79.98-.14.16-.29.18-.54.06-.24-.13-1.04-.39-1.99-1.23-.74-.66-1.24-1.48-1.38-1.73-.15-.25-.02-.38.11-.51.11-.11.24-.29.37-.43.12-.14.16-.25.24-.41.08-.17.04-.31-.02-.43-.06-.12-.55-1.33-.75-1.82-.2-.48-.41-.41-.55-.42h-.47c-.17 0-.43.06-.66.31-.22.25-.86.85-.86 2.07s.88 2.39 1 2.56c.13.16 1.74 2.65 4.22 3.72.59.25 1.05.4 1.41.52.59.19 1.13.16 1.56.1.48-.07 1.46-.6 1.67-1.18.2-.58.2-1.08.14-1.18-.06-.11-.22-.17-.47-.29Z"/></svg></a></div>
    </aside>'''

def crumbs(root, items):
    links = [f'<a href="{root}index.html">Home</a>']
    for label, slug in items[:-1]:
        links.append(action(label,root+local(slug),"crumb-link"))
    links.append(f'<span aria-current="page">{e(items[-1][0])}</span>')
    return '<nav class="crumb wrap" aria-label="Breadcrumb">' + '<span aria-hidden="true">/</span>'.join(links) + '</nav>'

def faq_markup(questions):
    return '<div class="answers">' + ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in questions) + '</div>'

def graph_faq(questions):
    return {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in questions]}

def business():
    return {"@type":["Organization","LocalBusiness"],"@id":BASE+"#workshop","name":SITE_NAME,"url":BASE,
            "logo":BASE+"assets/emblem.svg","telephone":"+916375755651","foundingDate":"1962",
            "address":{"@type":"PostalAddress","streetAddress":"Ghati Road, near Ganesh Colony","addressLocality":"Makrana",
                       "addressRegion":"Rajasthan","postalCode":"341505","addressCountry":"IN"},
            "openingHoursSpecification":{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],"opens":"09:00","closes":"21:00"}}

def page(route, title, desc, body, *, trail=(), extra=(), page_type="WebPage", index=True, share_image=None, missing=False):
    path = '404.html' if missing else local(route)
    root = (urlsplit(BASE).path if missing else "../"*len(Path(route).parts) or "./")
    url = BASE + ('404.html' if missing else route)
    graph = [{"@type":page_type,"@id":url+"#page","url":url,"name":title,"description":desc,"inLanguage":"en-IN",
              "isPartOf":{"@id":BASE+"#website"},"about":{"@id":BASE+"#workshop"}}]
    if trail:
        all_items = [('Home','')] + list(trail)
        graph.append({"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i,"name":name,"item":BASE+s} for i,(name,s) in enumerate(all_items,1)]})
    graph += list(extra)
    ld = json.dumps({"@context":"https://schema.org","@graph":graph},ensure_ascii=False,separators=(',',':')).replace("<","\\u003c")
    image = BASE + (share_image or editorial+"jaali-study.webp")
    write(path, f'''<!doctype html><html lang="en-IN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
    <title>{e(title)}</title><meta name="description" content="{e(desc)}"><meta name="robots" content="{'index,follow' if index else 'noindex,follow'}">
    <link rel="canonical" href="{e(url)}"><meta name="theme-color" content="#f9f6ef">
    <meta property="og:type" content="website"><meta property="og:site_name" content="SS Art Temple"><meta property="og:locale" content="en_IN">
    <meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{e(url)}"><meta property="og:image" content="{e(image)}">
    <meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{e(image)}">
    <link rel="icon" href="{root}assets/emblem.svg" type="image/svg+xml"><link rel="preload" href="{root}assets/fonts/garamond-regular.woff" as="font" type="font/woff" crossorigin>
    <link rel="stylesheet" href="{root}{versioned("styles.css")}"><noscript><style>@media(max-width:760px){{.mast-inner{{height:auto;min-height:4.5rem;padding-block:.7rem;grid-template-columns:1fr auto}}.mast-inner .brand{{grid-column:1}}.menu-toggle{{display:none}}#primary-nav{{display:flex;position:static;grid-column:1/-1;grid-row:2;justify-content:center;gap:1rem;padding:0;border:0;box-shadow:none}}#primary-nav a{{border:0}}.nav-enquire{{grid-column:2;grid-row:1}}}}</style></noscript><script src="{root}{versioned("app.js")}" defer></script><script src="{root}{versioned("cart.js")}" defer></script><script src="{root}{versioned("chat.js")}" defer></script><script type="application/ld+json">{ld}</script></head><body>
    {header(root)}<div class="cart-toast" role="status" aria-live="polite" hidden></div><main id="main">{crumbs(root,trail) if trail and not missing else ''}{body}</main>{footer(root)}{chat_markup(root, route)}</body></html>''')
    if index:
        pages.append(url)

def prepare_products():
    details = json.loads((ROOT/'product-details.json').read_text())
    # Case-insensitive filename lookup for user uploads on the Linux build host.
    def image_paths(folder):
        return {p.name.casefold(): p for p in sorted(folder.iterdir()) if p.is_file()} if folder.is_dir() else {}
    root_files = image_paths(ROOT)
    all_products = image_paths(ROOT/'assets/products')
    for c in CATEGORIES:
        products = c["products"] = []
        category_files = image_paths(ROOT/'assets/products'/c['slug'])
        for i, filename in enumerate(c["files"], 1):
            ref = f"{c['code']}-{i:02}"
            route = f"{c['slug']}/design-{i:02}/"
            stem = f"{c['prefix']}-{i:02}"
            key = filename.casefold()
            path = root_files.get(key) or category_files.get(key) or all_products.get(key)
            exterior = c['slug'] == 'marble-mandirs' and filename.lower().startswith('e')
            label = "Exterior marble mandir" if exterior else c['singular']
            info = details.get(ref,{})
            product = dict(ref=ref, route=route, name=info.get('name') or label.title(),
                           alt=info.get('alt') or label.capitalize() + " — SS Art Temple, Makrana",
                           desc=info.get('description',''), tagline=info.get('tagline',''), variants={}, exterior=exterior,
                           labelled=bool(info.get('name') and info.get('description')))
            products.append(product)
            if path:
                try:
                    with Image.open(path) as source:
                        im = ImageOps.exif_transpose(source).convert("RGB")
                        for size in (480,960):
                            thumb = im.copy()
                            thumb.thumbnail((size,round(size*1.4)))
                            asset = f"assets/optimised/{c['slug']}/{stem}-{size}.webp"
                            dest = output/asset
                            dest.parent.mkdir(parents=True, exist_ok=True)
                            thumb.save(dest,quality=81,method=4)
                            product['variants'][size] = (asset,*thumb.size)
                except (OSError, ValueError, UnidentifiedImageError) as exc:
                    print(f"Skipping unreadable catalogue image {path.name}: {exc}")
                    product['variants'].clear()
        c["live"] = [p for p in products if p["variants"]]

def pic(c, root, *, hero=False):
    if c['live']:
        return product_img(c['live'][0],root, not hero)
    return f'<img src="{root}{editorial}{c["cover"]}" width="600" height="700" alt="{e(c["cover_alt"])}" loading="{"eager" if hero else "lazy"}" decoding="async">'

def product_img(p,root,lazy=True):
    sm,sw,_ = p["variants"][480]
    lg,lw,lh = p["variants"][960]
    srcset = f'{root}{sm} {sw}w, {root}{lg} {lw}w' if sw!=lw else f'{root}{lg} {lw}w'
    return f'<img src="{root}{lg}" srcset="{srcset}" sizes="(max-width: 680px) 94vw, (max-width: 1000px) 48vw, 580px" alt="{e(p["alt"])}" width="{lw}" height="{lh}" loading="{"lazy" if lazy else "eager"}" decoding="async">'

def collection_card(c):
    return f'''<a class="collection-card" href="{local(c['slug']+'/')}"><div class="collection-photo">{pic(c,'')}</div><div class="card-label"><h3>{e(c['name'])}</h3><span>{e(c['theme'])}</span></div></a>'''

def home():
    film = (ROOT/"Video.mp4").is_file()
    desktop_film = versioned("Video.mp4") if film else ""
    mobile_film = versioned("Video-mobile.mp4") if (ROOT/"Video-mobile.mp4").is_file() else desktop_film
    desktop_webm = versioned("Video.webm") if (ROOT/"Video.webm").is_file() else ""
    mobile_webm = versioned("Video-mobile.webm") if (ROOT/"Video-mobile.webm").is_file() else desktop_webm
    video = (f'<video id="craft-film" autoplay muted loop playsinline preload="none" aria-hidden="true" data-src="{desktop_film}" data-mobile-src="{mobile_film}" data-webm="{desktop_webm}" data-mobile-webm="{mobile_webm}"></video>' if film else "")
    motion_control = '<button id="film-access" class="film-access" aria-controls="craft-film" aria-pressed="true" type="button" hidden>Control background motion</button>' if film else '' 
    story = action("Discover our story","about/index.html","underlink")
    home_faq = GENERAL_FAQS[1:]
    note = ('<p class="image-note">Collection imagery includes illustrative design studies. Current product photographs are available from the workshop.</p>' if any(not c['live'] for c in CATEGORIES) else '')
    mandirs=CATEGORIES[0]
    about_photo=product_img(mandirs['live'][1 if len(mandirs['live'])>1 else 0],'',lazy=False) if mandirs['live'] else pic(mandirs,'')
    murals=next(c for c in CATEGORIES if c['slug']=='wall-murals-cnc')
    commission_photo=product_img(murals['live'][1 if len(murals['live'])>1 else 0],'') if murals['live'] else pic(murals,'')
    reviews_url = "https://m.justdial.com/Makrana/S-S-ART-TEMPLE-Near-By-Ganesh-Colony-Ganesh-Colony/9999P1582-1582-250723142556-M7T9_BZDET"
    review_detail = "https://www.justdial.com/jdmart/Makrana/Designer/jdm-2182562-ent-5-9711662"
    body = f'''<section class="hero craft-hero"><div class="hero-photo"><picture><source media="(max-width: 680px)" srcset="{versioned(editorial+"craft-hero-small.webp")}">
    <img src="{versioned(editorial+"craft-hero.webp")}" width="832" height="466" alt="Illustrative artisan hand-carving a white marble mandir pillar" fetchpriority="high"></picture></div>{video}
    <div class="hero-inner wrap"><div class="hero-copy">
    <h1>The art of<br><em>Makrana marble.</em></h1><p class="hero-intro">Where patience, precision and stone become a lasting expression of Indian craftsmanship.</p>
    {action('Explore our craftsmanship','#collections','btn ivory')}</div></div></section>
    <section class="atelier home-about" id="about"><div class="wrap atelier-grid"><figure class="atelier-pic">{about_photo}</figure>
    <div class="atelier-copy"><p class="overline ornament">About SS Art Temple</p><h2>A legacy<br><em>carved in stone.</em></h2>
    <p>Since 1962, SS Art Temple has carried forward a family tradition of marble craftsmanship in Makrana, Rajasthan. Our work brings the enduring beauty of white marble into sacred spaces, architectural details and everyday objects.</p>
    <p>From the proportions of a mandir to the delicacy of a pierced jaali or the flowing form of a fountain, each commission begins with the customer's space, vision and requirements. Three generations of stoneworking heritage inform the care given to every curve, motif and finish.</p>
    {story}</div></div></section>
    <section class="wrap section" id="collections"><div class="section-title centered"><p class="overline">A legacy carved in stone · Since 1962</p><h2>Our <em>Craftsmanship</em></h2></div>
    <div class="collection-grid">{''.join(collection_card(c) for c in CATEGORIES)}</div>{note}</section>
    <section class="art-section tint" id="the-art"><div class="wrap section">
      <div class="section-title centered"><p class="overline">The Art</p><h2>From stone to <em>timeless form.</em></h2><p class="lead art-intro">Marble art is the transformation of natural stone through thoughtful design, skilled carving and careful finishing. The beauty of the finished piece starts long before its final polish.</p></div>
      <div class="art-process">
        <article class="art-stage"><figure><img src="{editorial}craft-temple-0.webp" width="832" height="466" loading="lazy" decoding="async" alt="Illustration of an artisan marking the design of a mandir on a rough marble block"></figure><h3>Drawing the form</h3><p>A commission begins with the right stone, proportions and a considered drawing. The motif is marked with reference to the intended shape, placement and dimensions, whether it is a shrine, jaali or relief panel.</p></article>
        <article class="art-stage"><figure><img src="{editorial}craft-temple-1.webp" width="832" height="466" loading="lazy" decoding="async" alt="Illustrative close-up of an artisan hand-carving a marble mandir pillar"></figure><h3>Carving the detail</h3><p>Shaping and carving give the design depth. Floral relief, arches, pillars and pierced patterns emerge gradually as the stone is worked. Depending on the pattern, precision machining and hand finishing can complement traditional carving.</p></article>
        <article class="art-stage"><figure><img src="{editorial}craft-fountain-2.webp" width="832" height="466" loading="lazy" decoding="async" alt="Illustrative marble fountain basin being wet-polished by a stone artisan"></figure><h3>Refining the finish</h3><p>The final surfaces, edges and carved transitions are refined to bring out the natural character of marble. The appropriate finish is discussed for the chosen piece, its use, care and installation.</p></article>
      </div><p class="art-media-note">The process film and workshop studies illustrate stoneworking techniques using AI-generated photographs and cinematic camera movement; they are not recordings of SS Art Temple’s own artisans or finished commissions.</p>
      <div class="art-cta">{action("Explore our craftsmanship","#collections","underlink")}{motion_control}</div>
    </div></section>
    <section class="wrap section" id="material"><div class="editorial-grid">
      <figure class="editorial-image"><img src="{editorial}craft-temple-0.webp" width="832" height="466" loading="lazy" decoding="async" alt="Illustration of a raw white marble block marked for a carved mandir"></figure>
      <div class="editorial-copy"><p class="overline">The stone of Makrana</p><h2>Beauty begins <em>with the stone.</em></h2>
        <p>Makrana marble is a natural calcitic stone found around Makrana, Rajasthan. Celebrated in architectural heritage such as the Taj Mahal, its fine character makes it a compelling material for sculpture, devotional spaces and decorative architectural work.</p>
        <p>Natural marble varies in shade, pattern and mineral character. For a commission, discuss the exact stone, finish, dimensions and intended setting with the workshop rather than choosing by appearance alone.</p>
        <a class="underlink" href="https://iugs-geoheritage.org/geoheritage_stones/makrana-marble/" target="_blank" rel="noopener noreferrer">Read about Makrana’s IUGS Heritage Stone designation</a>
      </div></div></section>
    <section class="tint" id="design-guide"><div class="wrap section">
      <div class="section-title centered"><p class="overline">From vision to placement</p><h2>Marble for <em>every setting.</em></h2><p class="lead commission-intro">The right marble design begins with how the space will be used. Consider these practical details before choosing a piece.</p></div>
      <div class="guide-cards">
        <article><figure><img src="{editorial}craft-temple-3.webp" width="832" height="466" loading="lazy" decoding="async" alt="Illustrative finished carved marble home mandir with floral lintel"></figure><h3>Sacred spaces</h3><p>For a home mandir, share the available width, height and depth, idol dimensions and preferred arch or pillar style. Exterior temples need a suitable site foundation and access for installation.</p>{action("Explore marble mandirs","marble-mandirs/index.html","underlink")}</article>
        <article><figure><img src="{editorial}craft-fountain-3.webp" width="832" height="466" loading="lazy" decoding="async" alt="Illustrative two-tier lotus marble fountain in a sunlit courtyard"></figure><h3>Gardens & courtyards</h3><p>For a water feature, consider its footprint, pump access, water supply and drainage. Place Tulsi pots where plants have adequate light and drainage, and discuss the stone finish for outdoor exposure.</p>{action("Explore marble fountains","marble-fountains/index.html","underlink")}</article>
        <article><figure><img src="{editorial}jaali-study.webp" loading="lazy" decoding="async" alt="Illustrative carved marble jaali study with intricate openwork"></figure><h3>Architecture & interiors</h3><p>Jaali screens and sculpted reliefs bring texture, privacy and light to interiors. Share opening dimensions, desired pattern, backing or frame, and installation requirements before finalising a design.</p>{action("Explore marble jaali","marble-jaali/index.html","underlink")}</article>
      </div><p class="image-note">Illustrative design and process studies; explore the collections for available catalogue photographs.</p>
    </div></section>
    <section class="wrap section commission-section" id="bespoke"><div class="section-title centered"><p class="overline">Bespoke marble art</p><h2>Made for <em>your space.</em></h2><p class="lead commission-intro">From a sacred corner to a statement wall, explore carved marble designs tailored to the character and proportions of your space.</p></div>
      <div class="commission-grid"><figure class="commission-photo">{commission_photo}</figure>
      <div class="commission-copy"><h3>Your vision, in marble.</h3><p>Whether you have a reference image, a rough idea or a specific architectural requirement, begin with the collection that inspires you. Share your space, measurements and preferred detailing so the workshop can discuss the right design, stone finish and quotation.</p>
      <dl class="commission-steps"><div><dt>Share your inspiration</dt><dd>A photo or sketch of the design you have in mind.</dd></div><div><dt>Discuss your dimensions</dt><dd>Share available space, carving details and finish.</dd></div><div><dt>Request your quotation</dt><dd>Confirm design, pricing, delivery and installation requirements.</dd></div></dl>
      {action('Discuss a custom design',enquiry('Hello SS Art Temple, I would like to discuss a bespoke marble design.'),'btn')}</div></div>
    </section>
    <section class="tint" id="marble-care"><div class="wrap section">
      <div class="editorial-grid"><figure class="editorial-image"><img src="{editorial}craft-fountain-2.webp" width="832" height="466" loading="lazy" decoding="async" alt="Illustrative process image of wet polishing a carved white marble fountain basin"></figure>
      <div class="editorial-copy"><p class="overline">Care & longevity</p><h2>Preserve the <em>craft.</em></h2><p>Careful finishing gives marble its character, and gentle maintenance helps preserve that finish. Natural marble is sensitive to acids; choose a stone-appropriate cleaning routine rather than harsh household cleaners.</p></div></div>
      <div class="care-answers">
        {faq_markup([("How should a marble mandir or handicraft be cleaned?", "Remove loose dust using a soft cloth. For routine cleaning, use water and a suitable pH-neutral stone cleaner, then rinse and dry gently. Avoid lemon juice, vinegar and abrasive scrubbers."), ("How can I maintain a marble fountain?", "Remove loose debris, monitor the water and follow the pump manufacturer’s care instructions. Ask the workshop about cleaners compatible with the specific marble finish; avoid acidic descalers on marble."), ("Does carved marble need sealing?", "Sealing depends on the particular stone, finish and exposure. Ask the workshop or stone specialist whether your piece should be sealed and which product is compatible.")])}
      </div><p class="care-source">General guidance: <a class="underlink" href="https://www.naturalstoneinstitute.org/consumers/care/" target="_blank" rel="noopener noreferrer">Natural Stone Institute — care and cleaning</a>. Confirm care for your individual piece.</p>
    </div></section>
    <section class="wrap section reviews-section" id="reviews">
      <div class="review-layout"><div class="review-summary"><p class="overline ornament">Customer reviews</p><h2>Words of <em>trust.</em></h2><div class="review-score"><strong>5.0</strong><div><span class="review-stars" aria-label="5 out of 5 stars">★★★★★</span><p>13 ratings · Justdial</p></div></div><p class="review-source">Public listing snapshot, December 2026.</p><a class="underlink" href="{reviews_url}" target="_blank" rel="noopener noreferrer">Read reviews on Justdial ↗</a></div>
      <div class="review-quotes"><blockquote><span class="review-stars" aria-label="5 out of 5 stars">★★★★★</span><p>“Good work”</p><cite>Kajal Goyal · <a href="{reviews_url}" target="_blank" rel="noopener noreferrer">Justdial</a></cite></blockquote><blockquote><span class="review-stars" aria-label="5 out of 5 stars">★★★★★</span><p>A customer praised the team's product knowledge and help choosing stone for their kitchen.</p><cite>Mohd javeb · <a href="{review_detail}" target="_blank" rel="noopener noreferrer">Justdial review, summarised</a></cite></blockquote></div>
      </div></section>
    <section class="wrap section qa-split home-answers" id="questions"><div><p class="overline">Before you commission</p><h2>Your <em>questions.</em></h2></div>{faq_markup(home_faq)}</section>
    <section class="tint visit-section" id="location"><div class="wrap section">
      <div class="section-title centered"><p class="overline">Visit us</p><h2>Find us in <em>Makrana.</em></h2><p class="lead">Explore our marble craftsmanship at the SS Art Temple workshop in Rajasthan.</p></div>
      <div class="location-grid"><div class="location-details"><h3>SS Art Temple</h3><address>{e(ADDRESS)}</address><p>Open daily, 9 am – 9 pm IST.</p><a class="underlink" href="tel:+916375755651">{PHONE}</a><div class="location-actions"><a class="btn" href="{e(MAP)}" target="_blank" rel="noopener noreferrer">Get directions on Google Maps</a>{action('Enquire on WhatsApp',WA,'underlink')}</div></div>
      <div class="location-map"><iframe title="Google Maps search for SS Art Temple, Ghati Road, Makrana" src="{e(MAP_EMBED)}" width="800" height="440" loading="lazy" referrerpolicy="no-referrer-when-downgrade" allowfullscreen></iframe><p class="map-note">Map shows the workshop address search. Confirm the exact entrance with the workshop before visiting.</p></div></div>
    </div></section>'''
    page('',"SS Art Temple | Makrana Marble Mandirs, Fountains & Handicrafts","Explore marble mandirs, fountains, handicrafts, Tulsi pots, jaali and wall murals from SS Art Temple, a family marble workshop in Makrana, Rajasthan, established in 1962. Discover our craft and request a custom quote.",body,
         extra=[business(),{"@type":"WebSite","@id":BASE+"#website","url":BASE,"name":SITE_NAME,"publisher":{"@id":BASE+"#workshop"}},graph_faq(home_faq)],
         share_image=editorial+"craft-hero.webp")

def cart_button(product):
    return f'<button type="button" class="btn add-cart" data-add-cart="{e(product["ref"])}" aria-pressed="false" hidden>Add to cart</button>'

def related(c,root):
    return '<nav class="related" aria-label="Other collections"><h2>Other collections</h2>'+''.join(action(o['name'],root+local(o['slug']+'/'),'underlink') for o in CATEGORIES if o!=c)+'</nav>'

def collection(c):
    root='../'
    slug=c['slug']+'/'
    live=c['live']
    def cards(items):
        if not items:
            return ''
        result=[]
        for p in items:
            # Photos and a clear action only. Verified optional short taglines can be added later.
            tagline=f'<p class="photo-tagline">{e(p["tagline"])}</p>' if p["tagline"] else ''
            result.append(f"""<article class="product-card"><a class="product-photo" href="{root}{local(p['route'])}" aria-label="View this {e(p['name'].lower())}">{product_img(p,root)}</a>{tagline}<div class="product-actions">{cart_button(p)}<noscript>{action('Enquire','../contact/index.html#enquire','underlink')}</noscript></div></article>""")
        return '<div class="product-grid">'+''.join(result)+'</div>'

    def editorial_block(chapter):
        title, *paras=chapter
        return '<article class="craft-editorial"><h2>'+e(title)+'</h2><div>'+''.join('<p>'+e(para)+'</p>' for para in paras)+'</div></article>'

    interior=[p for p in live if not p['exterior']]
    exterior=[p for p in live if p['exterior']]
    # Distribute design photos between substantive editorial chapters, preserving file order.
    stories=c['stories']
    n=len(interior)
    one=(n+2)//3
    two=(2*n+2)//3
    gallery=(editorial_block(stories[0])+cards(interior[:one])+
             editorial_block(stories[1])+cards(interior[one:two])+
             editorial_block(stories[2])+cards(interior[two:]))
    if c['slug']=='marble-mandirs':
        gallery+='<section class="exterior-gallery">'+editorial_block(EXTERIOR_STORY)+cards(exterior)+'</section>'
    if not live:
        gallery+=f'<div class="photo-enquiry"><p>Ask the workshop for current design photographs.</p>{action("Request design photographs",enquiry("Hello SS Art Temple, please share current design photographs from your "+c["name"]+" collection."),"underlink")}</div>'
    caption = '' if live else '<figcaption>Collection study</figcaption>'
    body=f"""<section class="wrap collection-intro"><div>{action("Back to Home",root+"index.html","back-home")}<h1>{e(c['name'])}</h1><p class="lead">{e(c['intro'])}</p>{action('Enquire on WhatsApp',enquiry('Hello SS Art Temple, I would like to enquire about '+c['name']+'.'),'btn')}</div><figure>{pic(c,root,hero=True)}{caption}</figure></section>
    <section class="wrap section gallery"><div class="section-title centered"><h2>Discover the <em>craft.</em></h2></div>{gallery}</section>
    <section class="tint"><div class="wrap section qa-split"><div><h2>Questions about<br><em>{e(c['short'].lower())}.</em></h2></div>{faq_markup(c['faqs'])}</div></section>
    <section class="enquire-band"><div class="wrap"><div><h2>Your vision, <em>carved in stone.</em></h2><p>View your selected designs and send your requirements to our Makrana workshop.</p></div>{action('View enquiry cart',root+'cart/index.html','btn ivory')}</div></section>
    <div class="wrap">{related(c,root)}{action('Back to Home',root+'index.html','back-home')}</div>"""
    graph=[business(),graph_faq(c['faqs'])]
    if live:
        graph.append({"@type":"ItemList","numberOfItems":len(live),"itemListElement":[{"@type":"ListItem","position":i,"url":BASE+p['route'],"name":p['name'],"image":BASE+p['variants'][960][0]} for i,p in enumerate(live,1)]})
        collection_images[BASE+slug] = [BASE+p['variants'][960][0] for p in live]
    page(slug,c['name']+" in Makrana, Rajasthan | SS Art Temple",c['intro'],body,trail=[(c['name'],slug)],extra=graph,page_type="CollectionPage",share_image=live[0]['variants'][960][0] if live else None)

def design(c,p):
    root="../../"
    live=bool(p['variants'])
    desc=p['desc'] or f"Explore this {p['name'].lower()} design and request a personalised quotation from SS Art Temple in Makrana. The workshop will discuss your dimensions, preferred finish and delivery requirements."
    photo=(product_img(p,root,False) if live else '<div class="photo-pending"><img src="../../assets/emblem.svg" width="76" height="84" alt=""><span>Photograph on request</span></div>')
    graph=[]
    if live and p['labelled']:
        graph=[{"@type":"Product","@id":BASE+p['route']+"#product","url":BASE+p['route'],"name":p['name'],"sku":p['ref'],
                "image":BASE+p['variants'][960][0],"brand":{"@type":"Brand","name":SITE_NAME},"manufacturer":{"@id":BASE+"#workshop"},
                "description":desc,"category":c['name']}]
    message=f"Hello SS Art Temple, I would like to enquire about this {p['name'].lower()}: {BASE+p['route']}"
    if live:
        message += "\nPhoto: "+BASE+p['variants'][960][0]
    actions=(cart_button(p)+action('View cart',root+'cart/index.html','underlink')) if live else action('Request photographs',enquiry(message),'btn')
    body=f"""<section class="wrap design-view"><div class="design-photo">{photo}</div><div>
    <h1>{e(p['name'])}</h1><p class="lead">{e(desc)}</p><div class="design-actions">{actions}</div>
    <p>{action('Back to '+c['name'],'../index.html','underlink')}</p><p>{action('Back to Home',root+'index.html','back-home')}</p></div></section>"""
    # Generic photo-only detail pages remain navigable; the content-rich collection is the indexable landing page.
    page(p['route'],p['name']+" | SS Art Temple",desc,body,trail=[(c['name'],c['slug']+'/'),("Design",p['route'])],index=live and p['labelled'],extra=graph,share_image=p['variants'][960][0] if live else None)

def cart_page():
    inventory = [
        {"id":p["ref"],"name":p["name"],"category":c["name"],"url":BASE+p["route"],
         "photo":BASE+p["variants"][960][0],"thumb":"../"+p["variants"][480][0],
         "src":"../"+p["variants"][960][0],"detail":"../"+local(p["route"])}
        for c in CATEGORIES for p in c["live"]
    ]
    data=json.dumps(inventory,ensure_ascii=False,separators=(',',':')).replace("<","\\u003c")
    body=f"""<section class="wrap section cart-page">
    {action('Continue shopping','../index.html#collections','back-home')}
    <h1>Your <em>cart.</em></h1>
    <p class="lead">Select your preferred designs and request a personalised quotation. No online payment is required.</p>
    <noscript><p>Enable JavaScript to use the cart, or {action('contact the workshop',WA,'underlink')}.</p></noscript>
    <div id="cart-empty" class="cart-empty" hidden><h2>Your cart is empty.</h2><p>Explore our craftsmanship and add a design you love.</p>{action('Explore craftsmanship','../index.html#collections','btn')}</div>
    <div id="cart-layout" class="cart-layout" hidden>
      <div class="cart-selection"><h2>Selected designs</h2><p id="cart-summary" role="status"></p><div id="cart-items"></div>
      {action('Continue shopping','../index.html#collections','underlink')}</div>
      <section class="enquiry-panel checkout-panel" aria-labelledby="checkout-heading"><h2 id="checkout-heading">Your details</h2><p>Tell us where the piece will be delivered and how to contact you.</p>
        <form id="checkout-form" autocomplete="on">
        <label for="checkout-name">Full name *</label><input id="checkout-name" name="name" autocomplete="name" maxlength="100" required>
        <label for="checkout-phone">Mobile / WhatsApp number *</label><input id="checkout-phone" name="phone" type="tel" autocomplete="tel" maxlength="24" required>
        <label for="checkout-email">Email (optional)</label><input id="checkout-email" name="email" type="email" autocomplete="email" maxlength="120">
        <label for="checkout-address">Delivery address *</label><textarea id="checkout-address" name="address" autocomplete="street-address" rows="3" maxlength="250" required></textarea>
        <div class="checkout-fields"><div><label for="checkout-city">City *</label><input id="checkout-city" name="city" autocomplete="address-level2" required maxlength="70"></div>
        <div><label for="checkout-state">State / region *</label><input id="checkout-state" name="state" autocomplete="address-level1" required maxlength="70"></div>
        <div><label for="checkout-pin">PIN / postal code *</label><input id="checkout-pin" name="pin" autocomplete="postal-code" required maxlength="16"></div>
        <div><label for="checkout-country">Country *</label><input id="checkout-country" name="country" autocomplete="country-name" value="India" required maxlength="60"></div></div>
        <label for="checkout-notes">Size, finish or other requirements (optional)</label><textarea id="checkout-notes" name="notes" rows="4" maxlength="500"></textarea>
        <p class="form-note">Your details are used only to prepare your enquiry on this device. They are shared with the workshop when you send the WhatsApp message. Price, availability and delivery are confirmed by the workshop.</p>
        <button class="btn checkout-submit" type="submit">Review WhatsApp enquiry</button>
        </form>
        <div id="checkout-review" hidden aria-live="polite"><h3>Ready to send</h3><p id="checkout-review-note">Open WhatsApp to send your selected designs and delivery details to SS Art Temple.</p>
        <div id="whatsapp-links"></div><button type="button" class="underlink plain-button" id="copy-enquiry">Copy enquiry text</button>
        <button type="button" class="underlink plain-button" id="edit-checkout">Edit details</button>
        <div class="photo-share"><h3>Photo attachment</h3><p>Download a photo sheet containing your selected products, then attach it in the same WhatsApp chat. On supported phones, you can also share the sheet directly.</p><p id="sheet-status" role="status"></p><div id="sheet-downloads"></div><button id="share-sheet" class="btn" type="button" hidden>Share photo sheet</button></div>
        </div>
      </section>
    </div>
    </section><script type="application/json" id="cart-inventory">{data}</script>"""
    page("cart/","Your design enquiry cart | SS Art Temple","Save your favourite marble designs and send an enquiry to SS Art Temple via WhatsApp.",body,trail=[("Cart","cart/")],index=False)

def about():
    body=f'''<section class="wrap collection-intro story-intro"><div><p class="overline ornament">Our workshop · Est. 1962</p><h1>At home in <em>Makrana.</em></h1>
    <p class="lead">SS Art Temple is a family marble workshop on Ghati Road in Makrana, Rajasthan. Three generations have worked here on mandirs, carved stone and decorative inlay.</p></div>
    <figure><img src="../assets/editorial/inlay-detail.webp" alt="Design study of a floral stone inlay in progress" width="640" height="1136"></figure></section>
    <section class="tint"><div class="wrap section"><div class="section-title"><p class="overline">From stone to finish</p><h2>Inside the <em>craft.</em></h2></div><div class="process-grid">
    <article><h3>Drawing the form</h3><p>A commission starts with a reference and measurements. The workshop discusses the proportions, stone and carving detail before settling the design.</p></article>
    <article><h3>Carving &amp; inlay</h3><p>Arches, columns and pierced jaali are cut into marble. For parchin work, shaped pieces of coloured stone are fitted into the surface to build a motif.</p></article>
    <article><h3>Finishing the piece</h3><p>The stone is finished by hand. The workshop can share progress photographs and discuss packing, delivery and installation for the destination.</p></article></div></div></section>
    <section class="wrap section qa-split"><div><p class="overline">Visit in person</p><h2>The <em>workshop.</em></h2></div>
    <div class="prose"><p>{ADDRESS}</p><p>Open daily, 9 am – 9 pm IST.</p>{action('Contact the workshop','../contact/index.html','underlink')}</div></section>'''
    page("about/","Our Makrana Marble Workshop Since 1962 | SS Art Temple","Meet SS Art Temple, a family marble workshop in Makrana, Rajasthan. Learn how mandirs, carved objects and stone inlay are designed and finished.",body,trail=[("Our workshop","about/")],page_type="AboutPage",extra=[business()])

def contact():
    options=''.join(f'<option>{e(c["name"])}</option>' for c in CATEGORIES)
    body=f'''<section class="wrap contact-layout"><div><p class="overline ornament">Visit &amp; enquire</p><h1>Visit the <em>workshop.</em></h1><p class="lead">Bring a sketch, a reference photograph or the measurements of your space. We’ll help you explore the stone and carving options.</p>
    <dl class="contact-info"><div><dt>Address</dt><dd><address>{ADDRESS}</address>{action("Open in Google Maps",MAP,"underlink")}</dd></div>
    <div><dt>Opening hours</dt><dd>9 am – 9 pm IST, every day</dd></div><div><dt>Phone &amp; WhatsApp</dt><dd>{action(PHONE,"tel:+916375755651","underlink")}<br>{action("Chat on WhatsApp",WA,"underlink")}</dd></div></dl></div>
    <section class="enquiry-panel" id="enquire"><h2>Make an <em>enquiry.</em></h2><p>Tell us about the piece you have in mind.</p>
    <form id="enquiry" action="{WA}" method="get" hidden><label for="name">Your name</label><input id="name" name="name" autocomplete="name" required maxlength="100">
    <label for="city">City <small>(optional)</small></label><input id="city" name="city" autocomplete="address-level2" maxlength="100">
    <label for="collection">Collection</label><select name="collection" id="collection" required><option value="" selected disabled>Select a collection</option>{options}<option>Custom commission</option></select>
    <label for="message">Your requirements</label><textarea rows="3" id="message" name="message" required maxlength="1400" placeholder="Size, design reference or installation space"></textarea>
    <button type="submit" class="btn">Continue to WhatsApp</button><p class="form-note">Your details open in a WhatsApp draft for you to send.</p></form>
    <noscript>{action("Send an enquiry on WhatsApp",WA,"btn")}</noscript></section></section>'''
    page("contact/","Contact SS Art Temple | Makrana Workshop Address & WhatsApp","Visit SS Art Temple on Ghati Road, near Ganesh Colony, Makrana. Open daily 9 am to 9 pm. Call or WhatsApp +91 63757 55651 for marble design enquiries.",body,trail=[("Visit & enquire","contact/")],page_type="ContactPage",extra=[business()])

def discovery():
    sitemap=Element("urlset",xmlns="http://www.sitemaps.org/schemas/sitemap/0.9", **{"xmlns:image":"http://www.google.com/schemas/sitemap-image/1.1"})
    for url in pages:
        entry=SubElement(sitemap,"url")
        SubElement(entry,"loc").text=url
        for photo in collection_images.get(url,[]):
            SubElement(SubElement(entry,"image:image"),"image:loc").text=photo
    write("sitemap.xml",tostring(sitemap,encoding="utf-8",xml_declaration=True).decode())
    write("robots.txt","User-agent: *\nAllow: /\n\nSitemap: "+BASE+"sitemap.xml\n")
    # The production HTML revalidates each visit; fingerprinted CSS/JS/video URLs change at build time.
    navigable = ["", "about/", "contact/", "cart/"] + [c["slug"]+"/" for c in CATEGORIES]
    rules = []
    for route in navigable:
        for url in ["/"+route, "/"+route+"index.html"] + (["/"+route.rstrip("/")] if route else []):
            rules.append(url+"\n  Cache-Control: no-cache")
    write("_headers", "\n\n".join(rules)+"\n")

    notes=['# SS Art Temple','', '> Family marble workshop in Makrana, Rajasthan, India, established in 1962. The workshop makes custom carved marble work and stone inlay.', '',
           '## Official pages','',f'- [Home]({BASE}): About the family workshop, six craftsmanship collections, marble artistry, Makrana stone and design guidance, bespoke commissions, marble care, public customer feedback, frequently asked questions and workshop directions.',f'- [Our workshop]({BASE}about/): History, materials and craft.',
           f'- [Contact]({BASE}contact/): Visit the workshop or enquire about a design.','','## Craftsmanship','']
    notes += [f'- [{c["name"]}]({BASE}{c["slug"]}/): {c["theme"]}.' for c in CATEGORIES]
    notes += ['','## Contact','',ADDRESS+'.',f'Phone and WhatsApp: {PHONE}. Open daily 9 am to 9 pm IST.',
              'Availability, grade, dimensions, price, dispatch and installation are confirmed with the workshop for each commission.','']
    write("llms.txt",'\n'.join(notes))

if __name__ == "__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--output",type=Path,default=ROOT,help="Static output directory. Default: render into the checkout for direct preview.")
    output=parser.parse_args().output.resolve()
    if output!=ROOT:
        output.mkdir(parents=True,exist_ok=True)
        for folder in ("editorial", "fonts"):
            shutil.copytree(ROOT/"assets"/folder, output/"assets"/folder, dirs_exist_ok=True)
        shutil.copy2(ROOT/"assets/emblem.svg", output/"assets/emblem.svg")
        for filename in ("styles.css","app.js","cart.js","chat.js","Video.mp4","Video-mobile.mp4","Video.webm","Video-mobile.webm"):
            if (ROOT/filename).is_file():
                shutil.copy2(ROOT/filename,output/filename)
    prepare_products()
    home()
    for category in CATEGORIES:
        collection(category)
        for product in category['products']:
            design(category,product)
    about()
    contact()
    cart_page()
    missing_body=f'<section class="wrap section error-page"><p class="overline">Page 404</p><h1>Page not found.</h1><p>This address may have changed. Explore the six marble collections or contact the workshop.</p>{action("Back to collections",BASE+"#collections")}</section>'
    page("", "Page not found | SS Art Temple","Return to the SS Art Temple marble collections.",missing_body,index=False,missing=True)
    discovery()
    write(".nojekyll","")
    print(f"Built catalogue; {len(pages)} indexable URLs; {sum(len(c['live']) for c in CATEGORIES)} catalogue photographs.")
