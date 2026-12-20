# Mediterranean Jazz Festival NYC — website

Hand-coded replacement for the Canva site at https://mjfnyc.my.canva.site/, built for Cloudflare.
Plain HTML and CSS with about 1 KB of JavaScript: no framework and no build step.

```
public/                  ← everything that gets deployed
  index.html             the page (all copy lives here)
  404.html
  _headers               security headers + caching (read by Cloudflare, not served)
  robots.txt
  assets/styles.css
  assets/main.js         scroll-reveal + "draw-on" animations (optional)
  assets/fonts/          Libre Baskerville, Radley, Outfit, Archivo (SIL OFL, Latin subset)
  assets/img/            team photos, logo, share image (WebP/PNG)
scripts/set-site-url.mjs sets the real domain in canonical / share / sitemap URLs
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

All text is in `public/index.html`, in page order. Colours and type sizes are CSS variables at the top of
`public/assets/styles.css`. To replace a team photo, add an 800 px wide WebP and a 480 px wide one to
`assets/img/` and update the `<img>` tag.

**Needs attention:** the Call for Artists still says applications are open with a deadline of July 1st, 2026.
See `docs/AUDIT.md` (C2).
