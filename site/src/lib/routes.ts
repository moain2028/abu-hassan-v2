// خريطة الروابط + بناة JSON-LD للصفحات الداخلية (مكان واحد حتى لا تنكسر الروابط).
// المخطط موثق في docs/design/sitemap-and-navigation.md:
//   /services/{slug}/ · /uniforms/ · /offerings/ · /cities/{slug}/ · /cities/{city}/{service}/ · /hafl-kamil/ · /portfolio/ · /partners/ · /about/ · /faq/ · /contact/
import { SITE } from './site';
import { CITY_LL } from './maps';
import { CITY_PAGES } from '../data/cities';
import type { Faq } from '../data/types';

export const U = {
  home: '/',
  services: '/services/',
  service: (s: string) => `/services/${s}/`,
  cities: '/cities/',
  city: (s: string) => (CITY_PAGES.includes(s) ? `/cities/${s}/` : `/cities/#${s}`),
  cityPage: (s: string) => `/cities/${s}/`,
  cityService: (c: string, s: string) => `/cities/${c}/${s}/`,
  uniforms: '/uniforms/',
  offerings: '/offerings/',
  hafl: '/hafl-kamil/',
  works: '/portfolio/',
  partners: '/partners/',
  about: '/about/',
  faq: '/faq/',
  /** round 4: «تواصل» merged into «من نحن» — /contact/ 301 → /about/ (public/_redirects) */
  contact: '/about/#contact',
  privacy: '/privacy/',
  terms: '/terms/',
  links: '/links/',
  /** round 4: المناسبات live inside «أعمالنا» — /occasions/ 301 → /portfolio/#occasions; each /occasions/{slug}/ page stays */
  occasions: '/portfolio/#occasions',
  /** صفحات تقرير 04: الخدمات النسائية تحت /services/ والمناسبات السبع تحت /occasions/ */
  topic: (slug: string, group: 'nisai' | 'occasion') => (group === 'occasion' ? `/occasions/${slug}/` : `/services/${slug}/`),
} as const;

export type Crumb = { name: string; href: string };
export const HOME_CRUMB: Crumb = { name: 'الرئيسية', href: '/' };

export const abs = (p: string) => new URL(p, SITE.url).href;

/** Licensable-image fields (Google Search Central) — same values are embedded as XMP in built photos (scripts/embed-image-rights.mjs). */
export const IMAGE_RIGHTS = {
  creator: { '@type': 'Organization', name: SITE.fullName, legalName: SITE.legalName },
  creditText: `${SITE.fullName} — جدة`,
  copyrightNotice: `© ${SITE.fullName}. جميع الحقوق محفوظة.`,
  license: `${SITE.url}/privacy/#image-rights`,
  acquireLicensePage: `${SITE.url}/about/`,
} as const;

export const imageObjectLd = (o: { url: string; id?: string; caption?: string; width?: number; height?: number }) => {
  const u = abs(o.url);
  return {
    '@type': 'ImageObject',
    ...(o.id ? { '@id': o.id } : {}),
    url: u, contentUrl: u,
    ...(o.caption ? { caption: o.caption } : {}),
    ...(o.width ? { width: o.width } : {}),
    ...(o.height ? { height: o.height } : {}),
    ...IMAGE_RIGHTS,
  };
};

export const crumbsLd = (c: Crumb[]) => ({
  '@type': 'BreadcrumbList',
  itemListElement: c.map((x, i) => ({ '@type': 'ListItem', position: i + 1, name: x.name, item: abs(x.href) })),
});

export const faqLd = (faqs: Faq[]) =>
  faqs.length
    ? { '@type': 'FAQPage', mainEntity: faqs.map((f) => ({ '@type': 'Question', name: f.q, acceptedAnswer: { '@type': 'Answer', text: f.a } })) }
    : null;

export const serviceLd = (o: { name: string; desc: string; path: string; areas: string[]; type?: string; image?: string }) => ({
  '@type': 'Service',
  name: o.name,
  description: o.desc,
  serviceType: o.type ?? o.name,
  url: abs(o.path),
  ...(o.image ? { image: abs(o.image) } : {}),
  provider: { '@id': `${SITE.url}/#business` },
  areaServed: o.areas.map((n) => ({ '@type': 'City', name: n })),
});

/** Straight-line distance (km) between two city slugs, haversine on WGS84 centres (default: from the Jeddah HQ). */
export const km = (a: string, b: string = SITE.hq) => {
  const p = CITY_LL[a], q = CITY_LL[b];
  if (!p || !q) return 0;
  const r = Math.PI / 180, dLat = (q[1] - p[1]) * r, dLon = (q[0] - p[0]) * r;
  const h = Math.sin(dLat / 2) ** 2 + Math.cos(p[1] * r) * Math.cos(q[1] * r) * Math.sin(dLon / 2) ** 2;
  return Math.round(2 * 6371 * Math.asin(Math.sqrt(h)));
};

/** WhatsApp message prefilled with the page topic. */
export const waMsg = (topic: string, city?: string) =>
  `السلام عليكم، أبي عرض سعر لـ«${topic}» من شركة ميقاف للمناسبات.\nالمدينة/الحي: ${city ?? ''}\nالتاريخ: \nعدد الضيوف التقريبي: \nرجال / نساء: `;
