# Changelog
Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
## 2026-12-14 — البريد الرسمي + توثيق النشر
- **info@migaaf.com:** Cloudflare Email Routing يحوّل إلى migaafevent@gmail.com؛ SPF يشمل Gmail؛ DMARC `p=none`. — `docs/runbooks/email-info-migaaf.md`.
- **النشر:** `docs/runbooks/deploy-cloudflare-pages.md` أعيدت كتابته لـ migaaf.com (المشروع، الأسرار، الصلاحيات، التحقق، المشاكل المعروفة).
- **قرارات المالك للمرحلة 3:** `docs/client/feedback/round-3-notes.md`. تقارير Gemini 02/03/04 محفوظة في `docs/research/gemini-2026-12-14/`.

## 2026-12-14 — مشروع Cloudflare جديد `migaaf` (مثل طيف)
- الموقع صار في مشروع Pages باسم `migaaf` مربوط مباشرة بـ `migaaf.com` و`www.migaaf.com` (كان `abu-hassan-v2`).
- `deploy-pages.yml` ينشر إلى `migaaf` عند كل push على `main`؛ صندوق المطوّر صار `incoming.migaaf.pages.dev`.
- حُذف تحويل الـ Worker التجريبي — نفس طريقة طيف: ملفات ثابتة + `_headers` فقط.

## 2026-12-14 — الدومين الرسمي migaaf.com
- `site/site.config.mjs`: `SITE_URL = https://migaaf.com` — canonical وخرائط الموقع وrobots وllms وSchema وحقوق الصور كلها على الدومين الجديد.
- `_headers`: نسخة `*.pages.dev` ونسخ المعاينة `X-Robots-Tag: noindex` حتى لا تنافس الدومين الرسمي في جوجل.

## 2026-12-14 — الجولة 3، المرحلة 2: هوية «شركة ميقاف للمناسبات — ضيافة الشيوخ»
### الهوية
- مصدر واحد: `site/src/lib/site.ts` (`name` «شركة ميقاف للمناسبات»، `sub` «ضيافة الشيوخ»، `legalName` «شركة ميقاف للأفراح والمناسبات»، `nameEn` «Migaaf Events»، `companyPhone`، الحسابات الأربعة الجديدة). رابط الموقع في `site/site.config.mjs` وحده (كان مؤقتاً `migaafevents.com`؛ صار `migaaf.com` بعد شراء المالك للدومين)، ويقرأ منه `astro.config.mjs` وسكربتات ما بعد البناء.
- الشعار من حزمة المالك: Micro-Mark في الهيدر والقائمة، الختم الكامل في الفوتر وصفحة الروابط، favicon/apple-touch/icon-192/512 + maskable جديد، `og-default.jpg` من صورة OG المعتمدة، و`site.webmanifest` بألوان الكحلي. حُذف `favicon.svg` وملفات lockup القديمة.
- `Wordmark` صار نصاً حياً: الاسم + «ضيافة الشيوخ» بارزة بالذهبي (بدل SVG «كيف الشيوخ»).
- كل نصوص الموقع والعناوين والوصف وJSON-LD (`Organization` باسم الكيان القانوني + هاتف الشركة، `LocalBusiness`/`WebSite` بالاسم الجديد، `twitter:site`).
### الهيدر والقائمة (هيكل طيف)
- شريط الصفحات الست (الرئيسية · الخدمات · الأزياء · التقديمات · أعمالنا · تواصل) ظاهر على الجوال كحبة عائمة تمرَّر أفقياً وتتوسط الصفحة الحالية، وتختفي عند النزول وترجع عند الصعود؛ على الكمبيوتر داخل الشريط.
- القائمة الجانبية ليست تنقلاً: واتساب + اتصال يعرض 0555449674، من نحن · نموذج الطلب · صفحة الروابط · الخصوصية، وتوقيع العباسي تك. «حفل كامل» و«من نحن» في الفوتر.
### الفوتر
- الختم + الاسم + «ضيافة الشيوخ»، كل حساب بمعرّفه، كتلة الشركة: الكيان القانوني والعنوان والسجل والضريبي و«هاتف الشركة 0560677731» نصاً فقط. أُزيلت «إحدى علامات».
### أُزيل
- فيديو الدلة في الهيرو (الصورة الثابتة باقية) و`scripts/alpha-video.ts`.
- خمس جهات من الشركاء (البيانات + 10 ملفات شعار) و3 صور تحمل أسماءها، مع كل الإشارات في النصوص وملف مواصفات الصور.
### سيو
- `robots.txt` و`llms.txt` صارا endpoints تُولَّد من نفس البيانات (لا روابط مكتوبة يدوياً).
### الفحص
- `verify-dist.mjs`: الفحص صار «رقم الشركة ممنوع داخل tel:/wa.me» (ADR-0016)، و`favicon.ico` + `llms.txt` بدل `favicon.svg`.
- البناء 26 صفحة بلا أخطاء؛ `verify-dist` ✔؛ `site_audit` 10 ملاحظات كلها تكرار صور (مؤجل للمرحلة 3)؛ بحث الممنوعات في `src` و`dist` = 0.
## 2026-12-14 — نشر تلقائي + صندوق المطوّر
### أُضيف
- `.github/workflows/deploy-pages.yml`: بناء `site/` ونشر `site/dist` إلى Cloudflare Pages `abu-hassan-v2` (`--branch=main`) عند push على `main` ويدوياً وعبر `workflow_call`.
- `.github/workflows/sync-developer-patch.yml`: كل 5 دقائق يجلب `https://incoming.abu-hassan-v2.pages.dev/latest.patch` ← بصمة SHA-256 (trailer `Inbox-Patch-SHA256`) لمنع التكرار ← فحص أمان (يرفض تعديل `.github/workflows/` والأسرار وIBAN والرقم الثاني للعميل) ← `git am --3way` ← `pnpm --dir site check` ← `pnpm --dir site build` ← push إلى `main` ثم استدعاء النشر. أي فشل يفتح Issue ولا يلمس `main`.
- `docs/runbooks/developer-inbox.md` وقسم النشر في `AGENTS.md`.
### أُصلح
- `astro check` كان يتعطل لأن TypeScript 7 لا يوفّر الواجهة البرمجية المطلوبة: `typescript` صار `^6.0.3` (devDependency) في `package.json` و`pnpm-lock.yaml` و`package-lock.json`.
- خطأ النوع الوحيد: `disableremoteplayback` صار `disableRemotePlayback` في `Hero.astro`. النتيجة `astro check`: 0 أخطاء، 0 تحذيرات.

