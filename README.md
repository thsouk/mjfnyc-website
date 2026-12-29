# Mediterranean Jazz Festival NYC — website

Hand-coded replacement for the Canva site at https://mjfnyc.my.canva.site/, built for Cloudflare.
Plain HTML and CSS with under 1 KB of JavaScript: no framework and no build step.
The layout reproduces the Canva original at every screen width (see `docs/PLAN.md`).

```
public/                  ← everything that gets deployed
  index.html             the page (all copy lives here)
  404.html
  _headers               security headers + caching (read by Cloudflare, not served)
  robots.txt
  assets/styles.css      fonts, colours, typography, components
  assets/layout.css      sizes and spacing per screen width (GENERATED, see below)
  assets/program.css     2027 Program & Tickets section (hand-written, poster style)
  assets/main.js         section fade-in on scroll (optional)
  assets/fonts/          Libre Baskerville, Radley, Montserrat, SUSE, Alike (SIL OFL, Latin subset)
  assets/img/            team photos, logo, share image (WebP/PNG)
scripts/set-site-url.mjs sets the real domain in canonical / share / sitemap URLs
tools/gen_layout.py      writes assets/layout.css from tools/canva-measurements.json
wrangler.jsonc           Cloudflare Workers config (static assets only)
docs/PLAN.md             how the site was analysed and rebuilt
docs/AUDIT.md            audit of the Canva site, and what the rebuild fixes
```

## Preview locally

```bash
npm install
```

```bash
npm run dev
```

Then open http://localhost:8787. This runs Cloudflare's own runtime, so headers and the 404 page behave as in production.

## Deploy to Cloudflare

Choose one.

**A. From your computer (quickest).** Wrangler opens your browser to sign in to Cloudflare the first time.

```bash
npx wrangler deploy
```

It prints the live address, e.g. `https://mjfnyc.<your-account>.workers.dev`.

**B. Through GitHub (auto-deploys on every push).** Push this folder to a GitHub repository. In the Cloudflare
dashboard go to *Workers & Pages → Create → Import a repository*, pick the repository, leave the build command
empty and the deploy command as `npx wrangler deploy`.

**C. Without a terminal.** In the Cloudflare dashboard go to *Workers & Pages → Create → Pages → Upload assets*
and drag in the `public` folder. (Pages reads the same `_headers` file.)

## Hosting on GitHub Pages (free alternative)

Used while mjfnyc.com can't be moved to Cloudflare's nameservers. Free for **public** repositories.

1. Repo **Settings → General → Danger Zone → Change visibility → Public**.
2. Repo **Settings → Pages → Build and deployment → Source: GitHub Actions**.
3. **Actions → Deploy to GitHub Pages → Run workflow** (afterwards it runs on every push to `main`).
4. **Settings → Pages → Custom domain:** `mjfnyc.com` → Save.
5. At the domain's DNS (Canva → Web domains → mjfnyc.com): switch **Connected to Canva** off, then add:

   | Type | Name/Host | Value |
   |---|---|---|
   | A | @ | 185.199.108.153 |
   | A | @ | 185.199.109.153 |
   | A | @ | 185.199.110.153 |
   | A | @ | 185.199.111.153 |
   | CNAME | www | thsouk.github.io |

6. When GitHub shows the DNS check as successful, tick **Enforce HTTPS** (the certificate can take up to an hour).

GitHub Pages ignores `public/_headers`, so the pages also carry their security policy in a `<meta>` tag.

## After the first deploy

1. **Custom domain:** in the dashboard open the `mjfnyc` Worker → *Settings → Domains & Routes → Add → Custom domain*.
2. **Tell the site its address** (makes share previews and the sitemap use absolute URLs), then deploy again:

   ```bash
   npm run set-url -- https://your-domain.example
   ```

   ```bash
   npx wrangler deploy
   ```

3. Submit `https://your-domain.example/sitemap.xml` in Google Search Console.

## Editing content

Sizes and spacing come from `public/assets/layout.css`, which is generated. To change them, edit
`tools/gen_layout.py` and run:

```bash
python3 tools/gen_layout.py tools/canva-measurements.json > public/assets/layout.css
```


All text is in `public/index.html`, in page order. Colours are CSS variables at the top of
`public/assets/styles.css`. To replace a team photo, add an 800 px wide WebP and a 480 px wide one to
`assets/img/` and update the `<img>` tag; its crop is set per person in `styles.css` (`.person--1 .frame img` …).
Longer or shorter copy is fine: sections grow to fit, they never clip.

**Program & Tickets** (January 2027) is in `public/index.html` under `id="program"`, with the poster images in
`assets/img/poster-2027-*.webp`. Ticket links appear twice: on each Get Tickets button and in the structured data
(`"offers"`) in the page head.
