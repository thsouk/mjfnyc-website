# Audit — mjfnyc.my.canva.site

Audited 20 December 2026, against the live Canva site. Tools: Chromium (Playwright) at 1440 px and 390 px,
Lighthouse 12 (mobile and desktop), axe-core 4, `curl`, a WCAG contrast calculator, and a word-level copy diff.
The last column of each table says whether the hand-coded rebuild in this repository fixes the issue.

## Scorecard

| Lighthouse | Original (mobile) | Original (desktop) | Rebuild (mobile) | Rebuild (desktop) |
|---|---|---|---|---|
| Performance | **54** | 78 | **97** | 100 |
| Accessibility | 94 | 94 | **100** | 100 |
| Best practices | 96 | 96 | **100** | 100 |
| SEO | **45** | 45 | **100** | 100 |
| Largest Contentful Paint | **14.1 s** | 2.4 s | 2.4 s | 0.5 s |
| Page weight | **3,040 KB** | 2,721 KB | 319 KB | 262 KB |
| Requests | 100 | 94 | 15 | 15 |
| axe-core violations | n/a | n/a | **0** | **0** |

Mobile figures use Lighthouse's simulated slow-4G phone, which is how Google scores pages.

---

## 1. Critical

| # | Finding | Evidence | Fix | Rebuild |
|---|---|---|---|---|
| C1 | **The site tells search engines not to index it.** Every response carries `X-Robots-Tag: none` (= `noindex, nofollow`). Google will not list the festival for its own name. | `curl -D - https://mjfnyc.my.canva.site/` → `x-robots-tag: none`; Lighthouse "Page is blocked from indexing". | In Canva, check the publish settings for search-engine visibility. A site on its own domain avoids Canva's subdomain defaults entirely. | ✅ No blocking header; `robots.txt` allows all; `sitemap.xml` generated once the domain is set. |
| C2 | ✅ *Resolved January 2027: section removed.* **The call for artists is out of date.** The page says "Applications are now open" with "Application deadline: July 1st, 2026". That date passed more than five months ago. | Section "Call for Artists". | Decide the status: say applications are closed, or give a new deadline. | ⚠️ Copy kept as published: this is the festival's decision. One edit in `public/index.html`. |
| C3 | **No way to apply other than a blank email.** "Apply Now", "Become a Partner", "Support the Festival" and "Contact us" all open an empty `mailto:` to a Gmail address, with no subject. On phones and computers with no mail app set up, the buttons do nothing. | All four CTAs → `mailto:mjfnyc.contact@gmail.com`. | Use an application form (Tally, Google Forms, Airtable, or a Cloudflare Worker form) and a festival-domain email address. | ◑ Buttons now pre-fill a subject ("Artist application – MJF NYC 6th Edition", "Partnership – …"); "Support" and "Contact" jump to their sections. A form is still recommended. |

## 2. Performance

| # | Finding | Evidence | Rebuild |
|---|---|---|---|
| P1 | 4.8 MB of JavaScript (≈1.2 MB compressed) to show a single page of text. One bundle alone is 1.04 MB compressed. 851 KB of it is unused. | Lighthouse "Reduce unused JavaScript"; 4.0 s script execution, 5.8 s main-thread work on mobile. | ✅ 1 KB of JS, not needed for the page to work. |
| P2 | First text appears after 10.4 s and the main content after 14.1 s on a mid-range phone, because content is drawn by JavaScript. | Lighthouse FCP 10.4 s, LCP 14.1 s, TTI 14.3 s. | ✅ Content is in the HTML: LCP 2.4 s mobile, 0.5 s desktop. |
| P3 | Images are oversized PNG/JPEG. The 80 px logo is an 800×800 PNG of 452 KB. | "Properly size images" 611 KB; "next-gen formats" 515 KB. | ✅ WebP at display size with `srcset`; logo 9 KB. |
| P4 | 610 KB of fonts across 10+ files, including scripts the page never uses (Arabic, Hebrew, Devanagari, Vietnamese). | Network log. | ✅ 7 Latin WOFF2 files, about 190 KB, two of them preloaded. |
| P5 | 91 assets have short cache lifetimes. | "Serve static assets with an efficient cache policy". | ✅ Fonts cached for a year (`immutable`), images 30 days. |
| P6 | 819 DOM nodes and console errors (`rect-element is not present in the container`). | Lighthouse; browser console. | ✅ ~150 nodes, clean console. |

## 3. Accessibility (WCAG 2.2 AA)

