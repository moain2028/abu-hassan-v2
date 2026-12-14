// خريطة التنقل — تُبنى كلها من ملفات البيانات: خدمة أو مدينة جديدة = سطر في services.ts / cities.ts
// فتظهر تلقائياً في الهيدر والقائمة المنسدلة وقائمة الجوال والفوتر وsitemap. (docs/design/sitemap-and-navigation.md)
import { SERVICES } from './services';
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

/** الشريط العلوي = كل الصفحات الأساسية (ملاحظة super.moain 14437606 #16): على الكمبيوتر صف أفقي كامل، وعلى الجوال
 *  نفس الترتيب في درج 50%. المدن وخدمة×مدينة صفحات فهرسة ثانوية: الفوتر + روابط سياقية فقط. (ADR-0015) */
// round 3 (2026-12-14, Tayf structure): six core pages, visible as a pill on EVERY screen (phone included).
// round 4 (owner voice 14-12): «تواصل» merged into «من نحن»; المناسبات live inside «أعمالنا»; the sheet holds sub-items only.
export const TOP_NAV = [
  { href: U.home, label: 'الرئيسية' },
  { href: U.services, label: 'الخدمات' },
  { href: U.uniforms, label: 'الأزياء' },
  { href: U.offerings, label: 'التقديمات' },
  { href: U.works, label: 'أعمالنا' },
  { href: U.about, label: 'من نحن' },
];

export const isCurrent = (href: string, path: string) => (href === '/' ? path === '/' : !href.includes('#') && path.startsWith(href));
