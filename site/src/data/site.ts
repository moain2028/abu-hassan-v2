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
  cr: '4030328529',
  vat: '310279944400003',
  address: {
    street: '5005 شارع عبدالرحمن الخزاعي',
    district: 'حي المروة',
    city: 'جدة',
    postal: '23545',
    country: 'SA',
  },
  handle: '@keifshuyukh',
  cities: [
    { slug: 'jeddah', name: 'جدة', note: 'المقر الرئيسي' },
    { slug: 'makkah', name: 'مكة المكرمة', note: 'خلال ساعة من جدة' },
    { slug: 'riyadh', name: 'الرياض', note: 'حيث بدأنا عام 2001' },
    { slug: 'taif', name: 'الطائف', note: 'مناسبات الصيف والمصايف' },
    { slug: 'sharqiya', name: 'المنطقة الشرقية', note: 'الدمام والخبر والظهران' },
  ],
} as const;

export function wa(text: string) {
  return `https://wa.me/${site.waNumber}?text=${encodeURIComponent(text)}`;
}

export const waBase = (subject: string) =>
  wa(`السلام عليكم، أرغب في عرض سعر لـ: ${subject}\nنوع المناسبة: \nالتاريخ: \nالمدينة: \nعدد الضيوف: `);
