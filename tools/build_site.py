#!/usr/bin/env python3
"""Builds the static HTML pages for the Greenstar website.

Edit the CONFIG values or page content below, then run:
    python3 tools/build_site.py
The generated pages, robots.txt, sitemap.xml, .htaccess and
.well-known/security.txt are written to the repository root.
"""
from pathlib import Path
from html import escape
from urllib.parse import quote
import json

ROOT = Path(__file__).resolve().parent.parent

# ---------------------------------------------------------------- CONFIG
SITE_URL = "https://greenstarwires.com/"   # keep the trailing slash
COMPANY = "Greenstar"
EMAIL = "ratikagarwal123@gmail.com"
PHONE = "+91 90521 40000"   # leave empty to hide
WHATSAPP = "919052140000"   # digits only with country code; leave empty to hide
WA_MESSAGE = "Hello Greenstar, I would like to enquire about your copper winding wires."
ADDRESS_LINES = ["Balanagar", "Hyderabad, Telangana", "India"]
MAPS_URL = "https://www.google.com/maps/search/?api=1&query=Balanagar%2C+Hyderabad%2C+Telangana"
YEAR = "2026"
# Search engine verification codes (paste the content="..." value from Google Search Console / Bing Webmaster Tools)
GOOGLE_VERIFICATION = ""
BING_VERIFICATION = ""
# IndexNow key (public by design): lets Bing and other engines know when pages change
INDEXNOW_KEY = "8cf39dd412ab20d42fba54e6cd269432"
# -----------------------------------------------------------------------


ICONS = {
    "bolt": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M13 2 4 14h7l-1 8 9-12h-7l1-8z"/></svg>',
    "temp": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M14 14.8V4a2 2 0 1 0-4 0v10.8a4 4 0 1 0 4 0z"/><path d="M12 9v8"/></svg>',
    "gear": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/></svg>',
    "shield": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg>',
    "pin": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 6-10 7L2 6"/></svg>',
    "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>',
    "whatsapp": '<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M17.472 14.382c-.297-.149-1.758-.867-2.03-.967-.273-.099-.471-.148-.67.15-.197.297-.767.966-.94 1.164-.173.199-.347.223-.644.075-.297-.15-1.255-.463-2.39-1.475-.883-.788-1.48-1.761-1.653-2.059-.173-.297-.018-.458.13-.606.134-.133.298-.347.446-.52.149-.174.198-.298.298-.497.099-.198.05-.371-.025-.52-.075-.149-.669-1.612-.916-2.207-.242-.579-.487-.5-.669-.51-.173-.008-.371-.01-.57-.01-.198 0-.52.074-.792.372-.272.297-1.04 1.016-1.04 2.479 0 1.462 1.065 2.875 1.213 3.074.149.198 2.096 3.2 5.077 4.487.709.306 1.262.489 1.694.625.712.227 1.36.195 1.871.118.571-.085 1.758-.719 2.006-1.413.248-.694.248-1.289.173-1.413-.074-.124-.272-.198-.57-.347m-5.421 7.403h-.004a9.87 9.87 0 01-5.031-1.378l-.361-.214-3.741.982.998-3.648-.235-.374a9.86 9.86 0 01-1.51-5.26c.001-5.45 4.436-9.884 9.888-9.884 2.64 0 5.122 1.03 6.988 2.898a9.825 9.825 0 012.893 6.994c-.003 5.45-4.437 9.884-9.885 9.884m8.413-18.297A11.815 11.815 0 0012.05 0C5.495 0 .16 5.335.157 11.892c0 2.096.547 4.142 1.588 5.945L.057 24l6.305-1.654a11.882 11.882 0 005.683 1.448h.005c6.554 0 11.89-5.335 11.893-11.893a11.821 11.821 0 00-3.48-8.413Z"/></svg>',  # Simple Icons, CC0
    "chat": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 11.5a8.4 8.4 0 0 1-9 8.4 8.6 8.6 0 0 1-3.8-.9L3 21l1.9-5.2A8.4 8.4 0 1 1 21 11.5z"/></svg>',
    "menu": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18"/></svg>',
}

# Built-in size on every icon: if the stylesheet fails to load or is stale, icons stay small.
ICONS = {k: v.replace("<svg ", '<svg width="24" height="24" ', 1) for k, v in ICONS.items()}

NAV = [("index.html", "Home"), ("about.html", "About"), ("products.html", "Products"), ("contact.html", "Contact")]

# Public, extension-free address of each page (the .htaccess serves about.html at /about, etc.)
CLEAN = {"index.html": "", "about.html": "about", "products.html": "products", "contact.html": "contact"}


def clean_links(html):
    """Rewrite internal links to the clean addresses."""
    html = html.replace('href="index.html"', 'href="./"')
    for f, c in CLEAN.items():
        if c:
            html = html.replace(f'href="{f}', f'href="{c}')
    return html


# Keyword-friendly image file names (assets/img/<name>-800.webp and -1600.webp)
IMG = {
    "hero": "winding-wire-manufacturing-plant-hyderabad",
    "line": "enamelled-wire-production-line",
    "cu_spool": "enamelled-copper-winding-wire-spool",
    "cu_stack": "super-enamelled-copper-wire-spools",
    "cu_trio": "enamelled-copper-wire-spools",
    "al_spool": "aluminium-winding-wire-greenstar",
    "al_pack": "aluminium-winding-wire-carton",
    "pair": "copper-winding-wire-spools",
    "detail": "enamelled-copper-wire-close-up",
}


def wa_href():
    return f"https://wa.me/{WHATSAPP}?text={quote(WA_MESSAGE)}"


