# Runbook: البناء والفحص
**متى:** قبل كل commit يمس `site/` وقبل كل نشر · **المدة المتوقعة:** 1–2 دقيقة · **الصلاحيات:** لا شيء
## الخطوات
1. `npm test` (= `npm run build` ثم `npm run verify`).
   - `build`: Astro يولّد `site/dist/` ويحوّل الصور إلى AVIF/WebP بعدة أحجام (هذا ما يأخذ الوقت؛ ~300 صورة مشتقة).
   - `verify` (`scripts/verify-dist.mjs`): lang/dir، title، canonical، H1 واحد، JSON-LD صالح، الروابط الداخلية، روابط واتساب/اتصال على رقم الحجز، غياب الرقم الثاني، robots/sitemap/favicon، لا ملف > 25MB.
2. التحذير «روابط لصفحات مخططة لم تُبنَ بعد» متوقع حتى تُبنى صفحات الخدمات والمدن (قائمة `PLANNED` في السكربت). أي رابط آخر مكسور = فشل.
3. `npm run secrets:scan` قبل الدفع.
## تقليص الخطوط (عند إضافة حروف/أوزان)
- المصادر: حزم @fontsource أو ملفات Google Fonts الأصلية (OFL). التقليص بـ `pyftsubset` (fonttools):
  `pyftsubset Amiri-Bold.ttf --unicodes="U+0020-007E,U+00A0-00FF,U+0600-06FF,U+0750-077F,U+FB50-FDFF,U+FE70-FEFF,U+200C-200F,U+2010-2027,U+066B-066C" --flavor=woff2 --layout-features='*' --output-file=site/public/fonts/amiri-700.woff2`
  (NOT TESTED في هذا المستودع — الملفات الحالية مقلّصة سابقاً.)
## CI على GitHub Actions (غير مفعّل بعد)
- القالب جاهز: `docs/runbooks/templates/ci.yml` (npm ci ← secrets:scan ← npm test على Node من `.node-version`).
- لم يُرفع إلى `.github/workflows/` لأن صلاحية الدفع الحالية لا تشمل `workflows`. للتفعيل (المالك من حسابه أو من واجهة GitHub): انسخه إلى `.github/workflows/ci.yml` وادفعه.

## التحقق من النجاح
- آخر سطر: `✔ dist سليم`، ورمز الخروج 0.
## التراجع (Rollback)
- `git restore site/` أو `git revert <commit>`.
