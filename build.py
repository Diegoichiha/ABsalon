# -*- coding: utf-8 -*-
"""Genera el sitio estático de AB Salon Equipment (rediseño sobre estructura Furnexa).
Uso: python build.py  ->  escribe los .html en esta carpeta."""
import os, re, html
ROOT = os.path.dirname(os.path.abspath(__file__))
PHONE1, PHONE2 = "727.531.5405", "800.393.2679"
TEL1, TEL2 = "tel:7275315405", "tel:8003932679"
ADDR = "14220 66th Street North, Suite E, Clearwater, FL"
HOURS = "Mon–Fri · 9am – 5pm"

# id real del sitio actual -> nombre corto
S = {83:"All-Purpose & Recline Chairs",6:"Hydraulic Styling Chairs",709:"Electric Styling Chairs",14:"Barber Chairs",154:"Hair Dryer Chairs",
97:"Technician & Reception Chairs",100:"Client Service Chairs",68:"Salon & Spa Stools",82:"Anti-Fatigue Mats",70:"Wall Styling Stations",
162:"Portable Roller Stations & Carts",85:"Back-to-Back Island Stations",93:"Wet Styling Stations",698:"Barber Stations",699:"Shampoo & Backwash Cabinets",
342:"Storage Cabinets & Lockers",105:"Color Storage Bars",26:"Vanity & Barber Mirrors",764:"Cosmetology School Equipment",634:"Salon Hair Dryers",
805:"Adjust-a-Sink (Wheelchair Accessible)",888:"Color & Heat Processors",18:"Backwash & Sidewash Systems",286:"YUME Head Spa",767:"Wall Mount Shampoo Cabinets",
863:"Shampoo Wet Stations",19:"Shampoo Chairs",47:"Shampoo Bowls",860:"Color Bar Systems",341:"Backwash Hamper Cabinets",695:"Roller Color Carts & Trays",
872:"Reception Desks & Waiting Room",61:"Retail Displays",716:"Shoe Shine Stands",52:"Barber Poles",72:"Multi-Purpose Stools",48:"Water Fountains & Displays",
2:"Pedicure Spas",183:"Portable Pedicure Stations",22:"Pedicure Stools & Technician Chairs",51:"Pedicure Carts & Trays",456:"Mani-Pedi Parts & Accessories",
28:"Manicure & Nail Tables",78:"Manicure & Pedicure Stools",334:"Manicure Roller Carts",333:"Nail Polish Display Racks",562:"Electric Treatment Beds",
37:"Hydraulic Facial & Treatment Beds",108:"Manual Lift Massage Beds",167:"Stationary Massage Tables",121:"Portable Massage Tables & Chairs",438:"Massage & Technician Stools",
46:"Facial Steamers",852:"Magnifying Lamps",876:"Steamer & Mag Lamp Combos",599:"Skin Care Machine Parts",39:"Hot Towel Cabinets & Sanitizers",
845:"Best-Selling Salon Parts",140:"Shampoo Bowl Parts",139:"Hair Dryer Parts",834:"Cabinetry Parts",65:"Salon Chair Parts",723:"Barber Pole Parts",
77:"Pedicure Spa Parts",606:"Massage Accessories",54:"Beauty Appliances & Blow Dryers"}

# slug, nombre, foto tarjeta (real del sitio, 250px), foto banner (stock), texto, ids
CATS = [
 ("seating","Salon Chairs","cat5.jpg","hero1.jpg","Hydraulic and electric styling chairs, barber chairs, dryer chairs, stools and anti-fatigue mats.",[6,709,14,83,154,97,100,68,82]),
 ("stations","Stations & Storage","cat23.jpg","hero3.jpg","Wall stations, portable roller carts, back-to-back islands, cabinets, lockers and color bars.",[70,162,85,93,698,699,342,105,860]),
 ("shampoo","Shampoo Systems","cat17.jpg","salon.jpg","Backwash and sidewash systems, shampoo chairs, bowls and wall-mount cabinets.",[18,286,767,863,19,47,341,699]),
 ("nail","Nail Salon","cat844.jpg","pedi.jpg","Pedicure spas, nail tables, technician stools, carts and polish displays.",[2,183,22,51,28,78,334,333,456]),
 ("barber","Barber Shop","cat13.jpg","barber.jpg","Barber chairs and stations, mirrors, poles, shoe-shine stands and floor mats.",[14,698,26,52,716,72,82]),
 ("hair","Hair Salon","cat57.jpg","salon.jpg","Hair dryers, processors, mirrors, accessible sinks and cosmetology school equipment.",[26,634,888,805,764,70,162,54]),
 ("reception","Reception Area","cat9.jpg","recep.jpg","Reception desks, waiting-room seating, retail displays and water features.",[872,61,716,72,48]),
 ("spa","Esthetician & Spa","cat40.jpg","spa.jpg","Treatment and massage beds, facial steamers, magnifying lamps and hot towel cabinets.",[562,37,108,167,121,438,46,852,876,39,599,606]),
 ("parts","Parts & Accessories","cat57.jpg","bw.jpg","Replacement parts for chairs, shampoo bowls, dryers, cabinetry, poles and pedicure spas.",[845,65,140,139,834,723,77,606,54]),
]
CD = {c[0]: c for c in CATS}
PIMG = {"seating":["hero1.jpg","salon.jpg","barber.jpg","moody.jpg"],"stations":["hero3.jpg","hero2.jpg","salon.jpg"],"shampoo":["hero3.jpg","salon.jpg"],
"nail":["pedi.jpg","nailblue.jpg"],"barber":["barber.jpg","moody.jpg","hero2.jpg","gold.jpg"],"hair":["salon.jpg","hero3.jpg","hero1.jpg"],
"reception":["recep.jpg","hero3.jpg"],"spa":["spa.jpg","pedi.jpg"],"parts":["bw.jpg","moody.jpg"]}
def slug(s): return re.sub(r"[^a-z0-9]+","-",s.lower()).strip("-")
def sub_img(cat, k): l = PIMG[cat]; return "assets/img/" + l[k % len(l)]

# producto -> (cat principal, [cats])
PROD = {}
for c in CATS:
    for k, i in enumerate(c[5]):
        p = PROD.setdefault(i, {"id": i, "name": S[i], "slug": slug(S[i]), "cats": [], "img": None, "main": c[0], "k": k})
        p["cats"].append(c[0])
for p in PROD.values(): p["img"] = sub_img(p["main"], p["k"])

