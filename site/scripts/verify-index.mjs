import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import fs from 'node:fs';
import path from 'node:path';
import sharp from 'sharp';
import { SITE_URL } from '../site.config.mjs';
const read = name => fs.readFileSync(path.join('dist', name), 'utf8');
const locs = xml => [...xml.matchAll(/<loc>([^<]+)<\/loc>/g)].map(m => m[1]);
const pages = locs(read('sitemap-0.xml'));
const images = read('sitemap-images.xml');
const retiredTeam = /team-red-shemagh-golden-dallahs-incense-prep-room-jeddah|v2-five-hosts-white-thobe-red-shumagh-dallahs/;
assert(!retiredTeam.test(images), 'Retired team shot in image sitemap');
const partners = read('partners/index.html');
const guest = 'الأمير عبدالعزيز بن تركي الفيصل';
assert(partners.includes('data-cap="أبو محسن مع ' + guest + '"'));
assert(partners.includes('alt="صورة تذكارية لأبي محسن مع ' + guest + '"'));
assert(!partners.includes('شخصية سعودية عامة بممر'));
assert.deepEqual(locs(images).sort(), [...pages].sort());
assert.equal(new Set(pages).size, pages.length);
for (const name of ['sitemap-0.xml','sitemap-images.xml']) {
  assert(locs(read('sitemap-index.xml')).includes(SITE_URL + '/' + name));
}
for (const name of ['sitemap-index.xml','sitemap-images.xml']) {
  assert(read('robots.txt').includes('Sitemap: ' + SITE_URL + '/' + name));
}
assert(read('_redirects').includes('/sitemap.xml /sitemap-index.xml 301'));
for (const city of ['jeddah','makkah','riyadh','taif','sharqiya']) {
  assert(pages.includes(SITE_URL + '/cities/' + city + '/'));
}
assert(!pages.includes(SITE_URL + '/links/'));
assert.match(read('links/index.html'), /content="noindex/);
const unique = new Set();
let entries = 0;
for (const block of images.matchAll(/<url>([\s\S]*?)<\/url>/g)) {
  const [url] = locs(block[1]);
  assert(url.startsWith(SITE_URL + '/'));
  const html = read(new URL(url).pathname + 'index.html');
  assert(!retiredTeam.test(html), 'Retired team shot on ' + url);
  const visiblePhotos = [...html.matchAll(/<img\b[^>]*\ssrc="\/_astro\/([\w-]+)\./g)].map(m => m[1]);
  assert.equal(new Set(visiblePhotos).size, visiblePhotos.length, 'Repeated image on ' + url);
  assert(html.includes('rel="canonical" href="' + url + '"'), url);
  assert(!/content="noindex/.test(html), url);
  assert.equal((html.match(/<h1\b/g)||[]).length,1,url);
  assert(!/cooffeka4k|5mohvk|coffeehowtheshewk12|cWibPjy9|catalog-suit-/.test(html), url);
  const preview = html.match(/property="og:image" content="([^"]+)"/)?.[1];
  assert.equal(new URL(preview).origin, SITE_URL);
  const {width,height} = await sharp(path.join('dist',new URL(preview).pathname)).metadata();
  const primary = [...html.matchAll(/<script type="application\/ld\+json"[^>]*>(.*?)<\/script>/gs)]
    .flatMap(m => JSON.parse(m[1])['@graph'] ?? []).find(n => n['@id'] === url + '#primaryimage');
  assert.equal(primary?.contentUrl, preview, url);
  assert.deepEqual([primary.width,primary.height],[width,height],url);
  for (const [key,value] of Object.entries({width,height})) {
    assert(html.includes('property="og:image:' + key + '" content="' + value + '"'),url);
  }
  if (/^[/]cities[/][a-z]+[/]$/.test(new URL(url).pathname)) {
    const photo = path.basename(new URL(preview).pathname).split('.')[0];
    assert.equal((html.match(/<img [^>]+>/g) ?? []).filter(tag => tag.includes(photo)).length, 1, url);
    assert(block[1].includes('/' + photo + '.'), url);
  }
  const variants = new Set();
  for (const match of block[1].matchAll(/<image:loc>([^<]+)<\/image:loc>/g)) {
    const src = new URL(match[1]);
    assert.equal(src.origin, SITE_URL);
    assert(html.includes(src.pathname),src.href);
    assert(fs.statSync(path.join('dist',src.pathname)).size>0);
    const stem = path.basename(src.pathname).split('.')[0];
    assert(!variants.has(stem),src.href);
    variants.add(stem);
    unique.add(src.href);
    entries++;
  }
  assert(variants.size > 0 && variants.size <= 1000);
}
const gallery = read('portfolio/index.html');
const grid = gallery.split('data-cat-grid')[1].split('</ul>')[0];
const photos = new Set([...grid.matchAll(/\/_astro\/([\w.-]+\.(?:webp|jpe?g))/gi)].map(m => m[1]));
assert(photos.size > 0, 'Missing gallery image URLs');
for (const name of photos) {
  const digest = createHash('sha256').update(fs.readFileSync(path.join('dist/_astro', name))).digest('hex').slice(0, 16);
  assert(name.includes('.seal-' + digest + '.'), 'Unversioned or stale photo: ' + name);
}
const count = (gallery.match(/<li [^>]*data-cat="/g)||[]).length;
assert(count>0 && gallery.includes('>'+count+'</b> صورة في المعرض'));
assert(gallery.match(/data-f="all"[^>]*>[^<]*<span[^>]*>(\d+)/)?.[1]===String(count));
const uniforms = read('uniforms/index.html');
const womensCards = [...uniforms.matchAll(/<article [^>]*data-c="nisai"[^>]*>([\s\S]*?)<\/article>/g)].map(m => m[1]);
const womensKeys = womensCards.map(card => card.match(/src="\/_astro\/([\w-]+)\./)?.[1]);
assert(womensKeys.length >= 14 && !womensKeys.includes(undefined), 'Missing women’s uniform photos');
assert.equal((uniforms.match(/<article [^>]*data-c="nisai"[^>]*data-first\b/g)||[]).length, womensCards.length,
  'Show every women’s uniform on first visit');
assert.equal(new Set(womensKeys).size, womensCards.length);
assert.equal(uniforms.match(/data-f="nisai"[^>]*>[^<]*<span[^>]*>(\d+)/)?.[1], String(womensCards.length));
const additions = fs.readdirSync('src/assets/photos').filter(name => /^hospitality-.*\.webp$/.test(name));
assert(additions.length >= 11);
const seals = JSON.parse(fs.readFileSync('scripts/seal-positions.json','utf8'));
for (const file of additions) {
  const stem = path.parse(file).name;
  const card = grid.split('</li>').filter(li => li.includes('/' + stem + '.'));
  assert.equal(card.length, 1, stem);
  assert(card[0].includes('loading="lazy"') && /alt="[^"]+"/.test(card[0]), stem);
  assert(card[0].includes('.webp') && images.includes('/' + stem + '.'), stem);
  assert(seals[stem], 'Missing seal position for ' + stem);
  const full = [...gallery.matchAll(/"contentUrl":"[^"]*\/_astro\/([^"]+)"/g)]
    .map(m => m[1]).find(name => name.startsWith(stem + '.'));
  assert(full?.includes('.seal-') && full.endsWith('.webp'), 'Unsealed structured data: ' + stem);
  const {xmp, exif} = await sharp(path.join('dist/_astro', full)).metadata();
  assert(xmp && !exif, 'Unexpected metadata: ' + stem);
  if (womensKeys.includes(stem)) assert(card[0].includes('data-cat="qahwajiyat"'), stem);
}
for (const key of ['ivory-dallah','ivory-waist-belt','white-incense-trim','lace-coffee-pour',
  'pearl-incense-pair','white-coffee-service','ivory-team-hall','lace-sleeve-detail','lace-dallah-full']) {
  const stem = 'hospitality-' + key;
  assert(womensKeys.includes(stem), key);
  assert(images.split('<loc>' + SITE_URL + '/uniforms/</loc>')[1]?.split('</url>')[0].includes('/' + stem + '.'), key);
}
const home = read('index.html');
const menu = home.match(/<dialog [^>]*id="site-menu"[^>]*>([\s\S]*?)<\/dialog>/)?.[1];
const footer = home.match(/<footer\b[^>]*>([\s\S]*?)<\/footer>/)?.[1];
assert(menu && footer);
for (const route of ['/faq/', '/privacy/']) {
  assert(!menu.includes('href="' + route + '"'), route);
  assert.equal(footer.split('href="' + route + '"').length - 1, 1, route);
}
const selectors = [...home.matchAll(/<select [^>]*name="occasion"[^>]*>([\s\S]*?)<\/select>/g)];
assert(selectors.length > 0);
for (const [,options] of selectors) {
  const values = [...options.matchAll(/<option[^>]*>([^<]+)<\/option>/g)].map(m => m[1]);
  assert.equal(new Set(values).size, values.length);
  assert(values.includes('اليوم الوطني السعودي') && values.includes('يوم التأسيس'));
  assert.equal(values.at(-1), 'مناسبة أخرى');
}
assert(!read('index.html').includes('data-from='));
for (const link of ['www.instagram.com/','www.tiktok.com/@','www.snapchat.com/add/','x.com/']) {
  assert(read('links/index.html').includes('https://'+link+'migaafevent'));
}
for (const url of unique) {
  const metadata = await sharp(path.join('dist',new URL(url).pathname)).metadata();
  assert(metadata.xmp && !metadata.exif, 'Image metadata: ' + url);
}
console.log({pages:pages.length,entries,distinctURLs:unique.size,count});
