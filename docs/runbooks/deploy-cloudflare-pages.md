# Runbook: النشر على Cloudflare Pages — migaaf.com
**آخر تحديث:** 2026-12-14 · **الحالة:** الموقع حي على https://migaaf.com · ⚠ النشر التلقائي ينتظر صلاحية (انظر «المشاكل المعروفة»)

## الصورة الكاملة
```
git push → main (GitHub moain2028/abu-hassan-v2)
   └─ .github/workflows/deploy-pages.yml
        ├─ pnpm --dir site install --frozen-lockfile
        ├─ pnpm --dir site build          (astro build + sitemap-images + IPTC/XMP)
        └─ wrangler pages deploy site/dist --project-name=migaaf --branch=main
                └─ Cloudflare Pages «migaaf» ─→ migaaf.com · www.migaaf.com
```
- **مشروع Cloudflare Pages:** `migaaf` (فرع الإنتاج `main`) — نفس طريقة طيف (`tayfaldiafa`): ملفات ثابتة + `_headers`، بلا Worker.
- **الدومين:** `migaaf.com` (اشتُري من Cloudflare Registrar 2026-12-14) + `www.migaaf.com` — سجلا CNAME (Proxied) إلى `migaaf.pages.dev`.
- **رابط الموقع في الكود:** `site/site.config.mjs` فقط (`SITE_URL`) — يقرأ منه astro.config وsite.ts وسكربتات ما بعد البناء وrobots/llms.
- **إعدادات الدومين (Cloudflare → SSL/TLS):** Full (strict) · Always Use HTTPS · Min TLS 1.2 · Automatic HTTPS Rewrites · HSTS من `_headers`.
- **`*.pages.dev`:** عليها `X-Robots-Tag: noindex` من `_headers` حتى لا تنافس الدومين الرسمي في جوجل.
- **صندوق المطوّر:** `incoming.migaaf.pages.dev` (فرع معاينة) — `docs/runbooks/developer-inbox.md`.
- **المشروع القديم `abu-hassan-v2`:** فُصل عنه الدومين؛ يُحذف بعد نجاح أول نشر تلقائي إلى `migaaf`.

## أسرار GitHub (Settings → Secrets → Actions)
| الاسم | القيمة | ملاحظة |
|---|---|---|
| `CLOUDFLARE_API_TOKEN` | توكن `migaaf-pages-deploy` (2026-12-14) | **Cloudflare Pages: Edit** فقط، محصور بحساب Moain.learn@gmail.com's Account — مُتحقَّق: يصل لمشروع migaaf |
| `CLOUDFLARE_ACCOUNT_ID` | `b410d19ebfba6e1b7b556d6ea2e1b23e` | حساب الدومين migaaf.com (مُتحقَّق من zone) |
> لا تُكتب أي قيمة توكن في المستودع أو المحادثة. التدوير: Cloudflare → My Profile → API Tokens → Roll، ثم تحديث السر في GitHub.

## صلاحيات توكن Cloudflare المطلوبة (أقل صلاحيات تكفي)
| النطاق | الصلاحية | لماذا |
|---|---|---|
| Account | **Cloudflare Pages: Edit** | النشر — ✅ مفعّلة منذ 2026-12-14 (أول نشر ناجح run 49304039837) |
| Account | Account Settings: Read | wrangler whoami |
| Zone migaaf.com | Zone: Read · DNS: Edit · Zone Settings: Edit · SSL and Certificates: Edit · Cache Purge | الدومين وHTTPS |
| Account / Zone | Email Routing Addresses: Edit · Email Routing Rules: Edit | بريد info@ (انظر `email-info-migaaf.md`) |

## النشر اليدوي (طوارئ فقط — يُمسح مع أول نشر تلقائي)
```sh
cd site && npm run build
CLOUDFLARE_API_TOKEN=… CLOUDFLARE_ACCOUNT_ID=… npx wrangler pages deploy dist --project-name migaaf --branch main
```

## التحقق من النجاح
```sh
curl -sI https://migaaf.com/ | grep -iE 'HTTP/|strict-transport|x-robots'   # 200، HSTS، بلا noindex
curl -s -o /dev/null -w '%{http_code} %{redirect_url}\n' http://migaaf.com/  # 301 → https
curl -s https://migaaf.com/robots.txt | tail -2                              # sitemaps على migaaf.com
curl -sI https://migaaf.pages.dev/ | grep -i x-robots                       # noindex
```
Actions: https://github.com/moain2028/abu-hassan-v2/actions/workflows/deploy-pages.yml

## المشاكل المعروفة
| التاريخ | المشكلة | الحل |
|---|---|---|
| 2026-12-14 | آخر نشر تلقائي فشل `Authentication error [10000]` على `/pages/projects/migaaf` | التوكن المحفوظ لا يحمل **Cloudflare Pages: Edit** — يضيفها المالك في نفس التوكن (القيمة لا تتغير) ثم يُعاد تشغيل الـ workflow |
| 2026-12-14 | GitHub يرفض تعديل `.github/workflows/*` بتوكن التطبيق الافتراضي | يُستخدم توكن شخصي بنطاق `workflow` (مرة واحدة) أو يعدّل المالك الملف من الواجهة |

## بعد الإطلاق
- Google Search Console: نطاق `migaaf.com` ← إرسال `https://migaaf.com/sitemap-index.xml` ← طلب فهرسة `/` أولاً (اسم الموقع العربي — التقرير 03 §2).
- Google Business Profile: الاسم القانوني النظيف، نطاق الخدمة داخل منطقة مكة فقط (التقرير 03 §1 بند 1–2)، الرقم 0555449674.

## التراجع (Rollback)
Cloudflare → Workers & Pages → `migaaf` → Deployments → النشر السابق → Rollback (فوري).


## سجل
- 2026-12-14: إنشاء توكن `migaaf-pages-deploy` (Pages: Edit، حساب ميقاف فقط)، تحديث السرّين، أول نشر تلقائي ناجح؛ migaaf.com و www يعرضان آخر نسخة.
- رسالة `npx canceled … wrangler` في السجل **غير مؤثرة**: wrangler-action يفحص وجود wrangler ثم يثبّته بنفسه، والرفع ينجح بعدها.


## سجل
- 2026-12-14: إنشاء توكن `migaaf-pages-deploy` (Pages: Edit، حساب ميقاف فقط)، تحديث السرّين، أول نشر تلقائي ناجح؛ migaaf.com و www يعرضان آخر نسخة.
- رسالة `npx canceled … wrangler` في السجل **غير مؤثرة**: wrangler-action يفحص وجود wrangler ثم يثبّته بنفسه، والرفع ينجح بعدها.

## 2026-12-14 — تنظيف بطلب المالك («من هذا المستودع إلى الدومين الرسمي فقط، غيره لا»)
- حُذف مشروع Cloudflare Pages القديم `abu-hassan-v2` (كان يعرض نسخة قديمة على abu-hassan-v2.pages.dev).
- عُطّل سير العمل `Sync developer patch` (كان يسحب باتشات من incoming.migaaf.pages.dev كل 5 دقائق). الملف باقٍ ومعطّل من إعدادات Actions.
- المسار الوحيد للنشر الآن: push إلى `main` في moain2028/abu-hassan-v2 → `deploy-pages.yml` → مشروع `migaaf` → migaaf.com / www.migaaf.com.
- درس: `*.mp4` كان في .gitignore فلم يُرفع فيديو الدلة ورجع 404 على الدومين → استثناء `!site/public/video/*.mp4`.