ICO = {"search":'<svg viewBox="0 0 24 24"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg>',
"bag":'<svg viewBox="0 0 24 24"><path d="M6 8h12l-1 12H7L6 8z"/><path d="M9 8a3 3 0 016 0"/></svg>',
"menu":'<svg viewBox="0 0 24 24"><path d="M4 8h16M4 16h16"/></svg>',
"up":'<svg viewBox="0 0 24 24"><path d="M6 15l6-6 6 6"/></svg>',"dn":'<svg viewBox="0 0 24 24"><path d="M6 9l6 6 6-6"/></svg>',
"l":'<svg viewBox="0 0 24 10"><path d="M24 5H2M6 1L2 5l4 4"/></svg>',"r":'<svg viewBox="0 0 24 10"><path d="M0 5h22M18 1l4 4-4 4"/></svg>'}
ICO.update({
"chair":'<svg viewBox="0 0 24 24"><path d="M7 3h10v8H7zM5 11h14v3H5zM12 14v5M8 21h8"/></svg>',
"mirror":'<svg viewBox="0 0 24 24"><ellipse cx="12" cy="10" rx="5.5" ry="7.5"/><path d="M12 17.5V21M8.5 21h7"/></svg>',
"scissors":'<svg viewBox="0 0 24 24"><circle cx="6" cy="7" r="2.6"/><circle cx="6" cy="17" r="2.6"/><path d="M8 8.6L20 18M8 15.4L20 6"/></svg>',
"bowl":'<svg viewBox="0 0 24 24"><path d="M3 10h18c0 5-4 8-9 8s-9-3-9-8zM12 18v3M8 21h8M8 6c0-2 2-3 4-3"/></svg>',
"dryer":'<svg viewBox="0 0 24 24"><path d="M3 8a4 4 0 014-4h7a4 4 0 014 4v2a4 4 0 01-4 4H7a4 4 0 01-4-4zM11 14v7h4v-7M20 7v4"/></svg>',
"truck":'<svg viewBox="0 0 24 24"><path d="M2 6h11v10H2zM13 9h4l4 4v3h-8"/><circle cx="6.5" cy="18" r="1.8"/><circle cx="16.5" cy="18" r="1.8"/></svg>',
"phone":'<svg viewBox="0 0 24 24"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 005 5L15 13l5 2v4a2 2 0 01-2 2A16 16 0 013 6a2 2 0 012-2z"/></svg>',
"ruler":'<svg viewBox="0 0 24 24"><path d="M3 16L16 3l5 5L8 21zM7 12l2 2M10 9l2 2M13 6l2 2"/></svg>',
"wrench":'<svg viewBox="0 0 24 24"><path d="M14.5 6.5a4 4 0 005 5L10 21a2.1 2.1 0 01-3-3l9.5-9.5z"/></svg>',
"tag":'<svg viewBox="0 0 24 24"><path d="M3 12V4h8l10 10-8 8z"/><circle cx="7.5" cy="8.5" r="1"/></svg>',
"cabinet":'<svg viewBox="0 0 24 24"><path d="M4 3h16v18H4zM12 3v18M9 11v2M15 11v2"/></svg>',
"pin":'<svg viewBox="0 0 24 24"><path d="M12 21s-7-6.2-7-11a7 7 0 0114 0c0 4.8-7 11-7 11z"/><circle cx="12" cy="10" r="2.5"/></svg>',
"clock":'<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
"check":'<svg viewBox="0 0 24 24"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>',
"calendar":'<svg viewBox="0 0 24 24"><path d="M4 6h16v14H4zM4 10h16M8 3v4M16 3v4"/></svg>',
"arrow":'<svg viewBox="0 0 24 24"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
"quote":'<svg viewBox="0 0 24 24"><path d="M4 5h16v11H9l-5 4z"/></svg>'})
NAVS = [("index.html","Home"),("shop.html","Shop"),("about.html","About"),("design.html","Design"),("blog.html","Blog"),("contact.html","Contact")]

def head(title, desc, cur, always=False):
    nav = "".join('<a href="%s"%s>%s</a>' % (h, ' class="on"' if h == cur else "", n) for h, n in NAVS)
    mob = "".join('<a href="%s">%s</a>' % (h, n) for h, n in NAVS)
    return ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
    '<title>%s</title><meta name="description" content="%s"><link rel="stylesheet" href="assets/styles.css?v=13"></head><body>'
    '<header class="hd%s"><a class="logo" href="index.html"><b>AB</b><span>AB SALON EQUIPMENT<small>SINCE 1982 · CLEARWATER, FL</small></span></a>'
    '<nav class="nav">%s</nav><div class="hr"><a class="ph" href="%s">%s<span>%s</span></a>'
    '<a class="ib" href="shop.html" aria-label="Search">%s</a><button class="ib open-q" aria-label="Quote list">%s<i class="qc" style="display:none">0</i></button>'
    '<button class="ib burger" aria-label="Menu">%s</button></div></header><nav class="mnav">%s</nav>'
    % (html.escape(title), html.escape(desc), " always" if always else "", nav, TEL1, ICO["phone"], PHONE1, ICO["search"], ICO["bag"], ICO["menu"], mob))

def foot():
    cats = "".join('<li><a href="cat-%s.html">%s</a></li>' % (c[0], c[1]) for c in CATS[:6])
    return ('<footer class="ft"><div class="nl"><div><span class="eyebrow" style="color:#888">Newsletter</span><h2>New arrivals &amp; deals</h2></div><form class="f" onsubmit="return false"><input type="email" placeholder="Your email"><button>Join</button></form></div><div class="g"><div><a class="logo" href="index.html"><b>AB</b><span>AB SALON EQUIPMENT</span></a>'
    '<p style="margin-top:22px;max-width:34ch">One source, one choice, one company. Salon, spa, nail and barber equipment since 1982.</p>'
    '<p style="margin-top:22px">%s<br>%s<br>%s</p><p><a href="%s">%s</a> · <a href="%s">%s</a></p></div>'
    '<div><h4>Links</h4><ul><li><a href="index.html">Home</a></li><li><a href="shop.html">Shop</a></li><li><a href="about.html">About us</a></li><li><a href="design.html">Layout &amp; design</a></li><li><a href="blog.html">Blog</a></li><li><a href="contact.html">Contact</a></li></ul></div>'
    '<div><h4>Categories</h4><ul>%s</ul></div>'
    '<div><h4>Support</h4><ul><li><a href="contact.html">Request a quote</a></li><li><a href="contact.html">Parts help</a></li><li><a href="design.html">Floor planning</a></li><li><a href="contact.html">Shipping information</a></li></ul></div></div>'
    '<div class="lg">AB Salon Equipment</div><div class="cp"><span>© 2026 AB Salon Equipment. All rights reserved.</span><span>Redesign concept · prices on request (MAP)</span></div></footer>'
    '<div class="ov"></div><aside class="dr"><header><h3>Your quote list</h3><button class="close-q">Close ✕</button></header><ul></ul>'
    '<footer><a class="btn dk mail" href="contact.html">Send my quote request</a><a class="btn ol" href="%s">Call %s</a></footer></aside>'
    '<script src="assets/main.js?v=13"></script></body></html>' % (ADDR, HOURS, "&nbsp;", TEL1, PHONE1, TEL2, PHONE2, cats, TEL1, PHONE1))