def phone_href():
    return "tel:" + "".join(c for c in PHONE if c.isdigit() or c == "+")


def picture(name, alt, sizes="(max-width: 860px) 100vw, 50vw", eager=False, w=1600, h=1066):
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<picture><img src="assets/img/{name}-1600.webp" '
            f'srcset="assets/img/{name}-800.webp 800w, assets/img/{name}-1600.webp 1600w" '
            f'sizes="{sizes}" width="{w}" height="{h}" alt="{escape(alt)}" decoding="async" {load}></picture>')


def logo(white=False):
    src = "logo-white.svg" if white else "logo.svg"
    return (f'<a class="logo" href="index.html" aria-label="{COMPANY} home">'
            f'<img src="assets/img/{src}" width="633" height="171" alt="{COMPANY}"></a>')


def asset_version(rel):
    import hashlib
    return hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()[:10]


def head(title, desc, path, graph=(), crumb=None, preload=None):
    url = SITE_URL + CLEAN.get(path, path)
    biz_id, site_id = SITE_URL + "#business", SITE_URL + "#website"
    business = {
        "@type": "LocalBusiness",
        "@id": biz_id,
        "name": COMPANY,
        "alternateName": "Greenstar Winding Wires",
        "description": "Manufacturer of super enamelled copper winding wire and aluminium winding wire in Balanagar, Hyderabad, Telangana.",
        "url": SITE_URL,
        "logo": {"@type": "ImageObject", "url": SITE_URL + "assets/img/icon-512.png", "width": 512, "height": 512},
        "image": [SITE_URL + "assets/img/og-image.jpg", SITE_URL + f"assets/img/{IMG['hero']}-1600.webp"],
        "email": EMAIL,
        "address": {"@type": "PostalAddress", "streetAddress": "Balanagar", "addressLocality": "Hyderabad",
                    "addressRegion": "Telangana", "addressCountry": "IN"},
        "areaServed": {"@type": "Country", "name": "India"},
        "knowsAbout": ["Enamelled copper winding wire", "Super enamelled copper wire", "Aluminium winding wire",
                       "Magnet wire", "Motor and transformer winding"],
    }
    if PHONE:
        business["telephone"] = PHONE
        business["contactPoint"] = [{"@type": "ContactPoint", "contactType": "sales", "telephone": PHONE,
                                     "email": EMAIL, "areaServed": "IN", "availableLanguage": ["English"]}]
    page_type = {"about.html": "AboutPage", "contact.html": "ContactPage"}.get(path, "WebPage")
    webpage = {"@type": page_type, "@id": url + "#webpage", "url": url, "name": title, "description": desc,
               "inLanguage": "en-IN", "isPartOf": {"@id": site_id}, "about": {"@id": biz_id}}
    nodes = [business,
             {"@type": "WebSite", "@id": site_id, "url": SITE_URL, "name": COMPANY, "inLanguage": "en-IN",
              "publisher": {"@id": biz_id}},
             webpage]
    if crumb:
        webpage["breadcrumb"] = {"@id": url + "#breadcrumb"}
        nodes.append({"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE_URL},
            {"@type": "ListItem", "position": 2, "name": crumb, "item": url}]})
    nodes += list(graph)
    ld = json.dumps({"@context": "https://schema.org", "@graph": nodes}, ensure_ascii=False, separators=(",", ":"))
    verify = ""
    if GOOGLE_VERIFICATION:
        verify += f'<meta name="google-site-verification" content="{escape(GOOGLE_VERIFICATION)}">\n'
    if BING_VERIFICATION:
        verify += f'<meta name="msvalidate.01" content="{escape(BING_VERIFICATION)}">\n'
    pre = ""
    if preload:
        pre = (f'<link rel="preload" as="image" href="assets/img/{preload}-1600.webp" '
               f'imagesrcset="assets/img/{preload}-800.webp 800w, assets/img/{preload}-1600.webp 1600w" '
               f'imagesizes="100vw" fetchpriority="high">\n')
    og_img = SITE_URL + "assets/img/og-image.jpg"
    csp = ("default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; "
           "font-src 'self'; connect-src 'self'; form-action 'self' mailto:; base-uri 'self'; "
           "object-src 'none'; manifest-src 'self'; upgrade-insecure-requests")
    return f"""<!DOCTYPE html>
<html lang="en-IN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="{csp}">
<meta name="referrer" content="strict-origin-when-cross-origin">
<meta http-equiv="X-Content-Type-Options" content="nosniff">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">
<link rel="canonical" href="{url}">
{verify}<meta name="geo.region" content="IN-TG">
<meta name="geo.placename" content="Hyderabad">
<meta name="theme-color" content="#0b4a2a">
<meta property="og:type" content="website">
<meta property="og:locale" content="en_IN">
<meta property="og:site_name" content="{COMPANY}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og_img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Greenstar enamelled copper and aluminium winding wire, Hyderabad">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{escape(title)}">
<meta name="twitter:description" content="{escape(desc)}">
<meta name="twitter:image" content="{og_img}">
<link rel="icon" href="favicon.ico" sizes="48x48">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="manifest" href="site.webmanifest">
<link rel="preload" href="assets/fonts/inter-var.woff2" as="font" type="font/woff2" crossorigin>
{pre}<link rel="stylesheet" href="assets/css/style.css?v={asset_version("assets/css/style.css")}">
<script src="assets/js/main.js?v={asset_version("assets/js/main.js")}" defer></script>
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""


def breadcrumb(name):
    return (f'<nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="index.html">Home</a></li>'
            f'<li aria-current="page">{name}</li></ol></nav>')


def header(path):
    items = "".join(
        f'<li><a href="{h}"{" aria-current=\"page\"" if h == path else ""}>{t}</a></li>' for h, t in NAV)
    return f"""<header class="site-header">
  <div class="wrap nav">
    {logo()}
    <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="menu">{ICONS["menu"]}Menu</button>
    <ul class="menu" id="menu">
      {items}
      <li><a class="btn btn-primary" href="contact.html#enquiry">Request a Quote</a></li>
    </ul>
  </div>
