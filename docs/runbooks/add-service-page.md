# Runbook: إضافة صفحة خدمة
**متى:** M2 — كل صفحة من الخدمات التسع · **المدة المتوقعة:** 2–4 ساعات للصفحة (نص حقيقي 700+ كلمة) · **الصلاحيات:** لا شيء
## الخطوات
1. الخدمة موجودة في `site/src/data/content.ts` (`services[]`: slug، title، short، tags، img، alt). الـ slug من خريطة 04-plan-sitemap-ux.md §3 — لا تخترع رابطاً.
2. أنشئ القالب مرة واحدة: `site/src/pages/services/[slug].astro` بـ `getStaticPaths()` من `services`، أو صفحة مستقلة لكل خدمة إن اختلف المحتوى كثيراً. اقترح وسّع `services[]` بحقول: `h1`, `intro`, `includes[]`, `options[]`, `faqs[]`, `gallery[]`, `related[]`.
3. اتبع قالب الصفحة (04-plan-sitemap-ux.md §5): مسار تنقل ← هيرو بـ H1 «{الخدمة} في جدة ومكة والرياض» وزرّي واتساب (`waBase(title)`) واتصال ← ماذا تشمل ← معرض (شبكة، لا سلايدر) ← الخيارات ← كيف نحسب السعر ← مناسبات تناسبها ← أكمل حفلك (3 خدمات مكمّلة + /hafl-kamil) ← المدن ← أسئلة الخدمة ← دعوة أخيرة.
4. Schema: `Service` + `BreadcrumbList` + `FAQPage` عبر prop `schema` في `Base.astro`. العنوان «{الخدمة} جدة ومكة والرياض | كيف الشيوخ» (≤ 60 حرفاً)، الوصف ≤ 155 حرفاً، `path="/services/{slug}"`.
5. الصور عبر `Img.astro` فقط، أبعاد ثابتة. صور العميل من `content/media/services/{slug}/` بعد التحسين، تُنسخ إلى `site/src/assets/img/services/{slug}/`.
6. النص: جديد كلياً (لا من keifaldiafa.com)، لا ادعاءات أرقام غير مؤكدة، لون القهوة ذهبي في أي صورة.
7. احذف نمط المسار من `PLANNED` في `scripts/verify-dist.mjs` عند اكتمال الخدمات التسع و`/services`.
8. `npm test` ← Lighthouse جوال (runbooks/lighthouse.md) ← قياس الحشوات مقابل measurements-v3.md ← CHANGELOG + STATUS.
## التحقق من النجاح
- `verify` نظيف للصفحة، H1 واحد، روابط «أكمل حفلك» تعمل، Rich Results Test يقبل Service وFAQ.
## التراجع (Rollback)
- `git revert` لـ commit الصفحة؛ لا 301 مطلوب قبل الإطلاق.