def card(p, big=False):
    n = html.escape(p["name"])
    return ('<a class="pc" href="p-%s.html" data-nm="%s" data-c="%s"><div class="im"><div class="ph3"><img src="%s" alt="%s" loading="lazy"></div><span class="tag">Call for price</span></div>'
    '<div class="tx"><h3>%s</h3><div class="pr">%s<span>Call for best price</span></div><button class="q" data-n="%s" aria-label="Add to quote">%s<em>+ Quote</em></button></div></a>'
    % (p["slug"], n.lower(), " ".join(p["cats"]), p["img"], n, n, ICO["phone"], n, ICO["quote"]))

def write(name, s):
    open(os.path.join(ROOT, name), "w", encoding="utf-8").write(s)

# ---------------- BLOG DATA ----------------
POSTS = [
 {"slug":"care-tips-hydraulic-styling-chairs","cat":"Care & maintenance","title":"How to keep hydraulic styling chairs working and looking beautiful","img":"hero2.jpg","date":"Draft","read":"4 min",
  "lead":"Styling and barber chairs are tools in operation day after day. A few minutes of care keeps them running smoothly for years.",
  "body":[("Check the hardware","Make sure all screws and bolts have the correct tension: armrests, foot treadles, footrests and base plates. A loose screw stresses the metal, enlarges the screw hole and eventually leads to product failure. It is much better to simply tighten it."),
          ("Fix the spongy top","A styling chair top with a bouncy feel usually means air has entered the hydraulic system, often because the chair was pulled from the top. Seat someone in the chair, pump it as high as it will go and keep pumping to push the air out. Then step on the treadle until the chair reaches its lowest point. Repeat at least five times."),
          ("Keep it clean, carefully","Always follow the manufacturer’s cleaning instructions. Harsh chemicals can ruin upholstery and dull metal finishes, and the oils in skin shorten the life of vinyl. Vinyl cracks if it is not cleaned regularly, and it is susceptible to dye and staining."),
          ("Protect the upholstery","Drape the cape carefully over the chair and use fitted clear plastic back covers, which reputable manufacturers provide for their chairs.")],"cta":("p-hydraulic-styling-chairs.html","Shop hydraulic styling chairs")},
 {"slug":"hydraulic-vs-electric-styling-chairs","cat":"Buying guide","title":"Hydraulic or electric styling chair: which one fits your salon?","img":"hero1.jpg","date":"Draft","read":"3 min",
  "lead":"Both chair types do the same job. The difference is how you adjust height, and how that feels over a full day behind the chair.",
  "body":[("Hydraulic chairs","A swivel top and a hydraulic base controlled by a foot pedal: pump to the height you need and press the pedal to lower. Simple, proven and easy to service, with many parts available."),
          ("Electric chairs","If you want something friendlier for your back and feet, electric styling chairs raise and lower at the touch of a control instead of repeated pumping."),
          ("Don’t forget the floor","Pair either style with anti-fatigue chair mats: they are comfortable for your feet during long days."),
          ("Ready to ship or custom","Choose from ready-to-ship models when you need a chair quickly, or custom-make yours from an assortment of colors and designs. Many name-brand chairs ship free to commercial addresses.")],"cta":("cat-seating.html","See all salon chairs")},
 {"slug":"planning-your-salon-layout","cat":"Design","title":"Planning your salon layout before you buy a single chair","img":"hero3.jpg","date":"Draft","read":"3 min",
  "lead":"The right equipment in the wrong place costs time every day. Planning the floor first helps every purchase fit.",
  "body":[("Start with the space","Measure the room and mark doors, plumbing and electrical. Shampoo areas need water and drainage, so they usually decide where everything else goes."),
          ("Match services to stations","List the services you offer — hair, color, barbering, nails, esthetics — and give each its own work zone with storage within reach."),
          ("Let us help","AB Salon Equipment provides salon layouts and floor space planning at an inexpensive rate. Custom cabinetry and custom styling stations are very popular with clients who use the service.")],"cta":("design.html","Layouts & floor planning")},
 {"slug":"finding-the-right-replacement-part","cat":"Parts & support","title":"Can’t find the part you need? Here is how to get it","img":"bw.jpg","date":"Draft","read":"2 min",
  "lead":"Salon equipment lasts for years, and so should your chair. Most issues are solved with the right part.",
  "body":[("Look in the parts catalog","We carry parts for salon chairs, shampoo bowls, hair dryers, cabinetry, barber poles and pedicure spas."),
          ("Send us a picture","If you do not see the part you need on our site, contact us and send a picture of your chair’s hydraulics. We will try to get you the salon parts you need.")],"cta":("cat-parts.html","Browse parts & accessories")},
 {"slug":"setting-up-a-nail-station","cat":"Nail & spa","title":"Setting up a nail salon: spas, tables and stools","img":"pedi.jpg","date":"Draft","read":"3 min",
  "lead":"A comfortable nail station keeps clients relaxed and technicians productive.",
  "body":[("Pedicure first","Pedicure spas are the centerpiece. Decide between fixed spas and portable pedicure stations, then add technician stools and carts for color and service trays."),
          ("Manicure tables","Manicure and nail tables should suit your technicians’ reach and your floor plan. Nail polish display racks keep color within sight."),
          ("Parts and accessories","Keep replacement parts for pedicure spas and manicure equipment in mind from day one.")],"cta":("cat-nail.html","Shop nail salon equipment")},
 {"slug":"make-a-phone-call-map-pricing","cat":"Buying guide","title":"What “MAP” means and why we ask you to call","img":"recep.jpg","date":"Draft","read":"2 min",
  "lead":"Many manufacturers set a minimum advertised price. That is why our site says “Make A Phone Call”.",
  "body":[("Best price by phone","MAP means minimum advertised price. Instead of showing a number online, we quote your best price directly, so you get the real figure for your order."),
          ("What to have ready","Tell us the services you offer, the space you have and the look you want. We will help you choose the right chair, station or system to fit your services and interior design.")],"cta":("contact.html","Request a quote")},
]
def blog_card(p):
    return ('<a class="bc" data-cat="%s" data-t="%s" href="blog-%s.html"><img src="assets/img/%s" alt="" loading="lazy"><div class="ov2"></div><span class="pill2">%s</span><h3>%s</h3></a>'
            % (p["cat"], html.escape((p["title"]+" "+p["lead"]+" "+p["cat"]).lower()), p["slug"], p["img"], p["cat"], html.escape(p["title"])))
