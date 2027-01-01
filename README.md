# Keshava Solutions website

Static company website for Keshava Solutions: IT services, consulting and the products Ratevya and Nirikhshan.
Plain HTML, CSS and JavaScript. No framework and no build step is needed to deploy.

## Structure

```
index.html              home page
services/*.html         one real page per service (AWS, Azure, Google Cloud, Kubernetes, Docker,
                        DevOps, Terraform, Monitoring, Cybersecurity, API, QA, AI)
404.html                not-found page
assets/css/styles.css   all styles
assets/js/              background.js (dotted background), home.js (pipeline and API animations),
                        service.js (terminal on service pages)
assets/favicon.svg, assets/og.png   icon and social share image
sitemap.xml, robots.txt search engine files
data/services.json      text for every service page and home card
templates/home_main.html  home page body
tools/build.py          regenerates index.html, services/*.html, 404.html, sitemap.xml, robots.txt
tools/package.py        copies the public files into dist/ (Cloudflare Pages output)
_headers                security and cache headers (Cloudflare Pages and Netlify)
tools/og.html           source of assets/og.png
.github/workflows/pages.yml  deploys to GitHub Pages on every push to main
```

## Deploy

### GitHub Pages (workflow included)
1. In the repository go to **Settings > Pages** and set **Source** to **GitHub Actions**.
2. Push to `main`. The workflow publishes the site and shows its address in the **Actions** tab.
3. For a custom domain, add it under **Settings > Pages**, create the DNS record GitHub asks for, then rebuild with your address (see below).

### Cloudflare Pages
1. In the Cloudflare dashboard go to **Workers & Pages > Create > Pages > Connect to Git** and choose this repository.
2. Use these settings:

| Setting | Value |
|---|---|
| Production branch | `main` |
| Framework preset | None |
| Build command | `python3 tools/build.py && python3 tools/package.py` |
| Build output directory | `dist` |

3. Under **Settings > Variables and Secrets** add (Production and Preview):
   - `SITE_URL` = your final address with no trailing slash, for example `https://www.example.com` or `https://keshava-solutions.pages.dev`
   - `CONTACT_EMAIL` = the real contact email
   - `SHOW_DRAFT_NOTES` = `0` when the text is final
4. Click **Save and Deploy**. Every push to `main` then redeploys the site.
5. For a custom domain open **Custom domains > Set up a custom domain** in the project and follow the DNS steps, then update `SITE_URL` to that domain and redeploy.

The build only publishes `index.html`, `404.html`, `services/`, `assets/`, `robots.txt`, `sitemap.xml` and `_headers` (security and cache headers). Templates, data and tools stay out of the published site.

Without a build step: set **Build command** to empty and **Build output directory** to `.`. It works, but it also publishes `tools/`, `templates/` and `data/`.

### Any other static host (Netlify, Vercel, S3, a normal web server)
Run `python3 tools/build.py && python3 tools/package.py` and publish the `dist` folder, or publish the repository root as it is.
All links are relative, so the site also works from a sub-folder.

## Change content

Edit `data/services.json` (service pages and cards) or `templates/home_main.html` (home page), then run:

```
python3 tools/build.py
```

Commit the regenerated files. Python 3 is the only requirement.

Settings (environment variables, all optional):

| Variable | Default | What it does |
|---|---|---|
| `SITE_URL` | the GitHub Pages address | Public address used in canonical links, sitemap and social tags. Set it to your real domain. |
| `CONTACT_EMAIL` | `hello@keshavasolutions.com` | Email shown on the site. |
| `CONTACT_PHONE` | `+91 99389 06602` | Phone number shown on the site. |
| `SHOW_DRAFT_NOTES` | `1` | `0` hides the "draft copy" notes. |

Example for launch:

```
SITE_URL=https://www.example.com CONTACT_EMAIL=you@example.com SHOW_DRAFT_NOTES=0 python3 tools/build.py
```

## Before launch checklist

- [ ] Confirm the email address and phone number.
- [ ] Replace the draft descriptions for Ratevya, Nirikhshan and each service with final text.
- [ ] Set `SITE_URL` to the real address and rebuild.
- [ ] Rebuild with `SHOW_DRAFT_NOTES=0` once the copy is final.
- [ ] Check the site on a phone and with `prefers-reduced-motion` turned on.

## Notes

- The dotted background and animations pause for visitors who ask their device to reduce motion.
- Fonts (Onest, JetBrains Mono) load from Google Fonts. If you need the site to work without third-party requests, self-host the fonts.
- The terminal and API log animations are illustrative examples, not live data.