</header>
"""


def footer():
    phone = f'<li><a href="{phone_href()}">{escape(PHONE)}</a></li>' if PHONE else ""
    wa = f'<li><a href="{wa_href()}" rel="noopener noreferrer" target="_blank">WhatsApp</a></li>' if WHATSAPP else ""
    wa_float = (f'<a class="wa-float" href="{wa_href()}" rel="noopener noreferrer" target="_blank" '
                f'aria-label="Chat with Greenstar on WhatsApp" title="Chat on WhatsApp">{ICONS["whatsapp"]}</a>\n'
                if WHATSAPP else "")
    return f"""<footer class="site-footer">
  <div class="wrap footer-grid">
    <div>
      {logo(white=True)}
      <p>Manufacturer of enamelled copper and aluminium winding wire for motors, transformers and electrical equipment.</p>
    </div>
    <div>
      <h4>Company</h4>
      <ul>{"".join(f'<li><a href="{h}">{t}</a></li>' for h, t in NAV)}</ul>
    </div>
    <div>
      <h4>Products</h4>
      <ul>
        <li><a href="products.html#copper">Enamelled Copper Wire</a></li>
        <li><a href="products.html#aluminium">Aluminium Winding Wire</a></li>
        <li><a href="products.html#gauge">Gauge Chart</a></li>
      </ul>
    </div>
    <div>
      <h4>Contact</h4>
      <ul>
        <li>{", ".join(ADDRESS_LINES)}</li>
        <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
        {phone}
        {wa}
      </ul>
    </div>
  </div>
  <div class="wrap footer-bottom">
    <span>&copy; {YEAR} {COMPANY}. All rights reserved.</span>
    <span>Enamelled winding wire manufacturer</span>
  </div>
</footer>
{wa_float}</body>
</html>
"""


def cta():
    call = f'\n        <a class="btn btn-ghost" href="{phone_href()}">Call {escape(PHONE)}</a>' if PHONE else ""
    return f"""<section class="section" aria-label="Enquiry">
  <div class="wrap">
    <div class="cta">
      <div>
        <h2>Request pricing and availability</h2>
        <p>Share the wire type, size and quantity. Our sales team will respond with a quotation.</p>
      </div>
      <div class="actions">
        <a class="btn btn-light" href="contact.html#enquiry">Send an Enquiry</a>{call}
      </div>
    </div>
  </div>
</section>
"""


FEATURES = [
    ("bolt", "High breakdown voltage", "Uniform enamel build for reliable insulation between turns."),
    ("temp", "Thermal class 180 °C", "Good performance at high temperature and resistance to softening breakdown."),
    ("gear", "High speed winding", "Smooth finish and consistent diameter suited to automated winding machines."),
    ("shield", "Durable insulation", "Resistant to abrasion, refrigerant, high frequency and corona."),
]

APPS = ["Electric motors", "Transformers", "Ceiling and table fans", "Pumps", "Compressors",
        "Ballasts and chokes", "Relays and coils", "Home appliances"]


def features_html():
    return "".join(
        f'<li class="feature"><div class="ico">{ICONS[i]}</div><h3>{t}</h3><p>{d}</p></li>' for i, t, d in FEATURES)


def apps_html():
    return "".join(f"<li>{a}</li>" for a in APPS)


# ------------------------------------------------------------------ HOME
def page_home():
    p = "index.html"
    return head("Winding Wire Manufacturer in Hyderabad | Greenstar",
                "Greenstar manufactures super enamelled copper winding wire and aluminium winding wire in Balanagar, Hyderabad. Class 180 °C, IEC and NEMA. Dealer enquiries welcome.",
                p, preload=IMG["hero"]) + header(p) + f"""<main id="main">
<section class="hero">
  {picture(IMG["hero"], "Winding wire enamelling line at the Greenstar plant in Hyderabad", sizes="100vw", eager=True, h=1183)}
  <div class="wrap">
    <div class="hero-inner">
      <span class="eyebrow">Winding Wire Manufacturer, Hyderabad</span>
      <h1>Enamelled Copper and Aluminium Winding Wire</h1>
      <p>Super enamelled copper and aluminium winding wire for motor and transformer manufacturers, rewinding workshops and dealers across India, made at our plant in Balanagar, Hyderabad.</p>
      <div class="actions">
        <a class="btn btn-light" href="products.html">View Products</a>
        <a class="btn btn-ghost" href="contact.html#enquiry">Request a Quote</a>
      </div>
    </div>
  </div>
</section>

