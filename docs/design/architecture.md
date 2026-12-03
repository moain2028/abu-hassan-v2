---
updated: 2026-12-03
---
# المعمارية — موقع كيف الشيوخ
1. **الأهداف والقيود** — حجز عبر واتساب/اتصال بأقل احتكاك · سيو محلي لخمس مدن · Lighthouse جوال ≥ 95/100/100/100 · عربي فقط RTL · استضافة شبه مجانية · بلا خادم ولا قاعدة بيانات.
2. **السياق (C4 L1)**
```mermaid
flowchart LR
  v([زائر / عميل]) -- بحث جوجل / إعلان / QR --> s[موقع كيف الشيوخ<br/>keifshuyukh.com]
  s -- wa.me/966555449674 رسالة جاهزة --> w[واتساب أبو محسن]
  s -- tel:+966555449674 --> p[اتصال]
  g[Google Search / Business Profile] -. sitemap · Schema .-> s
```
3. **الحاويات (C4 L2)** — موقع ثابت واحد (HTML/CSS/صور) مبني بـ Astro من `site/`، يُخدم من Cloudflare Pages CDN. لا JavaScript إلا سطور صغيرة مضمّنة (القائمة، النموذج، الظهور).
```mermaid
flowchart LR
  repo[(GitHub: moain2028/abu-hassan)] -- push main --> cf[Cloudflare Pages build<br/>npm run build]
  cf --> cdn[CDN: site/dist]
  cdn --> browser([متصفح الجوال])
```
4. **المكوّنات (C4 L3)** — داخل `site/src/`:
| المسار | الدور |
|---|---|
| `data/site.ts` | **مصدر وحيد** للاسم، الرقم (0555449674)، العنوان، السجل، الضريبي، المدن؛ دوال `wa()` و`waBase()` لرسائل واتساب |
| `data/types.ts` | نماذج المحتوى (Service، City، Package، Faq، Seo) |
| `data/services.ts` · `cities.ts` · `home.ts` · `legal.ts` · `partners.ts` | كل نصوص الموقع (القوالب تقرأ منها فقط) |
| `data/photos.ts` | فهرس صور العميل (مولَّد بـ scripts/media/build_photos.py): مفتاح `t###` ← الصورة، alt، التصنيف، نقطة التركيز |
| `lib/seo.ts` | دوال JSON-LD: baseGraph، crumbsLd، faqLd، serviceLd، webPageLd |
| `layouts/Base.astro` | `<head>` كامل + Header/Footer/MobileBar؛ OG = صورة هيرو الصفحة 1200×630؛ JSON-LD `@graph`؛ preload هيرو تلقائي عبر prop `hero` |
| `pages/` | 27 صفحة: index، services/[slug]، cities/[slug]، hafl-kamil، portfolio، partners، about، faq، contact، links، privacy، terms، 404 |
| `components/` | Header، Footer، MobileBar، PageHero، SecHead، Photo/Img، FaqList، CtaBand، Partners، QuoteForm، Crumbs، LegalPage، Icon |
| `scripts/` | reveal.ts، lightbox.ts (`<dialog>`) |
| `styles/global.css` | Tailwind 4 `@theme` (الرموز) + المكونات (`.btn`, `.plaque`, `.tile`…) |
| `assets/photos/` | 81 صورة عميل معالجة (تُحوَّل AVIF/WebP وقت البناء) |
| `public/` | الخطوط، الشعار (`brand/`)، favicon، OG، robots، `_headers` |
5. **السيناريوهات** — زائر من جوجل «قهوجيين جدة»: يصل للرئيسية (لاحقاً `/services/qahwajiin`) ← يرى الخدمة والصور ← يضغط واتساب في الشريط السفلي ← تُفتح محادثة برسالة فيها الخدمة والتاريخ والمدينة وعدد الضيوف. أو يملأ النموذج (4 خانات) ← JavaScript يركّب الرسالة ويفتح `wa.me`.
6. **النشر** — Cloudflare Pages من فرع `main` (runbooks/deploy-cloudflare-pages.md). المعاينة داخل بيئة التطوير: `serve` على المنفذ 4321 تحت pm2 باسم `keifshuyukh` يخدم `~/repos/abu-hassan/site/dist` (منذ 2026-12-03). إعادة التشغيل: `npm i -g serve@14 && cd site && pm2 start $(which serve) --name keifshuyukh -- dist -l 4321 -c serve.json && pm2 save` (انسخ `serve.json` إلى dist بعد كل بناء).
7. **المفاهيم المشتركة**
   - الروابط: لاتينية قصيرة، `build.format: directory` (`/services/qahwajiin/`)، `trailingSlash: 'ignore'`.
   - السيو: canonical لكل صفحة، sitemap تلقائي (يستثني 404)، robots يسمح بالكل، Schema لكل صفحة، OG 1200×630.
   - الأداء: CSS مضمّن، صور AVIF/WebP بـ srcset، خطوط مقلّصة preload، صفر JS إطار.
   - الوصول: رابط «تخطَّ إلى المحتوى»، `:focus-visible` نحاسي، H1 واحد، `prefers-reduced-motion`.
   - الفحص الآلي: `scripts/verify-dist.mjs` بعد كل بناء.
8. **المخاطر والدين التقني**
| الخطر | الاحتمال | الأثر | الخطة |
|---|---|---|---|
| روابط الرئيسية لـ 16 صفحة غير مبنية (/services/*، /cities/*، /portfolio) تعطي 404 | مؤكد الآن | متوسط (صفحة 404 مصممة بزر واتساب) | M2/M3؛ verify يحذّر منها |
| الصور مولّدة لا تمثل العمل الحقيقي | مؤكد الآن | عالٍ على الثقة | M4 عند وصول صور تليجرام |
| تضارب سيو مع كيف الضيافة (نفس الكلمات والمدن) | عالٍ | عالٍ | نصوص جديدة كلياً، تمييز بالطاقم السعودي والحفل الكامل |
| الشعار غير نهائي | متوسط | متوسط | الأصول معزولة في brand/ و public/brand — الاستبدال ملفات فقط |
| Node ≥ 22.23.4 مطلوب | منخفض | منخفض | `.node-version` + engines |
| SVG الشعار المتتبَّع ~63KB | منخفض | منخفض | lazy في التذييل؛ يمكن تبسيطه بـ svgo |
9. **المصطلحات** — NAP = الاسم والعنوان والرقم (يجب تطابقها حرفياً في كل المنصات) · قهوجي/صبّاب/مباشر = أدوار طاقم الضيافة · كوشة = منصة العروسين · تراس (Truss) = هياكل معدنية للشاشات والإضاءة · حفل كامل = باقة مجمّعة.
