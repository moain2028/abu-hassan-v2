// خريطة التنقل — تُبنى كلها من ملفات البيانات: خدمة أو مدينة جديدة = سطر في services.ts / cities.ts
// فتظهر تلقائياً في الهيدر والقائمة المنسدلة وقائمة الجوال والفوتر وsitemap. (docs/design/sitemap-and-navigation.md)
import { SERVICES } from './services';
import { CITIES } from './cities';
import { U } from '../lib/routes';
import type { ServiceGroup } from './types';

export const GROUPS: { id: ServiceGroup; t: string; s: string }[] = [
  { id: 'taqm', t: 'الطاقم', s: 'رجال ونساء وطاقم رسمي' },
  { id: 'tajhiz', t: 'التجهيز والتنسيق', s: 'كوش وقاعات ومخيمات وعُدّة' },
  { id: 'taqdimat', t: 'التقديمات', s: 'شعبي وبوفيه وتمور' },
];

export const SERVICE_GROUPS = GROUPS.map((g) => ({
  ...g,
  items: SERVICES.filter((s) => s.group === g.id).map((s) => ({ href: U.service(s.slug), t: s.navName, slug: s.slug, img: s.image })),
}));

/** الشريط العلوي (منطق كيف الضيافة مبسّط): 7 روابط لصفحات حقيقية — الخدمة ← صفحتها مباشرة من «خدماتنا». */
export const TOP_NAV = [
  { href: U.home, label: 'الرئيسية' },
  { href: U.services, label: 'خدماتنا' },
  { href: U.hafl, label: 'حفل كامل' },
  { href: U.works, label: 'أعمالنا' },
  { href: U.cities, label: 'المدن' },
  { href: U.about, label: 'من نحن' },
  { href: U.contact, label: 'تواصل' },
];

/** الورقة الكاملة (زر القائمة): كل صفحة على بعد نقرتين. */
export const SHEET = [
  { t: 'خدماتنا', items: SERVICES.map((s) => ({ href: U.service(s.slug), t: s.navName })) },
  { t: 'المدن', items: CITIES.map((c) => ({ href: U.city(c.slug), t: c.slug === 'jeddah' ? `${c.name} (المقر)` : c.name })) },
  { t: 'عن كيف الشيوخ', items: [
    { href: U.about, t: 'قصتنا منذ 2001' }, { href: U.partners, t: 'شركاء النجاح' }, { href: U.faq, t: 'الأسئلة الشائعة' },
    { href: U.hafl, t: 'باقات حفل كامل' }, { href: U.works, t: 'معرض أعمالنا' }, { href: U.contact, t: 'تواصل وعرض سعر' },
  ] },
];

export const isCurrent = (href: string, path: string) => (href === '/' ? path === '/' : !href.includes('#') && path.startsWith(href));
