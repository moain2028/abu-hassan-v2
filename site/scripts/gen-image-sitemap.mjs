// Post-build: dist/sitemap-images.xml — every indexable page with its real photos (og:image + <img> from /_astro/).
// Ported from tayfaldiafa-v3 (round 12). Skips noindex pages, decorative images (aria-hidden / empty alt).
import fs from 'node:fs';
import path from 'node:path';
import { SITE_URL } from '../site.config.mjs';

const DIST = path.resolve('dist');
const ORIGIN = SITE_URL;
const EXCLUDED = /^\/(links|404)\/?$/;
const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;').replace(/'/g, '&apos;');

function walk(dir, base = '') {
  const out = [];
  for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
    if (e.name.startsWith('_')) continue;
    const full = path.join(dir, e.name);
    if (e.isDirectory()) out.push(...walk(full, `${base}/${e.name}`));
    else if (e.name === 'index.html') { const r = base === '' ? '/' : `${base}/`; if (!EXCLUDED.test(r)) out.push(r); }
  }
  return out;
}

const routes = walk(DIST).sort((a, b) => (a === '/' ? -1 : b === '/' ? 1 : a.localeCompare(b)));
const lines = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">'];
let total = 0, pages = 0;
for (const r of routes) {
  const html = fs.readFileSync(path.join(DIST, r === '/' ? 'index.html' : path.join(r.slice(1), 'index.html')), 'utf8');
  if (/name="robots"\s+content="[^"]*noindex/i.test(html)) continue;
  const seen = new Set(); const imgs = [];
  const key = (url) => url.split('/').pop().split('.')[0];
  const og = html.match(/<meta\s+property="og:image"\s+content="([^"]+)"/i);
  if (og && og[1].startsWith(ORIGIN)) {
    const rel = og[1].slice(ORIGIN.length).split('?')[0];
    if (fs.existsSync(path.join(DIST, rel)) && !seen.has(key(rel))) { seen.add(key(rel)); imgs.push(rel); }
  }
  for (const m of html.matchAll(/<img[^>]+>/g)) {
    const tag = m[0];
    if (/aria-hidden="true"/i.test(tag) || /\salt(=""|[\s>/])/.test(tag)) continue; // decorative (empty or bare alt)
    // Use the largest real responsive candidate, never a missing derivative.
    const fallback = tag.match(/\ssrc="([^"]+)"/)?.[1];
    const choices = (tag.match(/\ssrcset="([^"]+)"/)?.[1] || '').split(',')
      .map(part => part.trim().split(/\s+/))
      .sort((a,b) => parseInt(b[1]) - parseInt(a[1])).map(([url]) => url);
    const src = [...choices, fallback].find(url => url?.startsWith('/_astro/') && fs.existsSync(path.join(DIST,url)));
    if (!src || seen.has(key(src))) continue;
    seen.add(key(src)); imgs.push(src);
  }
  if (!imgs.length) continue;
  pages++; total += imgs.length;
  lines.push('  <url>', `    <loc>${esc(ORIGIN + r)}</loc>`);
  for (const i of imgs) lines.push('    <image:image>', `      <image:loc>${esc(ORIGIN + i)}</image:loc>`, '    </image:image>');
  lines.push('  </url>');
}
lines.push('</urlset>', '');
fs.writeFileSync(path.join(DIST, 'sitemap-images.xml'), lines.join('\n'));

// link it from sitemap-index.xml too
const idx = path.join(DIST, 'sitemap-index.xml');
if (fs.existsSync(idx)) {
  let s = fs.readFileSync(idx, 'utf8');
  if (!s.includes('sitemap-images.xml')) {
    s = s.replace('</sitemapindex>', `<sitemap><loc>${ORIGIN}/sitemap-images.xml</loc></sitemap></sitemapindex>`);
    fs.writeFileSync(idx, s);
  }
}
console.log(`[image-sitemap] ${pages} pages, ${total} images → dist/sitemap-images.xml`);
