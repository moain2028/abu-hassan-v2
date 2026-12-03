// صور العميل الحقيقية (content/media/telegram-ahlam ← tools/media/build_photos.py ← data/photos.ts).
// IMG[key] = ImageMetadata؛ ALT/POS من الفهرس نفسه حتى لا ينفصل الوصف عن الصورة.
import { PHOTOS } from '../data/photos';

type K = keyof typeof PHOTOS;
export type ImgKey = K;
export const IMG = Object.fromEntries(Object.entries(PHOTOS).map(([k, p]) => [k, p.src])) as Record<K, ImageMetadata>;
export const ALT = (k: string) => (PHOTOS as Record<string, { alt: string }>)[k]?.alt ?? '';
export const POS = (k: string) => (PHOTOS as Record<string, { focal: string }>)[k]?.focal ?? '50% 45%';
export const TITLE = (k: string) => (PHOTOS as Record<string, { title: string }>)[k]?.title ?? '';
