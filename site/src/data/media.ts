// تجمع طبقة العرض الصور المستوردة والاختيارات الجديدة دون تغيير ملفات الأرشيف.
import { PHOTOS as P1, type Photo } from './photos';
import { PHOTOS_V2, type V2Cat } from './photos-v2';
import { HOSPITALITY } from './hospitality';

export type PhotoCat = V2Cat;
export type AnyPhoto = Omit<Photo, 'cat'> & { cat: PhotoCat; flags?: readonly string[] };
export const PHOTOS = {
  ...P1, ...PHOTOS_V2, ...HOSPITALITY,
  // الاسم من المرجع الذي زوّدنا به صاحب الصورة.
  w729898: {
    ...PHOTOS_V2.w729898,
    title: 'أبو محسن مع الأمير عبدالعزيز بن تركي الفيصل',
    alt: 'صورة تذكارية لأبي محسن مع الأمير عبدالعزيز بن تركي الفيصل',
  },
} as Record<keyof typeof P1 | keyof typeof PHOTOS_V2 | keyof typeof HOSPITALITY, AnyPhoto>;
/** صورة توضيحية مولّدة (لا يوجد حالياً — قرار المالك: صور الموقع كلها من أرشيفه). */
export const isAi = (k: string) => !!(PHOTOS as Record<string, AnyPhoto>)[k]?.flags?.includes('ai');
/** round 4 (owner + Gemini audit): never DISPLAY phone-bar screenshots, overlays/watermarks, old-logo shots, copies,
 *  rotated/blurred frames, stock or AI-suspect images. Files stay in the repo; they just never render. */
const HIDE_FLAGS = ['phone_bars', 'text_overlay', 'watermark', 'old_logo', 'competitor_frame', 'duplicate', 'ai_suspect', 'stock', 'blur', 'dark'];
const alternateCrops = ['t047','w062bef','wcd769e','w5a8534','wa7c040','w09d19c','w1e60ac','wb2432a','w7f8445','w5043a0','w06d5d4','w313787','wbec7b5','w31fc98','w9e4ef4'] satisfies (keyof typeof PHOTOS)[];
const HIDE_KEYS: string[] = ['w29ac06', 't176', ...alternateCrops];
export const isHidden = (k: string) => HIDE_KEYS.includes(k) || !!(PHOTOS as Record<string, AnyPhoto>)[k]?.flags?.some((f) => HIDE_FLAGS.includes(f));
export type PhotoKey = keyof typeof PHOTOS;
// اختيارات المعرض بعد مراجعة المصغرات وإطارات العرض.
// الأولوية لوضوح الخدمة والزي والإضاءة. اللقطات المتقاربة أو الضعيفة تبقى متاحة في النهاية.
const highlights: PhotoKey[] = [
  't150', 'wba1979', 't013', 'wa3d4b0', 'w5fff12', 't127', 'w60d63a', 'w094311',
  't166', 'ivoryDallah', 't011', 'w07add2', 'w920b37', 'w8b18d6', 'w986636', 'wee7fad',
  'silverCart', 'ivoryBelt',
  't020', 'w666683', 't111', 't014', 'w0eb778', 't038', 'w8e8f18', 'w99dfa5',
  'w1a9b41', 't194', 'w5f448e', 't196', 't023', 't045', 'w6f1715',
  'w528145', 'wf84ffa', 'w6e2648', 'wab5f06', 'lacePour', 'teaRose',
];
const late = new Set<PhotoKey>([
  'w3889ec', 'w1a3ae7', // لقطة شاشة باسم حساب، ومجلس في وسطه جزء مموّه
  'w463f8d', 'w229bc8', 'wa09d0a', 'wf4dac1', 't181', 't179', 'w65b8eb',
  'w292db0', 'wb8fbf0', 't031', 'w9698d6', 'wf6b0a5', 'wdfcef2', 'v142',
  't091', 't067', 'w7f6806', 'w7bc71b', 'w14e395', 'w343bab', 'w0b004f',
  'we42a65', 'w60c43a', 'w331b1c', 'wba62ec', 'w78b51f', 'wbadff7', 'w729898',
]);
const priority = new Map(highlights.map((key, i) => [key, highlights.length - i]));
export const photoTier = (k: PhotoKey) => late.has(k) ? 0 : priority.has(k) ? 3 : PHOTOS[k].score >= 4 ? 2 : 1;
export const comparePhotos = (a: PhotoKey, b: PhotoKey) =>
  photoTier(b) - photoTier(a) || (priority.get(b) ?? 0) - (priority.get(a) ?? 0) || PHOTOS[b].score - PHOTOS[a].score;
/** صور الأعمال (بدون التوثيق وكبار الشخصيات — لهما أقسامهما). */
export const isWork = (k: string) => Object.hasOwn(PHOTOS, k) && !isAi(k) && !isHidden(k) && !['tawthiq', 'vip'].includes((PHOTOS as Record<string, AnyPhoto>)[k]?.cat);
export const photosByCat = (c: PhotoCat): PhotoKey[] =>
  (Object.keys(PHOTOS) as PhotoKey[]).filter((k) => PHOTOS[k].cat === c && !isHidden(k)).sort(comparePhotos);
