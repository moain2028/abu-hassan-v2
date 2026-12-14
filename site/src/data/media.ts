// فهرس الصور الموحّد الذي يقرأه الموقع: صور الجولة 1–2 (photos.ts) + حزمة v2 (photos-v2.ts، 167 صورة).
// الترتيب بالأولوية يتم في lib/gallery.ts (score). لا تُستبعد أي صورة (قرار المالك 2026-12-14).
import { PHOTOS as P1, type Photo } from './photos';
import { PHOTOS_V2, type V2Cat } from './photos-v2';
import { PHOTOS_GEN } from './photos-gen';

export type PhotoCat = V2Cat;
export type AnyPhoto = Omit<Photo, 'cat'> & { cat: PhotoCat; flags?: readonly string[] };
export const PHOTOS = { ...P1, ...PHOTOS_V2, ...PHOTOS_GEN } as Record<keyof typeof P1 | keyof typeof PHOTOS_V2 | keyof typeof PHOTOS_GEN, AnyPhoto>;
/** صورة توضيحية مولّدة (ليست من أعمالنا الفعلية). */
export const isAi = (k: string) => !!(PHOTOS as Record<string, AnyPhoto>)[k]?.flags?.includes('ai');
export type PhotoKey = keyof typeof PHOTOS;
/** صور الأعمال (بدون التوثيق وكبار الشخصيات — لهما أقسامهما). */
export const isWork = (k: string) => !isAi(k) && !['tawthiq', 'vip'].includes((PHOTOS as Record<string, AnyPhoto>)[k]?.cat);
export const photosByCat = (c: PhotoCat): PhotoKey[] =>
  (Object.keys(PHOTOS) as PhotoKey[]).filter((k) => PHOTOS[k].cat === c).sort((a, b) => PHOTOS[b].score - PHOTOS[a].score);