def blog():
    s = head("Blog | AB Salon Equipment", "Guides and tips for salon, spa, nail and barber owners.", "blog.html", True)
    s += hero("hero2.jpg", "Blog", "Articles", "Explore guides and stories for salon, spa, nail and barber owners.", "78vh")
    f = POSTS[0]
    cats = []
    for p in POSTS:
        if p["cat"] not in [c for c, _ in cats]: cats.append((p["cat"], sum(1 for q in POSTS if q["cat"] == p["cat"])))
    chips = '<button class="chip on" data-bc="all">All<em>%d</em></button>' % len(POSTS) + "".join('<button class="chip" data-bc="%s">%s<em>%d</em></button>' % (c, c, n) for c, n in cats)
    s += ('<section class="wrap" style="margin-top:56px"><div class="bfilter"><label class="bsearch">%s<input id="bq" type="search" placeholder="Search articles" aria-label="Search articles"></label>'
          '<div class="bchips">%s</div><div class="bcount"><b id="bn">%d</b> articles</div></div></section>' % (ICO["search"], chips, len(POSTS)))
    s += ('<section class="wrap" id="bfeat" style="margin-top:28px"><a class="feat" href="blog-%s.html"><img src="assets/img/%s" alt=""><div class="ov2"></div><div class="in"><span class="pill2">%s</span><h2>%s</h2><p>%s</p><span class="lk" style="color:#fff">Read article %s</span></div></a></section>'
          % (f["slug"], f["img"], f["cat"], f["title"], f["lead"], ICO["arrow"]))
    s += '<section class="wrap sec"><div class="blog" id="bgrid">%s</div><div class="bempty" id="be" hidden><span class="ic big">%s</span><h3>No articles found</h3><p>Try another category or search term.</p></div></section>' % ("".join(blog_card(p) for p in POSTS), ICO["search"])
    write("blog.html", s + foot())
EXTRA = {
 "care-tips-hydraulic-styling-chairs": {"pts":["Check screws and bolts on armrests, treadles, footrests and base plates.","Bleed air from the pump if the chair top feels spongy: pump up, then lower, at least five times.","Clean with the manufacturer’s recommended products; harsh chemicals dull metal and damage upholstery.","Use fitted clear plastic back covers and drape the cape carefully."],"quote":"These chairs are tools in operation day after day — a few minutes of care keeps them running for years.","pair":"moody.jpg"},
 "hydraulic-vs-electric-styling-chairs": {"pts":["Hydraulic: foot-pedal pump, simple and proven.","Electric: raise and lower with a control, friendlier for back and feet.","Add anti-fatigue mats for comfort during long days.","Many name-brand chairs ship free to commercial addresses."],"quote":"Both chairs do the same job — the difference is how a full day feels behind the chair.","pair":"salon.jpg"},
 "planning-your-salon-layout": {"pts":["Measure the room and mark doors, plumbing and electrical.","Let the shampoo area decide where everything else goes.","Give each service its own work zone with storage within reach.","Ask us about layouts, custom cabinetry and custom styling stations."],"quote":"The right equipment in the wrong place costs time every single day.","pair":"hero1.jpg"},
 "finding-the-right-replacement-part": {"pts":["Parts for chairs, shampoo bowls, hair dryers, cabinetry, barber poles and pedicure spas.","Photograph the part or the chair’s hydraulics.","Send the picture through our contact page.","We will try to get you the part you need."],"quote":"Salon equipment lasts for years — and so should your chair.","pair":"gold.jpg"},
 "setting-up-a-nail-station": {"pts":["Choose fixed pedicure spas or portable pedicure stations.","Add technician stools and carts for color and service trays.","Pick manicure tables that suit your technicians’ reach.","Display nail polish within sight with display racks."],"quote":"A comfortable nail station keeps clients relaxed and technicians productive.","pair":"nailblue.jpg"},
 "make-a-phone-call-map-pricing": {"pts":["MAP means minimum advertised price.","We quote your best price directly by phone.","Tell us your services, your space and the look you want.","We help you choose the right chair, station or system."],"quote":"Instead of a number online, you get the real figure for your order.","pair":"hero3.jpg"},
}
def post(i, p):
    ex = EXTRA[p["slug"]]
    s = head(p["title"] + " | AB Salon Equipment", p["lead"], "blog.html")
    s += ('<section class="phero"><img src="assets/img/%s" alt=""><div class="pg"></div><div class="pin2"><div class="pt"><div class="pm"><span class="pill3">%s</span><span class="dt">DECEMBER 21, 2026</span></div><h1 data-split>%s</h1></div>'
          '<div class="au"><span class="av">AB</span><div><small>AUTHOR:</small><b>AB Salon Equipment Team</b></div></div></div></section>' % (p["img"], p["cat"], p["title"]))
    body = p["body"]
    parts = '<p class="lead2">%s</p>' % p["lead"]
    for k, (h, t) in enumerate(body):
        parts += "<h3>%s</h3><p>%s</p>" % (h, t)
        if k == 1 or (len(body) <= 2 and k == len(body) - 1):
            parts += '<h3>Key takeaways</h3><ul>%s</ul>' % "".join("<li>%s</li>" % x for x in ex["pts"])
            parts += '<div class="pair"><img src="assets/img/%s" alt=""><img src="assets/img/%s" alt=""></div>' % (p["img"], ex["pair"])
            parts += '<p class="qt scrub">%s</p>' % ex["quote"]
    others = [q for q in POSTS if q is not p][:3]
    s += '<article class="pbody">%s<div class="pcta"><h3>Need help choosing?</h3><p>Call us for your best price — MAP means “Make A Phone Call”.</p><a class="btn dk" href="%s">%s Call %s</a> <a class="btn ol" href="%s">%s %s</a></div></article>' % (parts, TEL1, ICO["phone"], PHONE1, p["cta"][0], p["cta"][1], ICO["arrow"])
    s += '<section class="rel"><div class="wrap"><h2 class="center" data-split>Related Articles</h2><div class="blog" style="margin-top:56px">%s</div></div></section>' % "".join(blog_card(q) for q in others)
    write("blog-%s.html" % p["slug"], s + foot())

