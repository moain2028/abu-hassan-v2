// فهرس الصور الموحّد الذي يقرأه الموقع: صور الجولة 1–2 (photos.ts) + حزمة v2 (photos-v2.ts، 167 صورة).
// الترتيب بالأولوية يتم في lib/gallery.ts (score). لا تُستبعد أي صورة (قرار المالك 2026-12-14).
import { PHOTOS as P1, type Photo } from './photos';
import { PHOTOS_V2, type V2Cat } from './photos-v2';

export type PhotoCat = V2Cat;
export type AnyPhoto = Omit<Photo, 'cat'> & { cat: PhotoCat; flags?: readonly string[] };
export const PHOTOS = { ...P1, ...PHOTOS_V2 } as Record<keyof typeof P1 | keyof typeof PHOTOS_V2, AnyPhoto>;
/** صورة توضيحية مولّدة (لا يوجد حالياً — قرار المالك: صور الموقع كلها من أرشيفه). */
export const isAi = (k: string) => !!(PHOTOS as Record<string, AnyPhoto>)[k]?.flags?.includes('ai');
/** round 4 (owner + Gemini audit): never DISPLAY phone-bar screenshots, overlays/watermarks, old-logo shots, copies,
 *  rotated/blurred frames, stock or AI-suspect images. Files stay in the repo; they just never render. */
const HIDE_FLAGS = ['phone_bars', 'text_overlay', 'watermark', 'old_logo', 'competitor_frame', 'duplicate', 'ai_suspect', 'stock', 'blur', 'dark'];
const alternateCrops = ['t047','w062bef','wcd769e','w5a8534','wa7c040','w09d19c','w1e60ac','wb2432a','w7f8445','w5043a0','w06d5d4','w313787','wbec7b5','w31fc98','w9e4ef4'] satisfies (keyof typeof PHOTOS)[];
const HIDE_KEYS: string[] = ['w29ac06', ...alternateCrops];
export const isHidden = (k: string) => HIDE_KEYS.includes(k) || !!(PHOTOS as Record<string, AnyPhoto>)[k]?.flags?.some((f) => HIDE_FLAGS.includes(f));
export type PhotoKey = keyof typeof PHOTOS;
/** صور الأعمال (بدون التوثيق وكبار الشخصيات — لهما أقسامهما). */
export const isWork = (k: string) => Object.hasOwn(PHOTOS, k) && !isAi(k) && !isHidden(k) && !['tawthiq', 'vip'].includes((PHOTOS as Record<string, AnyPhoto>)[k]?.cat);
export const photosByCat = (c: PhotoCat): PhotoKey[] =>
  (Object.keys(PHOTOS) as PhotoKey[]).filter((k) => PHOTOS[k].cat === c && !isHidden(k)).sort((a, b) => PHOTOS[b].score - PHOTOS[a].score);
