# تحليل المستودعات المرجعية الخمسة — ما نأخذه لـ«كيف الشيوخ»

> التاريخ: 2026-12-03 · الكاتب: مهندس برمجيات · نوع الوثيقة: تحليل فقط (لم يُعدَّل أي كود).
>
> **ما قُرئ فعلاً:** الكود في `~/repos/refs/` (نسخ محلية، قراءة فقط) — القوالب، المكوّنات، نماذج البيانات، ملفات CSS، صفحات المدن والخدمات، معالجة الصور، Schema/JSON-LD، sitemap/robots/_headers، الخطوط، السكربتات، ووثائق STATUS/LESSONS/ADR/DECISIONS. التحليلات السابقة في `tayfaldiafa-v2/docs/research/repos/` (r1–r4 و05) استُخدمت دليلاً للبحث فقط، وكل ادعاء هنا تحقّقتُ منه في الكود نفسه. حيث خالف الكودُ التحليلَ السابق ذكرتُ ذلك صراحة.
>
> **الإصدارات المقروءة:** tayfaldiafa-v2 `4ae88e9` · keif-aldiafa-web `98b2652` · qahwajeen `7cac667` · Diafat-al-Kaif `ed02ecf` · Diafat-al-Kaif2 `dea9510`.
>
> **اصطلاح المراجع:** `مستودع/مسار:سطر` نسبةً إلى `~/repos/refs/`. ومراجع abu-hassan نسبةً إلى جذر المستودع.
>
> **الأسرار:** في `keif-aldiafa-web/src/app/layout.tsx` رموز تحقق Search Console ومعرّفات تتبع؛ لم تُنسخ هنا ولا يجوز نسخها.

---

## 0. الخلاصة في سطور

- **tayfaldiafa-v2 هو الأقرب لنا تقنياً** (Astro 6 + Tailwind 4، `site/`، نفس إعداد `astro.config.mjs` تقريباً). منه نأخذ: نظام الفخامة (rim معدني بقناع، أزرار معدن مصقول، زجاج مدخّن، مخمل نبيذي، بطاقات `.fcard`/`.pcard`)، OG لكل صفحة من صورة الهيرو، `@graph` بمعرّفات `@id`، بُناة JSON-LD في `lib/routes.ts`، ورسالة واتساب لكل صفحة.
- **keif-aldiafa-web هو الإنتاج الحقيقي (keifaldiafa.com)**: منه نأخذ المنهج لا النص — حرّاس SEO والتشابه، سجل إثبات الأرقام `data/proof.json`، قرارات Schema المصحَّحة (لا `CateringService`، لا `streetAddress`، sameAs للملفات فقط)، lastmod صادق. **ولا ننسخ نصوصه ولا مصفوفة خدمة×مدينة.**
- **qahwajeen**: أفضل lightbox بـ`<dialog>` أصلي بلا مكتبة، تقطيع الخطوط بـ`unicode-range`، كتالوج الصور `assets/catalog.json`، وقاعدة line-height العربية.
- **Diafat-al-Kaif2** (أحدث من Diafat-al-Kaif ونسخة منه): «جهّز طلبك» بـ`<dialog>`، `PageSchema` بـ`primaryImageOfPage`، `launch.sh` وحارس الفهرسة، `css_guard.py`، توليد OG بالعربية بـPillow.
- **تصحيح للتحليل السابق:** مصفوفة `05-reuse-matrix.md` تقول إن طيف نقل «عارض `<dialog>` بلا إطار عمل»، لكن الكود الحالي في `tayfaldiafa-v2/site/src/scripts/lightbox.ts:1-10` يستخدم **PhotoSwipe v5** (حزمة `photoswipe 5.4.4` في `site/package.json`) يُحمَّل كسولاً. نمط `<dialog>` الأصلي الفعلي موجود في qahwajeen وDiafat-al-Kaif2.

---

## 1. tayfaldiafa-v2 — «طيف الضيافة» (الأهم)

### 1.1 التقنية والبنية
- Astro `^6` + `@tailwindcss/vite ^4` + `@astrojs/sitemap` + `sharp` + `photoswipe 5.4.4` (`site/package.json`).
- `site/astro.config.mjs`: `build: { inlineStylesheets: 'always', format: 'directory' }`، `compressHTML: true`، `image: { responsiveStyles: false }` — **مطابق تقريباً لإعدادنا** في `site/astro.config.mjs`.
- المجلدات: `src/layouts/{Base,Inner}.astro`، `src/components/` (+`inner/`)، `src/data/*.ts` (كل النصوص)، `src/lib/{site,routes,images,maps}.ts`، `src/scripts/{reveal,lightbox,alpha-video}.ts`، `src/styles/{global,inner}.css`، `src/assets/photos/*.jpg` (30 صورة مصدر)، `public/{fonts,brand,video,llms.txt,_headers,robots.txt,og.jpg}`.
- الأدوات: `tools/brand/` (بناء الشعار، ترميز فيديو الدلة)، `tools/map/` (خرائط Natural Earth)، `tools/research/` (لقطات وقياس مواقع)، `tools/hooks/` (منع الأسرار)، `tools/agents/` (تشغيل وكلاء متوازين).
- التوثيق: `STATUS.md`، `LESSONS.md`، `docs/adr/0001-0002`، `docs/research/` — نفس عُدّة التوثيق التي نستخدمها.

### 1.2 أقوى الأنماط (مع المرجع)
1. **حافة معدنية بقناع (rim)** — صنف واحد يضيف إطاراً بتدرّج نحاسي بعرض 1.5px لأي عنصر بأي `border-radius`، والعرض لكل جهة عبر `--rim-w`: `site/src/styles/global.css:154-161`.
2. **رموز المعدن المصقول** `--metal-rim` و`--metal-btn` و`--brush` (خطوط فرشاة بـ`repeating-linear-gradient`): `global.css:46-49`.
3. **زر معدني** `.btn-rg` (طبقات `inset` + حلقة داكنة + ظل سفلي + لمعة `glint` تمر كل 5 ثوانٍ) و**زر مخمل نبيذي** `.btn-wine`: `global.css:98-127`.
4. **نظام بطاقات موحّد**: `.fcard` (صورة طويلة + إطار داخلي رفيع + شريط عنوان نبيذي بخطين ذهبيين) و`.pcard` (إطار خارجي r20 + صورة r14 + عنوان Amiri): `global.css:180-210`.
5. **OG لكل صفحة من صورة الهيرو** عبر `getImage` بعرض 1200 وصيغة JPEG: `site/src/layouts/Inner.astro:1-14`.
6. **Schema `@graph` واحد** (LocalBusiness + WebSite بـ`@id`) تُضاف إليه عُقد الصفحة: `site/src/layouts/Base.astro:17-38`، وبُناة `crumbsLd`/`faqLd`/`serviceLd`: `site/src/lib/routes.ts:27-45`.
7. **صفحة المدينة ضد الـdoorway**: فقرات محلية فريدة + أحياء + أماكن + مسافة حقيقية (haversine) + الخدمات روابط لا نسخ: `site/src/pages/sharqiya/[city].astro:1-3,22-38,72-80`، و`km()` في `lib/routes.ts:47-54`.
8. **واتساب برسالة تخص الصفحة** `waMsg(topic, city)`: `lib/routes.ts:56-58`، والافتراضية `WA_DEFAULT` + `waLink`: `site/src/lib/site.ts:9-15`.

### 1.3 نقاط الضعف
- **صور مولّدة مؤقتة** (تعليق صريح في `src/lib/images.ts:1`)، ومفاتيح مكررة تشير لنفس الملف (`'equip-tent': eventTent`، `'equip-chairs': equipLights` في `images.ts:35-36`) — تكرار صورة واحدة بعناوين مختلفة.
- `Service.image` و`City` تستخدم `string` لمفتاح الصورة (`data/types.ts:29`) بدل `ImgKey`، فيضطر القالب لـ`as ImgKey` (`[city].astro:80`) — الخطأ لا يُكتشف عند البناء.
- `sameAs: []` فارغ و`address` بلا مدينة (`Base.astro:31-33`).
- كثافة التأثيرات: حبيبات فيلم ثابتة فوق الصفحة كلها (`body::after` بـ`mix-blend-mode: overlay`، `global.css:68-72`) + `backdrop-filter` في الهيدر والهيرو وPageHero — مكلفة على الجوالات الضعيفة. لا يوجد في المستودع قياس Lighthouse منشور يثبت العكس (M5 «⬜» في `STATUS.md:21`).
- `hreflang="ar-SA"` و`x-default` يشيران لنفس الرابط (`Base.astro:48-49`) — صحيح شكلاً لكنه بلا فائدة لموقع بلغة واحدة.
- المرحلة: صفحات المدن الـ15 فقط مبنية؛ الخدمات والتجهيزات والمناسبات في `lib/routes.ts:11-22` بلا صفحات بعد (آخر كوميت `4ae88e9`).

