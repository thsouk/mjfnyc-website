# MJF NYC — rebuild plan

Source: https://mjfnyc.my.canva.site/ (Canva Websites export, captured 20 Dec 2026)
Target: hand-coded static site on Cloudflare (Workers + static assets)

## 1. What the site is

A one-page brochure site for the **Mediterranean Jazz Festival NYC** (6th edition, January 2027).
It has no navigation, no forms and no third-party services; every button is a `mailto:` link.

| # | Section | Background | Contents |
|---|---------|------------|----------|
| 1 | Hero | cream `#F4F1E8` | Round logo, H1 "Mediterranean Jazz Festival NYC" (hand-drawn ellipse round "NYC", animated), tagline, "6TH EDITION – JANUARY 2027 – NEW YORK CITY", intro line, links "Support the Festival" (hand-drawn underline) and "Contact us" |
| 2 | Intro | cream | "Intro" paragraph, sub-head *A festival for musical crossings*, paragraph |
| 3 | Call for Artists | cream | Intro copy, deadline, **Apply Now** button, Application Guidelines (10-item list + optional note) |
| 4 | The 6th Edition | teal `#0097B2` | Heading + *– New York City*, copy, programme list, **Become a Partner** button |
| 5 | Curatorial Team | teal | 3 cards (photo with teal tint, name in Radley italic, role) |
| 6 | History + Past Artists | cream | *Five editions. One clear idea.*, copy, "Past Artists" + list of 21 acts |
| 7 | Support | teal | "Support the return of" / *MJF NYC*, copy, 7 funding items |
| 8 | Contact | teal | *Get in touch*, email, Instagram handle, city, logo |
| – | Footer | Canva's "Designed with Canva" bar | replace with the festival's own footer |

### Design tokens (measured from the live page)

| Token | Value | Use |
|-------|-------|-----|
| cream | `#F4F1E8` | light sections, text on teal |
| teal | `#0097B2` | brand colour: headings on cream, teal sections |
| navy | `#00357A` | ellipse, names, "– New York City", "Support the return of" |
| indigo | `#1F286C` | "Curatorial", button borders |
| ink | `#191919` | body text |
| Body | Libre Baskerville 16px / 22px | all paragraphs |
| Display | Codec Pro Regular / Heavy | H1, section headings |
| Names | Radley Italic 28px | team names |
| Buttons | Canva Sans Bold 16px | Apply Now / Become a Partner |

Layout: 1440px design canvas; content column about 820px centred; sections are 768px tall at desktop.
Motion: sections fade and rise in on scroll; ellipse and underline "draw on" (Lottie in the original).

### Fonts and licensing

| Original | Licence | Rebuild uses |
|----------|---------|--------------|
| Libre Baskerville | OFL (free) | **Libre Baskerville** (same font), self-hosted |
| Radley | OFL (free) | **Radley Italic** (same font), self-hosted |
| Codec Pro (Zetafonts) | Commercial, licensed to Canva only | **Outfit** (regular) + **Archivo Expanded 800** (heavy), self-hosted |
| Canva Sans (Colophon) | Custom for Canva only | **Outfit 600** |
| Unnamed italic serif ("Team") | Unknown | **Radley Italic** |

The Canva-only fonts and Canva's Lottie graphics are not re-used: they are licensed for use inside Canva.
The hand-drawn ellipse and underlines are redrawn as original inline SVG.

## 2. Architecture

- **Plain HTML + CSS + ~40 lines of vanilla JS.** No framework, no build step: the site is one page of copy,
  and the original's 4.8 MB of JavaScript is the main thing to get rid of.
- **Cloudflare Workers with static assets** (Cloudflare's recommended target for new static sites;
  Pages is in maintenance). `wrangler.jsonc` points `assets.directory` at `public/`; no Worker script.
- `public/_headers` sets security headers (CSP, HSTS, Referrer-Policy, Permissions-Policy, X-Content-Type-Options)
  and long-lived caching for `/assets/*`.
- Fonts subset to Latin and self-hosted as WOFF2; photos converted to WebP (JPEG fallback not needed:
  all supported browsers read WebP) with explicit width/height; logo PNG (452 KB) → WebP + small favicon set.
- Real semantics: one `<h1>`, `<h2>` per section, `<ul>` lists, `<header>/<main>/<footer>`, alt text,
  `lang="en-US"`, skip link, visible focus, `prefers-reduced-motion` honoured.
- SEO: title, meta description, canonical, Open Graph + Twitter card with a 1200×630 share image,
  JSON-LD `Festival` / `Organization`, `robots.txt`, `sitemap.xml`, `404.html`.

## 3. Steps

1. Capture: download HTML, render with Chromium at 1440 and 390 px, screenshot each section, extract copy,
   computed styles, fonts and media. ✅
2. Assets: optimise images, subset fonts, make favicon set and OG image.
3. Build `public/index.html`, `styles.css`, `main.js` section by section against the screenshots.
4. Verify: screenshot the rebuild at desktop / tablet / phone and compare with the original;
   run automated accessibility (axe) and link checks.
5. Deploy: `wrangler deploy` to a `*.workers.dev` URL; custom domain can be attached in the dashboard later.
6. Audit the live Canva site → `docs/AUDIT.md`, and note which findings the rebuild fixes.

## 4. Content decisions

The copy is kept word for word, except for these formatting slips, which are fixed:
- Lists that run together as one sentence are made real lists (6th-edition programme, funding items).
- "Marketing and press Documentation" split into two items.
- Missing commas in the past-artists list ("Antonio Lizana Quartet, Tarek Yamani Trio, Arooj Aftab, …").
- "Founded in 2017 Mediterranean…" → "Founded in 2017, Mediterranean…".
- The email address becomes a working link; mailto buttons get a pre-filled subject line.
- The Instagram link is removed: it pointed to the wrong account. Add the correct one when known.

Not changed (needs the festival's decision): the **application deadline of 1 July 2026 has passed**
while the page says "Applications are now open". Flagged in the audit.
