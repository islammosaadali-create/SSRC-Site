# SSRC website

Static website for SSRC (Sports Science & Research Center), Alberta, Canada.

## Layout

- `source/` is the generator.
  - `studies.py` holds every study summary and the topic list. Add or edit studies here.
  - `build.py` turns that data into HTML pages.
  - `studies_ar.py` holds the Arabic text of every study summary, plus Arabic topic names, study types and evidence labels. Every study in `studies.py` needs an entry here, or the build stops and names the missing ones.
  - `pages_ar.py` holds the Arabic interface text and the Arabic About, Privacy and AI-briefing pages.
  - `styles.css`, `app.js` and `_headers` (Cloudflare security headers) are copied into the built site as they are.
- `site/` is the built website. English pages are at the root and the Arabic (right-to-left) site mirrors them under `site/ar/`. Every page has a button that switches to the same page in the other language.
- `site/` is the built website. This folder is what gets hosted. It is plain HTML, CSS and JS with no build step.

## Rebuild after editing

You need Python 3 (no extra packages).

```bash
rm -rf site
python3 source/build.py site
```

Then commit both `source/` and `site/` and push. The host serves `site/` as it is.

To preview locally:

```bash
python3 -m http.server 8000 --directory site
```

and open http://localhost:8000.

## Hosting on Cloudflare Pages

Connect this repository in Cloudflare Pages with these settings:

| Setting | Value |
| --- | --- |
| Framework preset | None |
| Build command | *(leave empty)* |
| Build output directory | `site` |

Every push to the production branch redeploys the site automatically.

## Still to decide (placeholders)

- **Domain:** the site currently has no custom domain. Once one is chosen, add it under the Pages project's *Custom domains* tab.
- **Newsletter provider:** the subscribe form in the site only shows a message in the browser; it does not store emails yet. Once a provider is chosen, point the form at it in `source/app.js` and rebuild.