# ---------------- HOME ----------------
def home():
    slides = [("Salon Chairs","Beauty Shop","Hydraulic & Electric Styling Chairs","hero1.jpg","cat-seating.html","Professional seating for hair, color & barbering",(64,66)),
              ("Barber Shop","Barber Shop","Barber Chairs & Stations","barber.jpg","cat-barber.html","Classic barber furniture, built for daily use",(52,58)),
              ("Nail & Spa","Nail Salon","Pedicure Spas & Nail Tables","pedi.jpg","cat-nail.html","Pedicure spas, tables and technician stools",(60,62))]
    sh = "".join('<div class="sl%s"><img src="assets/img/%s" alt="%s"><h1 data-split>%s</h1><div class="hs" style="left:%d%%;top:%d%%"><i></i><span>%s</span></div><div class="meta"><span class="pill">%s</span><span class="nm">%s</span><a class="btn" href="%s">Shop now %s</a></div></div>'
        % (" on" if k == 0 else "", s[3], s[2], s[0], s[6][0], s[6][1], s[5], s[1], s[2], s[4], ICO["arrow"]) for k, s in enumerate(slides))
    mq = "".join("<span>%s</span>" % t for t in ["Serving owners since 1982","Free shipping on many name-brand chairs","Ready-to-ship salon chairs","Custom colors & finishes","MAP = Make A Phone Call for best price","Free layout & floor planning advice"])
    cards = "".join('<a class="cc" href="cat-%s.html"><div class="im"><img src="assets/img/src/%s" alt="%s" loading="lazy"></div><div class="tt"><h3>%s</h3><p>%d product lines</p></div></a>'
        % (c[0], c[2], c[1], c[1], len(c[5])) for c in CATS)
    bgrid = "".join(card(PROD[i]) for i in (6, 709, 14, 2, 19, 70))
    ic = lambda k: '<span class="ic">%s</span>' % ICO[k]
    why = ("Equipment %s built for the daily grind, with %s fitted stations %s and service that picks up the phone — from the first chair %s to the last shampoo bowl %s since 1982." % (ic("chair"), ic("mirror"), ic("scissors"), ic("dryer"), ic("bowl")))
    trust = [("Shipping","Many of our name-brand chairs ship free to commercial addresses, and a selection is ready to ship quickly.","truck","cat5.jpg"),
             ("Customization","Choose standard models or custom-make your chair from an assortment of colors and designs.","tag","cat57.jpg"),
             ("Design services","Layouts, floor planning, custom cabinetry and custom styling stations from the same team that sells the equipment.","ruler","cat23.jpg"),
             ("Parts help","Send us a picture of your chair’s hydraulics and we will try to get you the part you need.","wrench","cat17.jpg")]
    tr = "".join('<div class="ts%s"><div class="tl"><span class="ic big">%s</span><span class="eyebrow">%s</span><p>%s</p></div><div class="circ"><img src="assets/img/src/%s" alt=""></div></div>' % (" on" if k == 0 else "", ICO[t[2]], t[0], t[1], t[3]) for k, t in enumerate(trust))
    blog3 = "".join(blog_card(p) for p in POSTS[:3])
    strip = ["barber.jpg","salon.jpg","spa.jpg","pedi.jpg","gold.jpg","recep.jpg","hero2.jpg","nailblue.jpg"]
    sp = "".join('<img src="assets/img/%s" alt="">' % x for x in strip)
    s = head("AB Salon Equipment | Salon, Spa, Nail & Barber Furniture Since 1982", "Salon chairs, stations, shampoo systems, nail, barber and spa equipment. Serving owners since 1982 from Clearwater, Florida.", "index.html")
    s += ('<section class="hero">%s<div class="arr"><button class="up" aria-label="Previous">%s</button><button class="dn" aria-label="Next">%s</button></div><div class="dots"><b>01</b> / 03</div></section>'
          '<div class="mq"><div>%s%s</div></div>' % (sh, ICO["up"], ICO["dn"], mq, mq))
    s += ('<section class="sec"><h2 class="center rv" data-split>Shop by categories</h2><div class="carwrap"><div class="car">%s</div>'
          '<div class="carnav"><button aria-label="Prev">%s</button><button aria-label="Next">%s</button></div></div>' % (cards, ICO["l"], ICO["r"]))
    s += ('<div class="wrap"><div class="story"><div class="rv rx"><h2 class="big" data-split>Equipment designed to shape your salon, one chair, one station, one client at a time.</h2><a class="lk" href="about.html">Our story %s</a></div>'
          '<div class="rv"><p>Since 1982 we have supplied salon, spa and barbershop owners with the furniture they work on every day. One source, one choice, one company — from the first chair to the last reception desk, with the guidance of people you can call.</p></div></div>'
          '<div class="story" style="margin-top:56px"><div class="col2 rv rx"><div><div class="ph1 par"><img src="assets/img/barber.jpg" alt="Barber chair"></div><div class="cap"><b>Barber Shop</b><span>Chairs, stations and classic details</span></div></div></div>'
          '<div class="col2 rv rx"><span class="eyebrow" style="text-align:center">BUILT FOR DAILY USE, LONG LASTING</span><div class="ph2 par"><img src="assets/img/hero3.jpg" alt="Hair salon stations"></div>'
          '<div class="cap"><b>Hair Salon</b><span>Stations, mirrors and storage that fit your plan</span></div></div></div></div></section>' % ICO["arrow"])
    s += ('<section class="offer"><div class="a"><span class="ic big">%s</span><h3>Salon layouts<br>&amp; floor planning</h3><p>Our design team helps you place every chair and station — at an inexpensive rate.</p><a class="btn dk" href="design.html">Learn more %s</a></div>'
          '<div class="b"><span class="eyebrow">Free advice by phone</span><h3>Make a phone call</h3><p>Best prices are quoted directly. Talk to a specialist today.</p><a class="btn" href="%s">%s Call %s</a></div>'
          '<div class="c par"><img src="assets/img/gold.jpg" alt="Barbershop interior"></div></section>' % (ICO["ruler"], ICO["arrow"], TEL1, ICO["phone"], PHONE1))
    s += ('<section class="sec wrap"><h2 class="rv" data-split style="font-size:clamp(34px,4vw,56px)">Best sellers</h2><div class="bsgrid" style="margin-top:36px">%s</div>'
          '<div class="center" style="margin-top:48px"><a class="btn dk" href="shop.html">View all products %s</a></div></section>' % (bgrid, ICO["arrow"]))
    s += ('<section class="sec why wrap center"><span class="chipt">WHY FROM US</span><div class="t scrub">%s</div>'
          '<div class="stats"><div><b data-to="44">0<sup>+</sup></b><p>Years serving salon, spa & barbershop owners</p></div><div><b data-to="70">0<sup>+</sup></b><p>Product lines across salon, nail, barber & spa</p></div><div><b data-to="9">0</b><p>Departments, from chairs to replacement parts</p></div></div></section>' % why)
    s += ('<section class="t3d"><div class="trust"><div class="rings"></div><h2 class="center" data-split>Why owners choose us</h2><div class="tsl">%s</div><div class="carnav tn"><button aria-label="Prev">%s</button><button aria-label="Next">%s</button></div></div></section>' % (tr, ICO["l"], ICO["r"]))
    s += ('<section class="sec wrap"><h2 class="center rv" data-split>Our Blog</h2><div class="blog">%s</div><div class="center" style="margin-top:44px"><a class="btn dk" href="blog.html">All articles %s</a></div></section>' % (blog3, ICO["arrow"]))
    s += ('<section class="gal"><div class="gt">%s%s</div><div class="gbox"><h3>Transform your space today</h3><a class="btn" href="contact.html">Request a quote</a></div></section>' % (sp, sp))
    s += ('<section class="frame"><img src="assets/img/salon.jpg" alt=""><div class="fb"></div><div class="fin"><span class="eyebrow" style="color:#ccc">Quote list</span><h2>Build your quote list</h2><p>Add the items you like while you browse, then send them in one request. We reply with your best price.</p><a class="btn" href="shop.html">Start browsing %s</a></div></section>' % ICO["arrow"])
    write("index.html", s + foot())

