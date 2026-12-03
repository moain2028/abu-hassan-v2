# Runbook: النشر على Cloudflare Pages
**متى:** الإطلاق الأول (M6) ثم كل دمج إلى main · **المدة المتوقعة:** 20 دقيقة أول مرة، 2 دقيقة بعدها · **الصلاحيات:** حساب Cloudflare (المالك) + وصول GitHub للمستودع
> **NOT TESTED**: لم يُنشأ حساب/مشروع Cloudflare بعد (STATUS). الخطوات مبنية على وثائق Cloudflare Pages وإعدادات هذا المستودع.
## الخطوات — الطريقة A: ربط GitHub (موصى بها)
1. Cloudflare ← Workers & Pages ← Create ← Pages ← Connect to Git ← `moain2028/abu-hassan`.
2. الإعدادات:
   - Production branch: `main`
   - Framework preset: Astro (أو None)
   - Build command: `npm run build`
   - Build output directory: `site/dist`
   - Root directory: `/` (الجذر — npm workspaces)
   - متغير بيئة: `NODE_VERSION=24` (أو يكفي `.node-version` في الجذر)
3. Save and Deploy ← رابط `*.pages.dev`. افحصه (القسم أدناه).
4. الدومين: Custom domains ← `keifshuyukh.com` و`www.keifshuyukh.com` (بعد حجزه عبر Cloudflare Registrar باسم العميل). ثم قاعدة 301 من www إلى الجذر (Bulk Redirects أو `_redirects`).
5. `keifalshuyukh.com` (إن حُجز): Redirect Rule 301 إلى `https://keifshuyukh.com/$1`.
## الطريقة B: من الطرفية (wrangler)
```sh
npm test
npx wrangler pages deploy site/dist --project-name keifshuyukh --branch main
```
يتطلب `CLOUDFLARE_API_TOKEN` و`CLOUDFLARE_ACCOUNT_ID` في متغيرات البيئة — لا تكتبهما في المستودع.
## بعد الإطلاق
- Google Search Console: أضف النطاق، أرسل `https://keifshuyukh.com/sitemap-index.xml`.
- Google Business Profile باسم «كيف الشيوخ للضيافة والمناسبات» برقم 0555449674 (NAP مطابق حرفياً لـ site.ts).
## التحقق من النجاح
- `curl -sI https://keifshuyukh.com | grep -iE 'HTTP/|x-content-type|referrer'` ← 200 والرؤوس من `site/public/_headers`.
- واتساب والاتصال يعملان من جوال حقيقي؛ Lighthouse على الرابط المنشور (runbooks/lighthouse.md).
## التراجع (Rollback)
- Pages ← Deployments ← اختر النشر السابق ← Rollback to this deployment (فوري).
