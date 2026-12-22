// صور العميل الحقيقية (content/media/telegram-ahlam ← tools/media/build_photos.py ← data/photos.ts).
// IMG[key] = ImageMetadata؛ ALT/POS من الفهرس نفسه حتى لا ينفصل الوصف عن الصورة.
import { PHOTOS } from '../data/media';

type K = keyof typeof PHOTOS;
export type ImgKey = K;
export const IMG = Object.fromEntries(Object.entries(PHOTOS).map(([k, p]) => [k, p.src])) as Record<K, ImageMetadata>;
export const ALT = (k: string) => (PHOTOS as Record<string, { alt: string }>)[k]?.alt ?? '';
export const POS = (k: string) => (PHOTOS as Record<string, { focal: string }>)[k]?.focal ?? '50% 45%';
// Only for the vertical gallery crop. Page banners retain the original focal points.
const cardFocus: Partial<Record<K, string>> = {
  t150: '50% 15%', t181: '50% 5%', t009: '50% 68%', w3889ec: '50% 54%',
  w7fb6a1: '50% 68%', w14e395: '50% 68%', w229bc8: '50% 93%',
};
export const cardPosition = (k: string) => cardFocus[k as K] ?? POS(k);
export const TITLE = (k: string) => (PHOTOS as Record<string, { title: string }>)[k]?.title ?? '';
