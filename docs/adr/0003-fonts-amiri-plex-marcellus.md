---
status: accepted
date: 2026-12-02
---
# 0003 — الخطوط: Amiri 700 + IBM Plex Sans Arabic + Marcellus
## السياق والمشكلة
خط عناوين فخم كلاسيكي، خط نص واضح صغيراً على الجوال، ولاتيني متباعد للتوقيع (KEIF ALSHUYUKH) كما في المراجع. كل الخطوط يجب أن تكون قابلة للاستضافة الذاتية.
## الخيارات
عناوين: Amiri، Reem Kufi، El Messiri، ثمانية (تجاري). نص: Noto Naskh (كيف الضيافة)، IBM Plex Sans Arabic، Readex Pro، Tajawal. لاتيني: Marcellus، Cormorant.
## القرار
- العناوين **Amiri 700** · النص **IBM Plex Sans Arabic 400/600** · اللاتيني **Marcellus**.
- woff2 مقلّصة (عربي + لاتيني أساسي + أرقام) في `site/public/fonts/` (~100KB الإجمالي)، `font-display: swap` مع خطوط احتياطية مضبوطة المقاسات (CLS = 0).
- استُبعد Reem Kufi (سيئ الشكل صغيراً)، وثمانية (ترخيصه يمنع الاستضافة)، وCairo/Tajawal/Almarai (منتشرة فتبدو قالباً جاهزاً).
## العواقب
- ✔ كلها SIL OFL 1.1؛ لا طلبات لـ Google Fonts.
- ✘ إضافة حروف خارج المجموعة المقلّصة تتطلب إعادة التقليص (runbooks/build.md).
