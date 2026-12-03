// بيانات الموقع الثابتة — مصدر واحد للاسم والرقم والعنوان (NAP) في كل الصفحات والبيانات المنظمة.
export const site = {
  name: 'كيف الشيوخ',
  fullName: 'كيف الشيوخ للضيافة والمناسبات',
  latinName: 'Keif Alshuyukh',
  url: 'https://keifshuyukh.com',
  phoneDisplay: '0555449674',
  phoneIntl: '+966555449674',
  waNumber: '966555449674',
  founded: 2001,
  parent: 'شركة ميقاف للأفراح والمناسبات',
  parentShort: 'ميقاف',
  cr: '4030328529',
  vat: '310279944400003',
  address: {
    street: '5005 شارع عبدالرحمن الخزاعي',
    district: 'حي المروة',
    city: 'جدة',
    region: 'منطقة مكة المكرمة',
    postal: '23545',
    country: 'SA',
  },
  handle: '@keifshuyukh',
} as const;

export function wa(text: string) {
  return `https://wa.me/${site.waNumber}?text=${encodeURIComponent(text)}`;
}

/** رسالة واتساب جاهزة باسم الخدمة/الصفحة + خانات التفاصيل. */
export const waBase = (subject: string) =>
  wa(`السلام عليكم، أرغب في عرض سعر لـ: ${subject}\nنوع المناسبة: \nالتاريخ: \nالمدينة: \nعدد الضيوف: `);

export const tel = `tel:${site.phoneIntl}`;