### 1.4 ما نأخذه لكيف الشيوخ ولماذا
- **طبقة الفخامة كلها** (§6.1 أدناه) — لغتنا البصرية (فحمي/نحاسي/عنابي، ADR-0006) هي نفس عائلة ألوان طيف (روز-جولد/نبيذي)، فالأنماط تنتقل بتغيير قيم الرموز فقط.
- **`Inner.astro` + OG من صورة الهيرو** — عندنا اليوم صورة OG واحدة لكل الموقع (`site/public/og/og-home.jpg`، افتراضي في `site/src/layouts/Base.astro:13`). كل مشاركة واتساب لصفحة خدمة ستعرض صورة الرئيسية.
- **`@graph` + بُناة JSON-LD مركزية** — عندنا اليوم مصفوفة سكربتات منفصلة مبنية داخل `pages/index.astro:80-135`؛ ستتكرر في 9 خدمات + 5 مدن إن لم تُركَّز.
- **`PageHero` بزجاج مدخّن + مسار تصفح + جواب مباشر + حقائق + زرّي واتساب/اتصال**: `components/inner/PageHero.astro`، و`CtaBand` و`Faq` (`<details name="faq">`): `components/inner/Faq.astro:12`.
- **`waMsg` لكل صفحة**، و`km()` للمسافة من جدة في صفحات المدن (مكة/الطائف بالذات).

### 1.5 ما نتجنبه ولماذا
- **PhotoSwipe**: ممتاز لكن ≈54KB JS؛ معرضنا (/portfolio) يكفيه `<dialog>` أصلي (نمط qahwajeen) — انظر §6.6.
- **فيديو الدلة بقناة ألفا عبر WebGL** (`scripts/alpha-video.ts`) — تقنية جيدة لكنها خاصة بهوية طيف؛ لا أصل مكافئ عندنا.
- **حبيبات الفيلم الثابتة على كامل الصفحة** — نستخدمها على الهيرو فقط إن احتجناها.
- **خريطة الساحل الشرقي** (`components/inner/CoastMap.astro`) — خاصة بالشرقية؛ الفكرة (SVG ساكن من Natural Earth) صالحة لاحقاً لخريطة الغربية.

---

## 2. qahwajeen — «القهوة الملكية» (Vite + Hono)

### 2.1 التقنية والبنية
- Hono JSX يُصيَّر على الخادم (Vite + Wrangler)، أهداف Cloudflare/Vercel/Node؛ لا React في العميل. `src/index.tsx` (التوجيه والتحويلات)، `src/layout.tsx` (head)، `src/pages.tsx`، `src/onepage.tsx` (983 سطراً للأقسام)، `src/data.ts` (745 سطراً)، `src/ld.ts` (JSON-LD)، `src/imgmap.ts`/`imgmeta.ts` (مولَّدان)، `public/static/{style.css,app.js}`.
- الجودة: `qa/scripts/` (e2e، seo، أزرار ≥44px)، `qa/tools/build_images.py`، `qa/evidence/`.

### 2.2 أقوى الأنماط
1. **Lightbox بـ`<dialog>` أصلي بلا مكتبة**: البنية `src/onepage.tsx:867-886` (عدّاد `aria-live`، زر إغلاق، `figure`، شريط سابق/تالي/تعليق)، والسلوك `public/static/app.js:170-205` (`showModal()`، أسهم RTL معكوسة، نقر الخلفية يغلق، سحب ≥50px، قفل التمرير `html.lbx-on`، يتنقل في الصور الظاهرة فقط بعد الفلترة). CSS: `public/static/style.css:34-36`.
2. **تقطيع الخطوط بـ`unicode-range`**: ملفان لكل وزن (`amiri-700-arabic.woff2` 46KB + `-latin` 20KB) فلا يُنزَّل اللاتيني إلا عند الحاجة: `public/static/style.css:1`، وقرار تقليص Amiri من 100KB إلى 46KB: `docs/07-decisions.md:320`.
3. **كتالوج الصور مصدر حقيقة واحد**: `assets/catalog.json:1-17` (المفتاح الأصلي، اسم SEO جديد، alt يصف ما يظهر فعلاً، تعليق قصير، دمج المكرر `dup`، صناديق طمس شعارات الغير) → يولّد `src/imgmap.ts` و`src/imgmeta.ts` عبر `qa/tools/build_images.py:1-22`.
4. **`imageObj()`** بحقول الترخيص (license/acquireLicensePage/creditText/copyrightNotice) والأبعاد الحقيقية: `src/ld.ts:21-42`.
5. **head نظيف**: canonical + hreflang `ar-SA`/`x-default` + `robots max-image-preview:large` + OG من صورة الهيرو لكل صفحة (`hero` prop): `src/layout.tsx:62-99`.
6. **منشئ رسالة واتساب من 3 اختيارات** (مناسبة/طاقم/ضيوف) مع تأنيث تلقائي للأدوار حين يكون الطاقم نسائياً: `public/static/app.js:243-275`.
7. **أداء مقاس**: `content-visibility:auto` لما تحت الطية، وإلغاء `backdrop-filter` حيث لا يظهر فوق صورة: `public/static/style.css:4-7`.
8. **قاعدة line-height العربية** (h1 ≥ 1.44 بعد شكوى «تشابك الخطوط»): `docs/02-design-system.md` §3، وقاعدة «لا تشغّل purgecss» §1.6.

### 2.3 نقاط الضعف
- ملف CSS واحد مضغوط بـcsso ثم قواعد مُلحقة (`docs/02-design-system.md:5-7`) — صعب الصيانة.
- ثلاثة أهداف نشر وحاوية لموقع تسويقي (`package.json`، `Dockerfile`، `vercel.json`، `wrangler.jsonc`) — تعقيد بلا عائد.
- `app.js` بنمط ES5 وIIFE يدوية؛ لا أنواع.
- عانى من doorway: 79 صفحة مدن متشابهة حتى 97% قبل الحذف إلى 32 (`docs/07-decisions.md:316-317`).

### 2.4 ما نأخذه ولماذا
- **Lightbox `<dialog>`** كما هو منطقاً، مُعاداً كتابته كـ`<script>` TypeScript في Astro — لا تبعيات، تركيز محصور وEsc مجاناً من المتصفح.
- **تقطيع الخطوط عربي/لاتيني بـ`unicode-range`** لـAmiri (عندنا 53.8KB ملف واحد في `site/public/fonts/amiri-700.woff2`).
- **منطق `catalog.json`** لتنظيم صور العميل (صور تليجرام في `content/media/telegram-ahlam/` مقيّمة أصلاً): alt حقيقي لكل صورة، اسم SEO، دمج المكرر.
- **منشئ الرسالة بالتأنيث** لخدمتي «قهوجيين» و«ضيافة نسائية».

### 2.5 ما نتجنبه
- Hono/الخادم، ملف CSS المضغوط يدوياً، الختم المائي في الوسط فوق صور العميل قبل موافقته، ألوان الزمردي.

---

## 3. keif-aldiafa-web — keifaldiafa.com (الإنتاج الحقيقي، Next.js 14)

### 3.1 التقنية والبنية
- Next 14 App Router + Tailwind 3.4 + CSS يدوي `src/styles/v7.css` (872 سطراً). البيانات كلها في `src/lib/*.ts`. صفحات: ثابتة + 24 خدمة×مدينة (`src/app/(site)/[serviceCity]`) + 8 مدن (`locations/[city]`) + 6 صفحات نيّة.
- الفهرسة: `src/app/sitemap.ts`، `robots.ts`، `image-sitemap.xml/route.ts`، `sitemap_index.xml/route.ts`، `src/middleware.ts` (www→apex وروابط WordPress القديمة).
- الجودة: `scripts/seo-guard.mjs` (S1–S15)، `scripts/similarity-check.mjs`، `check-assets.mjs`، `lighthouserc.json`، `ci/quality.yml`، `data/proof.json`، `docs/DECISIONS.md` (D1–D184).