<section class="facts" aria-label="Key facts">
  <div class="wrap">
    <ul>
      <li><strong>Copper and Aluminium</strong><span>Two product lines</span></li>
      <li><strong>Class 180 °C</strong><span>Thermal rating</span></li>
      <li><strong>IEC / NEMA</strong><span>Standards followed</span></li>
      <li><strong>Hyderabad, India</strong><span>Manufacturing base</span></li>
    </ul>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <span class="eyebrow">Products</span>
      <h2>Winding wire products</h2>
      <p>Round enamelled winding wire in SWG and metric sizes, supplied on spools.</p>
    </div>
    <div class="grid-2">
      <article class="card">
        <div class="card-img">{picture(IMG["cu_spool"], "Spool of Greenstar super enamelled copper winding wire")}</div>
        <div class="card-body">
          <h3>Enamelled Copper Winding Wire</h3>
          <ul class="tags"><li>Class 180 °C</li><li>IEC / NEMA</li><li>SWG and mm sizes</li></ul>
          <p>Super enamelled copper wire with a high conductivity conductor for motors, transformers, fans and coils.</p>
          <a class="link" href="products.html#copper">Copper wire specifications &rarr;</a>
        </div>
      </article>
      <article class="card">
        <div class="card-img">{picture(IMG["al_spool"], "Greenstar enamelled aluminium winding wire spool and carton")}</div>
        <div class="card-body">
          <h3>Aluminium Winding Wire</h3>
          <ul class="tags"><li>Class 180 °C</li><li>IEC / NEMA</li><li>Lightweight</li></ul>
          <p>Enamelled aluminium conductor offering lower weight and cost for transformers, ballasts and motors.</p>
          <a class="link" href="products.html#aluminium">Aluminium wire specifications &rarr;</a>
        </div>
      </article>
    </div>
  </div>
</section>

<section class="section section-alt">
  <div class="wrap">
    <div class="section-head">
      <span class="eyebrow">Performance</span>
      <h2>Built for demanding windings</h2>
    </div>
    <ul class="features">{features_html()}</ul>
  </div>
</section>

<section class="section">
  <div class="wrap split">
    <div class="split-img">{picture(IMG["line"], "Enamelled copper wire spools on the Greenstar production line")}</div>
    <div>
      <span class="eyebrow">About Greenstar</span>
      <h2>Winding wire manufacturer in Hyderabad</h2>
      <p class="lead">Greenstar produces enamelled winding wire at its plant in Balanagar, Hyderabad, Telangana, for industrial buyers and trade partners across India.</p>
      <ul class="checks">
        <li>Copper and aluminium winding wire from one supplier</li>
        <li>Sizes in SWG and metric to customer requirement</li>
        <li>Packed on standard spools in branded cartons</li>
        <li>Supply to OEMs, rewinders and dealers</li>
      </ul>
      <div class="actions mt"><a class="btn btn-outline" href="about.html">About Greenstar</a></div>
    </div>
  </div>
</section>

<section class="section section-alt">
  <div class="wrap">
    <div class="section-head">
      <span class="eyebrow">Applications</span>
      <h2>Applications of our winding wire</h2>
    </div>
    <ul class="apps">{apps_html()}</ul>
  </div>
</section>
{cta()}</main>
""" + footer()


# ----------------------------------------------------------------- ABOUT
def page_about():
    p = "about.html"
    return head("About Greenstar | Winding Wire Manufacturer, Hyderabad",
                "Greenstar is a manufacturer of super enamelled copper and aluminium winding wire in Balanagar, Hyderabad, Telangana, supplying OEMs, rewinders and dealers across India.",
                p, crumb="About") + header(p) + f"""<main id="main">
<section class="page-hero">
  <div class="wrap">
    {breadcrumb("About")}
    <h1>About Greenstar Winding Wires</h1>
    <p>Enamelled winding wire manufacturer based in Balanagar, Hyderabad, Telangana.</p>
  </div>
</section>

<section class="section">
  <div class="wrap split">
    <div>
      <h2>Who we are</h2>
      <p class="lead">Greenstar manufactures super enamelled copper winding wire and aluminium winding wire for the electrical industry.</p>
      <p>Our wire is used in motors, transformers, fans, pumps and a wide range of electrical equipment. We supply manufacturers, rewinding workshops and dealer networks, with products made to IEC and NEMA standards.</p>
      <p>Our focus is consistent quality, dependable supply and responsive service to trade customers.</p>
    </div>
    <div class="split-img">{picture(IMG["line"], "Winding wire production line at Greenstar, Balanagar, Hyderabad")}</div>
  </div>
</section>

<section class="section section-alt">
  <div class="wrap">
    <div class="section-head">
      <h2>What we offer</h2>
    </div>
    <div class="grid-2">
      <div class="feature">
        <div class="ico">{ICONS["gear"]}</div>
        <h3>Manufacturing</h3>
        <p>Enamelling and spooling of copper and aluminium wire at our Hyderabad facility, with sizes made to order.</p>
      </div>
      <div class="feature">
        <div class="ico">{ICONS["shield"]}</div>
        <h3>Quality</h3>
        <p>Thermal class 180 °C insulation produced to IEC and NEMA standards for dependable performance in service.</p>
      </div>
      <div class="feature">
        <div class="ico">{ICONS["bolt"]}</div>
        <h3>Range</h3>
        <p>Enamelled copper and aluminium winding wire across SWG and metric sizes from a single source.</p>
      </div>
      <div class="feature">
        <div class="ico">{ICONS["chat"]}</div>
        <h3>Trade support</h3>
        <p>Direct communication with our sales team for quotations, size availability and dealer enquiries.</p>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="section-head">
      <h2>Who we serve</h2>
    </div>
    <ul class="apps">
      <li>Motor manufacturers</li>
      <li>Transformer manufacturers</li>
      <li>Fan and pump makers</li>
      <li>Appliance manufacturers</li>
      <li>Rewinding workshops</li>
      <li>Dealers and distributors</li>
      <li>Electrical contractors</li>
      <li>Panel and coil makers</li>
    </ul>
  </div>
</section>

