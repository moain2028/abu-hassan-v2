// شركاء النجاح — شعارات رسمية من مصدر كل جهة (content/media/partners/جدول الشعارات الرسمية ومصادرها.md).
// ⚠ بانتظار تأكيد العميل (أبو محسن) على القائمة وإذن العرض — STATUS.md. لإخفاء القسم: SHOW_PARTNERS = false.
export const SHOW_PARTNERS = true;
export type Partner = { slug: string; name: string; light: string; w: number; h: number; where: string; photo?: string };
export const PARTNERS: Partner[] = [
  { slug: 'savola', name: 'صافولا للأغذية', light: '/partners/savola-light.svg', w: 1168, h: 522, where: 'ضيافة استقبال في المقر', photo: 't136' },
  { slug: 'roshn', name: 'مجموعة روشن', light: '/partners/roshn-light.svg', w: 208, h: 182, where: 'ضيافة في المقر والمكاتب' },
  { slug: 'effat-university', name: 'جامعة عفت', light: '/partners/effat-university-light.svg', w: 358, h: 486, where: 'ركن تراثي وطاقم استقبال', photo: 't173' },
  { slug: 'casablanca', name: 'الدار البيضاء للخدمات الفندقية', light: '/partners/casablanca-light.webp', w: 954, h: 154, where: 'ضيافة استقبال في المقر', photo: 't162' },
  { slug: 'ministry-hajj-umrah', name: 'وزارة الحج والعمرة', light: '/partners/ministry-hajj-umrah-light.svg', w: 382, h: 117, where: 'جناح في مؤتمر ومعرض الحج' },
  { slug: 'ashraqat', name: 'أشرقت', light: '/partners/ashraqat-light.webp', w: 548, h: 600, where: 'جناح في مؤتمر ومعرض الحج' },
  { slug: 'saudia-hajj-umrah', name: 'السعودية للحج والعمرة', light: '/partners/saudia-hajj-umrah-light.svg', w: 289, h: 346, where: 'جناح في مؤتمر ومعرض الحج', photo: 't181' },
  { slug: 'rehlat-wa-manafe', name: 'رحلات ومنافع', light: '/partners/rehlat-wa-manafe-light.svg', w: 69, h: 42, where: 'جناح في مؤتمر ومعرض الحج', photo: 't180' },
  { slug: 'gadreen', name: 'قادرين', light: '/partners/gadreen-light.svg', w: 4821, h: 2773, where: 'جناح في مؤتمر ومعرض الحج' },
  { slug: 'perfection', name: 'بيرفكشن لتنظيم المؤتمرات', light: '/partners/perfection-light.webp', w: 700, h: 284, where: 'تجهيز فعالية' },
];
