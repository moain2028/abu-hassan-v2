---
id: REQ-002
status: approved
updated: 2026-12-03
---
# صفحات الخدمات التسع + فهرس الخدمات
## القصة
بصفتي باحثاً في جوجل عن «قهوجيين جدة» أو «كوش أعراس» أريد صفحة مخصصة للخدمة حتى أرى ما تشمله وأحجز مباشرة.
## المتطلبات (صيغة EARS)
- REQ-002.1 — The site shall provide one page per service at /services/{slug} for: qahwajiin، qahwajiyat، taqm-saudi، kosha-tazyin، shashat-truss، buffet-thabaeh، taqdimat، mutamarat-sharikat، afrah-milka، and an index at /services.
- REQ-002.2 — Each service page shall follow the template in 04-plan-sitemap-ux.md §5 and contain at least 700 words of original Arabic text.
- REQ-002.3 — Each service page shall emit Service, BreadcrumbList and FAQPage JSON-LD.
- REQ-002.4 — When the visitor taps WhatsApp on a service page, the prefilled message shall name that service.
- REQ-002.5 — Each service page shall link to three complementary services and /hafl-kamil.
## معايير القبول (قابلة للاختبار)
- [ ] `npm run verify` بلا تحذيرات لمسارات /services.
- [ ] Lighthouse جوال ≥ 95/100/100/100 لكل صفحة.
- [ ] Rich Results Test يقبل Service وFAQ.
- [ ] لا جملة منسوخة من keifaldiafa.com.
## خارج النطاق
- صفحات خدمة×مدينة (المرحلة 2).
