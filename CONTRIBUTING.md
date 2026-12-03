# المساهمة
- الفروع: `feat/…` `fix/…` `docs/…` `content/…` · Commits: [Conventional Commits](https://www.conventionalcommits.org/) بالعربية أو الإنجليزية: `feat(site): صفحة القهوجيين`.
- كل PR: يربط متطلباً (REQ-…) أو مشكلة، `npm test` ينجح، يحدّث CHANGELOG وSTATUS.
- صفحة جديدة: اتبع docs/runbooks/add-service-page.md، ثم احذف مسارها من `PLANNED` في scripts/verify-dist.mjs.
- تعريف "مكتمل": يبني + `npm run verify` نظيف + Lighthouse جوال ≥ 95 في الأداء و100 في البقية + مقاس مقابل المرجع + STATUS محدّث.