| # | Finding | Evidence | Rebuild |
|---|---|---|---|
| A1 | **No `<h1>`**, and almost no headings. Only "Application Guidelines" (h2), "Please include:" (h3) and one empty `<h2>` are marked up. Screen-reader users cannot jump between sections. | DOM inspection. | ✅ One `h1`, an `h2` per section, `h3` for sub-sections and team members. |
| A2 | **Reading order is scrambled.** In the page source each heading comes *after* its paragraph ("Founded in 2017…" is read before "Intro"; the team members before "Curatorial Team"). | Word-level diff of DOM text vs. visual order. | ✅ Source order matches visual order. |
| A3 | **Low colour contrast on body text.** Teal `#0097B2` on cream is 3.06:1; cream on teal is 3.06:1; navy `#00357A` on teal is 3.39:1. AA needs 4.5:1 for text under 24 px (18.7 px bold). Affected: links, "Application Guidelines", button labels, all body text in the teal sections, team roles. | Contrast calculation. | ✅ Brand teal kept for backgrounds and large headings (which pass at 3:1); small text uses `#007489` on cream (4.8:1) and `#00163A` on teal (5.2:1). |
| A4 | **Images have no `alt` text** (logo and all three team photos). | Lighthouse, axe. | ✅ Descriptive alt text; the decorative repeat logo has `alt=""`. |
| A5 | **Tagline is ~8–10 px on phones.** Canva shrinks the hero tagline to fit on one line, so it renders at about 8 px at 390 px wide. | Mobile line-box measurement. | ⚠️ Kept as in the original, at the festival's request for an identical look. One setting in `tools/gen_layout.py` (`MIN_FONT`) gives it a 12 px floor. |
| A6 | **Small tap targets.** "Contact us" and "Support the Festival" are 17 px tall on phones (WCAG 2.2 asks for 24 px; 44 px is the usual guidance). | Mobile measurement. | ✅ Hero links, buttons and footer links are all 44 px or taller. |
| A7 | Lists are not lists: guidelines, programme and funding items are lines of text or run-on sentences. | DOM. | ✅ `<ul>` lists. |
| A8 | No skip link, no landmarks except `<main>`, no visible focus style of the site's own, animations ignore "reduce motion". | DOM / CSS. | ✅ Skip link, header/main/footer, strong focus ring, `prefers-reduced-motion` respected. |
| A9 | Page language is `en-GB` while the copy is US English ("program", "inquiries", "July 1st"). Screen readers pick the wrong voice and pronunciation. | `<html lang="en-GB">`. | ✅ `lang="en-US"`. |

## 4. SEO and sharing

| # | Finding | Rebuild |
|---|---|---|
| S1 | Indexing blocked (see C1). | ✅ |
| S2 | No meta description, so search results and shares show an arbitrary snippet. | ✅ |
| S3 | No share image (`og:image`) and no Twitter card: links shared on WhatsApp, Instagram DMs, Facebook, X, Slack or iMessage show no preview picture. | ✅ 1200×630 share card. |
| S4 | No `robots.txt` or `sitemap.xml` (both 404). | ✅ (sitemap is written when you run `npm run set-url`) |
| S5 | No structured data, so Google cannot see it is a festival, or when it happens. | ✅ `Festival` + `Organization` JSON-LD. |
| S6 | Text drawn by script and headings missing (A1), so crawlers see a weak outline. | ✅ |
| S7 | On a `*.my.canva.site` subdomain: the festival doesn't own the address, and moving later loses any search ranking it builds. | ◑ Rebuild deploys anywhere; attach the festival's own domain in Cloudflare. |

## 5. Content and copy

| # | Finding | Rebuild |
|---|---|---|
| K1 | Deadline in the past (see C2). | ⚠️ left for the festival |
| K2 | Run-on list in "The 6th Edition": "…experimental. Concerts Special collaborations Artist talks Community and educational programming Possible film, dance…" | ✅ made a list |
| K3 | Funding list merges two items: "Marketing and press Documentation". | ✅ split |
| K4 | Past-artists list is missing commas: "Antonio Lizana Quartet Tarek Yamani Trio Arooj Aftab, …" | ✅ commas added |
| K5 | "Founded in 2017 Mediterranean Jazz Festival NYC…" needs a comma after 2017. | ✅ |
| K6 | Stray invisible letters "R" and "S" in the hero (cream text on cream), which screen readers announce. | ✅ removed |
| K7 | Email address in "Get in touch" is plain text, not a link. The Instagram handle shown (@mjfnyc) is not the festival's correct account. | ✅ email linked; incorrect Instagram handle removed. Add the right account to the contact section and footer when confirmed. |
| K8 | "Support the Festival" (hero) opens an email instead of going to the Support section. | ✅ jumps to Support |
| K9 | No dates, venue or tickets yet for an event five to six weeks away. "The full lineup will be announced soon." If dates are fixed, publish them: it's the first thing visitors look for. | ⚠️ content needed |
| K10 | No partner/sponsor logos, past-edition photos, video or press quotes, although the copy talks about five editions at DROM. Social proof helps the partnership ask. | ⚠️ content needed |
| K11 | No navigation on a long page (8 screens on desktop, about 9 on phones). | ◑ in-page links, back-to-top in the footer; a small sticky nav is an easy next step |
| K12 | Contact is a personal-style Gmail address. A festival-domain address (e.g. info@…) looks more credible to sponsors and institutions. | ⚠️ needs a domain |

## 6. Security and privacy

| # | Finding | Rebuild |
|---|---|---|
| X1 | Canva serves sensible baseline headers (nosniff, SAMEORIGIN, referrer policy) but no Content-Security-Policy and no HSTS. | ✅ Strict CSP (`default-src 'none'`, self-only), HSTS, `frame-ancestors 'none'`, Permissions-Policy, COOP. |
| X2 | Footer links point to *Canva's* terms, acceptable-use and privacy policies, which do not describe the festival. | ✅ Replaced with the festival's own footer. The rebuild sets no cookies and loads nothing third-party, so no cookie banner is needed. Add a privacy note if a form or analytics is added. |
| X3 | Plain email address in the page invites spam harvesting. | Not changed (a form, C3, is the real fix). |

---

## Priorities for the festival

1. **Today:** fix the deadline wording (C2). Deploy the rebuild, or turn on search visibility in Canva (C1).
2. **This week:** put the site on the festival's own domain, set up a festival email address, add an application form (C3, S7, K12).
3. **Before announcing the lineup:** publish dates, venue and ticket links (K9), past-edition photos and partner logos (K10), and add a small navigation (K11).
