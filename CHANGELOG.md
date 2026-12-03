# Changelog
Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
## [Unreleased]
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
