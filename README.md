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
- `.github/workflows/deploy-cpanel.yml`: deploys to cPanel automatically after each push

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

## Search engines

- Pages are served at clean addresses (`/about`, `/products`, `/contact`). `.htaccess` redirects the `.html` and old WordPress addresses to them.
- Each page has a unique title and description, a canonical link, Open Graph and Twitter tags, and structured data (LocalBusiness, WebSite, breadcrumbs, and an FAQ on the products page).
- `sitemap.xml` lists every page with its images.
- After each deploy the workflow notifies Bing and other IndexNow search engines. The key file is `<INDEXNOW_KEY>.txt` in the site root.
- To verify the site in Google Search Console or Bing Webmaster Tools, paste the meta tag code into `GOOGLE_VERIFICATION` or `BING_VERIFICATION` in `tools/build_site.py`, rebuild and push. Then submit `https://greenstarwires.com/sitemap.xml`.

## Automatic deploy

Every push to the default branch runs the "Deploy to cPanel" GitHub Action. It asks cPanel to pull
the new commit, runs `.cpanel.yml`, checks that greenstarwires.com serves the new pages and notifies search engines.

One-time setup, in GitHub under Settings > Secrets and variables > Actions > New repository secret:

| Secret | Value |
| --- | --- |
| `CPANEL_HOST` | cPanel server hostname, e.g. `greenstarwires.com` |
| `CPANEL_USER` | cPanel username, e.g. `greenstarwires` |
| `CPANEL_TOKEN` | API token from cPanel > Security > Manage API Tokens |
| `CPANEL_REPO_PATH` | Repository Path from cPanel > Git Version Control, e.g. `/home2/greenstarwires/repositories/greenstar` |

Run it by hand from the Actions tab with "Run workflow" if needed.