### 3.2 ما في الإنتاج ويعمل (أقوى الأنماط)
1. **Schema مصحَّح بقرارات موثّقة** `src/lib/schema.ts`: Organization (`:14-40`)، LocalBusiness كـService Area Business بلا `streetAddress` و`geo` لمركز المدينة و`hasMap` و`hasCredential` (السجل/الضريبة/المركز السعودي للأعمال) و`knowsAbout` (`:42-129`)؛ تعليق صريح أن `CateringService` ليس نوعاً في schema.org (`:45-46`)؛ `priceRange` نسبي بلا أرقام (`:104-109`)؛ `WebPage` بـ`primaryImageOfPage` (`:146-178`)؛ `ImageGallery` بـ`@id` واحد للمؤلف بدل التكرار (`:186-233`)؛ وحذف FAQPage JSON-LD مع إبقاء الأسئلة مرئية (`:261-269`، يستند إلى سجل تغييرات Google كما ورد في التعليق — لم أتحقق منه خارجياً).
2. **sameAs = صفحات ملفات فقط**، وwa.me مستبعد لأنه رابط فعل، مع منهج تحقق لكل حساب: `src/lib/site.ts:42-94`.
3. **رسائل واتساب منظَّمة لكل سياق**: `waLink(message)` في `site.ts:37-40`؛ رسالة صفحة خدمة×مدينة `src/lib/localPage.ts:301` («أرغب بحجز {الخدمة} لمناسبة في {المدينة}: التاريخ/المكان/عدد الضيوف»)، ورسالة صفحة المدينة `:340`، وأخرى تذكر مصدر الزيارة (صفحة التواصل/الروابط) `src/components/pages/ContactChannels.tsx:21`، وزر طافٍ يختفي عند ظهور الهيرو أو قسم التواصل `src/components/v7/WhatsAppFab.tsx:9-39`.
4. **حارس SEO** `scripts/seo-guard.mjs:8-25`: طول العنوان والوصف، H1 واحد، canonical، JSON-LD صالح بلا `streetAddress`/`CateringService`، كلمات محظورة («فروعنا/مقرنا»)، أرقام غير موثّقة، روابط داخلية ≥3، التشابه، الإملاء المقاس (قهوجيين لا قهوجيون).
5. **فاحص التشابه ضد الـdoorway** `scripts/similarity-check.mjs:1-40`: يزيل الهيدر/الفوتر، يحيّد أسماء المدن ومشتقاتها إلى `__CITY__`، ويحسب نسبة difflib لكل زوج؛ العتبة 0.60 تُشدَّد إلى 0.45.
6. **سجل إثبات الأرقام** `data/proof.json`: كل رقم تسويقي بـ`verified_by_owner` ومصدره.
7. **lastmod صادق ثابت** من git بدلاً من تاريخ البناء: `src/app/sitemap.ts:7-44`، وخريطة صور بـ`image:loc` فقط وفق المواصفة الحالية: `src/app/image-sitemap.xml/route.ts:1-11`.
8. **`lighthouserc.json`**: 5 روابط × 3 تشغيلات، عتبات أداء 0.9 / وصول 0.95 / SEO 1.0 / ممارسات 0.9 ووزن ≤1.6MB.
9. **robots يسمح صراحة لبوتات إجابة الذكاء الاصطناعي** (`src/app/robots.ts:12-14`)، و`content-visibility:auto` للأقسام تحت الطية (`v7.css:50-52`)، وتحميل مسبق لصورتي الهيرو حسب `media` (`src/components/home/HeroPicture.tsx:22-26`).

### 3.3 نقاط الضعف (من الكود ووثائقه)
- **مصفوفة خدمة×مدينة** `LOCAL_PAGES` = كل الخدمات × كل المدن (`src/lib/localPages.ts:116-118`)، والتعليق نفسه (`:120-124`) يقر بأن التوسيع الأفقي «doorway مؤكد (تشابه 88.3% مُقاس)». المولّد يسقط إلى قالب `svcText()` بـ`${ar}` حين لا يوجد نص يدوي (`localPage.ts:280-282`)، وصفحة المدينة تولّد H1/العنوان قالبياً (`localPage.ts:328-330`).
- **أداء الجوال**: LCP 4.4–5.6 ث في تقرير `audit/02_PERFORMANCE_REPORT.md:38`.
- **`X-Robots-Tag` المشروط** كان يُخفي الموقع كله خارج Vercel production (تعليق `next.config.js:69-80`) — درس: منع الفهرسة يجب أن يكون صريحاً لا افتراضياً خفياً.
- نسختان متوازيتان للمدن (`src/lib/localPages.ts` و`src/lib/cities.ts`).
- 49 صورة OG مصمَّمة تحمل رقماً قديماً «+500» (حسب `r3-keif.md`؛ لم أفتح الصور).

### 3.4 ما نأخذه ولماذا
- **قرارات Schema المصحَّحة** (SAB، `hasCredential` لأن عندنا سجل تجاري ورقم ضريبي تحت ميقاف — ADR-0009، `knowsAbout`، sameAs للملفات فقط، `primaryImageOfPage`).
- **حارس SEO + فاحص التشابه** كسكربتات Node تعمل على `site/dist` — عندنا `scripts/verify-dist.mjs` (71 سطراً) قابل للتوسيع بها؛ وهي شرط M3 («500+ كلمة فريدة لا تبديل اسم» في `STATUS.md`).
- **`proof.json`** — الإحصاءات معلّقة عند العميل (`STATUS.md` «أرقام الإحصاءات»)، فلا يُعرض رقم قبل تأكيده.
- **lastmod ثابت صادق** عبر خيار `serialize` في `@astrojs/sitemap`.
- **`lighthouserc.json`** بعد تعديل `startServerCommand` لـ`astro preview` وإعداد الجوال.
- **منهج «لا صفحة بلا طلب مقاس»** `docs/seo-2026-11/05-playbook-new-sites.md:7-11`.

### 3.5 ما يجب ألا ننسخه
- **نصوصه كلها** (`src/lib/local/*.ts`، `intent/*.ts`، `homeContent.ts`، `servicesContent.ts`): كيف الضيافة منافس في جدة نفسها؛ نسخ أو إعادة صياغة قريبة = محتوى مكرر بين موقعين في نفس السوق يضر الاثنين (وهو خارج النطاق صراحةً في `STATUS.md`: «نسخ نصوص keifaldiafa.com»).
- **صفحات خدمة×مدينة القالبية** — doorway بالقياس (88%).
- صوره وشعاراته وشعارات شركائه (49 في `public/images/partners/`) — ملك لعميل آخر.
- `X-Robots-Tag` المشروط، وCSP الطويل الخاص بأدوات تتبع لا نستخدمها.

---

## 4. Diafat-al-Kaif و Diafat-al-Kaif2 — «ضيافة الكيف» (Next.js 16، تصدير ساكن)

### 4.1 التقنية والبنية
- Next 16 + React 19 + Tailwind 4، `output: 'export'`. **النسختان كود واحد** بكوميت واحد لكل منهما؛ `diff -rq` يُظهر اختلاف البيانات والصفحات (`site.ts`، `Landing.tsx`، `QuoteBuilder.tsx`، `globals.css`…). **K2 هو المرجع** (جنوب المملكة، أُزيل ادعاء «11 سنة» غير المؤكد — تعليق `Diafat-al-Kaif2/src/lib/site.ts`).
- `src/app/` (areas/[city]، areas/[city]/[service]، services/[service]، guides، llms.txt/route.ts)، `src/components/{home,shared,ui}`، `src/lib/*`، `scripts/*.py` + `launch.sh`.

