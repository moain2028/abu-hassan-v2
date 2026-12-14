// llms.txt — a plain-text map for AI search / citation engines (GEO). Generated from the same data as the pages,
// so the name, numbers, URL, services and cities never drift.
import type { APIRoute } from 'astro';
import { SITE } from '../lib/site';
import { U, abs } from '../lib/routes';
import { SERVICES } from '../data/services';
import { CITIES, CITY_PAGES } from '../data/cities';
import { NISAI, OCCASIONS } from '../data/topics';

const A = SITE.address;
export const GET: APIRoute = () => {
  const lines = [
    `# ${SITE.fullName} (${SITE.nameEn})`,
    '',
    `> ${SITE.name} — ${SITE.sub}: شركة ضيافة مناسبات مقرها جدة، تعمل منذ ${SITE.since}. قهوجيين وصبابين رجال، وقهوجيات وصبابات للحفلات النسائية، وطاقم سعودي للفعاليات الرسمية، وكوش وتنسيق قاعات، وبوفيهات وتقديمات — وتخدم جدة ومكة المكرمة والطائف والرياض والمنطقة الشرقية.`,
    '',
    '## بيانات التواصل والمنشأة',
    `- الاسم: ${SITE.fullName} (${SITE.nameEn})`,
    `- الكيان القانوني: ${SITE.legalName} — سجل تجاري ${SITE.cr}، الرقم الضريبي ${SITE.vat}`,
    `- الموقع: ${SITE.url}/`,
    `- رقم الحجز (اتصال وواتساب): +${SITE.phoneIntl} (${SITE.phone})`,
    `- العنوان: ${A.street}، ${A.district}، ${A.city} ${A.postal}، المملكة العربية السعودية`,
    `- الحسابات: ${SITE.socials.map((s) => `${s.name} ${s.url}`).join(' · ')}`,
    '- نطاق الخدمة: جدة، مكة المكرمة، الطائف، الرياض، المنطقة الشرقية',
    '',
    '## الصفحات الرئيسية',
    `- [الرئيسية — شركة ضيافة جدة](${abs(U.home)})`,
    `- [خدمات الضيافة](${abs(U.services)})`,
    `- [أزياء القهوجيين والصبابات](${abs(U.uniforms)})`,
    `- [التقديمات: قهوة سعودية وشاي وتمور وحلا](${abs(U.offerings)})`,
    `- [حفل كامل: طاقم وكوش وبوفيه من جهة واحدة](${abs(U.hafl)})`,
    `- [أعمالنا — صور من مناسباتنا](${abs(U.works)})`,
    `- [جهات ورعاية خدمناها](${abs(U.partners)})`,
    `- [من نحن](${abs(U.about)})`,
    `- [الأسئلة الشائعة](${abs(U.faq)})`,
    `- [من نحن والتواصل وطلب عرض سعر](${abs(U.contact)})`,
    '',
    '## الخدمات',
    ...SERVICES.map((s) => `- [${s.name}](${abs(U.service(s.slug))})`),
    ...NISAI.map((t) => `- [${t.nav}](${abs(U.topic(t.slug, t.group))})`),
    '',
    '## المناسبات',
    `- [أعمالنا والمناسبات](${abs(U.occasions)})`,
    ...OCCASIONS.map((t) => `- [${t.nav}](${abs(U.topic(t.slug, t.group))})`),
    '',
    '## المدن',
    `- [المدن والمناطق التي نخدمها](${abs(U.cities)})`,
    ...CITIES.filter((c) => CITY_PAGES.includes(c.slug)).map((c) => `- [قهوجيين وصبابين في ${c.name}](${abs(U.cityPage(c.slug))})`),
    '',
  ];
  return new Response(lines.join('\n'), { headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
};