# ---------------- SHOP ----------------
def shop():
    s = head("Shop | AB Salon Equipment", "All salon, nail, barber, spa and reception equipment.", "shop.html")
    s += hero("hero3.jpg", "Shop", "Shop", "Professional furniture and equipment for salons, spas, nail and barber shops.", "82vh")
    boxes = "".join('<label class="ck"><input type="checkbox" value="%s"><span class="bx">%s</span>%s<em>%d</em></label>' % (c[0], ICO["check"], c[1], len(c[5])) for c in CATS)
    prods = sorted(PROD.values(), key=lambda p: ([c[0] for c in CATS].index(p["main"]), p["k"]))
    s += ('<section class="wrap shop"><aside class="side"><div class="sg"><h4>Search</h4><label class="bsearch2">%s<input id="sq" type="search" placeholder="Search products"></label></div>'
          '<div class="sg"><h4>Departments</h4>%s</div>'
          '<div class="sg sh2"><span class="ic big">%s</span><h4 style="margin:14px 0 6px;color:#fff">Need a hand?</h4><p>Call for models, finishes and your best price.</p><a class="btn" href="%s">Call %s</a></div></aside>'
          '<div class="sm"><div class="sbar"><span><b id="sc">%d</b> products</span><select id="ss"><option value="d">Default</option><option value="az">Name A–Z</option><option value="za">Name Z–A</option></select></div>'
          '<div class="bsgrid" id="shopgrid">%s</div><nav class="pager" aria-label="Pagination"></nav><div class="bempty" id="se" hidden><span class="ic big">%s</span><h3>No products found</h3><p>Try another department or search term.</p></div></div></section>'
          % (ICO["search"], boxes, ICO["phone"], TEL1, PHONE1, len(prods), "".join(card(p) for p in prods), ICO["search"]))
    write("shop.html", s + foot())

# ---------------- COMPONENTES ----------------
def fc(ic, t, p):
    return '<div class="fc rv"><span class="ic big">%s</span><h3>%s</h3><p>%s</p></div>' % (ICO[ic], t, p)
def fgrid(items, cols=3):
    return '<div class="fgrid" style="--c:%d">%s</div>' % (cols, "".join(fc(*i) for i in items))
def band(title, text, img="salon.jpg"):
    return ('<section class="wrap" style="padding-bottom:110px"><div class="band"><img src="assets/img/%s" alt=""><div class="bov"></div><div class="bin"><h2>%s</h2><p>%s</p>'
            '<div class="two"><a class="btn" href="contact.html">Request a quote %s</a><a class="btn ol" href="%s">%s Call %s</a></div></div></div></section>' % (img, title, text, ICO["arrow"], TEL1, ICO["phone"], PHONE1))
def sechead(eyebrow, title, text=""):
    return '<div class="sh"><span class="chipt">%s</span><h2 data-split>%s</h2>%s</div>' % (eyebrow, title, ("<p>%s</p>" % text) if text else "")

# ---------------- CATEGORY ----------------
def category(c):
    slug_, name, _, banner, txt, ids = c
    s = head(name + " | AB Salon Equipment", txt, "shop.html")
    s += hero(banner, '<a href="shop.html">Shop</a> / %s' % name, name, txt, "72vh")
    items = [PROD[i] for i in ids]
    rem = (-len(items)) % 3
    filler = ('<div class="pc ctac" style="grid-column:span %d"><span class="ic big">%s</span><h3>Can’t find what you need?</h3><p>Our team knows the full catalog. Call for models, finishes and your best price.</p><a class="btn" href="%s">Call %s</a></div>' % (rem, ICO["phone"], TEL1, PHONE1)) if rem else ""
    s += '<section class="wrap sec"><div class="eyebrow">%d product lines</div><div class="bsgrid">%s%s</div></section>' % (len(items), "".join(card(p) for p in items), filler)
    others = "".join('<a class="cc" href="cat-%s.html"><div class="im"><img src="assets/img/src/%s" alt="" loading="lazy"></div><div class="tt"><h3>%s</h3><p>%d product lines</p></div></a>' % (o[0], o[2], o[1], len(o[5])) for o in CATS if o[0] != slug_)
    s += '<section class="sec" style="padding-top:0"><h2 class="center">Other departments</h2><div class="carwrap"><div class="car">%s</div></div></section>' % others
    write("cat-%s.html" % slug_, s + foot())

# ---------------- PRODUCT / LINE ----------------
HYD = ("Salon chairs with hydraulic pumps make it easier for cosmetologists to cut and style all lengths of hair. They have a swivel top and a hydraulic base controlled by a foot pedal: pump to the height you need, press and hold the pedal to lower. "
       "Choose a ready-to-ship model or custom-make your chair from an assortment of colors and designs. Many name-brand chairs ship free to commercial addresses.")
