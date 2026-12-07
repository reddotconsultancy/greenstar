# Greenstar website

Static website for Greenstar, manufacturer of enamelled copper and aluminium winding wire (Balanagar, Hyderabad).

Live: https://greenstarwires.com/ (deployed to cPanel with `.cpanel.yml`)

## Structure

- `index.html`, `about.html`, `products.html`, `contact.html`, `404.html`: pages (generated)
- `assets/css/style.css`, `assets/js/main.js`: styles and scripts
- `assets/img/`: optimised WebP photos, icons and share image
- `assets/fonts/`: self-hosted Inter font (SIL Open Font License)
- `tools/build_site.py`: generator for the pages, `robots.txt`, `sitemap.xml`, `.htaccess` and `.well-known/security.txt`
- `.htaccess`: Apache settings for the cPanel host (custom 404 page, HTTPS, redirects for old WordPress addresses, security headers, caching)
- `.cpanel.yml`: files copied to `public_html` on deploy

## Editing

The site address, contact details (email, phone, WhatsApp, address) and page text live in `tools/build_site.py`.
After editing, rebuild the files, then commit, push and deploy from cPanel:

```bash
python3 tools/build_site.py
```

## Security

No third-party scripts, fonts or trackers. Each page sets a strict Content Security Policy,
referrer policy and frame protection. The enquiry form sends nothing to a server; it opens the
visitor's email app with the enquiry filled in.

## Domain

The site address is `SITE_URL` in `tools/build_site.py` (currently `https://greenstarwires.com/`).
Change it there and rebuild; every page, `robots.txt`, `sitemap.xml`, `.htaccess` and `security.txt` follow it.
