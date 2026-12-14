# AGENTS.md — كيف الشيوخ (abu-hassan)
موقع «كيف الشيوخ للضيافة والمناسبات» — إحدى علامات شركة ميقاف، جدة. العميل: أبو محسن (حسن سبعان).
## ابدأ هنا
1. STATUS.md ← ما تم وما بقي. 2. docs/design/architecture.md ← كيف يعمل الموقع. 3. docs/requirements/04-plan-sitemap-ux.md §3 ← خريطة الصفحات المعتمدة.
## الأوامر (من مجلد `site/`، Node ≥ 22.23.4)
- تثبيت: `cd site && npm install --legacy-peer-deps` · تطوير: `npm run dev` (http://localhost:4321)
- بناء: `npm run build` ← `site/dist` (+ sitemap-images + حقوق الصور) · فحص: `node ../tools/qa/verify-dist.mjs` و`python3 ../tools/qa/site_audit.py dist`
- قبل كل push: `npm run secrets:scan`
## الخريطة
`site/` الكود · `docs/` المتطلبات والتصميم والقرارات والتشغيل · `brand/` الشعار والهوية · `refs/` المراجع البصرية · `content/media/` صور العميل المصنفة
## القواعد
- الاسم والأرقام والعنوان والحسابات من `site/src/lib/site.ts` فقط، ورابط الموقع من `site/site.config.mjs` فقط. كل زر واتساب/اتصال = رقم الحجز **0555449674**؛ رقم الشركة (ميقاف) يظهر نصاً في كتلة بيانات الشركة بالفوتر وعقدة `Organization` فقط، ولا يُستخدم في أي زر (ADR-0016، يلغي جزئياً ADR-0008). `verify-dist.mjs` يفشل إن ظهر في رابط `tel:`/`wa.me`.
- عربي فقط، RTL، روابط لاتينية قصيرة (ADR-0004، 0005). خريطة الروابط = 04-plan-sitemap-ux.md §3.
- التصميم: طابق المرجع ref-4 وكثافة keifaldiafa.com (حشوة 44/88) — لا تخترع أسلوباً. أي قسم جديد يُقاس مقابل المرجع (docs/design/measurements-v3.md).
- الشعار والصور الفنية **تُولَّد بمولّد صور** — لا تُرسم بالكود/SVG يدوي (ADR-0007، LESSONS).
- لون القهوة ذهبي مصفر `#E2C16B` — لا بني (لون الشاي).
- لا نسخ نصوص keifaldiafa.com (محتوى مكرر يضر الموقعين).
- لا أسرار ولا بيانات مالية في المستودع (SECURITY.md).
- قرار ← docs/adr/ · مشكلة > 30 دقيقة أو تصحيح من المالك ← LESSONS.md · تغيير ظاهر ← CHANGELOG.md + STATUS.md.

## النشر وصندوق المطوّر (Developer Inbox)
- **الموقع الحي `https://migaaf.com` (مشروع Cloudflare Pages `migaaf`) يُنشر من GitHub فقط** عبر `.github/workflows/deploy-pages.yml` (عند push على `main`).
- **لا تنشر أبداً بـ `--branch=main`** على مشروع Cloudflare `migaaf`. أي نشر يدوي يُمسح مع أول نشر من المستودع.
- إذا ما تقدر ترفع على GitHub: جهّز باتش (`git format-patch origin/main --stdout > /tmp/inbox/latest.patch`) وارفعه **فقط** إلى `--branch=incoming`:
  `npx wrangler pages deploy /tmp/inbox --project-name=migaaf --branch=incoming`
- `sync-developer-patch.yml` يلتقطه كل 5 دقائق: فحص أمان (لا تعديل على `.github/workflows/`، لا أسرار) ← `git am --3way` ← `pnpm --dir site check` ← `pnpm --dir site build` ← push إلى `main` + نشر. أي فشل = Issue و`main` لا يُلمس.
- ابدأ دائماً من آخر `main` حتى لا يحصل تعارض. التفاصيل: `docs/runbooks/developer-inbox.md`.
