// نماذج المحتوى — كل نصوص الموقع في ملفات data/*.ts، والقوالب تقرأ منها فقط.
// مفاتيح الصور (image/gallery) تشير إلى PHOTOS في src/data/photos.ts (يولّده سكربت الصور).
export type Faq = { q: string; a: string };
export type Seo = { title: string; desc: string; h1: string }; // title ≤ 60 حرفاً، desc ≤ 155

export type ServiceSlug =
  | 'qahwajiin' | 'qahwajiyat' | 'taqm-rasmi' | 'kosha-qaat' | 'makatib-mukhayamat'
  | 'rukn-shaabi' | 'tumur-shokolata' | 'buffet-muqabbilat' | 'idda-dalal';

export type ServiceGroup = 'taqm' | 'tajhiz' | 'taqdimat';

export type Service = {
  slug: ServiceSlug;
  no: string;              // '01'…'09'
  group: ServiceGroup;     // مجموعة القائمة (الطاقم / التجهيز / التقديمات) — data/nav.ts
  navName: string;         // اسم قصير للقائمة والفوتر (≤ 22 حرفاً)
  name: string;            // الاسم في البطاقات والقائمة
  short: string;           // سطر واحد ≤ 90 حرفاً للبطاقة
  tags: string[];          // 3 وسوم قصيرة
  seo: Seo;
  keyword: string;         // الكلمة الأساسية الوحيدة للصفحة
  lede: string;            // فقرة الهيرو (سطران)
  intro: string[];         // 2–4 فقرات أصلية
  includes: { title: string; desc: string }[];       // 5–7 بنود «ماذا تشمل»
  options: { title: string; desc: string; fit: string }[]; // 3–4 خيارات/ترتيبات (زي، أحجام، أنواع)
  pricing: string[];       // 2–3 فقرات صادقة: كيف نحسب العدد والسعر (بلا أرقام أسعار)
  occasions: string[];     // مناسبات تناسبها (نص قصير لكل واحدة)
  related: ServiceSlug[];  // 3 خدمات مكملة
  faqs: Faq[];             // 4–6
  image: string;           // مفتاح صورة البطاقة/الهيرو
};

export type CitySlug = 'jeddah' | 'makkah' | 'riyadh' | 'taif' | 'sharqiya';
export type City = {
  slug: CitySlug;
  name: string;            // جدة
  seo: Seo;
  keyword: string;
  lede: string;
  local: string[];         // 3–5 فقرات محلية حقيقية خاصة بالمدينة (لا تُنسخ لمدينة أخرى)
  areas: string[];         // أحياء/مناطق معروفة
  venues: string[];        // أنواع أماكن المناسبات الشائعة هناك
  logistics: string[];     // الحجز المسبق، النقل، الإقامة…
  topServices: ServiceSlug[];
  faqs: Faq[];             // 3–5 خاصة بالمدينة
  nearby: CitySlug[];
  image: string;
};

export type Package = {
  id: string; name: string; fit: string; featured?: boolean;
  items: string[]; services: ServiceSlug[]; image: string;
};

/** صفحة خدمة×مدينة (round 1) — محتوى محلي حقيقي فقط؛ draft = noindex حتى الاعتماد. */
export type CityService = {
  city: CitySlug; service: ServiceSlug; draft?: boolean;
  seo: Seo; keyword: string; lede: string; pts: string[];
  local: string[]; areas: string[]; shotsCats: string[]; faqs: Faq[]; image: string;
};
