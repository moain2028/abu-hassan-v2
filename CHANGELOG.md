# Changelog
Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
## [Unreleased]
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
