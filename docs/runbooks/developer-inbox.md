# صندوق المطوّر (Developer Inbox) — abu-hassan-v2
> للمطوّر/الوكيل اللي ما يقدر يرفع على GitHub. يرسل تعديله كباتش إلى **صندوق** على Cloudflare، وGitHub يلتقطه ويطبّقه ويحفظه وينشره تلقائياً.
> **الموقع الحي يُنشر من المستودع فقط.** لا أحد ينشر على `--branch=main` يدوياً.

## المسار
```
المطوّر ──(wrangler --branch=incoming)──> https://incoming.abu-hassan-v2.pages.dev/latest.patch
                                              │  كل 5 دقائق (أو فوراً بزر Run workflow)
                                              ▼
   .github/workflows/sync-developer-patch.yml
     1) لا يوجد باتش / فارغ            → يتوقف بهدوء
     2) بصمة SHA-256 مطبّقة سابقاً      → يتوقف (تُحفظ في trailer: Inbox-Patch-SHA256)
     3) فحص الأمان: يرفض أي تعديل على .github/workflows/ وأي توكن/سر/IBAN/الرقم الثاني للعميل
     4) git am --3way على نسخة نظيفة من main
     5) pnpm --dir site check  ثم  pnpm --dir site build
     6) نجاح كامل → push إلى main + استدعاء deploy-pages.yml → https://abu-hassan-v2.pages.dev
        أي فشل   → main والموقع لا يُلمسان + Issue بعنوان «[inbox] فشل تطبيق باتش <بصمة>» فيه السبب والسجل
```
- `deploy-pages.yml` يعمل أيضاً عند أي push عادي على `main` ويدوياً، ويبني `site/` وينشر `site/dist` إلى مشروع Cloudflare Pages `abu-hassan-v2` على `--branch=main`.
- الأسرار المطلوبة في GitHub: `CLOUDFLARE_API_TOKEN` و`CLOUDFLARE_ACCOUNT_ID` (مضافة).

## خطوات المطوّر (كل مرة)
```bash
# أول مرة: git clone https://github.com/moain2028/abu-hassan-v2.git && cd abu-hassan-v2
git fetch origin && git rebase origin/main          # ابدأ دائماً من آخر main
# ... عدّل ...
pnpm --dir site install --frozen-lockfile
pnpm --dir site check && pnpm --dir site build      # لازم ينجحان محلياً
git add <الملفات> && git commit -m "وصف واضح"
mkdir -p /tmp/inbox && git format-patch origin/main --stdout > /tmp/inbox/latest.patch
CLOUDFLARE_API_TOKEN=<توكنك> CLOUDFLARE_ACCOUNT_ID=b410d19ebfba6e1b7b556d6ea2e1b23e \
  npx wrangler pages deploy /tmp/inbox --project-name=abu-hassan-v2 --branch=incoming
```
**ممنوع:** `--branch=main` · تعديل ملفات `.github/workflows/` عبر الصندوق (يُرفض) · كتابة أي توكن أو الرقم الثاني للعميل.

**النتيجة:** https://github.com/moain2028/abu-hassan-v2/actions/workflows/sync-developer-patch.yml
- ✅ أخضر + commit فيه `Inbox-Patch-SHA256` على main = التعديل منشور.
- ❌ Issue جديد = اقرأ السبب، صحّح، أعد الإرسال (البصمة الجديدة تُلتقط تلقائياً).

## لصاحب المستودع
- تشغيل فوري: Actions ← «Sync developer patch» ← Run workflow (خانة رابط بديل، وخيار force لإعادة باتش فشل سابقاً).
- الجدولة كل 5 دقائق هي أقل حد في GitHub، وGitHub قد يؤخّر أو يتخطى بعض الدورات وقت الضغط؛ زر Run workflow يعمل دائماً.
- GitHub يوقف الجدولة في المستودعات العامة بعد 60 يوماً بلا نشاط؛ تُعاد بزر Enable في صفحة الـ workflow.
- تعديل ملفات الـ workflow نفسها يتم من المالك مباشرة على GitHub (لا عبر الصندوق).

## سجل الاختبار (2026-12-14)
| الاختبار | النتيجة |
|---|---|
| push عادي على main | `deploy-pages.yml` نشر `a14f461` على الموقع الحي ✅ |
| باتش سليم في incoming | طُبّق (`8884567`، trailer `Inbox-Patch-SHA256: 4c06c25f…`) ← check + build ← push ← نشر production ✅ |
| نفس الباتش مرة ثانية | توقف «مطبّق سابقاً»، النشر skipped، main بدون تغيير ✅ |
| باتش يعدّل `.github/workflows/` | رُفض في فحص الأمان، main والموقع بدون تغيير، فُتح Issue #1 بالسبب ✅ |
