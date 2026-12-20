// Usage: node scripts/set-site-url.mjs https://your-domain.example
// Makes social-share and structured-data URLs absolute, adds <link rel="canonical"> and og:url,
// and writes sitemap.xml + the Sitemap line in robots.txt. Safe to run again with a new URL.
import { readFileSync, writeFileSync } from 'node:fs';

const raw = process.argv[2];
if (!raw || !/^https:\/\/[^/]+/.test(raw)) {
  console.error('Give the site address, e.g. node scripts/set-site-url.mjs https://mjfnyc.org');
  process.exit(1);
}
const site = raw.replace(/\/+$/, '');
const pub = new URL('../public/', import.meta.url);
const file = (n) => new URL(n, pub);

let html = readFileSync(file('index.html'), 'utf8');
const abs = (path) => site + path;

// Strip any URL set by an earlier run, so the script can be re-run with a different domain.
html = html.replace(/https:\/\/[^"]+?(\/assets\/img\/[^"]+)"/g, '$1"')
           .replace(/"(url|@id)": "https:\/\/[^"]+\/"/g, '"$1": "/"')
           .replace(/\n  <link rel="canonical"[^>]*>/, '')
           .replace(/\n  <meta property="og:url"[^>]*>/, '');

html = html
  .replace(/(content|"image"|"logo")(=|: )"(\/assets\/img\/[^"]+)"/g, (_, k, sep, p) => `${k}${sep}"${abs(p)}"`)
  .replace(/"url": "\/"/g, `"url": "${site}/"`)
  .replace('<meta name="theme-color"', `<link rel="canonical" href="${site}/">\n  <meta property="og:url" content="${site}/">\n  <meta name="theme-color"`);
writeFileSync(file('index.html'), html);

const today = new Date().toISOString().slice(0, 10);
writeFileSync(file('sitemap.xml'),
`<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url><loc>${site}/</loc><lastmod>${today}</lastmod></url>
</urlset>
`);
writeFileSync(file('robots.txt'), `User-agent: *\nAllow: /\n\nSitemap: ${site}/sitemap.xml\n`);
console.log(`Site URL set to ${site}/`);