<section class="section section-alt">
  <div class="wrap gallery" aria-label="Product photos">
    {picture(IMG["cu_trio"], "Three spools of enamelled copper winding wire", sizes="(max-width: 860px) 100vw, 50vw")}
    {picture(IMG["cu_stack"], "Stacked spools of super enamelled copper wire", sizes="(max-width: 860px) 50vw, 25vw")}
    {picture(IMG["pair"], "Two spools of enamelled winding wire", sizes="(max-width: 860px) 50vw, 25vw")}
    {picture(IMG["detail"], "Close view of enamelled copper winding wire on a spool", sizes="(max-width: 860px) 50vw, 25vw")}
    {picture(IMG["al_pack"], "Greenstar aluminium winding wire carton and spools", sizes="(max-width: 860px) 50vw, 25vw")}
  </div>
</section>
{cta()}</main>
""" + footer()


# -------------------------------------------------------------- PRODUCTS
SWG = [(8, .160), (9, .144), (10, .128), (11, .116), (12, .104), (13, .092), (14, .080), (15, .072),
       (16, .064), (17, .056), (18, .048), (19, .040), (20, .036), (21, .032), (22, .028), (23, .024),
       (24, .022), (25, .020), (26, .018), (27, .0164), (28, .0148), (29, .0136), (30, .0124),
       (31, .0116), (32, .0108), (33, .0100), (34, .0092), (35, .0084), (36, .0076), (37, .0068),
       (38, .0060), (39, .0052), (40, .0048), (41, .0044), (42, .0040), (43, .0036), (44, .0032)]
RHO = {"cu": 17.241, "al": 28.264}       # ohm.mm2/km at 20 C (IEC 60028 / IEC 60889)
DENSITY = {"cu": 8.89, "al": 2.703}      # g/cm3 -> kg/km per mm2


def gauge_rows():
    import math
    out = []
    for swg, inch in SWG:
        d = inch * 25.4
        a = math.pi * d * d / 4
        cells = [f"<td>{swg}</td>", f"<td>{d:.3f}</td>", f"<td>{inch:.4f}</td>", f"<td>{a:.4f}</td>"]
        for m in ("cu", "al"):
            r = RHO[m] / a
            w = DENSITY[m] * a
            rs = f"{r:.2f}" if r < 100 else f"{r:,.1f}"
            ws = f"{w:.2f}" if w < 10 else f"{w:.1f}"
            cells.append(f'<td class="m-{m}">{rs}</td><td class="m-{m}">{ws}</td>')
        out.append(f'<tr data-swg="{swg}" data-mm="{d:.3f}">{"".join(cells)}</tr>')
    return "\n".join(out)


def spec_table(rows):
    return '<table class="spec"><tbody>' + "".join(
        f"<tr><th scope=\"row\">{k}</th><td>{v}</td></tr>" for k, v in rows) + "</tbody></table>"


FAQ = [
    ("What is super enamelled copper wire?",
     "It is copper winding wire coated with a thin layer of enamel insulation, used to wind motors, transformers and coils. Greenstar supplies it with thermal class 180 °C insulation."),
    ("What is the difference between copper and aluminium winding wire?",
     "Copper has higher conductivity, so windings are smaller. Aluminium weighs about 30% of copper for the same volume and costs less, but needs about 1.6 times the cross section for the same resistance."),
    ("Which wire sizes does Greenstar supply?",
     "Round enamelled wire in SWG and metric sizes, made to order. The gauge chart on this page lists standard SWG diameters with resistance and weight per km."),
    ("Which standards does Greenstar winding wire follow?",
     "Greenstar winding wire follows IEC and NEMA standards and is rated thermal class 180 °C."),
    ("Do you supply dealers and distributors?",
     "Yes. Greenstar supplies OEMs, rewinding workshops, dealers and distributors across India. Contact the sales team for dealer terms."),
    ("How can I get a quotation?",
     "Send the wire type, size and quantity through the enquiry form, WhatsApp or phone. The sales team responds with pricing and availability."),
]


def faq_html():
    return "\n      ".join(
        f'<details><summary>{escape(q)}</summary><p>{escape(a)}</p></details>' for q, a in FAQ)


def page_products():
    p = "products.html"
    feats = "".join(f"<li>{t}</li>" for t in [
        "Temperature class 180 °C",
        "High resistance to thermal shock",
        "Good performance at high temperature and softening breakdown",
        "Suitable for high speed automated winding",
        "Resistant to wear, refrigerant, high frequency and corona",
        "High breakdown voltage",
        "Low dielectric loss angle",
    ])
    cu = spec_table([
        ("Conductor", "Annealed high conductivity copper"),
        ("Shape", "Round"),
        ("Insulation", "Enamel, thermal class 180 °C"),
        ("Insulation build", "Grade 1 and Grade 2"),
        ("Standards", "IEC 60317 / NEMA MW 1000"),
        ("Sizes", "SWG and metric, as per order"),
        ("Packing", "Plastic spools in cartons"),
    ])
    al = spec_table([
        ("Conductor", "Electrical grade aluminium"),
        ("Shape", "Round"),
        ("Insulation", "Enamel, thermal class 180 °C"),
        ("Insulation build", "Grade 1 and Grade 2"),
        ("Standards", "IEC 60317 / NEMA MW 1000"),
        ("Sizes", "SWG and metric, as per order"),
        ("Packing", "Plastic spools in Greenstar cartons"),
    ])
    faq_ld = {"@type": "FAQPage", "@id": SITE_URL + "products#faq", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
    return head("Enamelled Copper & Aluminium Winding Wire | Greenstar",
                "Specifications of Greenstar super enamelled copper winding wire and aluminium winding wire, class 180 °C, with an SWG to mm gauge chart showing resistance and weight per km.",
                p, graph=[faq_ld], crumb="Products") + header(p) + f"""<main id="main">
