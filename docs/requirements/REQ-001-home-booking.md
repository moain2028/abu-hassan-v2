---
id: REQ-001
status: implemented
updated: 2026-12-03
---
# الرئيسية: حجز فوري عبر واتساب واتصال
## القصة
بصفتي صاحب مناسبة أريد أن أطلب عرض سعر من الجوال بضغطة حتى لا أبحث عن رقم أو أملأ نموذجاً طويلاً.
## المتطلبات (صيغة EARS)
- REQ-001.1 — The site shall show WhatsApp and call actions to 0555449674 on every page. (دائم)
- REQ-001.2 — While the viewport is below 1024px, the site shall keep a fixed bottom bar with WhatsApp, call and quote actions from first paint. (حالة)
- REQ-001.3 — When the visitor submits the quote form with all four fields, the site shall open wa.me/966555449674 with a prefilled message containing them. (حدث)
- REQ-001.4 — If a quote field is empty on submit, then the site shall block submission and mark the field. (خطأ)
- REQ-001.5 — The site shall never publish the client's second phone number. (دائم)
## معايير القبول (قابلة للاختبار)
- [x] `npm run verify`: روابط `wa.me/966555449674` و`tel:+966555449674` في الرئيسية، والرقم الثاني غائب.
- [x] Playwright 2/12/2026: النموذج يرفض الفارغ ثم يفتح واتساب (measurements-v3.md).
- [ ] اختبار على جوال حقيقي بعد النشر.
## خارج النطاق
- إرسال النموذج إلى خادم/بريد؛ الحجز بالتقويم؛ الدفع.