def product(p):
    main = CD[p["main"]]
    desc = HYD if p["id"] == 6 else ("Browse our selection of %s. Ask about current models, finishes and ready-to-ship options — we will quote your best price by phone or email." % p["name"].lower())
    rel = [PROD[i] for i in main[5] if i != p["id"]][:3]
    n = html.escape(p["name"])
    s = head(p["name"] + " | AB Salon Equipment", desc[:150], "shop.html", True)
    feats = "".join('<div class="pf"><span class="ic">%s</span><div><b>%s</b><small>%s</small></div></div>' % (ICO[i], t, d) for i, t, d in [("truck","Free shipping","Many name brands, commercial addresses"),("tag","Custom options","Colors & designs available"),("ruler","Layout help","Floor planning at an inexpensive rate"),("wrench","Parts support","We help you find the right part")])
    acc = "".join('<details%s><summary>%s<span class="ic"><svg viewBox="0 0 24 24"><path d="M12 6v12M6 12h12"/></svg></span></summary><p>%s</p></details>' % (" open" if k == 0 else "", h, t) for k, (h, t) in enumerate([
        ("Description", desc), ("Shipping & delivery", "Many of our name-brand chairs ship free to commercial addresses, and a selection is ready to ship quickly. Call to confirm availability for your order."), ("Pricing (MAP)", "MAP means minimum advertised price. We quote your best price directly — call %s." % PHONE1)]))
    s += ('<section class="wrap pd"><div class="pgal par2"><img src="%s" alt="%s"></div><div class="pinfo"><div class="eyebrow"><a href="index.html">Home</a> / <a href="cat-%s.html">%s</a></div>'
          '<h1 data-split>%s</h1><div class="prow"><span class="prc">Call for best price</span><span class="pill4">MAP</span><span class="stk">%s In-house experts</span></div>'
          '<p class="pdesc">%s</p>'
          '<div class="buy"><div class="qty"><button type="button" data-qm>−</button><span>1</span><button type="button" data-qp>+</button></div><button class="btn dk q" data-n="%s" style="flex:1;justify-content:center">Add to quote</button></div>'
          '<a class="btn ol cl" href="%s">%s Call %s</a><div class="pfeat">%s</div></div></section>'
          % (p["img"], n, main[0], main[1], n, ICO["check"], desc[:170] + ("…" if len(desc) > 170 else ""), n, TEL1, ICO["phone"], PHONE1, feats))
    s += '<section class="wrap" style="padding-bottom:90px"><div class="accs">%s</div></section>' % acc
    if p["id"] == 6:
        s += ('<section class="wrap" style="padding-bottom:100px"><div class="prose"><h2>Care tips for hydraulic chairs</h2><p>Check that screws and bolts have the correct tension — armrests, foot treadles, footrests and base plates. A loose screw stresses the metal and can lead to product failure.</p>'
              '<p>If the chair top feels spongy, air has entered the system. Seat someone in the chair, pump it to its highest point and keep pumping, then release the treadle to the lowest point. Repeat at least five times.</p>'
              '<p>Clean regularly with the manufacturer’s recommended products: harsh chemicals dull metal and damage upholstery, and vinyl cracks if it is not cleaned.</p></div></section>')
    s += '<section class="rel"><div class="wrap"><h2 class="center" data-split>You may also need</h2><div class="bsgrid" style="margin-top:56px;background:#fff">%s</div></div></section>' % "".join(card(r) for r in rel)
    write("p-%s.html" % p["slug"], s + foot())

# ---------------- ABOUT / DESIGN / CONTACT ----------------
def hero(img, crumb, title, text, h="78vh"):
    return ('<section class="ph-hero" style="height:%s"><img src="assets/img/%s" alt=""><div class="pg"></div><div class="in"><div class="crumb"><a href="index.html">Home</a> / %s</div><h1>%s</h1><p>%s</p></div>'
            '<a class="scd" href="#main" aria-label="Scroll">%s</a></section><span id="main"></span>' % (h, img, crumb, title, text, ICO["dn"]))

def about():
    s = head("About | AB Salon Equipment", "Serving salon, spa and barbershop owners since 1982.", "about.html")
    mq = "".join("<span>About us</span><i></i>" for _ in range(6))
    s += ('<section class="ahero"><div class="amq"><div>%s</div></div><div class="arch par3"><img src="assets/img/hero1.jpg" alt=""></div>'
          '<div class="ac l">ELEVATING SALONS, SPAS<br>AND BARBERSHOPS DAILY</div><div class="ac r">• EST. 1982</div></section>' % (mq + mq))
    s += ('<section class="wrap sec"><div class="atxt rv"><p>Our story began in 1982 in Clearwater, Florida, with one idea: salon, spa and barbershop owners deserve one source, one choice, one company. We manufacture and distribute salon furniture nationally — from styling chairs and stations to shampoo systems, nail and spa equipment.</p>'
          '<p>Because prices follow each manufacturer’s minimum advertised price (MAP), we quote your best price directly. Call, and we will help you choose the right piece for your services and your interior design.</p></div>'
          '<div class="awide"><div class="par"><img src="assets/img/salon.jpg" alt=""></div><div class="adark rx"><h3>Our philosophy</h3><p>Every salon is different. We help you match equipment to your services, your space and your look — and we stay by your side with parts and support after the sale.</p><p>From ready-to-ship chairs to custom cabinetry and styling stations, our job is to make your work day easier.</p></div></div></section>')
    s += ('<section class="wrap sec center"><span class="spark">%s</span>' % '<svg viewBox="0 0 48 48"><path d="M24 2c1 12 10 21 22 22-12 1-21 10-22 22-1-12-10-21-22-22C14 23 23 14 24 2z"/></svg>'
          + '<h2 class="rv" data-split style="max-width:14ch;margin:26px auto 22px">Where service inspires every piece we sell</h2><p class="rv" style="max-width:62ch;margin:0 auto;color:var(--ink2)">Every AB Salon Equipment order begins with a conversation. We listen to how you work, then guide you to equipment built for daily use, with options to customize colors and designs and a selection ready to ship.</p></section>')
    s += '<section class="fullimg par"><img src="assets/img/gold.jpg" alt=""></section>'
    why = "".join('<div class="wy rv"><span class="ic">%s</span><div><h3>%s</h3><p>%s</p></div></div>' % (ICO[i], t, d) for i, t, d in [
        ("chair","Built for daily use","Professional chairs and stations chosen for salons, spas and barbershops."),
        ("tag","Custom colors & designs","Make your chair your own from an assortment of finishes."),
        ("ruler","Layout & floor planning","We help you plan the room at an inexpensive rate."),
        ("truck","Ready to ship, nationwide","A selection ships quickly, and many name brands ship free to commercial addresses.")])
    s += ('<section class="wrap sec"><div class="whyg"><div><h2 data-split>Why AB Salon Equipment</h2><div class="wys">%s</div></div><div class="wimg par"><img src="assets/img/hero2.jpg" alt=""></div></div></section>' % why)
    s += ('<section class="wrap" style="padding-bottom:100px"><p class="qt scrub" style="margin:0 auto 50px!important;max-width:22ch;font-size:clamp(30px,4vw,56px)!important">Great service adapts, inspires, elevates and enhances every salon.</p>'
          '<div class="cols2"><p>We believe the right chair, the right station and the right plan make a salon feel complete. Each piece we offer is chosen to balance comfort, durability and function, so it works as hard as you do.</p>'
          '<p>Our team stands behind everything we sell: ask us about models, finishes, replacement parts and layouts, and we will quote your best price by phone.</p></div></section>')
    s += ('<section class="wrap sec" style="padding-top:20px"><div class="sh"><span class="chipt">BUILT FOR YOUR SHOP</span><h2 data-split>Designed for impact</h2><p>A closer look at what makes AB Salon Equipment different.</p></div>'
          '<div class="bento"><div class="bt b1 rv"><img src="assets/img/hero1.jpg" alt=""><div class="bov2"></div><div class="bcp"><b>Ergonomic seating</b><span>Comfort engineered for long days</span></div></div>'
          '<div class="bt b2 rv"><span class="bign" data-to="44">0</span><sup>+</sup><p>Years serving owners</p></div>'
          '<div class="bt b3 rv"><span class="ic big">%s</span><b>Since 1982</b><span>One source, one choice, one company.</span></div>'
          '<div class="bt b4 rv"><img src="assets/img/barber.jpg" alt=""><div class="bov2"></div><div class="bcp"><b>Salon layouts &amp; floor planning</b><span>Plan the room, then choose the equipment</span></div></div></div></section>' % ICO["calendar"])
    deps = "".join('<a class="cc" href="cat-%s.html"><div class="im"><img src="assets/img/src/%s" alt="%s" loading="lazy"></div><div class="tt"><h3>%s</h3><p>%d product lines</p></div></a>' % (c[0], c[2], c[1], c[1], len(c[5])) for c in CATS)
    s += '<section class="sec" style="padding-top:0"><h2 class="center" data-split>Meet our departments</h2><div class="carwrap"><div class="car">%s</div><div class="carnav"><button aria-label="Prev">%s</button><button aria-label="Next">%s</button></div></div></section>' % (deps, ICO["l"], ICO["r"])
    s += band("Let’s plan your next salon", "Tell us about your space and services. We will help you choose the right equipment and quote your best price.", "hero3.jpg")
    write("about.html", s + foot())

