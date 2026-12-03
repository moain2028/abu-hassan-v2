# Lighthouse — الموقع الكامل (2026-12-03)
قياس محلي فعلي: Lighthouse 13.7 على `serve` (المعاينة pm2 على 4321)، Chrome headless، الجوال = محاكاة Moto G Power + 4G بطيء (الافتراضي)، الكمبيوتر = `--preset=desktop`. آخر تشغيل لكل صفحة هو المعتمد (الأرقام تتذبذب ±3 بين التشغيلات في الأداء).
- 404 = SEO 69 **مقصود**: `noindex` (Lighthouse يخصم على noindex).
- لم يُقس على الدومين النهائي (Cloudflare) بعد — يُعاد عبر pagespeed.web.dev بعد النشر.

| الجهاز | الصفحة | الأداء | الوصول | الممارسات | SEO | LCP | CLS | TBT |
|---|---|---|---|---|---|---|---|---|
| desktop | /cities/jeddah | 100 | 100 | 100 | 100 | 0.5 s | 0 | 0 ms |
| desktop | / | 100 | 100 | 100 | 100 | 0.6 s | 0 | 0 ms |
| desktop | /portfolio | 100 | 100 | 100 | 100 | 0.6 s | 0 | 0 ms |
| desktop | /services/qahwajiin | 100 | 100 | 100 | 100 | 0.4 s | 0 | 0 ms |
| mobile | /404 | 100 | 100 | 100 | 69 | 1.5 s | 0 | 40 ms |
| mobile | /about | 100 | 100 | 100 | 100 | 1.9 s | 0 | 20 ms |
| mobile | /cities | 100 | 100 | 100 | 100 | 1.8 s | 0 | 0 ms |
| mobile | /cities/jeddah | 100 | 100 | 100 | 100 | 1.8 s | 0 | 0 ms |
| mobile | /cities/riyadh | 99 | 100 | 100 | 100 | 2.0 s | 0 | 0 ms |
| mobile | /contact | 100 | 100 | 100 | 100 | 0.9 s | 0 | 0 ms |
| mobile | /faq | 100 | 100 | 100 | 100 | 0.8 s | 0 | 30 ms |
| mobile | /hafl-kamil | 97 | 100 | 100 | 100 | 2.6 s | 0 | 10 ms |
| mobile | / | 96 | 100 | 100 | 100 | 2.1 s | 0 | 200 ms |
| mobile | /links | 100 | 100 | 100 | 100 | 1.4 s | 0 | 0 ms |
| mobile | /partners | 100 | 100 | 100 | 100 | 1.7 s | 0 | 10 ms |
| mobile | /portfolio | 99 | 100 | 100 | 100 | 2.0 s | 0 | 0 ms |
| mobile | /privacy | 100 | 100 | 100 | 100 | 0.9 s | 0 | 10 ms |
| mobile | /services | 100 | 100 | 100 | 100 | 1.9 s | 0 | 0 ms |
| mobile | /services/kosha-qaat | 99 | 100 | 100 | 100 | 1.9 s | 0 | 110 ms |
| mobile | /services/qahwajiin | 100 | 100 | 100 | 100 | 1.7 s | 0 | 10 ms |
