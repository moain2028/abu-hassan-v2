// فحص ما بعد البناء: يتأكد أن site/dist سليم قبل النشر. يخرج برمز 1 عند أي خطأ.
// التشغيل: npm run verify (بعد npm run build)
import { readFileSync, existsSync, readdirSync, statSync } from 'node:fs';
import { join, relative } from 'node:path';
import { createHash } from 'node:crypto';

const DIST = new URL('../site/dist/', import.meta.url).pathname;
const PHONE = '966555449674';                 // رقم الحجز المعتمد (ADR-0008)
// الرقم الثاني للعميل لا يُكتب في المستودع؛ نقارن بصمته (sha256 لآخر 9 أرقام بلا 0/966).
const FORBIDDEN_SHA = 'caa7e3b9c5fdabdf7dd05de7ea8d414b1d590f5e2b1d4f6fa6f84a6ad6a4f993';
const hasForbidden = (text) => [...text.matchAll(/(?:\+?966|0)?\s?(5\d{8})/g)]
  .some((m) => createHash('sha256').update(m[1]).digest('hex') === FORBIDDEN_SHA);
// روابط مخطط لها في docs/requirements/04-plan-sitemap-ux.md §3 ولم تُبنَ بعد (تحذير لا خطأ).
// احذف المسار من هنا عند بناء صفحته.
const PLANNED = [/^\/services(\/[a-z-]+)?\/?$/, /^\/cities\/[a-z]+\/?$/, /^\/portfolio\/?$/];

const errors = [];
const warnings = new Set();
if (!existsSync(join(DIST, 'index.html'))) {
  console.error('✘ site/dist/index.html غير موجود — شغّل npm run build أولاً');
  process.exit(1);
}

const walk = (d) => readdirSync(d).flatMap((f) => {
  const p = join(d, f);
  return statSync(p).isDirectory() ? walk(p) : [p];
});
const files = walk(DIST);
const pages = files.filter((f) => f.endsWith('.html'));
const routeExists = (path) => {
  const clean = path.replace(/[?#].*$/, '').replace(/\/$/, '');
  if (clean === '') return true;
  return [clean, `${clean}.html`, `${clean}/index.html`].some((c) => existsSync(join(DIST, c)));
};

for (const file of pages) {
  const rel = relative(DIST, file);
  const html = readFileSync(file, 'utf8');
  if (!/<html[^>]*lang="ar"[^>]*dir="rtl"/.test(html)) errors.push(`${rel}: لا يحمل lang="ar" dir="rtl"`);
  if (!/<title>[^<]{5,}<\/title>/.test(html)) errors.push(`${rel}: <title> مفقود أو قصير`);
  if (!rel.startsWith('404') && !/<link rel="canonical"/.test(html)) errors.push(`${rel}: canonical مفقود`);
  const h1 = (html.match(/<h1[\s>]/g) || []).length;
  if (h1 !== 1) errors.push(`${rel}: عدد H1 = ${h1} (المطلوب 1)`);
  if (hasForbidden(html)) errors.push(`${rel}: يحتوي الرقم الثاني الممنوع نشره`);
  for (const m of html.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/g)) {
    try { JSON.parse(m[1]); } catch { errors.push(`${rel}: JSON-LD غير صالح`); }
  }
  for (const m of html.matchAll(/href="(\/[^"]*)"/g)) {
    const href = m[1];
    if (href.startsWith('//') || routeExists(href)) continue;
    if (PLANNED.some((r) => r.test(href))) warnings.add(href);
    else errors.push(`${rel}: رابط داخلي مكسور ${href}`);
  }
}

const home = readFileSync(join(DIST, 'index.html'), 'utf8');
if (!home.includes(`wa.me/${PHONE}`)) errors.push('index.html: رابط واتساب على رقم الحجز مفقود');
if (!home.includes(`tel:+${PHONE}`)) errors.push('index.html: رابط الاتصال على رقم الحجز مفقود');
for (const f of ['robots.txt', 'sitemap-index.xml', 'favicon.svg']) {
  if (!existsSync(join(DIST, f))) errors.push(`${f} مفقود`);
}
const big = files.filter((f) => statSync(f).size > 25 * 1024 * 1024);
for (const f of big) errors.push(`${relative(DIST, f)} أكبر من 25MB (حد Cloudflare Pages للملف)`);

console.log(`صفحات: ${pages.length} · ملفات: ${files.length}`);
if (warnings.size) console.log(`⚠ روابط لصفحات مخططة لم تُبنَ بعد (${warnings.size}): ${[...warnings].sort().join(' ')}`);
if (errors.length) {
  for (const e of errors) console.error(`✘ ${e}`);
  process.exit(1);
}
console.log('✔ dist سليم');
