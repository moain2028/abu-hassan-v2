---
status: accepted
date: 2026-12-02
---
# 0002 — الاستضافة على Cloudflare Pages
## السياق والمشكلة
الاستضافة والدومين علينا ضمن السعر المتفق؛ نحتاج تكلفة شبه صفرية وسرعة داخل السعودية وHTTPS تلقائي.
## الخيارات
1. Cloudflare Pages 2. Netlify 3. Vercel 4. استضافة مشتركة (cPanel)
## القرار
Cloudflare Pages: مجاني، نقاط CDN في جدة والرياض والدمام، HTTPS وHTTP/3 تلقائي، رؤوس عبر `site/public/_headers`. الدومين عبر Cloudflare Registrar (بسعر التكلفة) باسم العميل. البريد عبر Cloudflare Email Routing.
## العواقب
- ✔ لا تكلفة استضافة؛ نشر من git أو `wrangler pages deploy`.
- ✘ حد 25MB للملف الواحد و20,000 ملف — لا فيديو كبير داخل الموقع (يُستضاف خارجياً أو يُضغط).
- ✘ يحتاج حساب Cloudflare (لم يُنشأ بعد — STATUS).
