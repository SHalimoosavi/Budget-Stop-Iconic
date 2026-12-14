#!/usr/bin/env python3
"""Build Budget Stop Iconic -> dist/.  Usage: python3 build.py [https://site-url/]  (or env SITE_URL, GSC_TOKEN)"""
import os,re,sys,json,shutil,datetime,html
from urllib.parse import quote
R=os.path.dirname(os.path.abspath(__file__));S=R+'/src';D=R+'/dist'
URL=(sys.argv[1] if len(sys.argv)>1 else os.environ.get('SITE_URL','')).strip()
if URL and not URL.endswith('/'):URL+='/'
GSC=os.environ.get('GSC_TOKEN','').strip()
NUM='919985448055';TODAY=datetime.date.today().isoformat()
MAPS='https://www.google.com/maps/search/?api=1&query='+quote('Budget Stop Iconic Saidabad Hyderabad')
IG='https://www.instagram.com/budgetstopiconic/';YT='https://www.youtube.com/@BudgetstopIconic'
def wa(m):return f'https://wa.me/{NUM}?text='+quote(m,safe='')
MSG={'general':"Hello Budget Stop Iconic! I visited your website and would like to enquire about your collection. Please share the available products and pricing.",
'delivery':"Hello Budget Stop Iconic! I would like to know about delivery availability and delivery charges.",
'visit':"Hello Budget Stop Iconic! I would like to visit the store. Please confirm the store timings and the latest availability."}
def pm(n):return f"Hello Budget Stop Iconic! I am interested in {n}. Please share the price, available sizes, colours and availability."
E=html.escape
CATS=[('Track Pants &amp; Joggers','Sportswear styles','nike-panel-track-pants-sm.webp',600,794,'Woven track pants with contrast panels in brown, black, olive and red','#collection'),
('Cargo Pants','Multi-pocket styles','california-cargo-joggers-sm.webp',600,799,'Colour-block cargo joggers in green, orange, blue, red, black and grey','#collection'),
('Hoodie Sets','Hoodie and trouser looks','brown-hoodie-set.webp',540,960,'Model in a two-tone hoodie and matching trousers inside the store','#looks'),
('Casual Shirts','Statement and everyday','casual-shirts.webp',540,960,'Model in a casual shirt with black trousers at the store','#looks')]
cats=''.join(f'<a class="cat rv" href="{h}"><img src="assets/img/{i}" width="{w}" height="{hh}" loading="lazy" alt="{E(a)}"><span>{n}<small>{s}</small></span></a>' for n,s,i,w,hh,a,h in CATS)
PROD=[('Zip-Panel Woven Track Pants','Track Pants & Joggers','nike-panel-track-pants','Woven track pants with contrast side panels and zip detailing, photographed in brown, black, olive, grey and red.',1080,1430,'Six woven track pants with contrast white side panels laid flat, in brown, black, olive, grey and red'),
('Colour-Block Cargo Joggers','Cargo Pants','california-cargo-joggers','Colour-block cargo joggers with multiple flap pockets and elasticated cuffs, photographed in green, orange, blue, red, black and grey.',1080,1439,'Six colour-block cargo joggers with flap pockets laid flat in green, orange, blue, red, black and grey')]
coll=''
for n,c,i,d,w,h,a in PROD:
    coll+=(f'<article class="card rv" data-name="{E(n)}" data-cat="{E(c)}" data-desc="{E(d)}" data-img="assets/img/{i}.webp" data-alt="{E(a)}" data-wa="{wa(pm(n))}">'
    f'<a class="im" href="assets/img/{i}.webp" data-open aria-label="View details: {E(n)}"><img src="assets/img/{i}-sm.webp" srcset="assets/img/{i}-sm.webp 600w, assets/img/{i}.webp 1080w" sizes="(min-width:900px) 440px, 92vw" width="{w}" height="{h}" loading="lazy" alt="{E(a)}"></a>'
    f'<div class="tx"><p class="k">{E(c)}</p><h3>{E(n)}</h3><div class="row"><a class="btn btn-line" href="assets/img/{i}.webp" data-open>View Details</a><a class="btn btn-gold" href="{wa(pm(n))}" target="_blank" rel="noopener noreferrer">Enquire on WhatsApp</a></div></div></article>')
