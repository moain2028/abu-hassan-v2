// بيانات الموقع الثابتة — مصدر واحد للاسم والأرقام والعنوان (NAP) في كل الصفحات والبيانات المنظمة.
// الهوية (الجولة 3، 2026-12-14): «شركة ميقاف للمناسبات — ضيافة الشيوخ».
// الأرقام (ADR-0016): كل زر واتساب/اتصال = رقم أبو محسن (phone). رقم الشركة (companyPhone) في كتلة بيانات الشركة
// بالفوتر وعقدة Organization فقط — لا يُستخدم في أي زر.
import { SITE_URL } from '../../site.config.mjs';

export const SITE = {
  /** الاسم القصير الظاهر (الهيدر، العناوين، الرسائل) */
  name: 'شركة ميقاف للمناسبات',
  /** السطر الذهبي البارز تحت الاسم */
  sub: 'ضيافة الشيوخ',
  /** الاسم الكامل للعرض والبيانات المنظمة */
  fullName: 'شركة ميقاف للمناسبات — ضيافة الشيوخ',
  /** الكيان القانوني المسجل */
  legalName: 'شركة ميقاف للأفراح والمناسبات',
  nameEn: 'Migaaf Events',
  url: SITE_URL,
  phone: '0555449674',
  phoneIntl: '966555449674',
  companyPhone: '0560677731',
  companyPhoneIntl: '966560677731',
  since: 2001,
  cr: '4030328529',
  vat: '310279944400003',
  address: { street: '5005 شارع عبدالرحمن الخزاعي', district: 'حي المروة', city: 'جدة', region: 'منطقة مكة المكرمة', postal: '23545', country: 'SA' },
  geo: { lat: 21.6105, lng: 39.2136 },
  /** الحسابات الرسمية (من المالك 2026-12-14) */
  socials: [
    { id: 'insta', name: 'إنستغرام', handle: '@cooffeka4k', url: 'https://www.instagram.com/cooffeka4k' },
    { id: 'tiktok', name: 'تيك توك', handle: '@coffeehowtheshewk12', url: 'https://www.tiktok.com/@coffeehowtheshewk12' },
    { id: 'x', name: 'إكس', handle: '@5mohvk', url: 'https://x.com/5mohvk' },
    { id: 'snap', name: 'سناب شات', handle: 'سناب شات', url: 'https://snapchat.com/t/cWibPjy9' },
  ],
  /** حساب إكس لبطاقات تويتر */
  xHandle: '@5mohvk',
  hq: 'jeddah',
} as const;

export const WA_DEFAULT =
  'السلام عليكم، أبي عرض سعر لضيافة مناسبة من شركة ميقاف للمناسبات.\nنوع المناسبة: \nالمدينة: \nالتاريخ: \nعدد الضيوف التقريبي: ';

export const waLink = (text: string = WA_DEFAULT) =>
  `https://wa.me/${SITE.phoneIntl}?text=${encodeURIComponent(text)}`;

export const telLink = `tel:+${SITE.phoneIntl}`;
