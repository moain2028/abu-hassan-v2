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
assert.equal((uniforms.match(/data-c="nisai"/g)||[]).length,5);
assert(!read('index.html').includes('data-from='));
for (const link of ['www.instagram.com/','www.tiktok.com/@','www.snapchat.com/add/','x.com/']) {
  assert(read('links/index.html').includes('https://'+link+'migaafevent'));
}
for (const url of unique) {
  const metadata = await sharp(path.join('dist',new URL(url).pathname)).metadata();
  assert(metadata.xmp && !metadata.exif, 'Image metadata: ' + url);
}
console.log({pages:pages.length,entries,distinctURLs:unique.size,count});
