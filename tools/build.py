"""Render the static catalogue from the photographs present in the checkout."""
import argparse
import json
import os
import shutil
from html import escape
from pathlib import Path
from urllib.parse import quote, urlencode, urlsplit
from xml.etree.ElementTree import Element, SubElement, tostring

from PIL import Image, ImageOps
from catalogue import CATEGORIES, GENERAL_FAQS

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
            return f"https://{project_host}/"
        return deployment.rstrip("/") + "/"
    return "https://prataprathore7773malas-beep.github.io/sstempleart/"


BASE = site_url()
PHONE = "+91 63757 55651"
WA = "https://wa.me/916375755651"
ADDRESS = "Ghati Road, near Ganesh Colony, Makrana 341505, Rajasthan, India"
MAP = "https://www.google.com/maps/search/?" + urlencode({"api": 1, "query": "SS Art Temple, " + ADDRESS})
SITE_NAME = "SS Art Temple"
editorial = "assets/editorial/"
pages = []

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
    <nav id="primary-nav" aria-label="Main navigation"><a href="{root}index.html#collections">Craftsmanship</a><a href="{root}about/index.html">Our workshop</a><a href="{root}contact/index.html">Visit us</a></nav>
    <a class="nav-enquire" href="{root}contact/index.html#enquire">Enquire</a></div></header>'''

def footer(root):
    return f'''<footer><div class="wrap footer-grid"><div><a class="brand foot-brand" href="{root}index.html">{mark(root)}</a>
    <p>Marble carving and inlay from<br>Makrana, Rajasthan.</p></div>
    <div><h2>Craftsmanship</h2>{''.join(action(c['name'],root+local(c['slug']+'/'),'foot-link') for c in CATEGORIES)}</div>
    <div><h2>Workshop</h2>{action('Our story',root+'about/index.html','foot-link')}{action('Visit & enquire',root+'contact/index.html','foot-link')}{action('Order questions',root+'index.html#questions','foot-link')}</div>
    <div><h2>Get in touch</h2>{action(PHONE,'tel:+916375755651','foot-link')}{action('WhatsApp',WA,'foot-link')}<p>Daily, 9 am – 9 pm IST</p></div></div>
    <div class="wrap foot-base"><span>© SS Art Temple</span><span>Makrana, Rajasthan, India</span></div></footer>'''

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
    write(path, f'''<!doctype html><html lang="en-IN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{e(title)}</title><meta name="description" content="{e(desc)}"><meta name="robots" content="{'index,follow' if index else 'noindex,follow'}">
    <link rel="canonical" href="{e(url)}"><meta name="theme-color" content="#f9f6ef">
    <meta property="og:type" content="website"><meta property="og:site_name" content="SS Art Temple"><meta property="og:locale" content="en_IN">
    <meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{e(url)}"><meta property="og:image" content="{e(image)}">
    <meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{e(image)}">
    <link rel="icon" href="{root}assets/emblem.svg" type="image/svg+xml"><link rel="preload" href="{root}assets/fonts/garamond-regular.woff" as="font" type="font/woff" crossorigin>
    <link rel="stylesheet" href="{root}styles.css"><noscript><style>@media(max-width:760px){{.mast-inner{{height:auto;min-height:4.5rem;padding-block:.7rem;grid-template-columns:1fr auto}}.mast-inner .brand{{grid-column:1}}.menu-toggle{{display:none}}#primary-nav{{display:flex;position:static;grid-column:1/-1;grid-row:2;justify-content:center;gap:1rem;padding:0;border:0;box-shadow:none}}#primary-nav a{{border:0}}.nav-enquire{{grid-column:2;grid-row:1}}}}</style></noscript><script src="{root}app.js" defer></script><script type="application/ld+json">{ld}</script></head><body>
    {header(root)}<main id="main">{crumbs(root,trail) if trail and not missing else ''}{body}</main>{footer(root)}</body></html>''')
    if index:
        pages.append(url)

def prepare_products():
    details = json.loads((ROOT/'product-details.json').read_text())
    for c in CATEGORIES:
        products = c["products"] = []
        for i in range(1,len(c["files"])+1):
            ref = f"{c['code']}-{i:02}"
            route = f"{c['slug']}/design-{i:02}/"
            stem = f"{c['prefix']}-{i:02}"
            filename = c["files"][i-1]
            candidates = [ROOT/filename, ROOT/'assets/products'/c['slug']/filename, ROOT/'assets/products'/filename]
            path = next((p for p in candidates if p.is_file()), candidates[0])
            exterior = c['slug']=='marble-mandirs' and i>32
            info = details.get(ref,{})
            product = dict(ref=ref, route=route, name=info.get('name') or (f"Exterior marble mandir {i-32:02}" if exterior else f"{c['singular']} {i:02}"),
                           alt=info.get('alt') or f"{c['singular']} design {i:02}", desc=info.get('description',''), variants={}, exterior=exterior)
            products.append(product)
            if path.is_file():
                with Image.open(path) as source:
                    im = ImageOps.exif_transpose(source).convert("RGB")
                    for size in (480,960):
                        thumb = im.copy()
                        thumb.thumbnail((size,round(size*1.4)))
                        filename = f"assets/optimised/{c['slug']}/{stem}-{size}.webp"
                        dest = output/filename
                        dest.parent.mkdir(parents=True, exist_ok=True)
                        thumb.save(dest,quality=81,method=4)
                        product['variants'][size] = (filename,*thumb.size)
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
    video = ('''<video muted loop playsinline preload="none" aria-hidden="true" data-src="hero1.mp4"></video>
    <button class="film-toggle" type="button" hidden>Play film</button>''' if (ROOT/"hero1.mp4").is_file() else "")
    story = action("Inside the workshop","about/index.html","underlink")
    home_faq = GENERAL_FAQS[1:]
    note = ('<p class="image-note">Collection imagery includes illustrative design studies. Current product photographs are available from the workshop.</p>' if any(not c['live'] for c in CATEGORIES) else '')
    body = f'''<section class="hero"><div class="hero-photo"><picture><source media="(max-width: 680px)" srcset="{editorial}jaali-study-small.webp">
    <img src="{editorial}jaali-study.webp" width="1000" height="1333" alt="Circular floral jaali framed by a carved marble arch, design study" fetchpriority="high"></picture></div>{video}
    <div class="hero-inner wrap"><div class="hero-copy"><p class="overline ornament">Makrana · Since 1962</p>
    <h1>The art of<br><em>Makrana marble.</em></h1><p class="hero-intro">Hand-carved mandirs, fountains and objects for the home, from our family workshop in Rajasthan.</p>
    {action('Explore our craftsmanship','#collections','btn ivory')}</div></div></section>
    <section class="wrap section" id="collections"><div class="section-title centered"><p class="overline">A legacy carved in stone · Since 1962</p><h2>Our <em>Craftsmanship</em></h2></div>
    <div class="collection-grid">{''.join(collection_card(c) for c in CATEGORIES)}</div>{note}</section>
    <section class="atelier"><div class="wrap atelier-grid"><figure class="atelier-pic"><img src="{editorial}inlay-detail.webp" alt="A close-up study of coloured stone being set into a floral marble pattern" width="640" height="960" loading="lazy"></figure>
    <div class="atelier-copy"><p class="overline ornament">The Makrana workshop</p><h2>Three generations<br>of <em>stonework.</em></h2>
    <p>SS Art Temple has worked in marble since 1962. In our workshop, a mandir takes shape in the arch of a doorway, the cut of a jaali and the final polish of the stone.</p>{story}</div></div></section>
    <section class="wrap section qa-split" id="questions"><div><p class="overline">Before you commission</p><h2>Your <em>questions.</em></h2></div>{faq_markup(home_faq)}</section>
    <section class="enquire-band"><div class="wrap"><div><p class="overline">Custom commissions</p><h2>Have a piece <em>in mind?</em></h2></div>{action('Speak to the workshop','contact/index.html#enquire','btn ivory')}</div></section>'''
    page('',"SS Art Temple | Makrana Marble Mandirs, Fountains & Handicrafts","Explore marble mandirs, fountains, handicrafts, Tulsi pots, jaali and wall murals from SS Art Temple, a family marble workshop in Makrana, Rajasthan, established in 1962.",body,
         extra=[business(),{"@type":"WebSite","@id":BASE+"#website","url":BASE,"name":SITE_NAME,"publisher":{"@id":BASE+"#workshop"}},graph_faq(home_faq)])

def related(c,root):
    return '<nav class="related" aria-label="Other collections"><h2>Other collections</h2>'+''.join(action(o['name'],root+local(o['slug']+'/'),'underlink') for o in CATEGORIES if o!=c)+'</nav>'

def collection(c):
    root='../'
    slug=c['slug']+'/'
    refs = ''.join(action(p['ref']+' · '+p['name'],root+local(p['route']),'ref-link') for p in c['products'])
    reference_index = f'<details class="reference-index"><summary>Browse all {len(c["products"])} design references</summary><div class="ref-grid">{refs}</div></details>'
    live=c['live']
    def cards(items):
        return '<div class="product-grid">'+''.join(f'<a class="product-card" href="{root}{local(p["route"])}"><div>{product_img(p,root)}</div><small>{e(p["ref"])}</small><h3>{e(p["name"])}</h3></a>' for p in items)+'</div>' if items else ''
    interior=[p for p in live if not p['exterior']]
    exterior=[p for p in live if p['exterior']]
    split=max(1,(len(interior)+1)//2)
    guide=c['guide']
    gallery=cards(interior[:split])+f'<article class="craft-editorial"><h2>{e(guide[0])}</h2><p>{e(guide[1])}</p></article>'+cards(interior[split:])
    if c['slug']=='marble-mandirs':
        gallery+='<section class="exterior-gallery"><h2>Exterior Marble Mandirs</h2><p>Outdoor temple designs require attention to foundation, drainage, weather exposure and assembly. Share site dimensions with the workshop.</p>'+cards(exterior)+'</section>'
    if not live:
        gallery+=f'<div class="photo-enquiry">{action("Request design photographs",enquiry("Hello SS Art Temple, please share current design photographs."),"underlink")}</div>'
    caption = '' if live else '<figcaption>Collection study</figcaption>'
    body=f'''<section class="wrap collection-intro"><div>{action("Back to Home",root+"index.html","underlink")}<p class="overline ornament">The craftsmanship</p><h1>{e(c['name'])}</h1><p class="lead">{e(c['intro'])}</p>{action('Enquire on WhatsApp',enquiry('Hello SS Art Temple, I would like to enquire about '+c['name']+'.'),'btn')}</div><figure>{pic(c,root,hero=True)}{caption}</figure></section>
    <section class="wrap section gallery"><div class="section-title"><h2>Explore the <em>designs.</em></h2></div>{gallery}{reference_index}</section>
    <section class="tint"><div class="wrap section qa-split"><div><p class="overline">Collection guide</p><h2>Questions about<br><em>{e(c['short'].lower())}.</em></h2></div>{faq_markup(c['faqs'])}</div></section>
    <div class="wrap">{related(c,root)}</div>'''
    graph=[graph_faq(c['faqs'])]
    if live:
        graph.append({"@type":"ItemList","numberOfItems":len(live),"itemListElement":[{"@type":"ListItem","position":i,"url":BASE+p['route'],"name":p['name']} for i,p in enumerate(live,1)]})
    page(slug,c['name']+" in Makrana, Rajasthan | SS Art Temple",c['intro'],body,trail=[(c['name'],slug)],extra=graph,page_type="CollectionPage",share_image=live[0]['variants'][960][0] if live else None)

def design(c,p):
    root="../../"
    live=bool(p['variants'])
    desc=p['desc'] or f"Ask SS Art Temple in Makrana about {p['name'].lower()} (reference {p['ref']}), available sizes, carving details and delivery to your city."
    photo=(product_img(p,root,False) if live else '<div class="photo-pending"><img src="../../assets/emblem.svg" width="76" height="84" alt=""><span>Photograph on request</span></div>')
    graph=[]
    if live:
        graph=[{"@type":"Product","@id":BASE+p['route']+"#product","url":BASE+p['route'],"name":p['name'],"sku":p['ref'],
                "image":BASE+p['variants'][960][0],"brand":{"@type":"Brand","name":SITE_NAME},"manufacturer":{"@id":BASE+"#workshop"},
                "description":desc,"category":c['name']}]
    message=f"Hello SS Art Temple, please share photographs, sizes and a quotation for {p['name']} (reference {p['ref']}). {BASE+p['route']}"
    body=f'''<section class="wrap design-view"><div class="design-photo">{photo}</div><div><p class="overline">{e(c['name'])} · {p['ref']}</p>
    <h1>{e(p['name'])}</h1><p class="lead">{e(desc)}</p>{action('Enquire about this design',enquiry(message),'btn')}<p>{action('Back to '+c['name'],'../index.html','underlink')}</p></div></section>'''
    page(p['route'],p['name']+" · "+p['ref']+" | SS Art Temple",desc,body,trail=[(c['name'],c['slug']+'/'),(p['ref'],p['route'])],index=live,extra=graph,share_image=p['variants'][960][0] if live else None)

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
    sitemap=Element("urlset",xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
    for url in pages:
        SubElement(SubElement(sitemap,"url"),"loc").text=url
    write("sitemap.xml",tostring(sitemap,encoding="utf-8",xml_declaration=True).decode())
    write("robots.txt","User-agent: *\nAllow: /\n\nSitemap: "+BASE+"sitemap.xml\n")
    notes=['# SS Art Temple','', '> Family marble workshop in Makrana, Rajasthan, India, established in 1962. The workshop makes custom carved marble work and stone inlay.', '',
           '## Official pages','',f'- [Home]({BASE}): Collections and common commissioning questions.',f'- [Our workshop]({BASE}about/): History, materials and craft.',
           f'- [Contact]({BASE}contact/): Visit the workshop or enquire about a design.','','## Collections','']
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
        for filename in ("styles.css","app.js","hero1.mp4"):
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
    missing_body=f'<section class="wrap section error-page"><p class="overline">Page 404</p><h1>Page not found.</h1><p>This address may have changed. Explore the six marble collections or contact the workshop.</p>{action("Back to collections",BASE+"#collections")}</section>'
    page("", "Page not found | SS Art Temple","Return to the SS Art Temple marble collections.",missing_body,index=False,missing=True)
    discovery()
    write(".nojekyll","")
    print(f"Built catalogue; {len(pages)} indexable URLs; {sum(len(c['live']) for c in CATEGORIES)} catalogue photographs.")