<section class="page-hero">
  <div class="wrap">
    {breadcrumb("Products")}
    <h1>Enamelled Copper and Aluminium Winding Wire</h1>
    <p>Enamelled copper and aluminium winding wire, thermal class 180 °C, produced to IEC and NEMA standards.</p>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <article class="product" id="copper">
      <div class="product-media">
        {picture(IMG["cu_spool"], "Super enamelled copper winding wire on a spool", sizes="(max-width: 1000px) 100vw, 45vw")}
        {picture(IMG["cu_trio"], "Three spools of enamelled copper winding wire", sizes="(max-width: 1000px) 100vw, 45vw")}
      </div>
      <div>
        <span class="eyebrow">Product 01</span>
        <h2>Enamelled Copper Winding Wire</h2>
        <p class="lead">Super enamelled copper wire: an annealed copper conductor with enamel insulation, for windings that need high conductivity and a compact coil.</p>
        <h3>Specifications</h3>
        {cu}
        <h3>Features</h3>
        <ul class="checks">{feats}</ul>
        <h3>Applications</h3>
        <p>Motors, transformers, fans, pumps, compressors, relays, coils and home appliances.</p>
        <div class="actions mt"><a class="btn btn-primary" href="contact.html?product=copper#enquiry">Enquire for Copper Wire</a></div>
      </div>
    </article>

    <article class="product" id="aluminium">
      <div class="product-media">
        {picture(IMG["al_spool"], "Greenstar enamelled aluminium winding wire with carton", sizes="(max-width: 1000px) 100vw, 45vw")}
        {picture(IMG["al_pack"], "Aluminium winding wire spool and Greenstar packaging", sizes="(max-width: 1000px) 100vw, 45vw")}
      </div>
      <div>
        <span class="eyebrow">Product 02</span>
        <h2>Aluminium Winding Wire</h2>
        <p class="lead">Enamelled aluminium conductor for applications where lower weight and material cost are priorities.</p>
        <h3>Specifications</h3>
        {al}
        <h3>Features</h3>
        <ul class="checks">{feats}</ul>
        <h3>Applications</h3>
        <p>Distribution and power transformers, ballasts, chokes, motors, fans and stabilisers.</p>
        <div class="actions mt"><a class="btn btn-primary" href="contact.html?product=aluminium#enquiry">Enquire for Aluminium Wire</a></div>
      </div>
    </article>
  </div>
</section>

<section class="section section-alt" id="gauge">
  <div class="wrap">
    <div class="section-head">
      <span class="eyebrow">Technical Data</span>
      <h2>SWG to mm wire gauge chart</h2>
      <p>Bare conductor diameter, cross sectional area, DC resistance and weight per kilometre at 20 °C.</p>
    </div>
    <div class="table-tools">
      <div class="seg" role="group" aria-label="Conductor material">
        <button type="button" data-metal="cu" aria-pressed="true">Copper</button>
        <button type="button" data-metal="al" aria-pressed="false">Aluminium</button>
      </div>
      <input class="search" id="gauge-search" type="search" placeholder="Find by SWG or mm, e.g. 22 or 0.71" aria-label="Find by SWG or diameter">
    </div>
    <div class="table-scroll">
      <table class="gauge show-cu" id="gauge-table">
        <thead>
          <tr>
            <th scope="col">SWG</th>
            <th scope="col">Diameter (mm)</th>
            <th scope="col">Diameter (in)</th>
            <th scope="col">Area (mm²)</th>
            <th scope="col" class="m-cu">Resistance Cu (Ω/km)</th>
            <th scope="col" class="m-cu">Weight Cu (kg/km)</th>
            <th scope="col" class="m-al">Resistance Al (Ω/km)</th>
            <th scope="col" class="m-al">Weight Al (kg/km)</th>
          </tr>
        </thead>
        <tbody>
{gauge_rows()}
        </tbody>
      </table>
    </div>
    <p class="note">Nominal values for bare conductor, calculated with resistivity of 0.017241 Ω·mm²/m for copper and 0.028264 Ω·mm²/m for aluminium. Enamel adds to overall diameter depending on grade. For reference only; contact us for exact specifications.</p>
  </div>
</section>

<section class="section" id="faq">
  <div class="wrap faq-wrap">
    <div class="section-head">
      <span class="eyebrow">FAQ</span>
      <h2>Frequently asked questions</h2>
    </div>
    <div class="faq">
      {faq_html()}
    </div>
  </div>
</section>
{cta()}</main>
""" + footer()


# --------------------------------------------------------------- CONTACT
def page_contact():
    p = "contact.html"
    phone_li = ""
    if PHONE:
        phone_li = f'<li><div class="ico">{ICONS["phone"]}</div><div><small>Phone</small><a href="{phone_href()}">{escape(PHONE)}</a></div></li>'
    wa_li = ""
    if WHATSAPP:
        wa_li = f'<li><div class="ico">{ICONS["whatsapp"]}</div><div><small>WhatsApp</small><a href="{wa_href()}" rel="noopener noreferrer" target="_blank">Chat on WhatsApp</a></div></li>'
    return head("Contact Greenstar | Winding Wire Supplier, Hyderabad",
                f"Contact Greenstar for super enamelled copper and aluminium winding wire quotations and dealer enquiries. Call {PHONE} or WhatsApp. Balanagar, Hyderabad.",
                p, crumb="Contact") + header(p) + f"""<main id="main">
<section class="page-hero">
  <div class="wrap">
    {breadcrumb("Contact")}
    <h1>Contact Greenstar</h1>
    <p>Winding wire quotations, size availability and dealer enquiries.</p>
  </div>
