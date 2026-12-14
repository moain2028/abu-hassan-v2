// صور توضيحية مولّدة (قرار المالك round 3، 2026-12-14: «اعتمد صور الذكاء الاصطناعي لما لا صور حقيقية له»).
// flags: ['ai'] → لا تدخل «أعمالنا» ولا الشرائط العامة (isWork)، وتُوسم «صورة توضيحية» حيث تظهر، وتحمل DigitalSourceType
// = trainedAlgorithmicMedia في XMP (scripts/embed-image-rights.mjs). تُستبدل بصور حقيقية عند توفرها.
import type { ImageMetadata } from 'astro';
import g_bisht from '../assets/photos/gen-bisht-black-gold-trim-golden-dallah-majlis.jpg';
import g_safarjia from '../assets/photos/gen-safarjia-banquet-waiters-silver-platters-wedding-hall.jpg';
import g_aza from '../assets/photos/gen-condolence-majlis-golden-dallah-dates-water.jpg';
import g_cleanup from '../assets/photos/gen-post-event-hall-cleanup-crew-trays-crates.jpg';
import g_greentea from '../assets/photos/gen-green-tea-mint-glasses-gold-tray.jpg';
import g_blacktea from '../assets/photos/gen-black-tea-istikana-silver-tray-sugar.jpg';
import g_nescafe from '../assets/photos/gen-nescafe-latte-gold-rim-cups-chocolates.jpg';
import type { V2Cat } from './photos-v2';
type G = { src: ImageMetadata; alt: string; cat: V2Cat; title: string; focal: string; orient: 'h' | 'v' | 's'; score: number; hero: boolean; flags: readonly string[] };
export const PHOTOS_GEN = {
  gbisht: { src: g_bisht, alt: 'مضيف سعودي بالبشت الأسود المطرز بالذهبي يصب القهوة السعودية من دلة ذهبية في مجلس فاخر', cat: 'qahwajiin', title: 'البشت الأسود المطرز بالذهبي', focal: '50% 30%', orient: 'v', score: 3.6, hero: false, flags: ['ai'] },
  gsafarjia: { src: g_safarjia, alt: 'سفرجية بالصديري الأسود المطرز والقفازات البيضاء يقدمون الأطباق المغطاة في قاعة أفراح فاخرة', cat: 'buffet', title: 'السفرجية وتقديم الولائم', focal: '50% 35%', orient: 'v', score: 3.6, hero: false, flags: ['ai'] },
  gaza: { src: g_aza, alt: 'مجلس عزاء هادئ بدلال القهوة السعودية الذهبية والتمر والمياه ومضيف بالثوب الأبيض', cat: 'qahwajiin', title: 'ضيافة مجلس العزاء', focal: '50% 35%', orient: 'v', score: 3.6, hero: false, flags: ['ai'] },
  gcleanup: { src: g_cleanup, alt: 'طاقم ترتيب يجمع الصواني والبيالات في صناديق وينظف ممر قاعة الأفراح بعد انتهاء الحفل', cat: 'kosha', title: 'ترتيب القاعة بعد الحفل', focal: '50% 50%', orient: 'v', score: 3.6, hero: false, flags: ['ai'] },
  ggreentea: { src: g_greentea, alt: 'بيالات الشاي الأخضر بأوراق النعناع الطازج على صينية ذهبية مع إبريق زجاجي', cat: 'mashrubat', title: 'الشاي الأخضر بالنعناع', focal: '50% 50%', orient: 'v', score: 3.6, hero: false, flags: ['ai'] },
  gblacktea: { src: g_blacktea, alt: 'شاي أسود في استكانات زجاجية بحواف ذهبية على صينية فضية مع مكعبات السكر', cat: 'mashrubat', title: 'الشاي الأسود في الاستكانات', focal: '50% 50%', orient: 'v', score: 3.6, hero: false, flags: ['ai'] },
  gnescafe: { src: g_nescafe, alt: 'فناجين نسكافيه بالحليب بحواف ذهبية على صينية ذهبية مع شوكولاتة تقدمها مضيفة بقفازات بيضاء', cat: 'mashrubat', title: 'النسكافيه بالحليب', focal: '50% 55%', orient: 'v', score: 3.6, hero: false, flags: ['ai'] },
} satisfies Record<string, G>;