## 2026-12-14 — هيكلية وسيو من طيف الضيافة (بدون تغيير التصميم)
### أُزيل
- قسم «باقات جاهزة — تعدّل فيها ما تريد» من الرئيسية وصفحات المدن وصفحة حفل كامل (بطلب المالك)، مع كل الروابط والنصوص التي تشير للباقات. صفحة «حفل كامل» باقية بخطواتها وإضافاتها.
### الجوال
- بطاقة الخدمة الأولى (البارزة) كانت تملأ شاشة الجوال كلها: 380px على الجوال، 460px من 600px، والكمبيوتر كما هو (560px). نفس الإطار والألوان.
### سيو (منقول من طيف — الجولات 11–14)
- `robots`/`googlebot`: `max-image-preview:large, max-snippet:-1, max-video-preview:-1`.
- `og:image:height` و`og:image:alt` و`twitter:title/description/image`.
- JSON-LD لكل صفحة: `WebPage` + `ImageObject` (`primaryImageOfPage`) بحقول حقوق الصور، و`contactPoint` و`openingHoursSpecification` و`logo` كـ ImageObject في `LocalBusiness`.
- `sitemap-images.xml` (23 صفحة، 334 صورة) مربوطة في `sitemap-index.xml` و`robots.txt` — `site/scripts/gen-image-sitemap.mjs`.
- حقوق الصور XMP/IPTC داخل صور الموقع المبنية — `site/scripts/embed-image-rights.mjs` + قسم «حقوق الصور» في الخصوصية (`/privacy/#image-rights`).
- `llms.txt` و`robots.txt` يرحب بزواحف البحث بالذكاء الاصطناعي.
- `tools/qa/site_audit.py`: فحص العنوان/الوصف/H1/canonical/hreflang/og/JSON-LD/alt/الروابط المكسورة/تكرار الصور داخل الصفحة.
### معروف
- الفحص يجد صوراً مكررة داخل 10 صفحات (الرئيسية وجدة وغيرها) — تُعالج مع دفعة الصور الجديدة من المالك.

