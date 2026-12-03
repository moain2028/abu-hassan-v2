# Runbook: قياس Lighthouse
**متى:** بعد كل تغيير ظاهر وقبل كل تسليم · **المدة المتوقعة:** 5 دقائق · **الصلاحيات:** لا شيء
## الخطوات
1. `npm run build`
2. خدمة dist بنفس رؤوس الإنتاج: `npx serve site/dist -l 4322 -c ../serve.json` (المسار نسبي إلى dist؛ أو `npm run preview`).
3. جوال (الإعداد الافتراضي = Moto G Power، 4G محاكى):
   `npx lighthouse http://localhost:4322/ --chrome-flags="--headless=new --no-sandbox" --output html --output json --output-path ./lh-mobile --quiet`
4. كمبيوتر: أضف `--preset=desktop` و`--output-path ./lh-desktop`.
5. احفظ التقرير المرجعي في `docs/design/evidence/lighthouse/` عند كل نسخة رئيسية، وحدّث جدول README.
## المعايير (تعريف "مكتمل")
| | الأداء | الوصول | أفضل الممارسات | السيو | LCP | CLS |
|---|---|---|---|---|---|---|
| جوال | ≥ 95 | 100 | 100 | 100 | ≤ 2.5s هدف | 0 |
| كمبيوتر | 100 | 100 | 100 | 100 | ≤ 1s | 0 |
- القياس المحلي يتأثر بالجهاز: كرّر 3 مرات وخذ الوسيط. القياس الحاسم بعد النشر على الرابط الحقيقي.
## التحقق من النجاح
- آخر قياس مسجل: جوال 97/100/100/100 (LCP 2.6s)، كمبيوتر 100×4 — 2/12/2026، التقارير في evidence/lighthouse/.
## التراجع (Rollback)
- إن نزل الأداء: قارن حجم الصفحة (التقرير ← Network) وابحث عن صورة بلا `Img.astro` أو خط جديد.