LOOK=[('camo-cargo','Camo Cargo Trousers with Black Shirt','Cargo Pants & Shirts'),('brown-hoodie-set','Two-Tone Hoodie and Trouser Set','Hoodie Sets'),
('usa-hoodie-set','Colour-Block Hoodie with Wide-Leg Trousers','Hoodie Sets'),('casual-shirts','Textured Casual Shirt with Black Trousers','Casual Shirts'),
('shirt-look','Statement Shirt with Relaxed Trousers','Casual Shirts'),('storefront-checks','Checked Shirt with Relaxed Trousers','Casual Shirts')]
looks=''.join(f'<article class="reel rv"><div class="pl"><img src="assets/img/{k}.webp" width="540" height="960" loading="lazy" alt="Video preview: {E(n)}"><button type="button" data-src="assets/video/{k}.mp4" data-label="{E(n)}" aria-label="Play video: {E(n)}"><b></b></button></div>'
 f'<div class="tx"><p class="eyebrow">{E(c)}</p><h3>{E(n)}</h3><a class="btn btn-line" href="{wa(pm(n))}" target="_blank" rel="noopener noreferrer">Enquire on WhatsApp</a></div></article>' for k,n,c in LOOK)
FAQ=[("Where is Budget Stop Iconic located?","Budget Stop Iconic is in Saidabad, beside the DCP Office, Hyderabad, Telangana, India. Use the Get Directions button on this page to open it in Google Maps."),
("What are the store opening hours?","The store is open from 9:00 AM to 11:00 PM."),
("How can I find out product prices?","Prices depend on current stock, so please enquire on WhatsApp at +91 99854 48055. Share the product you like and the team will reply with the price, sizes and availability."),
("Does Budget Stop Iconic offer delivery?","Yes, delivery is available. Delivery charges are payable by the customer. Please confirm delivery availability and charges on WhatsApp."),
("How can I place an order?","Message the store on WhatsApp at +91 99854 48055 with the product you want. The team will confirm availability, delivery details and your order there."),
("How can I see the latest collection?","Browse the collection and trending looks on this page, follow @budgetstopiconic on Instagram, watch the YouTube channel, or visit the store in Saidabad."),
("How can I contact the store?","Call or WhatsApp +91 99854 48055, email budgetstopiconic@gmail.com, or visit the store in Saidabad, beside the DCP Office, Hyderabad.")]
faq=''.join(f'<details class="rv"><summary><h3>{E(q)}</h3></summary><p>{E(a)}</p></details>' for q,a in FAQ)
def ld():
    sid=URL+'#store' if URL else None
    st={"@type":"ClothingStore","name":"Budget Stop Iconic","alternateName":"Budget Stop Iconic Premium Men's Wear","description":"Budget Stop Iconic is a premium men's wear clothing store in Saidabad, Hyderabad, offering trending men's attire including track pants, cargo joggers, hoodie sets and casual shirts.",
    "telephone":"+919985448055","email":"budgetstopiconic@gmail.com","founder":{"@type":"Person","name":"Razi Najafi"},
    "address":{"@type":"PostalAddress","streetAddress":"Beside DCP Office, Saidabad","addressLocality":"Hyderabad","addressRegion":"Telangana","addressCountry":"IN"},
    "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","opens":"09:00","closes":"23:00"}],"hasMap":MAPS,"sameAs":[IG,YT],
    "areaServed":{"@type":"City","name":"Hyderabad"},"knowsAbout":["Men's clothing","Track pants","Cargo pants","Hoodies","Casual shirts"]}
    web={"@type":"WebSite","name":"Budget Stop Iconic","inLanguage":"en-IN"}
    page={"@type":"WebPage","name":"Budget Stop Iconic | Premium Men's Wear in Saidabad, Hyderabad","inLanguage":"en-IN"}
    if URL:
        st.update({"@id":sid,"url":URL,"image":URL+"og-image.jpg","logo":URL+"assets/img/logo.png"})
        web.update({"@id":URL+"#website","url":URL,"publisher":{"@id":sid}});page.update({"@id":URL+"#webpage","url":URL,"isPartOf":{"@id":URL+"#website"},"about":{"@id":sid}})
    fq={"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}
    return '<script type="application/ld+json">'+json.dumps({"@context":"https://schema.org","@graph":[st,web,page,fq]},ensure_ascii=False)+'</script>'
shutil.rmtree(D,ignore_errors=True);shutil.copytree(S,D)
h=open(S+'/index.html',encoding='utf8').read()
h=re.sub(r'\{\{wa:(\w+)\}\}',lambda m:wa(MSG[m[1]]).replace('&','&amp;'),h)
for k,v in {'{{CATS}}':cats,'{{COLLECTION}}':coll,'{{LOOKS}}':looks,'{{FAQ}}':faq,'{{MAPS}}':MAPS,'{{YEAR}}':str(datetime.date.today().year),'{{JSONLD}}':ld(),
 '{{GSC}}':f'<meta name="google-site-verification" content="{E(GSC)}">' if GSC else ''}.items():h=h.replace(k,v)
h=re.sub(r'<!--ABS-->(.*?)<!--/ABS-->',(lambda m:m[1]) if URL else '',h,flags=re.S).replace('{{SITE_URL}}',URL)
open(D+'/index.html','w',encoding='utf8').write(h)
open(D+'/404.html','w',encoding='utf8').write(re.sub(r'<main.*?</main>','<main id="main" class="sec"><div class="wrap narrow center"><h1>Page not found</h1><p>This page does not exist. <a href="./">Return to Budget Stop Iconic</a>.</p></div></main>',h,flags=re.S).replace('<title>','<title>Page not found | ',1).replace('<meta name="robots" content="index,follow','<meta name="robots" content="noindex,follow').replace('href="#','href="./#').replace('href="assets/','href="/assets/') if False else
 '<!DOCTYPE html><html lang="en-IN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex"><title>Page not found | Budget Stop Iconic</title><style>body{background:#0b0a09;color:#efe8d8;font:1.1rem system-ui;display:grid;place-items:center;min-height:100vh;text-align:center;margin:0;padding:24px}a{color:#d4af5f}</style></head><body><main><h1>Page not found</h1><p>This page does not exist.</p><p><a href="./">Go to Budget Stop Iconic</a></p></main></body></html>')
open(D+'/.nojekyll','w').close()
if URL:
    open(D+'/sitemap.xml','w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1"><url><loc>{URL}</loc><lastmod>{TODAY}</lastmod><changefreq>weekly</changefreq><priority>1.0</priority><image:image><image:loc>{URL}assets/img/store.webp</image:loc></image:image></url></urlset>\n')
    open(D+'/robots.txt','w').write(f'User-agent: *\nAllow: /\n\nSitemap: {URL}sitemap.xml\n')
else:open(D+'/robots.txt','w').write('User-agent: *\nAllow: /\n')
open(D+'/manifest.webmanifest','w').write(json.dumps({"name":"Budget Stop Iconic","short_name":"Budget Stop","description":"Premium Men's Wear, Saidabad, Hyderabad","start_url":"./","scope":"./","display":"browser","background_color":"#0b0a09","theme_color":"#0b0a09","icons":[{"src":"icon-192.png","sizes":"192x192","type":"image/png"},{"src":"icon-512.png","sizes":"512x512","type":"image/png"}]}))
open(D+'/llms.txt','w').write(f"""# Budget Stop Iconic
> Budget Stop Iconic is a premium men's wear clothing store in Saidabad, Hyderabad, Telangana, India. Owner: Razi Najafi.

## Facts
- Category: Men's clothing store (trending men's attire: track pants, cargo joggers, hoodie sets, casual shirts)
- Address: Saidabad, beside DCP Office, Hyderabad, Telangana, India
- Hours: 9:00 AM - 11:00 PM
- Phone / WhatsApp: +91 99854 48055
- Email: budgetstopiconic@gmail.com
- Delivery: Available. Delivery charges are payable by the customer. Confirm on WhatsApp.
- Prices: Not listed online. Customers enquire via WhatsApp for current pricing and availability.
- Instagram: {IG}
- YouTube: {YT}
- Website: {URL or '(set after deployment)'}
""")
print('built',D,'URL=',URL or '(none)')
