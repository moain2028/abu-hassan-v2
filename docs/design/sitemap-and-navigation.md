# خريطة الموقع والتنقل — كيف الشيوخ

مصدر التنقل الوحيد: `site/src/data/nav.ts` (يتولد من `services.ts` و`cities.ts`). إضافة خدمة = إدخال واحد في `services.ts`؛ الهيدر والفوتر والقائمة والفهارس تتحدث تلقائياً.

## البار العلوي (6)
الرئيسية `/` · خدماتنا `/services/` · حفل كامل `/hafl-kamil/` · أعمالنا `/portfolio/` · من نحن `/about/` · تواصل `/contact/`

## الصفحات
- الخدمات: `/services/` + 9 صفحات `/services/{slug}/` في 3 مجموعات (الطاقم، التجهيز والتنسيق، التقديمات).
- المدن: `/cities/` + المنشور فقط ما في `CITY_PAGES` (حالياً `jeddah`)؛ البقية «صفحتها قريباً».
- أخرى: `/partners/` `/faq/` `/links/` `/privacy/` `/terms/` `/404`.

## نشر مدينة جديدة
أضف slug إلى `CITY_PAGES` في `site/src/data/cities.ts` ثم `pnpm build`.
