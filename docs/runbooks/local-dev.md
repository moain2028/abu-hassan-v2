# Runbook: التشغيل المحلي
**متى:** أول مرة على جهاز جديد أو بعد سحب تغييرات · **المدة المتوقعة:** 3 دقائق · **الصلاحيات:** لا شيء
## الخطوات
1. Node ≥ 22.23.4 (المختبر: 24.23.0؛ `.node-version` = 24). تحقق: `node -v`.
   - Node 22.23.3 أو أقدم يفشل: Astro 7 يرفضه. ثبّت 24 (nvm/fnm/volta، أو ملف node الرسمي وأضف `bin/` إلى PATH).
2. من جذر المستودع: `npm ci`
3. `npm run dev` ← http://localhost:4321 (إعادة تحميل فورية).
   - في الخلفية: `cd site && npx astro dev --background`، ثم `npx astro dev status|logs|stop`.
4. عدّل في `site/src/`. البيانات في `site/src/data/site.ts` و`content.ts`.
## التحقق من النجاح
- الرئيسية تفتح بالعربي RTL، زر واتساب يفتح `wa.me/966555449674`.
## التراجع (Rollback)
- `rm -rf node_modules site/node_modules && npm ci`
