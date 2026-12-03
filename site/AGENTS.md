# site/AGENTS.md
اقرأ [../AGENTS.md](../AGENTS.md) أولاً — القواعد والأوامر هناك.

## خاص بهذا المجلد
- بيانات الاسم والرقم والعنوان (NAP) في `src/data/site.ts` فقط — لا تكتبها حرفياً في أي صفحة.
- محتوى الخدمات والباقات والأزياء والأسئلة في `src/data/content.ts`.
- كل صورة عبر `src/components/Img.astro` (AVIF/WebP، أبعاد ثابتة). الصور الأصلية في `src/assets/img/`.
- الخطوط محلية مقلّصة في `public/fonts/` — لا تضف خطاً من CDN.
- رؤوس HTTP: `public/_headers` (Cloudflare) و`serve.json` (المعاينة المحلية) — حدّث الاثنين معاً.
- خادم التطوير في الخلفية: `npx astro dev --background` ثم `astro dev stop|status|logs`.
- مرجع Astro: https://docs.astro.build
