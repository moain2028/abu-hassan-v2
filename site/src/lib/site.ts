// بيانات الموقع الثابتة — مصدر واحد للاسم والرقم والعنوان (NAP) في كل الصفحات والبيانات المنظمة.
// رقم الحجز الرسمي وحده (ADR-0008)؛ الرقم الثاني لا يُنشر أبداً.
export const SITE = {
  name: 'كيف الشيوخ',
  fullName: 'كيف الشيوخ للضيافة والمناسبات',
  nameEn: 'Keif Alshuyukh',
  url: 'https://keifshuyukh.com',
  phone: '0555449674',
  phoneIntl: '966555449674',
  since: 2001,
  parent: 'شركة ميقاف للأفراح والمناسبات',
  parentShort: 'ميقاف',
  cr: '4030328529',
  vat: '310279944400003',
  address: { street: '5005 شارع عبدالرحمن الخزاعي', district: 'حي المروة', city: 'جدة', region: 'منطقة مكة المكرمة', postal: '23545', country: 'SA' },
  geo: { lat: 21.6105, lng: 39.2136 },
  handle: '@keifshuyukh',
  /** الحسابات الرسمية — كلها باسم واحد keifshuyukh مطابق للدومين (ملاحظة #17).
   *  ⚠ افتراض: الحسابات تُنشأ بهذا الاسم؛ حتى يؤكد العميل إنشاءها تبقى الروابط هنا وحدها مصدر الحقيقة. */
  socials: [
    { id: 'insta', name: 'إنستغرام', url: 'https://instagram.com/keifshuyukh' },
    { id: 'x', name: 'إكس', url: 'https://x.com/keifshuyukh' },
    { id: 'snap', name: 'سناب شات', url: 'https://snapchat.com/add/keifshuyukh' },
    { id: 'tiktok', name: 'تيك توك', url: 'https://www.tiktok.com/@keifshuyukh' },
  ],
  hq: 'jeddah',
} as const;

export const WA_DEFAULT =
  'السلام عليكم، أبي عرض سعر لضيافة مناسبة من كيف الشيوخ.\nنوع المناسبة: \nالمدينة: \nالتاريخ: \nعدد الضيوف التقريبي: ';

export const waLink = (text: string = WA_DEFAULT) =>
  `https://wa.me/${SITE.phoneIntl}?text=${encodeURIComponent(text)}`;

export const telLink = `tel:+${SITE.phoneIntl}`;
