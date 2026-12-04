# Greenstar website

Static website for Greenstar, manufacturer of enamelled copper and aluminium winding wire (Balanagar, Hyderabad).

Live: https://reddotconsultancy.github.io/greenstar/

## Structure

- `index.html`, `about.html`, `products.html`, `contact.html`, `404.html`: pages (generated)
- `assets/css/style.css`, `assets/js/main.js`: styles and scripts
- `assets/img/`: optimised WebP photos, icons and share image
- `assets/fonts/`: self-hosted Inter font (SIL Open Font License)
- `tools/build_site.py`: page generator

## Editing

Contact details (email, phone, WhatsApp, address) and page text live in `tools/build_site.py`.
After editing, rebuild the pages:

```bash
python3 tools/build_site.py
```

## Security

No third-party scripts, fonts or trackers. Each page sets a strict Content Security Policy,
referrer policy and frame protection. The enquiry form sends nothing to a server; it opens the
visitor's email app with the enquiry filled in.

## Custom domain

To serve on greenstarwires.com, add a `CNAME` file containing the domain, point DNS to GitHub Pages,
and update `SITE_URL` in `tools/build_site.py`, `robots.txt`, `sitemap.xml` and `.well-known/security.txt`.