### 4.2 أقوى الأنماط (K2)
1. **«جهّز طلبك» بـ`<dialog>` أصلي**: 6 خطوات (مناسبة/ضيوف/مطلوب متعدد/زي/مدينة/تاريخ) + حقل حر لكل خطوة، يبني رسالة واتساب مرتّبة `buildMessage()`؛ `showModal()` + `html.modal-open` + إرجاع التركيز للزر عند الإغلاق؛ bottom-sheet بارتفاع `92svh` على الجوال: `src/components/home/QuoteBuilder.tsx:7-14,63-71,82-96,129-135`، و`globals.css:743-747`.
2. **`PageSchema`**: `@graph` من WebPage (`primaryImageOfPage` بصورة حقيقية من الصفحة، `isPartOf #website`، `about #business`) + BreadcrumbList: `src/components/shared/PageSchema.tsx:5-63`.
3. **OG لكل صفحة مولَّد بالعربية** بـPillow+raqm من صور حقيقية + عنوان الصفحة، بلا أرقام أو جوال: `scripts/og.py:1-12`، ومفاتيحه `src/lib/og.ts:4-11`.
4. **حماية المعاينة من الفهرسة**: بلا `NEXT_PUBLIC_SITE_URL` ⇒ `isPreview` ⇒ noindex وrobots `Disallow: /`: `src/lib/site.ts:42,49`، `src/app/robots.ts:14-19`.
5. **`launch.sh`**: يحقن الدومين، يولّد QR لـ`/links/?src=qr` ويتحقق بقراءته، tsc+eslint، بناء، ثم يفحص كل `index.html` (لا noindex، canonical على الدومين، لا بقايا معاينة، sitemap على الدومين): `scripts/launch.sh:1-77`.
6. **`css_guard.py`**: يفشل إن اختفى صنف حركة/مظهر أساسي من CSS الناتج — بعد حادثة حذف 333 سطراً بالخطأ: `scripts/css_guard.py:1-24`.
7. **`/llms.txt` يُبنى من نفس البيانات** فلا يختلف عن الصفحات: `src/app/llms.txt/route.ts:8-25`.
8. **صفحات خدمة×مدينة فقط حيث يوجد طلب ونص فريد** (4 صفحات لا 48): `src/lib/cityServices.ts:1-5`. و`_headers` بـCSP يقصر `form-action` على wa.me: `public/_headers`.

### 4.3 نقاط الضعف
- **`'@type': ['LocalBusiness', 'CateringService']`** (`src/components/shared/JsonLd.tsx:24`) — نوع غير موجود في schema.org بحسب قرار كيف D178.
- **الأداء**: Lighthouse جوال 72–77 وLCP 4.5–5.2ث، `Render Delay = 91%`، DOM≈1,795: `docs/PERFORMANCE.md:9-30` (وحسب r4). السبب hydration لـReact على صفحة ثقيلة.
- النطاق الافتراضي `https://preview.local` يتسرّب إلى canonical/OG إن نُسي متغير البيئة (`site.ts:42`) — آمن لأنه يمنع الفهرسة، لكنه هش.
- تكديس تأثيرات (نجمة 3D، دخان، شرر، وسام) — ثقل بصري ووزن.
- ساعات «24/7» في Schema (`JsonLd.tsx:45-46`) مأخوذة من ملف واتساب للأعمال؛ نمط خطر إن لم تطابق Google Business Profile.

### 4.4 ما نأخذه ولماذا
- **«جهّز طلبك» بـ`<dialog>`** كمكوّن Astro + `<script>` (بلا React): يحوّل «عرض سعر» في شريط الجوال السفلي (`docs/design/design-system.md:57`) إلى رسالة واتساب كاملة.
- **`PageSchema`/`primaryImageOfPage`** — يندمج مع نمط OG من صورة الهيرو.
- **نمط `launch.sh`** كخطوة M6: حقن الدومين + فحص `dist` لكل صفحة + QR لصفحة `/links` (M5).
- **`css_guard`** كفحص داخل `verify-dist.mjs` لأصناف الفخامة الأساسية (`.rim`، `.btn-metal`…).
- **`og.py`** (فكرة) إن أردنا OG مصمَّمة بنص عربي بدل صورة الهيرو المجردة — بعد وصول صور العميل.

### 4.5 ما نتجنبه
- React/Next وhydration، الأيقونات المضمّنة الثقيلة، `CateringService`، تكديس المؤثرات، الألوان البنفسجية، العلامة المائية في الوسط.

---

## 5. حالة abu-hassan الآن (للمقارنة)

- `site/src/layouts/Base.astro`: OG افتراضي واحد `/og/og-home.jpg` (`:13`)، Schema مصفوفة سكربتات منفصلة (`:56`)، لا `Inner.astro`، لا hreflang.
- `site/src/pages/index.astro:80-135`: `'@type': ['LocalBusiness', 'FoodEstablishment']` + FAQPage + WebSite، كل عقدة بـ`@context` خاص.
- `site/src/components/Img.astro`: غلاف `<Picture>` جيد (AVIF/WebP، `priority`).
- `site/src/data/types.ts` (غير ملتزم بعد في git): `Service`/`City` بـ`seo`، `keyword`، `local[]`، `related` — قريب جداً من نموذج طيف، لكن `image: string` بلا نوع.
- `site/public/_headers`: بلا HSTS وبلا كاش لـ`/brand` و`/og`. `robots.txt` بسيط. لا `llms.txt`. لا lightbox (`grep` لا يجد `dialog` إلا قائمة الجوال في `Header.astro:37`).
- الخطوط: `plex-400/600` + `amiri-700` (53.8KB ملف واحد) + `marcellus` — بلا تقطيع عربي/لاتيني.

---

## 6. قسم خاص: tayfaldiafa-v2 بالتفصيل

### 6.1 الفخامة البصرية — كيف تُبنى

الفكرة: **لا صور زخرفية ولا SVG للإطارات** — كل الفخامة طبقات CSS: تدرّجات متعددة + ظلال `inset` + أقنعة. ثلاث «مواد» أساسية:

**أ) المعدن المصقول (روز-جولد)** — رموز في `:root` (`global.css:46-49`):
```css
--metal-rim: linear-gradient(160deg, #f6dccb 0%, #c99577 22%, #8f5e4b 48%, #d9ad93 70%, #7c4f40 100%);
--metal-btn: linear-gradient(180deg, #f3d6c2 0%, #e1ba9d 34%, #c99a7e 62%, #b68669 100%);
--brush: repeating-linear-gradient(90deg, rgba(255,255,255,.05) 0 1px, transparent 1px 3px, rgba(0,0,0,.04) 3px 4px);
```
السر في `--metal-rim`: خمس محطات تتناوب فاتح/داكن بزاوية 160° فتحاكي انعكاس الضوء على حافة معدنية، و`--brush` خطوط شعرية بعرض 1px تعطي ملمس «الفرشاة».

**ب) الحافة `.rim`** (`global.css:154-161`) — أهم صنف قابل للنقل:
```css
.rim { position: relative; }
.rim::before {
  content: ""; position: absolute; inset: 0; z-index: 3; border-radius: inherit; pointer-events: none;
  padding: var(--rim-w, 1.5px); background: var(--metal-rim);
  -webkit-mask: linear-gradient(#000 0 0) content-box, linear-gradient(#000 0 0); -webkit-mask-composite: xor;
  mask: linear-gradient(#000 0 0) content-box exclude, linear-gradient(#000 0 0);
}
```
تقنية «القناع المزدوج»: طبقة بتدرّج معدني، يُقصّ منها `content-box` فيبقى إطار بعرض `padding` فقط، ويرث `border-radius` — يعمل مع أي شكل (حبة، بطاقة، شريط بحواف سفلية فقط). العرض لكل جهة: `--rim-w: 0 1.5px 1.5px` في الهيدر الملتصق بأعلى الصفحة (`components/Header.astro:79`). يستخدمه: الهيدر، شريط التنقل، بطاقة الهيرو، حبة المدن، `PageHero`، `CtaBand`.

**ج) الزر المعدني `.btn-rg`** (`global.css:109-116`) — 7 طبقات ظل:
```css
.btn-rg { color: #2a1216; background: var(--brush), var(--metal-btn);
  text-shadow: 0 1px 0 rgba(255,240,230,.55);           /* حفر النص */
  box-shadow: inset 0 1px 0 rgba(255,255,255,.85),       /* لمعة الحافة العليا */
    inset 0 -2px 3px rgba(110,60,42,.45),                 /* ظل داخلي سفلي = تقعّر */
    inset 0 0 0 1px rgba(255,236,224,.25),
    0 0 0 1px #7c4f40, 0 2px 0 #5a3428,                   /* حلقة داكنة + سُمك المعدن */
    0 10px 24px -6px rgba(0,0,0,.7), 0 0 22px rgba(233,195,174,.18); }  /* ظل الإسقاط + توهج */
.btn-rg::after { /* لمعة تمر */ background: linear-gradient(110deg, transparent 35%, rgba(255,255,255,.55) 50%, transparent 65%);
  transform: translateX(130%); animation: glint 5s var(--ease) infinite 1.2s; }
```
القاعدة: `0 2px 0 <داكن>` يعطي «سُمكاً» فيزيائياً للزر، و`inset 0 1px 0 white` لمعة الحافة. اللمعة تتحرك بـ`transform` فقط (compositor).

