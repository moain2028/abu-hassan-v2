# خريطة الموقع والتنقل — كيف الشيوخ

مصدر التنقل الوحيد: `site/src/data/nav.ts` (يتولد من `services.ts` و`cities.ts`). إضافة خدمة = إدخال واحد في `services.ts`؛ الهيدر والفوتر والقائمة والفهارس تتحدث تلقائياً.

## البار العلوي (8) — ADR-0015
الرئيسية `/` · خدماتنا `/services/` · الأزياء `/uniforms/` · التقديمات `/offerings/` · حفل كامل `/hafl-kamil/` · أعمالنا `/portfolio/` · من نحن `/about/` · تواصل `/contact/`
الكمبيوتر: صف أفقي بجانب الشعار (بلا قائمة جانبية). الجوال: درج 50% بالترتيب نفسه.

## الصفحات
- الخدمات: `/services/` + 9 صفحات `/services/{slug}/` في 3 مجموعات (الطاقم، التجهيز والتنسيق، التقديمات).
- المدن (ثانوية — فوتر وروابط سياقية): `/cities/` + المنشور فقط ما في `CITY_PAGES` (حالياً `jeddah`). صفحة المدينة = الرئيسية بمحتوى مخصص (`LocalPage`).
- خدمة×مدينة: `/cities/{city}/{service}/` من `CITY_SERVICES` (حالياً `makkah/qahwajiyat` مسودة noindex).
- الكتالوجات: `/uniforms/` `/offerings/` `/portfolio/` بفلاتر تثبت أعلى الشاشة (`Catalog.astro`).
- أخرى: `/partners/` `/faq/` `/links/` `/privacy/` `/terms/` `/404`.

## نشر مدينة جديدة
أضف slug إلى `CITY_PAGES` في `site/src/data/cities.ts` ثم `pnpm build`.