## [Unreleased]
## [0.6.1] - 2026-12-03 — «احجز طلبك» + طريقة الكتالوجات (super.moain 14469534) + إصلاح التراكب (14472096)
### Added
- `OrderForm.astro` نموذج طلب واحد مشترك (المناسبة، المدينة، التاريخ، العدد، الخدمات التسع) يفتح واتساب برسالة مرتبة إلى 0555449674؛ نافذة منبثقة فاخرة `#order-pop` في الهيدر تفتحها أي `[data-order-open]` بدون مغادرة الصفحة.
- `scripts/picker.ts` منتقي داخل الصفحة بدل قائمة الجوال (المدن شبكة 3 أعمدة) — فئات `.opk-*`.
- `Filter.astro` + `Tile.astro` (نمط كتالوج طيف بهوية كيف الشيوخ): أزرار تصنيف ثابتة أعلى الشاشة، أول زيارة عيّنتان من كل تصنيف + «عرض الكل»، عدّاد، `?c=`، كل بطاقة «اطلب | الخدمة» متجاورين.
- QA: `tools/qa/r2-order.py` (الزر والنموذج والكتالوج) و`tools/qa/overlap.py` (عناصر ثابتة غير مسموحة، تداخل الأقسام، شيء فوق الهيرو) على 25 صفحة × عرضين.
### Changed
- «تواصل مباشر» في شريط المدن بالهيرو و«اتصال مباشر» في هيرو الصفحات الداخلية → «احجز طلبك» (نافذة الطلب)؛ شريط CTA: «احجز طلبك | واتساب»؛ الدرج فيه «احجز طلبك».
- /services/ و/uniforms/ و/offerings/ صارت كتالوج بطاقات Tile؛ نماذج الرئيسية ومحلية المدن و/contact/ صارت المكوّن المشترك.
### Fixed
- شريط المدن في الهيرو (كمبيوتر 1271px): كان يظهر جزء مقصوص من السطر التالي تحت «جدة • مكة المكرمة • الطائف» — كل سطر صار في خانة 2.4em داخل نافذة 1.7em مع تلاشٍ ناعم أعلى/أسفل؛ سطر واحد دائماً (ellipsis إن طال).
- بطاقة باقة «فعالية رسمية» كانت تطلع فوق الهيرو: فئة `.pk` العامة للمنتقي تصادمت مع `.pk` بطاقات الباقات فصارت `position: fixed` → أُعيدت تسمية المنتقي `.opk`.
## [0.6.0] - 2026-12-03 — الجولة الأولى من ملاحظات super.moain (فرع v2)
### Added
- `/uniforms/` و`/offerings/` (كتالوجات بصرية)، `/cities/makkah/qahwajiyat/` (نموذج خدمة×مدينة، مسودة noindex).
- `LocalPage.astro`: صفحة المدينة وخدمة×مدينة = الرئيسية نفسها بمحتوى مخصص؛ `Catalog.astro` بفلاتر sticky و`?c=`.
- قواعد عامة: `.duo` (زران متجاوران دائماً)، `.stick` (فلاتر ثابتة)، `.readmore` (النص الطويل مطوي)، `.glass` (بطاقة شفافة فوق صورة).
- حسابات السوشال الموحدة `SITE.socials` (+ sameAs)، صفحة `/links` على نمط كيف الضيافة، صفحة تواصل بالحسابات.
- الوثائق: ملاحظات الجولة 1، البحوث التسعة + خلاصتها، الكلمات المفتاحية، تحليل الهيكلية، ADR-0015.
### Changed
- الهيدر: كمبيوتر صف أفقي لـ8 صفحات أساسية بلا قائمة جانبية؛ جوال درج 50%.
- الفوتر: شعار وحسابات، أربعة أعمدة، المدن ثانوية، لوحة توقيع «إعداد شركة العباسي تك».
- هيرو كل صفحة داخلية: صورة كاملة + بطاقة زجاجية بإطار قوس، يمين الشاشة في الكمبيوتر.
- العناوين وH1 والأوصاف من بحث الكلمات (كلمة أساسية واحدة لكل صفحة).
- صفحة الخدمة: «ماذا تشمل» أولاً، النص الطويل والتسعير مطويان أسفل.
- أعمالنا: شبكة 2×2 جوال / 4 كمبيوتر بدل الصور الكبيرة.
## [0.5.0] - 2026-12-03 — الموقع الكامل
### Added
- **27 صفحة**: الرئيسية (13 قسماً «من كل شي شوية»)، `/services` + 9 صفحات خدمة بأسماء العميل (قهوجيين، قهوجيات، الطاقم الرسمي، الكوش والقاعات، المكاتب والمخيمات، الركن الشعبي، التمور والشوكولاته، البوفيهات والمقبلات، العُدّة)، `/hafl-kamil`، `/cities` + 5 مدن، `/portfolio` (81 صورة حقيقية بفلاتر وعارض)، `/partners`، `/about`، `/faq` (21 سؤالاً)، `/contact`، `/links` (+ `qr-links.svg`)، `/privacy`، `/terms`، 404.
- الشعار المعتمد الجديد (الرجل يصب القهوة) SVG بطبقتين، IoU 0.991، 24 نسخة + أيقونات + OG — `brand/logo-final/` (ADR-0012).
- 81 صورة عميل حقيقية معالجة (قص، تصحيح لوني خفيف، إزالة علامة مائية في 2) بأسماء SEO لاتينية وalt عربي — `site/src/data/photos.ts` + `content/media/site-photos/manifest.json` و«فهرس صور الموقع.md».
- SEO: JSON-LD `@graph` لكل صفحة (LocalBusiness+FoodService، Organization ميقاف مع السجل والضريبي، WebSite، WebPage، Service، FAQPage، BreadcrumbList، ItemList/ImageGallery/OfferCatalog)، OG 1200×630 من صورة هيرو كل صفحة، hreflang ar-SA، sitemap بـ ar-SA.
- عارض صور `<dialog>` بلا مكتبات، فلاتر المعرض، نموذج عرض السعر يحمل الخدمة.
- `docs/design/تحليل المستودعات المرجعية.md`؛ ADR-0012، ADR-0013؛ أدلة Lighthouse ولقطات في `docs/design/evidence/`.
- verify-dist: أطوال العنوان/الوصف، تكرارها، hreflang، og:image، alt وأبعاد كل صورة، ملفات الأصول المفقودة.
### Changed
- اللوحة: ذهبي الشعار #C9A063 بدل النحاسي (ADR-0013)؛ أنماط معدنية فاخرة مستلهمة من tayfaldiafa-v2.
- slugs الخدمات الجديدة (taqm-rasmi، kosha-qaat، makatib-mukhayamat، rukn-shaabi، tumur-shokolata، buffet-muqabbilat، idda-dalal) بدل القديمة غير المنشورة.
### Removed
- الصور المولّدة المؤقتة (`site/src/assets/img`) وشعارات v2/v3 من `site/public/brand`.
### Added
- `content/media/telegram-ahlam/`: صور محادثة احلام سبعان مدققة: 148 صورة فريدة بأسماء `ترتيب-رقم-وصف` مرتبة بالجودة، ولقطات 51 فيديو، والفهرس مع التقييم البصري والصلاحية وقسم الموقع، وتحليل كلام احلام، وتقرير التدقيق.
- `content/media/partners/`: 10 شعارات شركاء رسمية من مواقع الجهات (SVG/PNG/WebP)، واللوحة، وجدول المصادر.
- `content/media/_index.csv`: سطر لكل ملف فريد.
### Changed
- قاعدة الشركاء: الشعار من الموقع الرسمي فقط، لا قص من الصور.
## [0.4.0] - 2026-12-03
### Added
- المستودع abu-hassan بهيكلية موحدة: `site/` (بتاريخه الكامل عبر git subtree)، `docs/` (متطلبات، تصميم، ADR، runbooks، postmortems)، `brand/`، `refs/`، `content/media/`.
- npm workspaces في الجذر؛ `npm test` = بناء + `scripts/verify-dist.mjs` (lang/dir، H1 واحد، canonical، JSON-LD، الروابط الداخلية، رقم الحجز، منع نشر الرقم الثاني).
- قالب CI في `docs/runbooks/templates/ci.yml` (غير مفعّل).
- `scripts/scan-secrets.mjs`؛ `site/public/_headers` لـ Cloudflare Pages؛ `.node-version`.
### Removed
- اعتماديتا خطَّي Reem Kufi وAref Ruqaa غير المستخدمتين.
- البيانات المالية (حساب بنكي، إيصال) والأرقام غير المنشورة من وثائق المتطلبات.
## [0.3.0] - 2026-12-02
### Changed
- شعار مولّد بمولّد صور (الأفقي النحاسي) متتبَّع إلى SVG بدل الشعار المرسوم بالكود.
- كثافة الرئيسية: حشوة الأقسام 44 جوال / 88 كمبيوتر؛ الجوال 10,798px (كيف الضيافة 12,295px).
## [0.2.0] - 2026-12-02
### Changed
- إعادة تصميم كاملة بلغة ref-4: هيدر زجاجي، بطاقة نحاسية، هيرو طبيعة صامتة، بلاطات بيج، لمسات عنابية؛ تسلسل أقسام كيف الضيافة محسّناً.
## [0.1.0] - 2026-12-02
### Added
- الرئيسية الأولى (Astro + Tailwind)، خطوط مقلّصة، صفحة 404، sitemap. Lighthouse جوال 98/100/100/100.
