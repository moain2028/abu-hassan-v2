// شركاء النجاح — شعارات رسمية من مصدر كل جهة (content/media/partners/جدول الشعارات الرسمية ومصادرها.md).
// round 3 (2026-12-14): خمس جهات محذوفة بطلب المالك (القائمة في docs/plan/round-3-migaaf-phase1-report.md)؛ وميقاف خارج الشبكة لأنها اسم الموقع.
// ⚠ بانتظار تأكيد العميل (أبو محسن) على القائمة وإذن العرض — STATUS.md. لإخفاء القسم: SHOW_PARTNERS = false.
export const SHOW_PARTNERS = true;
export type Partner = { slug: string; name: string; light: string; w: number; h: number; where: string; photo?: string };
export const PARTNERS: Partner[] = [
  { slug: 'roshn', name: 'مجموعة روشن', light: '/partners/roshn-light.svg', w: 208, h: 182, where: 'ضيافة في المقر والمكاتب' },
  { slug: 'effat-university', name: 'جامعة عفت', light: '/partners/effat-university-light.svg', w: 358, h: 486, where: 'ركن تراثي وطاقم استقبال', photo: 't173' },
  { slug: 'ministry-hajj-umrah', name: 'وزارة الحج والعمرة', light: '/partners/ministry-hajj-umrah-light.svg', w: 382, h: 117, where: 'جناح في مؤتمر ومعرض الحج' },
  { slug: 'saudia-hajj-umrah', name: 'السعودية للحج والعمرة', light: '/partners/saudia-hajj-umrah-light.svg', w: 289, h: 346, where: 'جناح في مؤتمر ومعرض الحج', photo: 't181' },
  { slug: 'perfection', name: 'بيرفكشن لتنظيم المؤتمرات', light: '/partners/perfection-light.webp', w: 700, h: 284, where: 'تجهيز فعالية' },
];