</section>

<section class="section">
  <div class="wrap contact-grid">
    <div>
      <h2>Get in touch</h2>
      <ul class="info">
        {phone_li}
        {wa_li}
        <li><div class="ico">{ICONS["mail"]}</div><div><small>Email</small><a href="mailto:{EMAIL}">{EMAIL}</a></div></li>
        <li><div class="ico">{ICONS["pin"]}</div><div><small>Address</small><span>{"<br>".join(ADDRESS_LINES)}</span><br><a href="{MAPS_URL}" rel="noopener noreferrer" target="_blank" class="map-link">View on map &rarr;</a></div></li>
      </ul>
    </div>

    <form class="form" id="enquiry" action="mailto:{EMAIL}" method="post" enctype="text/plain" novalidate data-email="{EMAIL}">
      <h2>Send an enquiry</h2>
      <div class="fields">
        <div class="field"><label for="f-name">Name <span class="req">*</span></label><input id="f-name" name="name" autocomplete="name" required maxlength="80"></div>
        <div class="field"><label for="f-company">Company</label><input id="f-company" name="company" autocomplete="organization" maxlength="120"></div>
        <div class="field"><label for="f-phone">Phone <span class="req">*</span></label><input id="f-phone" name="phone" type="tel" autocomplete="tel" required maxlength="20" pattern="[0-9+()\\-\\s]{{7,20}}"></div>
        <div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" autocomplete="email" maxlength="120"></div>
        <div class="field"><label for="f-product">Product <span class="req">*</span></label>
          <select id="f-product" name="product" required>
            <option value="">Select</option>
            <option value="Enamelled Copper Winding Wire">Enamelled Copper Winding Wire</option>
            <option value="Aluminium Winding Wire">Aluminium Winding Wire</option>
            <option value="Both">Both</option>
          </select>
        </div>
        <div class="field"><label for="f-type">Enquiry type</label>
          <select id="f-type" name="type">
            <option>Quotation</option>
            <option>Dealership</option>
            <option>Technical query</option>
            <option>Other</option>
          </select>
        </div>
        <div class="field full"><label for="f-size">Size and quantity</label><input id="f-size" name="size" maxlength="160" placeholder="e.g. 22 SWG, 500 kg"></div>
        <div class="field full"><label for="f-msg">Message</label><textarea id="f-msg" name="message" maxlength="1500"></textarea></div>
        <div class="hp" aria-hidden="true"><label for="f-web">Website</label><input id="f-web" name="website" tabindex="-1" autocomplete="off"></div>
      </div>
      <div class="form-foot">
        <p>Submitting opens your email app with the enquiry ready to send to {EMAIL}.</p>
        <button class="btn btn-primary" type="submit">Send Enquiry</button>
      </div>
      <p class="form-status" role="status" aria-live="polite"></p>
    </form>
  </div>
</section>
</main>
""" + footer()


def page_404():
    from urllib.parse import urlparse
    # Absolute base so assets load when the error page is shown at any depth, e.g. /old/wp/page/
    base = f'<base href="{urlparse(SITE_URL).path}">\n'
    h = head("Page not found | Greenstar", "The page you requested could not be found.", "404.html")
    h = h.replace('<meta charset="utf-8">\n', '<meta charset="utf-8">\n' + base, 1)
    h = h.replace(f'<link rel="canonical" href="{SITE_URL}404.html">\n', '')
    h = h.replace('<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1">',
                  '<meta name="robots" content="noindex, follow">')
    h = h.replace(f'<meta property="og:url" content="{SITE_URL}404.html">\n', '')
    return h + header("") + """<main id="main">
<section class="section notfound">
  <div class="wrap">
    <span class="eyebrow">404</span>
    <h1>Page not found</h1>
    <p class="lead">The page you are looking for does not exist or has moved.</p>
    <div class="actions center"><a class="btn btn-primary" href="index.html">Go to Home</a><a class="btn btn-outline" href="contact.html">Contact Us</a></div>
  </div>
</section>
</main>
""" + footer()


# ------------------------------------------------------- SUPPORT FILES
def robots_txt():
    return f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}sitemap.xml\n"


def sitemap_xml():
    import datetime
    today = datetime.date.today().isoformat()
    pages = [
        ("", "1.0", [(IMG["hero"], "Winding wire manufacturing plant, Hyderabad"),
                     (IMG["cu_spool"], "Super enamelled copper winding wire"),
                     (IMG["al_spool"], "Aluminium winding wire")]),
        ("products", "0.9", [(IMG["cu_spool"], "Enamelled copper winding wire spool"),
                             (IMG["cu_trio"], "Enamelled copper wire spools"),
                             (IMG["al_spool"], "Greenstar aluminium winding wire"),
                             (IMG["al_pack"], "Aluminium winding wire carton")]),
        ("about", "0.7", [(IMG["line"], "Enamelled wire production line"),
                          (IMG["cu_stack"], "Super enamelled copper wire spools"),
                          (IMG["pair"], "Copper winding wire spools"),
                          (IMG["detail"], "Enamelled copper wire close up")]),
        ("contact", "0.8", []),
    ]
    out = []
    for path, pr, imgs in pages:
        im = "".join(f"\n    <image:image><image:loc>{SITE_URL}assets/img/{n}-1600.webp</image:loc></image:image>"
                     for n, _ in imgs)
        out.append(f"  <url>\n    <loc>{SITE_URL}{path}</loc>\n    <lastmod>{today}</lastmod>\n"
                   f"    <priority>{pr}</priority>{im}\n  </url>")
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n' + "\n".join(out) + "\n</urlset>\n")


def security_txt():
    return (f"Contact: mailto:{EMAIL}\nExpires: {int(YEAR) + 1}-12-31T23:59:59.000Z\n"
            f"Preferred-Languages: en\nCanonical: {SITE_URL}.well-known/security.txt\n")


def htaccess():
    """Apache config for the cPanel host. Each block is guarded so a missing module cannot cause a 500 error."""
    from urllib.parse import urlparse
    root = urlparse(SITE_URL).path
    csp = ("default-src 'self'; script-src 'self'; style-src 'self'; img-src 'self' data:; font-src 'self'; "
           "connect-src 'self'; form-action 'self' mailto:; base-uri 'self'; object-src 'none'; "
           "manifest-src 'self'; frame-ancestors 'self'; upgrade-insecure-requests")
    return fr"""# Greenstar static website. Generated by tools/build_site.py; edit there, not here.