def design():
    s = head("Salon Layouts & Floor Planning | AB Salon Equipment", "Salon layout and floor space planning, custom cabinetry and custom styling stations.", "design.html")
    s += hero("hero3.jpg", "Design", "Layouts &amp; floor planning", "Plan your salon before you buy a single chair.")
    s += ('<section class="wrap sec">' + sechead("DESIGN SERVICES", "From empty room to working salon") +
          fgrid([("ruler","Salon layouts & floor space planning","We provide layout and space planning services for our clients at an inexpensive rate."),
                 ("cabinet","Custom cabinetry","Very popular with clients who use our layout and space planning service."),
                 ("mirror","Custom styling stations","Stations built to your space, finishes and workflow.")]) + '</section>')
    steps = "".join('<div class="tstep" style="--i:%d"><div class="nd"><span class="ic big">%s</span><em>0%d</em></div><div class="tc"><h3>%s</h3><p>%s</p></div></div>' % (k, ICO[i], k + 1, t, d) for k, (i, t, d) in enumerate([
        ("scissors","Tell us your services","Hair, color, barbering, nails or spa: each has its own work zone."),
        ("ruler","Share your space","Send room dimensions or a sketch, with doors, plumbing and outlets."),
        ("chair","We plan the layout","We place chairs, stations, shampoo and storage to fit the floor."),
        ("phone","Get your best price","Call us and we quote the equipment on your plan.")]))
    s += '<section class="wrap" style="padding-bottom:110px"><div class="tlbox"><div class="sh"><span class="chipt">HOW IT WORKS</span><h2 data-split>Four simple steps</h2></div><div class="tl"><div class="tlt"><i class="tlp"></i><b class="tld"></b></div>%s</div></div></section>' % steps
    s += band("Request your salon layout", "Our team will help you plan the space and quote the equipment.", "salon.jpg")
    write("design.html", s + foot())

def contact():
    s = head("Contact | AB Salon Equipment", "Call or write to AB Salon Equipment for your best price.", "contact.html")
    s += '<section class="chero"><h1>Get in touch</h1><p>We’re here to help with your equipment needs, layouts, parts or quotes. Call and we will quote your best price.</p></section>'
    info = "".join('<div class="ci rv"><span class="ic big">%s</span><div><h3>%s</h3><p>%s</p></div></div>' % (ICO[i], t, d) for i, t, d in [
        ("phone","Customer support",'Reach our team for product questions, parts and quotes.<br><a href="%s">%s</a> · <a href="%s">%s</a>' % (TEL1, PHONE1, TEL2, PHONE2)),
        ("pin","Visit us","14220 66th Street North, Suite E<br>Clearwater, Florida"),
        ("clock","Hours","Monday – Friday<br>9am – 5pm"),
        ("ruler","Layout & design","Ask about salon layouts, floor planning, custom cabinetry and custom styling stations.")])
    s += ('<section class="wrap" style="padding:20px var(--pad) 100px"><div class="cgrid2"><div class="cinfo2">%s</div>'
          '<form class="cform cbox2" onsubmit="event.preventDefault();this.innerHTML=\'<h2>Thank you — we will contact you shortly.</h2>\'"><h3>Send us a message</h3><p class="sub">We value your questions and feedback.</p>'
          '<label>Name<input placeholder="Your name" required></label><label>Email<input type="email" placeholder="you@example.com" required></label><label>Phone<input placeholder="Phone number"></label>'
          '<label>Subject<select><option>Salon</option><option>Nail</option><option>Barber</option><option>Spa / Esthetician</option><option>Parts</option><option>Layout &amp; design</option></select></label>'
          '<label>Message<textarea name="msg" placeholder="How can we help?"></textarea></label><button class="btn dk" style="justify-content:center">Send message %s</button></form></div></section>' % (info, ICO["arrow"]))
    qa = [("What does MAP mean?","Minimum advertised price. We quote your best price directly, so please call us."),
          ("Do you ship nationwide?","Yes. Many of our name-brand chairs ship free to commercial addresses."),
          ("Can you help me find a replacement part?","Yes. Send us a picture of your chair’s hydraulics and we will try to get you the part you need."),
          ("Do you offer layout planning?","Yes, salon layouts and floor space planning at an inexpensive rate, plus custom cabinetry and styling stations.")]
    s += '<section class="wrap" style="padding-bottom:110px">' + sechead("FAQ", "Quick answers") + '<div class="faq">%s</div></section>' % "".join('<details class="rv"><summary>%s<span class="ic">%s</span></summary><p>%s</p></details>' % (q, '<svg viewBox="0 0 24 24"><path d="M12 6v12M6 12h12"/></svg>', a2) for q, a2 in qa)
    write("contact.html", s + foot())

home(); shop(); about(); design(); contact(); blog()
for _i,_p in enumerate(POSTS): post(_i,_p)
for c in CATS: category(c)
for p in PROD.values(): product(p)
print("ok", len(CATS), "categorias,", len(PROD), "lineas")
