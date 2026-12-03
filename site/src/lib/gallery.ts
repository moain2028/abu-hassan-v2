// مجموعات الصور المشتركة بين وحدات الأقسام (الرئيسية + الصفحات الداخلية) وصفحة أعمالنا.
// كلها صور العميل الحقيقية من data/photos.ts — لا صور مولّدة ولا صور منافسين.
import { PHOTOS, type PhotoCat, type PhotoKey } from '../data/photos';
import { UNIFORMS as U_DATA } from '../data/home';

export const CATS: Record<PhotoCat, string> = {
  qahwajiin: 'قهوجيين', qahwajiyat: 'ضيافة نسائية', rasmi: 'رسمي وشركات', taqm: 'الطاقم', kosha: 'كوش وقاعات',
  makatib: 'مكاتب ومخيمات', shaabi: 'الركن الشعبي', tumur: 'تمور وشوكولاته', buffet: 'بوفيهات', idda: 'العُدّة والدلال',
};
export type Cat = PhotoCat;
export type Shot = { k: PhotoKey; img: ImageMetadata; cat: Cat; b: string; s: string; pos: string; orient: 'h' | 'v' | 's' };

const shot = (k: PhotoKey): Shot => {
  const p = PHOTOS[k] as (typeof PHOTOS)[PhotoKey] & { place?: string };
  return { k, img: p.src, cat: p.cat, b: p.title, s: p.place ?? p.alt.split('،')[0].slice(0, 70), pos: p.focal, orient: p.orient };
};

/** كل الصور مرتبة: الأعلى تقييماً أولاً (فهرس.md). */
export const ALL_SHOTS: Shot[] = (Object.keys(PHOTOS) as PhotoKey[])
  .filter((k) => !(PHOTOS[k] as { video?: boolean }).video || PHOTOS[k].score >= 3.5)
  .sort((a, b) => PHOTOS[b].score - PHOTOS[a].score)
  .map(shot);

/** عيّنة متنوعة للرئيسية: صورة من كل تصنيف بالتناوب حتى لا تتكرر الفئة في الشريط. */
export const MIX = (n = 10, cats?: Cat[]): Shot[] => {
  const pool = cats ? ALL_SHOTS.filter((s) => cats.includes(s.cat)) : ALL_SHOTS;
  const by = new Map<Cat, Shot[]>();
  pool.forEach((s) => by.set(s.cat, [...(by.get(s.cat) ?? []), s]));
  const out: Shot[] = [];
  while (out.length < n && [...by.values()].some((l) => l.length)) for (const l of by.values()) { const x = l.shift(); if (x && out.length < n) out.push(x); }
  return out;
};

export const byCats = (cats: Cat[], n = 8, skip: string[] = []) => ALL_SHOTS.filter((s) => cats.includes(s.cat) && !skip.includes(s.k)).slice(0, n);

/** أزياء الطاقم (من home.ts — الصورة لكل زي). */
export const UNIFORMS = U_DATA.map((u) => ({ img: PHOTOS[u.image as PhotoKey].src, b: u.name, s: u.note, pos: PHOTOS[u.image as PhotoKey].focal }));

/** ما يصل إلى الضيوف: تقديمات حقيقية من أعمالنا. */
export const OFFERINGS: { k: PhotoKey; t: string }[] = [
  { k: 't112', t: 'قهوة تركية وكابتشينو' },
  { k: 't073', t: 'الشاي في البيالات' },
  { k: 't152', t: 'تمور محشية مغلفة' },
  { k: 't183', t: 'شوكولاته فاخرة' },
  { k: 't126', t: 'دلال نجدية فضية' },
  { k: 't049', t: 'خبز البر والسمن' },
  { k: 't045', t: 'بوفيه القصر' },
  { k: 't113', t: 'شاي الليمون والأحمر' },
].filter((o) => o.k in PHOTOS) as { k: PhotoKey; t: string }[];