**د) المخمل النبيذي** — زر `.btn-wine` (`global.css:117-121`): `radial-gradient(120% 90% at 50% 0%, rgba(255,255,255,.1), transparent 55%), linear-gradient(180deg, #4a1424, #2a0912 60%, #1d050c)` مع حلقتين خارجيتين (`0 0 0 1.5px #b98571, 0 0 0 2.5px rgba(40,14,20,.9)`). وحبة المدن `.pill` (`components/Hero.astro` الأسطر ≈164-172) تضيف **وبر المخمل**: `::after` بضوضاء SVG `feTurbulence baseFrequency='1.4 .35'` (تردد غير متساوٍ = ألياف أفقية) بـ`mix-blend-mode: soft-light` و`inset 0 -4px 10px rgba(0,0,0,.5)` للعمق. والعنصر النشط في القائمة «معدن مضغوط»: `inset 0 2px 4px rgba(0,0,0,.55)` + حلقة نحاسية (`Header.astro:110-116`).

**هـ) الزجاج المدخّن** — بطاقة الهيرو `.glass` (`Hero.astro` ≈118-125) و`.ph-card` (`styles/inner.css:10-13`):
```css
.ph-card { border-radius: 22px; --rim-w: 1.5px;
  background: var(--brush), radial-gradient(120% 90% at 85% -20%, rgba(233,195,174,.12), transparent 55%),
              linear-gradient(180deg, rgba(40,32,36,.78), rgba(20,16,19,.86));
  backdrop-filter: blur(14px) saturate(140%);
  box-shadow: inset 0 1px 0 rgba(255,236,224,.12), 0 24px 50px -24px rgba(0,0,0,.95); }
```
وفي الهيرو طبقات إضافية: `.spec` (انعكاس قطري ثابت)، `.sweep` (ضوء يمر مرة واحدة بعد الظهور)، `.band` (شريط زخرفي معيّني من `repeating-linear-gradient(±45deg)` بقناع تلاشٍ أفقي).

**و) الظلال** — نمط ثابت في كل البطاقات: ظل كبير **بانتشار سالب** `0 18px 32px -18px rgba(0,0,0,.95)` (الظل يقع تحت البطاقة فقط لا حولها) + حلقة رفيعة `0 0 0 1px rgba(201,149,119,.32)` بدل `border` (لا تغيّر الأبعاد) + `inset 0 1px 0` للحافة العليا. عند المرور تزداد الحلقة إلى `.5–.6` ويضاف توهج نحاسي خافت `0 0 26px rgba(233,195,174,.1)` (`global.css:183-210`).

**ز) الحواف (border-radius)**: أزرار وحبوب `999px`؛ `.pcard` خارجي 20 وداخلي 14 (فرق = الحشوة 7px تقريباً، فتبدو الحواف متوازية)؛ `.fcard` 8 وإطاره الداخلي 4 على بعد 6px؛ `.ph-card` 22 (26 على الكمبيوتر)؛ الهيدر `0 0 22px 22px`.

**ح) التدرّجات النصية والفواصل**: `.rg-text` نص بتدرّج معدني (`global.css:83`)، فاصل تحت عناوين الأقسام `--grad-rule` بعرض 84px وتوهج (`:91`)، أرقام الإحصاءات بتدرّج عمودي `#fff3ea → #ecc9b5 → #b98571` بخط Marcellus (`Hero.astro` قسم `.proof`).

**ط) البطاقات** (`global.css:180-210`):
- `.fcard`: إطار داخلي `.frame { inset: 6px; border: 1px solid rgba(225,186,157,.7) }` + شريط عنوان `.banner` نبيذي `linear-gradient(180deg,#6a1529,#4f0f1f)` بخطين ذهبيين أعلاه وأسفله (`::before/::after` بتدرّج `transparent → #e1ba9d → transparent`) + `.cap` تعليق سفلي على تدرّج داكن.
- `.pcard`: إطار خارجي `linear-gradient(180deg,#2b2226,#1c1618)` بحشوة 7px، صورة `aspect-ratio: 4/3` و`.pt` عنوان Amiri و`.ps` سطر ثانوي.
- ضغط لمسي: `:active { transform: scale(.975) }` ومرور `translateY(-4/-5px)` داخل `@media (hover: hover)` فقط.

**التكيّف لكيف الشيوخ:** نستبدل القيم بلوحتنا (`--color-copper-200…700`، `--color-burg-700…900`، `--color-char-*` في `site/src/styles/global.css` من abu-hassan). مثلاً `--metal-rim: linear-gradient(160deg, #F1D6BF 0%, #D4A27F 22%, #7A5038 48%, #E6BC9B 70%, #6a4430 100%)`. الأسماء المقترحة عندنا: `.rim`، `.btn-metal`، `.btn-velvet`، `.glass-card`، `.fcard`، `.pcard` — كـ`@layer components` حتى تعيش مع Tailwind.

### 6.2 تنظيم الصور
- **المصدر** في `site/src/assets/photos/*.jpg` (يمر عبر `astro:assets` → AVIF/WebP بأحجام متعددة)، والثابت غير المعالج في `public/` (الشعار، الفيديو، الخطوط).
- **سجل مركزي** `site/src/lib/images.ts`: استيراد كل صورة مرة واحدة وتصديرها في `IMG` بمفتاح وصفي و`export type ImgKey = keyof typeof IMG` (`:22-46`). البيانات تشير إلى المفتاح لا المسار، فتغيير الصورة في مكان واحد.
- **الاستخدام**: `<Picture formats={['avif','webp']} widths={[480,800,1200]} sizes="100vw" loading="eager" fetchpriority="high">` للهيرو (`components/inner/PageHero.astro:17`)، و`<Image widths={[280,480]} sizes="(min-width:900px) 270px, 44vw" loading="lazy">` للبطاقات (`pages/sharqiya/[city].astro:80`) — `sizes` حقيقية لكل شبكة (الدرس الذي وفّر 26% من البايتات في Diafat-al-Kaif2 `docs/PERFORMANCE.md:30`).
- **OG لكل صفحة** (`layouts/Inner.astro:10-14`):
```astro
interface Props { title: string; desc: string; ld?: Record<string, unknown>[]; og?: ImageMetadata; noindex?: boolean }
const ogSrc = og ? (await getImage({ src: og, width: 1200, format: 'jpg', quality: 78 })).src : undefined;
<Base title={title} desc={desc} ld={ld.filter(Boolean)} image={ogSrc} noindex={noindex}>
```
وفي `Base.astro:13-14`: `image = '/og.jpg'` افتراضياً و`new URL(image, SITE.url).href` لجعله مطلقاً. صفحة المدينة تمرّر نفس صورة الهيرو `og={heroImg}` (`[city].astro:40`) — **صورة واحدة تخدم الهيرو والمعاينة، فلا تفترق أبداً**. JPEG لأن واتساب وبعض المنصات لا تعرض AVIF في المعاينة.
- **ملاحظة تحسين لنا:** طيف لا يمرّر `height` ولا `fit`، فتخرج الصورة بنسبة الأصل لا 1200×630، ولا يكتب `og:image:width/height`. Astro عندنا (7.4.14) يدعم `fit` في خدمة sharp (`node_modules/astro/dist/assets/services/sharp.js:63,121`)، فالأفضل: `getImage({ src, width: 1200, height: 630, fit: 'cover', format: 'jpg', quality: 78 })` مع وسوم الأبعاد التي يكتبها `Base.astro` عندنا أصلاً (`:47-48`).

### 6.3 نموذج البيانات (`site/src/data/types.ts`)
- `Seo = { title, desc, h1 }` مشترك (`:3`).
- `City` (`:5-18`): `slug`، `tier: 1|2` (عمق الصفحة)، `lede` (جواب مباشر سطران)، **`local: string[]` «لا تُنسخ لمدينة أخرى»**، `districts`، `venues`، `occasions` (slugs)، `faqs`، `nearby` (slugs) — العلاقات بالمفاتيح، وتُحل في القالب بـ`find` + `filter` (`[city].astro:25-26`).
- `Service` (`:21-30`): `group`، `short`، `lede`، `intro[]`، `includes[]`، `roles?`، `arrangements[]` (ترتيبات حسب حجم المناسبة)، `faqs`، **`keywords[]` (صيغ البحث الشائعة)**، `image`.
- `EquipGroup` بـ`pairsWith` و`Occasion` بـ`needs: {staff, rukn, equip}` و`season` و`featured`.
- مبدأ الملف (سطر 1): «كل نصوص الموقع تُكتب في ملفات البيانات، والقوالب تقرأ منها فقط».
- **مقارنة بنا:** `site/src/data/types.ts` عندنا أغنى (`keyword` واحد لكل صفحة، `pricing`، `related`، `logistics`) — نأخذ من طيف: `tier`، `nearby`، `venues`، `lede` كجواب مباشر، وجعل `image: ImgKey` بدل `string` (تحسين على طيف نفسه).

