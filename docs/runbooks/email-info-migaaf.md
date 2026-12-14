# Runbook: البريد الرسمي info@migaaf.com
**آخر تحديث:** 2026-12-14 · **الحالة:** الاستقبال ✅ يعمل · الإرسال باسم info@ ⏳ خطوة المالك في Gmail

## كيف يعمل
```
مرسل خارجي → info@migaaf.com → Cloudflare Email Routing → migaafevent@gmail.com   (استقبال)
Gmail «إرسال بريد باسم» → smtp.gmail.com:587 (TLS) → المستلم يرى From: info@migaaf.com   (إرسال/رد)
```
- لا خادم بريد ولا اشتراك: Cloudflare Email Routing (مجاني) للاستقبال + Gmail للإرسال.
- الإعداد على Cloudflare تم عبر API في 2026-12-14.

## سجلات DNS (zone migaaf.com)
| النوع | الاسم | القيمة | الغرض |
|---|---|---|---|
| MX ×3 | migaaf.com | route1/2/3.mx.cloudflare.net | الاستقبال (أضافها تفعيل Email Routing) |
| TXT | migaaf.com | `v=spf1 include:_spf.mx.cloudflare.net include:_spf.google.com ~all` | يسمح لـ Cloudflare **و Gmail** بالإرسال باسم الدومين (لا يذهب للمزعج) |
| TXT | cf2024-1._domainkey.migaaf.com | `v=DKIM1; …` | توقيع Cloudflare للرسائل المحوّلة |
| TXT | _dmarc.migaaf.com | `v=DMARC1; p=none; rua=mailto:info@migaaf.com` | مراقبة فقط؛ تُشدَّد لاحقاً إلى `quarantine` بعد أسبوعين بلا مشاكل |

## قاعدة التوجيه
- `info@migaaf.com` ← Forward ← `migaafevent@gmail.com` (الوجهة موثّقة 2026-12-14).
- إضافة عنوان آخر (مثل `abumohsen@`): Cloudflare → migaaf.com → Email → Email Routing → Routing rules → Create address.

## خطوة المالك: الرد باسم info@ من Gmail (مرة واحدة)
1. Gmail (حساب migaafevent@gmail.com) ← ⚙️ ← عرض جميع الإعدادات ← الحسابات والاستيراد ← إرسال بريد باسم ← إضافة عنوان آخر.
2. الاسم: `شركة ميقاف للمناسبات` · البريد: `info@migaaf.com` · **إزالة** ✔ «التعامل معه كاسم مستعار».
3. SMTP: `smtp.gmail.com` · المنفذ `587` · المستخدم `migaafevent@gmail.com` · كلمة المرور: **كلمة مرور تطبيق** (16 حرفاً من myaccount.google.com/apppasswords) · TLS.
4. رمز التأكيد يصل إلى info@ ← يُحوَّل إلى نفس Gmail ← يُدخَل.
5. «الرد من نفس العنوان الذي أُرسلت إليه الرسالة» + «جعله افتراضياً».
> كلمة مرور التطبيق تُحفظ في Gmail فقط — لا تُكتب في المستودع. تحققنا منها (دخول SMTP ناجح) دون حفظها.

## التحقق
- أرسل من بريد خارجي إلى info@migaaf.com ← يصل Gmail خلال ثوانٍ.
- رُد عليه ← المستلم يرى `info@migaaf.com`. (قد يظهر «عبر gmail.com» في بعض البرامج — طبيعي مع Gmail المجاني؛ يزول فقط مع Google Workspace.)

## المشاكل المعروفة
| المشكلة | الحل |
|---|---|
| إنشاء القاعدة رُفض `Destination address is not verified [2054]` | المالك ضغط Verify في رسالة Cloudflare ثم أُنشئت القاعدة |
| كلمة مرور التطبيق وتوكنات Cloudflare/GitHub ظهرت في المحادثة | تدوير بعد الانتهاء (Roll / حذف وإعادة إنشاء) |
