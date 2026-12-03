// دوال البيانات المنظمة (JSON-LD). كل الصفحات تضيف عقدها إلى @graph واحد في Base.astro.
import { site } from '../data/site';
import type { Faq } from '../data/types';

export const abs = (p: string) => new URL(p, site.url).toString();
export const ID = { business: `${site.url}/#business`, org: `${site.url}/#org`, site: `${site.url}/#website` };

const cities = ['جدة', 'مكة المكرمة', 'الرياض', 'الطائف', 'المنطقة الشرقية'];

/** العقد الثابتة في كل صفحة: المنشأة المحلية + الشركة الأم + الموقع. */
export const baseGraph = () => [
  {
    '@type': ['LocalBusiness', 'FoodService'],
    '@id': ID.business,
    name: site.fullName,
    alternateName: [site.name, site.latinName],
    url: site.url,
    logo: abs('/brand/ks-full-original.svg'),
    image: abs('/og/og-default.jpg'),
    telephone: site.phoneIntl,
    foundingDate: String(site.founded),
    priceRange: '$$',
    knowsLanguage: 'ar',
    address: {
      '@type': 'PostalAddress',
      streetAddress: site.address.street,
      addressLocality: site.address.city,
      addressRegion: site.address.region,
      postalCode: site.address.postal,
      addressCountry: site.address.country,
    },
    areaServed: cities.map((name) => ({ '@type': 'City', name })),
    knowsAbout: ['القهوة السعودية', 'ضيافة المناسبات', 'قهوجيين وصبابين', 'كوش الأفراح', 'الركن الشعبي', 'البوفيهات'],
    contactPoint: { '@type': 'ContactPoint', telephone: site.phoneIntl, contactType: 'reservations', availableLanguage: 'ar' },
    parentOrganization: { '@id': ID.org },
  },
  {
    '@type': 'Organization',
    '@id': ID.org,
    name: site.parent,
    vatID: site.vat,
    identifier: [
      { '@type': 'PropertyValue', propertyID: 'CR', name: 'السجل التجاري', value: site.cr },
      { '@type': 'PropertyValue', propertyID: 'VAT', name: 'الرقم الضريبي', value: site.vat },
    ],
    address: { '@type': 'PostalAddress', addressLocality: site.address.city, addressCountry: site.address.country },
    subOrganization: { '@id': ID.business },
  },
  { '@type': 'WebSite', '@id': ID.site, url: site.url, name: site.fullName, inLanguage: 'ar-SA', publisher: { '@id': ID.business } },
];

export const crumbsLd = (items: { name: string; path: string }[]) => ({
  '@type': 'BreadcrumbList',
  itemListElement: items.map((c, i) => ({ '@type': 'ListItem', position: i + 1, name: c.name, item: abs(c.path) })),
});

export const faqLd = (faqs: readonly Faq[]) => ({
  '@type': 'FAQPage',
  mainEntity: faqs.map((f) => ({ '@type': 'Question', name: f.q, acceptedAnswer: { '@type': 'Answer', text: f.a } })),
});

export const serviceLd = (o: { name: string; desc: string; path: string; image?: string; area?: string[] }) => ({
  '@type': 'Service',
  '@id': `${abs(o.path)}#service`,
  name: o.name,
  serviceType: o.name,
  description: o.desc,
  url: abs(o.path),
  ...(o.image ? { image: abs(o.image) } : {}),
  provider: { '@id': ID.business },
  areaServed: (o.area ?? cities).map((name) => ({ '@type': 'City', name })),
  availableChannel: { '@type': 'ServiceChannel', servicePhone: site.phoneIntl, serviceUrl: abs('/contact') },
});

export const webPageLd = (o: { path: string; title: string; desc: string; image?: string; type?: string }) => ({
  '@type': o.type ?? 'WebPage',
  '@id': `${abs(o.path)}#webpage`,
  url: abs(o.path),
  name: o.title,
  description: o.desc,
  inLanguage: 'ar-SA',
  isPartOf: { '@id': ID.site },
  about: { '@id': ID.business },
  ...(o.image ? { primaryImageOfPage: { '@type': 'ImageObject', url: abs(o.image) } } : {}),
});