### 6.4 Schema `@graph` في `layouts/Base.astro`
```ts
const ld = { '@context': 'https://schema.org', '@graph': [
  { '@type': 'LocalBusiness', '@id': `${SITE.url}/#business`, name, alternateName, url, telephone,
    image, logo, foundingDate, areaServed: CITIES.map((c) => ({ '@type': 'City', name: c.name })),
    address: { '@type': 'PostalAddress', addressRegion: 'المنطقة الشرقية', addressCountry: 'SA' }, knowsLanguage: ['ar'], sameAs: [] },
  { '@type': 'WebSite', '@id': `${SITE.url}/#site`, url, name, inLanguage: 'ar-SA', publisher: { '@id': `${SITE.url}/#business` } },
  ...extra ] };
```
(`Base.astro:17-38`)، وكل صفحة تمرّر `ld=[crumbsLd(crumbs), serviceLd({...}), faqLd(c.faqs)].filter(Boolean)` (`[city].astro:29-33`)، و`serviceLd` يربط `provider: { '@id': '/#business' }` (`lib/routes.ts:37-45`). فائدته: سكربت واحد، `@context` مرة واحدة، والكيان معرَّف مرة ويُشار إليه بـ`@id` — يتجنب مشكلة كيف (`creator` مكرر 81 مرة و72KB في `/services` حسب `r3-keif.md`).
**تحسيناتنا عليه:** إضافة `WebPage` بـ`primaryImageOfPage` (نمط Diafat-al-Kaif2 وكيف)، و`addressLocality: 'جدة'` + `hasCredential` + `knowsAbout` (نمط كيف)، وإبقاء `sameAs` فارغاً حتى تتأكد الحسابات.

### 6.5 hreflang و llms.txt
- hreflang: `<link rel="alternate" hreflang="ar-SA">` + `x-default` لنفس canonical (`Base.astro:48-49`، ونفسه في qahwajeen `src/layout.tsx:79-80`). لموقعنا العربي فقط (ADR-0004) هو اختياري؛ لا ضرر من إضافته ولا عائد كبير — يكفي `lang="ar" dir="rtl"` و`og:locale ar_SA` (موجودان عندنا).
- `public/llms.txt`: ملف Markdown يدوي (عنوان، ملخص `>`، النطاق، الحجز، «الأسعار لا تُنشر»، قائمة صفحات بروابط مطلقة). **الأفضل** نمط Diafat-al-Kaif2: صفحة Astro `src/pages/llms.txt.ts` تُبنى من `data/*.ts` فلا تتقادم (`Diafat-al-Kaif2/src/app/llms.txt/route.ts:8-12`).

### 6.6 الـlightbox
- **ما في طيف فعلاً:** PhotoSwipe v5 (`scripts/lightbox.ts`) بعقد بلا استيراد: أي عنصر `[data-lb="group"]` فيه `<img>` يفتح معرض مجموعته، و`data-cap`/`data-sub` للتعليق (`:6-8`). مزايا تستحق النقل حتى مع `<dialog>`:
  - تحميل JS عند **أول نية** فقط (`pointerenter`/`touchstart` → `load()`) لا في الحزمة الأولى (`:45-46, 119-126`).
  - **اختيار أكبر مرشح من `srcset`** لعرض الصورة بدقة كاملة دون URL منفصل (`full()` في `:15-29`).
  - جعل المحفّز قابلاً للوصول تلقائياً: `tabIndex=0` و`role="button"` و`aria-label="تكبير: …"` (`:120-122`)، وEnter/Space يفتحان (`:115-118`).
  - شارة تكبير CSS بأيقونة SVG مضمّنة في `[data-lb]::before` (`global.css:166-173`).
  - احترام `prefers-reduced-motion` (`:54,59`).
- **التوصية لنا:** `<dialog>` أصلي (بنية qahwajeen `src/onepage.tsx:867-886` وسلوك `public/static/app.js:170-205`) + عقد `data-lb` وانتقاء `srcset` ووصولية طيف. النتيجة ≈2–3KB JS بلا تبعية.

### 6.7 الظهور (reveal)
`scripts/reveal.ts:1-13`: `IntersectionObserver` واحد بـ`rootMargin: '0px 0px -6% 0px'` و`threshold: .06`، يضيف `.in` ثم `unobserve`. CSS (`global.css:129-132`): `.rv { opacity:0; transform: translateY(16px) }`، و**`html:not(.js) .rv { opacity:1 }`** مع `document.documentElement.classList.add('js')` في `<head>` (`Base.astro:69`) — المحتوى يظهر حتى لو فشل JS. تأخير متدرّج للبطاقات: `style={`transition-delay:${i * 60}ms`}` (`[city].astro:79`). وفي نفس الملف: أزرار «عرض المزيد» بـ`data-toggle` (`reveal.ts:15-25`). **عندنا** `.reveal` في `docs/design/design-system.md:60` — نتأكد أن حارس `html:not(.js)` موجود.

### 6.8 التحكم بالأداء
- `inlineStylesheets: 'always'` (`astro.config.mjs:8`) — لا طلب CSS يحجب الرسم.
- تحميل مسبق لخطّين فقط (Naskh وAmiri) + `preload` اختياري لصور الهيرو بـ`fetchpriority="high"` (`Base.astro:58-60`).
- الهيرو: `loading="eager" fetchpriority="high"`، والبطاقات `lazy` بأحجام حقيقية.
- الفيديو بعد حدث `load` وفي `requestIdleCallback`، ويتوقف خارج الشاشة وفي التبويب الخلفي، ويحترم Save-Data وreduced-motion (`scripts/alpha-video.ts:1-12, 60-65`).
- `@media (prefers-reduced-motion: reduce)` يلغي كل الحركات (`global.css:149-152`)، والتأثيرات بـ`transform/opacity` فقط.
- مخاطر يجب أن نتجنبها: `backdrop-filter` على عناصر كثيرة + حبيبات ثابتة على كامل الشاشة — qahwajeen ألغى الضبابية حيث لا تظهر فوق صورة (`public/static/style.css:7`)، ونفعل مثله.
- `_headers` (`public/_headers`): أمان + HSTS + كاش `immutable` لـ`/_astro/*` و`/fonts/*` و30 يوماً لـ`/video`، `/brand`.

---

## 7. قسم خاص: keif-aldiafa-web — ما ينفع وما يضر

### 7.1 في الإنتاج ويعمل
- **Schema** (§3.2-1): Organization + LocalBusiness (SAB) + WebSite في الـlayout، وBreadcrumbList + Service + WebPage + ImageGallery لكل صفحة نية (`src/components/local/IntentRoute.tsx:7,38`). أهم قراراته الموثّقة في التعليقات: لا `CateringService` (`schema.ts:45-46`)، العنوان بمستوى المدينة (`:47`)، `geo` لمركز المدينة (`:48`)، `hasCredential` للسجل والضريبة (`:113-117`)، `priceRange` نسبي (`:104-109`)، وأن `areaServed` بمدينة في `generateServiceSchema` «أقوى للسيو المحلي» (`:239-256`).
- **صفحات المدن** `/locations/<slug عربي>` بنص يدوي في `src/lib/cities.ts` + `getCityPage()` (`localPage.ts:305-342`) الذي يجمع أول فقرة من كل خدمة يدوية للمدينة ويضيف أسئلة المدينة — أي صفحة المدينة «تلخص وتربط» لا تكرر. وترتيب الأحياء بما يكتبه الباحث فعلاً (`localPages.ts:24-27`).
- **رسائل واتساب** بقالب ثابت الحقول (التاريخ/المكان/عدد الضيوف) لكل نوع صفحة (`localPage.ts:301,340`)، ورسالة تحمل مصدر الزيارة (`ContactChannels.tsx:21`)، وزر طافٍ ذكي (`WhatsAppFab.tsx`). كل رابط يحمل `data-ev` لتتبع التحويل (`HomePage.tsx:225,247`).
- **`lighthouserc.json`** (§3.2-8) و`ci/quality.yml` (tsc → lint → build → guard:seo → guard:similarity، حسب r3).
- **حرّاس** `seo-guard.mjs` و`similarity-check.mjs` و`proof.json`.
- **الخطوط**: Amiri 700 + Noto Naskh متغيّر + Marcellus محلية (`src/app/layout.tsx:17-44`) — نفس ثلاثي طيف؛ نحن اخترنا Plex بدل Naskh (ADR-0003).

### 7.2 ما يجب ألا ننسخه
1. **نصوصه** — كل `src/lib/local/<city>.ts` و`intent/*.ts` وأوصاف الخدمات والأزياء. كيف الضيافة وكيف الشيوخ في **نفس المدينة ونفس الخدمة**؛ أي تشابه في النص يجعل Google يختار نسخة واحدة ويُسقط الأخرى، ويُضعف الاثنين أمام المنافسين. حتى البنية الحرفية للعناوين (`h1: [سطر ذهبي, سطر أبيض]`) نأخذها شكلاً لا صياغة.
2. **مصفوفة خدمة×مدينة** — `LOCAL_PAGES = SERVICES × CITIES` (`localPages.ts:116-118`) مع قالب احتياطي `svcText()`؛ قياسهم أنفسهم 88.3% تشابه (`:120-124`)، وqahwajeen حذف 47 صفحة لنفس السبب (`docs/07-decisions.md:316-317`)، وDiafat-al-Kaif2 قصرها على 4 صفحات بطلب مقاس (`src/lib/cityServices.ts:1-5`). خطتنا تؤجلها للمرحلة 2 بعد الإطلاق (`STATUS.md` M7) — وتبقى مشروطة بطلب مقاس + نص يدوي + فاحص تشابه ≤ 45%.
3. **أصوله**: الصور (314 في `public/images/catalog/`) والشعارات والشركاء وصور OG.
4. **العناوين القالبية لصفحة المدينة** (`localPage.ts:329-330`: «ضيافة {المدينة} — قهوجيين ومناسبات»).
5. **`X-Robots-Tag` المشروط ببيئة Vercel** (`next.config.js:69-80`).

---

## 8. مصفوفة القرار

| النمط | المصدر (ملف) | القرار | أين يطبَّق في abu-hassan |
|---|---|---|---|
| حافة معدنية بقناع `.rim` + `--rim-w` | tayfaldiafa-v2 `site/src/styles/global.css:154-161` | نأخذ (بألواننا) | `site/src/styles/global.css` `@layer components` |
| رموز `--metal-rim`/`--metal-btn`/`--brush` | tayfaldiafa-v2 `global.css:46-49` | نعدّل (قيم نحاسية من `--color-copper-*`) | `global.css` `@theme`/`:root` |
| زر معدني `.btn-rg` + لمعة `glint` | tayfaldiafa-v2 `global.css:109-116,124-127` | نعدّل → `.btn-metal` | أزرار CTA الرئيسية، شريط الجوال السفلي |
| زر مخمل `.btn-wine` / حبة مخمل بوبر SVG | tayfaldiafa-v2 `global.css:117-121`؛ `components/Hero.astro` (`.pill`) | نعدّل → `.btn-velvet` بالعنابي | زر الاتصال الثانوي، شريط المدن |
| زجاج مدخّن `.ph-card` | tayfaldiafa-v2 `site/src/styles/inner.css:10-13` | نأخذ (الضبابية فوق الصور فقط) | `PageHero` للصفحات الداخلية |
| بطاقات `.fcard`/`.pcard` | tayfaldiafa-v2 `global.css:180-210` | نعدّل | بطاقات الخدمات والأزياء والمعرض |
| ظلال بانتشار سالب + حلقة بدل border | tayfaldiafa-v2 `global.css:183-185,200-202` | نأخذ | كل البطاقات |
| `Inner.astro` + OG من صورة الهيرو | tayfaldiafa-v2 `site/src/layouts/Inner.astro:10-14` | نعدّل (`height:630, fit:'cover'`) | `site/src/layouts/Inner.astro` جديد |
| `@graph` واحد بـ`@id` | tayfaldiafa-v2 `site/src/layouts/Base.astro:17-38` | نأخذ | `site/src/layouts/Base.astro` (بدل مصفوفة `index.astro:80-135`) |
| بُناة `crumbsLd`/`faqLd`/`serviceLd` + `U` للمسارات | tayfaldiafa-v2 `site/src/lib/routes.ts:8-45` | نأخذ | `site/src/lib/routes.ts` جديد |
| `waMsg(topic, city)` لكل صفحة | tayfaldiafa-v2 `lib/routes.ts:56-58` | نأخذ | `site/src/data/site.ts` |
| `PageHero` (مسار + H1 + جواب + حقائق + زرّان) | tayfaldiafa-v2 `components/inner/PageHero.astro` | نأخذ | `site/src/components/inner/PageHero.astro` |
| `Faq` بـ`<details name>` و`CtaBand` | tayfaldiafa-v2 `components/inner/Faq.astro:12`، `CtaBand.astro` | نأخذ | صفحات الخدمات والمدن |
| سجل صور `IMG` + `ImgKey` | tayfaldiafa-v2 `site/src/lib/images.ts:22-46` | نعدّل (`image: ImgKey` في الأنواع) | `site/src/lib/images.ts` + `data/types.ts` |
| نموذج City (`tier`، `local[]`، `nearby`، `venues`) | tayfaldiafa-v2 `site/src/data/types.ts:5-18` | نعدّل (ندمج في نموذجنا) | `site/src/data/types.ts` |
| reveal بحارس `html:not(.js)` + تأخير متدرّج | tayfaldiafa-v2 `scripts/reveal.ts`، `global.css:129-132` | نأخذ | `site/src/scripts/reveal.ts` |
| مسافة haversine في صفحة المدينة | tayfaldiafa-v2 `lib/routes.ts:47-54` | نعدّل (من جدة) | صفحات مكة/الطائف/الرياض |
| PhotoSwipe | tayfaldiafa-v2 `scripts/lightbox.ts` | نتجنب (54KB) — نأخذ عقد `data-lb` فقط | — |
| فيديو ألفا WebGL، خريطة الساحل، حبيبات كامل الصفحة | tayfaldiafa-v2 `scripts/alpha-video.ts`، `CoastMap.astro`، `global.css:68-72` | نتجنب | — |
| Lightbox بـ`<dialog>` أصلي | qahwajeen `src/onepage.tsx:867-886`، `public/static/app.js:170-205` | نأخذ (TypeScript) | `site/src/scripts/lightbox.ts` + `/portfolio` |
| تقطيع الخط عربي/لاتيني بـ`unicode-range` | qahwajeen `public/static/style.css:1` | نأخذ | `site/public/fonts/` + `@font-face` |
| كتالوج صور `catalog.json` (alt حقيقي، اسم SEO، dup) | qahwajeen `assets/catalog.json:1-17`، `qa/tools/build_images.py` | نعدّل (بلا ختم مائي تلقائي) | `content/media/` → `site/src/assets/img/` |
| `imageObj()` بحقول الترخيص | qahwajeen `src/ld.ts:21-42` | نعدّل | معرض `/portfolio` (ImageGallery) |
| منشئ رسالة بالتأنيث | qahwajeen `public/static/app.js:243-275` | نأخذ المنطق | «جهّز طلبك» |
| إلغاء `backdrop-filter` حيث لا صورة خلفه | qahwajeen `public/static/style.css:7` | نأخذ | مراجعة CSS |
| Hono/ثلاثة أهداف نشر، CSS مضغوط يدوياً | qahwajeen `package.json`، `style.css` | نتجنب | — |
| قرارات Schema (SAB، hasCredential، لا CateringService، sameAs ملفات) | keif-aldiafa-web `src/lib/schema.ts:42-129`، `site.ts:42-94` | نأخذ | `Base.astro` `@graph` (ونراجع `FoodEstablishment`) |
| `WebPage.primaryImageOfPage` | keif `schema.ts:146-178`؛ Diafat-al-Kaif2 `PageSchema.tsx:33-53` | نأخذ | `Inner.astro` |
| حارس SEO (S1–S15 مختارة) | keif `scripts/seo-guard.mjs:8-25` | نعدّل | `scripts/verify-dist.mjs` |
| فاحص التشابه بتحييد المدن | keif `scripts/similarity-check.mjs:1-40` | نأخذ | `scripts/similarity.mjs` جديد (شرط M3) |
| `proof.json` لإثبات الأرقام | keif `data/proof.json` | نأخذ | `content/proof.json` + فحص في verify |
| lastmod ثابت صادق | keif `src/app/sitemap.ts:7-44` | نعدّل (`serialize` في `@astrojs/sitemap`) | `site/astro.config.mjs` |
| `lighthouserc.json` | keif `lighthouserc.json` | نعدّل (جوال، `astro preview`) | جذر المستودع + `docs/runbooks/templates/ci.yml` |
| robots يسمح لبوتات الذكاء الاصطناعي | keif `src/app/robots.ts:12-14`؛ Diafat-al-Kaif2 `robots.ts:12-19` | نأخذ | `site/public/robots.txt` |
| زر واتساب طافٍ يختفي فوق الهيرو/التواصل | keif `src/components/v7/WhatsAppFab.tsx:9-39` | نعدّل (عندنا شريط سفلي ثابت) | منطق إخفاء الشريط فوق `#contact` |
| نصوص كيف، مصفوفة خدمة×مدينة، أصوله | keif `src/lib/local/*`، `localPages.ts:116-124` | نتجنب | — |
| «جهّز طلبك» بـ`<dialog>` + `buildMessage` | Diafat-al-Kaif2 `src/components/home/QuoteBuilder.tsx:63-135` | نأخذ (Astro + script) | زر «عرض سعر» + `components/QuoteForm.astro` |
| حماية المعاينة من الفهرسة | Diafat-al-Kaif2 `src/lib/site.ts:42-49`، `robots.ts:14-19` | نعدّل (`_headers` لـ`*.pages.dev`) | `site/public/_headers` |
| `launch.sh` (دومين + فحص dist + QR) | Diafat-al-Kaif2 `scripts/launch.sh` | نعدّل | `scripts/launch.mjs` لـM6 |
| `css_guard` لأصناف أساسية | Diafat-al-Kaif2 `scripts/css_guard.py` | نأخذ (داخل verify) | `scripts/verify-dist.mjs` |
| `/llms.txt` من البيانات | Diafat-al-Kaif2 `src/app/llms.txt/route.ts` | نأخذ | `site/src/pages/llms.txt.ts` |
| OG بنص عربي مولَّد بـPillow | Diafat-al-Kaif2 `scripts/og.py` | مؤجل (بعد صور العميل) | `scripts/og.py` اختياري |
| `CateringService`، React/hydration، مؤثرات مكدّسة | Diafat-al-Kaif2 `JsonLd.tsx:24`، `components/home/*` | نتجنب | — |

---

## 9. خلاصة التوصيات (قابلة للتنفيذ في Astro)

1. **طبقة الفخامة في `global.css`**: أضف رموز `--metal-rim` و`--metal-btn` و`--brush` بألواننا، ثم الأصناف `.rim` (قناع مزدوج + `--rim-w`)، `.btn-metal` (7 طبقات ظل + `::after` لمعة)، `.btn-velvet` (عنابي + حلقتان)، `.glass-card`، `.fcard`، `.pcard` داخل `@layer components`. المرجع: §6.1.
2. **قاعدة الظلال**: حلقة `0 0 0 1px` بدل `border` + ظل بانتشار سالب + `inset 0 1px 0` للحافة العليا؛ المرور داخل `@media (hover: hover)` والضغط `scale(.975)`.
3. **`backdrop-filter` فقط فوق الصور** (الهيدر، بطاقة الهيرو، `PageHero`)؛ لون مصمت في غيرها. لا حبيبات على كامل الصفحة.
4. **أنشئ `site/src/layouts/Inner.astro`** يستقبل `og?: ImageMetadata` ويولّد `getImage({ src: og, width: 1200, height: 630, fit: 'cover', format: 'jpg', quality: 78 })` ويمرّره لـ`Base` — والصفحة تمرّر نفس صورة الهيرو. صورة OG ثابتة للرئيسية تبقى.
5. **وحّد Schema في `Base.astro` كـ`@graph` واحد**: `#business` (LocalBusiness — راجع `FoodEstablishment`؛ أضف `addressLocality: 'جدة'` بلا شارع، `hasCredential` للسجل والضريبة، `knowsAbout`، `sameAs` للحسابات المتحقق منها فقط) + `#website` + عقد الصفحة. أضف لكل صفحة داخلية `WebPage` بـ`primaryImageOfPage`.
6. **أنشئ `site/src/lib/routes.ts`**: كائن `U` لكل المسارات + `crumbsLd()` و`faqLd()` و`serviceLd({ provider: {'@id': '#business'}, areaServed: City })` + `waMsg(topic, city)`. ملاحظة: نتيجة FAQPage المنسّقة أُوقفت حسب تعليق كيف (`schema.ts:261-269`) — قرار إبقاء `faqLd` أو حذفه يُسجَّل في ADR بعد التحقق من وثائق Google.
7. **مكوّنات الصفحات الداخلية**: `PageHero` (زجاج + rim + مسار تصفح + H1 + جواب مباشر سطران + حقائق + واتساب/اتصال)، `Faq` بـ`<details name="faq">`، `CtaBand` — لصفحات M2 وM3.
8. **Lightbox بـ`<dialog>` أصلي** في `site/src/scripts/lightbox.ts`: عقد `[data-lb="group"]` + `data-cap` (من طيف)، `showModal()` + أسهم RTL + سحب ≥50px + نقر الخلفية + `html.lb-on` لقفل التمرير + التنقل بين العناصر الظاهرة فقط بعد الفلترة (من qahwajeen)، واختيار أكبر مرشح في `srcset` + `tabIndex/role/aria-label` تلقائياً (من طيف). بلا تبعيات.
9. **«جهّز طلبك» بـ`<dialog>`**: خطوات المناسبة/الضيوف/المطلوب/المدينة/التاريخ + نص حر، `buildMessage()` إلى `wa.me` مع تأنيث الأدوار للضيافة النسائية، bottom-sheet `92svh` على الجوال، وإرجاع التركيز للزر. يحل محل/يكمل `QuoteForm.astro`.
10. **سجل الصور**: `site/src/lib/images.ts` بـ`IMG` و`ImgKey`، و`image: ImgKey` في `data/types.ts`؛ وملف كتالوج لصور العميل (alt يصف ما يظهر، اسم وصفي، دمج المكرر) على نمط `qahwajeen/assets/catalog.json`. `sizes` حقيقية لكل شبكة.
11. **الخطوط**: قسّم `amiri-700.woff2` إلى عربي ولاتيني بـ`unicode-range` (ومثله Plex إن احتوى لاتينياً كاملاً)، وابقِ preload للعربي فقط.
12. **حرّاس في `scripts/verify-dist.mjs`**: (أ) SEO مختار من `seo-guard.mjs` — طول العنوان ≤60 والوصف 120–158 وعدم تكرارهما، H1 واحد، canonical على الدومين، JSON-LD يمر `JSON.parse` بلا `streetAddress`/`CateringService`، كلمات محظورة («فروعنا»)؛ (ب) أرقام تسويقية لا تظهر إلا إن وُجدت في `content/proof.json` مؤكدة؛ (ج) أصناف أساسية موجودة في CSS الناتج (نمط `css_guard`).
13. **`scripts/similarity.mjs`** على `site/dist` (إزالة الهيدر/الفوتر، تحييد أسماء المدن ومشتقاتها، نسبة لكل زوج، العتبة 0.45 لصفحات المدن) — شرط قبول M3، وشرط مسبق لأي صفحة خدمة×مدينة في M7.
14. **الفهرسة**: `site/src/pages/llms.txt.ts` يُبنى من `data/*.ts`؛ robots يسمح صراحة لبوتات البحث بالذكاء الاصطناعي؛ `serialize` في `@astrojs/sitemap` لـlastmod حقيقي؛ `_headers` يضيف HSTS وكاش لـ`/brand/*` و`/og/*` وترويسة `X-Robots-Tag: noindex` لنطاق المعاينة `*.pages.dev` فقط.
15. **الإطلاق (M6)**: `scripts/launch.mjs` على نمط `launch.sh` — يتحقق أن كل `index.html` قابل للفهرسة وcanonical على `keifshuyukh.com` وsitemap على الدومين، ويولّد QR لـ`/links/?src=qr` ويتحقق بقراءته؛ و`lighthouserc.json` (جوال، 5 روابط، أداء ≥0.95 كما في معيار M1).

**حدود هذه الدراسة:** قراءة كود فقط؛ لم أبنِ أي مستودع ولم أشغّل Lighthouse عليه، فأرقام الأداء منقولة من وثائق المستودعات نفسها (مع مراجعها). ادعاءات سياسات Google (FAQ، image:caption) منقولة من تعليقات الكود ولم تُتحقق خارجياً.
