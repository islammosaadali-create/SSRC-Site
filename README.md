# SSRC website

Static website for SSRC (Sports Science & Research Center), Alberta, Canada.

## Layout

- `source/` is the generator.
  - `studies.py` holds every study summary and the topic list. Add or edit studies here.
  - `build.py` turns that data into HTML pages.
  - The site is built in four languages: English (`en`), Arabic (`ar`), French (`fr`) and German (`de`), listed in `LANGS` in `build.py`.
  - `pages_<lang>.py` (for example `pages_fr.py`) holds each language's interface text and its About, Privacy and AI-briefing pages. Every one of these files has the same names, so a new language starts as a copy of `pages_en.py`.
  - Spanish (`es`) has the sport needs tool only. `pages_es.py` holds the menu, footer and newsletter text around it, and links to pages with no Spanish version open the English ones. The language menu offers Spanish only on that page. `PAGES` in `build.py` says which pages each language has.
  - `studies_<lang>.py` holds the translated text of every study summary, plus translated topic names, study types and evidence labels (English needs none). Every study in `studies.py` needs an entry in each of them, or the build stops and names the missing ones.
  - `sport_needs.json` holds the sport needs tool (`sport-needs.html`): every sport, its numbers, 1 to 5 fitness ratings, movements, injuries, tests and sources, with each text in all five languages (English, Arabic, French, German and Spanish). To add a sport, copy an existing one and give it a new `id`; `[key]` in a text cites an entry in `refs`. The build stops and names the place if a translation is missing. `sport-needs.js` draws the page (it also holds the sport icons) and `sport-needs.css` styles it. The ratings are SSRC's coaching judgement, not measured values.
  - `styles.css`, `app.js` and `_headers` (Cloudflare security headers) are copied into the built site as they are.
- `site/` is the built website. This folder is what gets hosted. It is plain HTML, CSS and JS with no build step. English pages are at the root; the Arabic (right-to-left), French and German sites mirror them under `site/ar/`, `site/fr/` and `site/de/`. Every page has a language menu that opens the same page in any of the four languages. The course pages are in English only.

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

## Paid course (Stripe)

The site runs as a Cloudflare Worker with static assets (`wrangler.toml`, `worker/index.js`).
The Worker takes payments through Stripe Checkout and only lets paying students open `/learn/`.

- Course title, price text, outline and lessons: `source/course.py`, then rebuild.
- Hand-built lessons (with narration audio) live in `source/learn/` and are copied into `site/learn/` as they are. Point a lesson to one with `page=` in `source/course.py`. The current course, Science-Based Fitness Trainer, lives in `source/learn/pft/`; its pages are built in the course workspace and copied here.
- The free sample lesson is `free_lesson` in `source/course.py`; the matching path is `FREE` in `worker/index.js`.
- The earlier course (Evidence-Based Fitness Foundations) is parked in `source/archive/` and is not on the site for now.
- Lesson videos: put an embed URL (YouTube unlisted, Vimeo or Cloudflare Stream) in each lesson's `video` field.

### One-time setup

1. In Stripe, create a Product for the course with a one-time Price. Copy its Price ID (`price_...`) into `STRIPE_PRICE_ID` in `wrangler.toml`.
2. Set the secrets (they are never stored in this repository):

   ```bash
   npx wrangler secret put STRIPE_SECRET_KEY   # sk_live_... (or sk_test_... to test first)
   npx wrangler secret put SESSION_SECRET      # any random string of 32+ characters
   npx wrangler secret put RESEND_API_KEY      # optional: emails sign-in links to returning students
   ```

   Or in the Cloudflare dashboard: Workers & Pages > ssrc-site > Settings > Variables and Secrets.
3. Deploy with `npx wrangler deploy` (the settings in `wrangler.toml` replace `--assets=./site`).

### How access works

After paying, Stripe sends the student back to `/api/verify`, which checks the payment with Stripe and sets a signed cookie for 365 days.
On a new device the student enters their email on `course-access.html`; if Stripe has a paid checkout for that email, they get a 30-minute sign-in link by email (needs `RESEND_API_KEY` and `EMAIL_FROM`).
Stripe is the only record of who paid; there is no separate database.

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
