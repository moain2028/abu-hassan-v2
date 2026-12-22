// يفحص الملفات المتتبعة في git عن أسرار وبيانات حساسة. شغّله قبل كل push: npm run secrets:scan
import { execSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
// ADR-0016 permits the company number only in the two canonical data fields.
const FORBIDDEN_SHA = 'caa7e3b9c5fdabdf7dd05de7ea8d414b1d590f5e2b1d4f6fa6f84a6ad6a4f993';
const hasForbidden = (text) => [...text.matchAll(/(?:\+?966|0)?\s?(5\d{8})/g)]
  .some((m) => createHash('sha256').update(m[1]).digest('hex') === FORBIDDEN_SHA);


const PATTERNS = [
  [/ghp_[A-Za-z0-9]{20,}/, 'GitHub token'],
  [/github_pat_[A-Za-z0-9_]{20,}/, 'GitHub fine-grained token'],
  [/gh[oursu]_[A-Za-z0-9]{30,}/, 'GitHub token'],
  [/api_hash\s*[:=]\s*['"]?[0-9a-f]{32}/i, 'Telegram api_hash'],
  [/sk_(live|test)_[A-Za-z0-9]{16,}/, 'Stripe key'],
  [/AKIA[0-9A-Z]{16}/, 'AWS key'],
  [/-----BEGIN [A-Z ]*PRIVATE KEY-----/, 'private key'],
  [/xox[abpr]-[A-Za-z0-9-]{10,}/, 'Slack token'],
  [/\bSA\d{2}(?: ?\d{4}){5}\b/, 'IBAN سعودي'],
];
const files = execSync('git ls-files -co --exclude-standard', { encoding: 'utf8' })
  .split('\n').filter((f) => f && /\.(md|mjs|js|ts|astro|json|txt|css|html|svg|yml|yaml|toml|env|sh|py)$/i.test(f))
  .filter((f) => !/node_modules\//.test(f));
let hits = 0;
for (const f of files) {
  let text;
  try { text = readFileSync(f, 'utf8'); } catch { continue; }
  for (const [re, name] of PATTERNS) {
    if (re.test(text) && f !== 'scripts/scan-secrets.mjs') { console.error(`✘ ${f}: ${name}`); hits++; }
  }
  // Keep scanning every other occurrence, including tel: and WhatsApp links.
  const checked = f === 'site/src/lib/site.ts'
    ? text.replace(/^  companyPhone(?:Intl)?: '(?:0|966)5\d{8}',$/gm, '')
    : text;
  if (hasForbidden(checked)) { console.error(`✘ ${f}: الرقم الثاني للعميل (لا يُنشر)`); hits++; }
}
if (hits) process.exit(1);
console.log(`✔ لا أسرار في ${files.length} ملفاً`);
