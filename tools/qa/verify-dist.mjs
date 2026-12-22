// فحص ما بعد البناء: يتأكد أن site/dist سليم قبل النشر. يخرج برمز 1 عند أي خطأ.
// التشغيل: npm run verify (بعد npm run build)
import { readFileSync, existsSync, readdirSync, statSync } from 'node:fs';
import { join, relative } from 'node:path';
import { createHash } from 'node:crypto';

import { fileURLToPath } from 'node:url';
const DIST = fileURLToPath(new URL('../../site/dist/', import.meta.url));
const PHONE = '966555449674';                 // رقم الحجز المعتمد — كل الأزرار (ADR-0016)
// رقم الشركة (ميقاف): مسموح نصاً في كتلة بيانات الشركة وعقدة Organization فقط (ADR-0016، يلغي جزئياً ADR-0008).
// ممنوع في أي زر/رابط اتصال أو واتساب — نقارن بصمته (sha256 لآخر 9 أرقام) داخل روابط tel: و wa.me فقط.
const COMPANY_SHA = 'caa7e3b9c5fdabdf7dd05de7ea8d414b1d590f5e2b1d4f6fa6f84a6ad6a4f993';
const hasForbidden = (text) => [...text.matchAll(/(?:tel:|wa\.me\/|api\.whatsapp\.com\/send\?phone=)\+?(?:966|0)?(5\d{8})/g)]
  .some((m) => createHash('sha256').update(m[1]).digest('hex') === COMPANY_SHA);
// روابط مخطط لها في docs/requirements/04-plan-sitemap-ux.md §3 ولم تُبنَ بعد (تحذير لا خطأ).
// احذف المسار من هنا عند بناء صفحته.
const PLANNED = []; // كل صفحات الخريطة مبنية (2026-12-03)

const errors = [];
const titles = [];
const descs = [];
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
  if (hasForbidden(html)) errors.push(`${rel}: رقم الشركة مستخدم في زر اتصال/واتساب (ADR-0016: الأزرار لرقم الحجز فقط)`);
  const t = (html.match(/<title>([^<]*)<\/title>/) || [])[1] || '';
  const d = (html.match(/<meta name="description" content="([^"]*)"/) || [])[1] || '';
  if (t.length > 65) errors.push(`${rel}: العنوان أطول من 65 حرفاً (${t.length})`);
  if (!rel.startsWith('404') && (d.length < 70 || d.length > 170)) errors.push(`${rel}: الوصف ${d.length} حرفاً (المطلوب 70–170)`);
  if (!rel.startsWith('404')) { titles.push([rel, t]); descs.push([rel, d]); }
  if (!rel.startsWith('404') && !/hreflang="ar-SA"/.test(html)) errors.push(`${rel}: hreflang ar-SA مفقود`);
  if (!/<meta property="og:image" content="https:\/\//.test(html)) errors.push(`${rel}: og:image مفقود`);
  for (const im of html.replace(/<script[\s\S]*?<\/script>/g, "").matchAll(/<img\b[^>]*>/g)) {
    if (!/\salt(="|[\s>])/.test(im[0])) errors.push(`${rel}: صورة بلا alt`);
    if (!/\swidth="/.test(im[0]) || !/\sheight="/.test(im[0])) errors.push(`${rel}: صورة بلا أبعاد ${im[0].slice(0, 80)}`);
  }
  for (const m of html.matchAll(/(?:src|srcset|href)="(\/(?:_astro|brand|partners|og|fonts)\/[^" ,]+)/g)) {
    if (!existsSync(join(DIST, decodeURI(m[1])))) errors.push(`${rel}: ملف مفقود ${m[1]}`);
  }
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
for (const f of ['robots.txt', 'llms.txt', 'sitemap-index.xml', 'favicon.ico']) {
  if (!existsSync(join(DIST, f))) errors.push(`${f} مفقود`);
}
for (const [arr, name] of [[titles, 'العنوان'], [descs, 'الوصف']]) {
  const seen = new Map();
  for (const [r, v] of arr) { if (seen.has(v)) errors.push(`${name} مكرر: ${r} و ${seen.get(v)}`); else seen.set(v, r); }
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