# Serve index.html first, even if old WordPress files are still on the server
DirectoryIndex index.html index.php

# Show the site's own error page for missing addresses, including old WordPress links
ErrorDocument 404 {root}404.html

# No directory listings; no content negotiation (it would interfere with clean addresses)
Options -Indexes -MultiViews

<IfModule mod_rewrite.c>
  RewriteEngine On
  RewriteBase {root}

  # Use the address without www
  RewriteCond %{{HTTP_HOST}} ^www\.(.+)$ [NC]
  RewriteRule ^ https://%1%{{REQUEST_URI}} [L,R=301]

  # Always use HTTPS
  RewriteCond %{{HTTPS}} off
  RewriteCond %{{HTTP:X-Forwarded-Proto}} !https
  RewriteRule ^ https://%{{HTTP_HOST}}%{{REQUEST_URI}} [L,R=301]

  # Old .html addresses to clean addresses: /about.html -> /about, /index.html -> /
  RewriteCond %{{THE_REQUEST}} \s/+index\.html[\s?] [NC]
  RewriteRule ^ {root} [L,R=301]
  RewriteCond %{{THE_REQUEST}} \s/+(about|products|contact)\.html[\s?] [NC]
  RewriteRule ^ {root}%1 [L,R=301]

  # Common WordPress page addresses to their new pages
  RewriteRule ^(about-us|company)/?$ {root}about [L,R=301,NC]
  RewriteRule ^(contact-us|enquiry)/?$ {root}contact [L,R=301,NC]
  RewriteRule ^(product|shop)(/.*)?$ {root}products [L,R=301,NC]
  RewriteRule ^products/.+$ {root}products [L,R=301,NC]
  RewriteRule ^(about|products|contact)/$ {root}$1 [L,R=301,NC]
  RewriteRule ^(home|index\.php)/?$ {root} [L,R=301,NC]

  # Serve clean addresses from the .html files: /about -> about.html
  RewriteCond %{{REQUEST_FILENAME}} !-f
  RewriteCond %{{REQUEST_FILENAME}}.html -f
  RewriteRule ^([a-z0-9-]+)$ $1.html [L]
</IfModule>

<IfModule mod_headers.c>
  Header always set X-Content-Type-Options "nosniff"
  Header always set X-Frame-Options "SAMEORIGIN"
  Header always set Referrer-Policy "strict-origin-when-cross-origin"
  Header always set Permissions-Policy "camera=(), microphone=(), geolocation=(), payment=()"
  Header always set Content-Security-Policy "{csp}"
  Header always set Strict-Transport-Security "max-age=31536000" env=HTTPS
  Header unset X-Powered-By
</IfModule>

<IfModule mod_deflate.c>
  AddOutputFilterByType DEFLATE text/html text/css application/javascript text/javascript image/svg+xml application/manifest+json text/plain application/xml
</IfModule>

<IfModule mod_expires.c>
  ExpiresActive On
  ExpiresDefault "access plus 1 week"
  ExpiresByType text/html "access plus 0 seconds"
  ExpiresByType text/css "access plus 1 week"
  ExpiresByType application/javascript "access plus 1 week"
  ExpiresByType image/webp "access plus 1 month"
  ExpiresByType image/png "access plus 1 month"
  ExpiresByType image/jpeg "access plus 1 month"
  ExpiresByType image/svg+xml "access plus 1 month"
  ExpiresByType image/x-icon "access plus 1 month"
  ExpiresByType font/woff2 "access plus 1 year"
</IfModule>

AddType application/manifest+json .webmanifest
AddType font/woff2 .woff2

# Block access to repository and build files if they are ever copied to the server
<FilesMatch "(^\.(git|cpanel\.yml|nojekyll)|\.(py|md)$)">
  Require all denied
</FilesMatch>
RedirectMatch 404 /\.git(/|$)
RedirectMatch 404 ^{root}tools(/|$)
"""


def main():
    files = {"index.html": page_home(), "about.html": page_about(), "products.html": page_products(),
             "contact.html": page_contact(), "404.html": page_404(),
             "robots.txt": robots_txt(), "sitemap.xml": sitemap_xml(),
             ".well-known/security.txt": security_txt(), ".htaccess": htaccess()}
    for name in ("index.html", "about.html", "products.html", "contact.html", "404.html"):
        files[name] = clean_links(files[name])
    files[f"{INDEXNOW_KEY}.txt"] = INDEXNOW_KEY
    for old in ROOT.glob("*.txt"):
        if len(old.stem) == 32 and old.stem != INDEXNOW_KEY and old.read_text().strip() == old.stem:
            old.unlink()  # previous IndexNow key file
    for name, text in files.items():
        out = ROOT / name
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
        print("wrote", name)


if __name__ == "__main__":
    main()
