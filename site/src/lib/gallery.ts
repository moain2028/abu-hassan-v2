// مجموعات الصور المشتركة بين وحدات الأقسام (الرئيسية + الصفحات الداخلية) وصفحة أعمالنا.
// كلها صور العميل الحقيقية من data/photos.ts — لا صور مولّدة ولا صور منافسين.
import { PHOTOS, isWork, isHidden, type PhotoCat, type PhotoKey } from '../data/media';
import { UNIFORMS as U_DATA, AUDIENCES } from '../data/home';
import { SERVICES } from '../data/services';
import { CITIES } from '../data/cities';
import { TOPICS } from '../data/topics';

export const CATS: Record<PhotoCat, string> = {
  qahwajiin: 'قهوجيين', qahwajiyat: 'ضيافة نسائية', rasmi: 'رسمي وشركات', taqm: 'الطاقم', kosha: 'كوش وقاعات',
  makatib: 'مكاتب ومخيمات', shaabi: 'الركن الشعبي', tumur: 'تمور وشوكولاته', buffet: 'بوفيهات', idda: 'العُدّة والدلال',
  mashrubat: 'المشروبات', tawthiq: 'توثيق وإنجازات', vip: 'مع ضيوفنا',
};
export type Cat = PhotoCat;
export type Shot = { k: PhotoKey; img: ImageMetadata; cat: Cat; b: string; s: string; pos: string; orient: 'h' | 'v' | 's' };

const shot = (k: PhotoKey): Shot => {
  const p = PHOTOS[k];
  // round 4: whole first clause of the alt (never cut mid-word); the card clamps it visually to two lines
  return { k, img: p.src, cat: p.cat, b: p.title, s: p.place ?? p.alt.split('،')[0], pos: p.focal, orient: p.orient };
};

/** كل صور الأعمال مرتبة بالأولوية: الأفخم والأنظف أولاً (قرار المالك 2026-12-14 — لا استبعاد، الأضعف في الآخر). */
export const ALL_SHOTS: Shot[] = (Object.keys(PHOTOS) as PhotoKey[])
  .filter((k) => isWork(k))
  .sort((a, b) => PHOTOS[b].score - PHOTOS[a].score)
  .map(shot);

/** صور ثابتة في بطاقات الأقسام (الخدمات/المدن/الجمهور/الأزياء/التقديمات) — تُستبعد من الشرائط حتى لا تتكرر صورة في نفس الصفحة. */
const OFFER_KEYS = () => OFFERINGS.map((o) => o.k as string);
let _res: Set<string> | null = null;
export const RESERVED = () => (_res ??= new Set<string>([
  ...SERVICES.map((s) => s.image), ...CITIES.map((c) => (c as { image?: string }).image ?? ''),
  ...AUDIENCES.map((a) => a.image), ...U_DATA.map((u) => u.image), ...OFFER_KEYS(), ...TOPICS.map((t) => t.image),
]));
const FREE = () => ALL_SHOTS.filter((s) => !RESERVED().has(s.k));

/** عيّنة متنوعة للرئيسية: صورة من كل تصنيف بالتناوب حتى لا تتكرر الفئة في الشريط. */
export const MIX = (n = 10, cats?: Cat[]): Shot[] => {
  const pool = cats ? FREE().filter((s) => cats.includes(s.cat)) : FREE();
  const by = new Map<Cat, Shot[]>();
  pool.forEach((s) => by.set(s.cat, [...(by.get(s.cat) ?? []), s]));
  const out: Shot[] = [];
  while (out.length < n && [...by.values()].some((l) => l.length)) for (const l of by.values()) { const x = l.shift(); if (x && out.length < n) out.push(x); }
  return out;
};

export const byCats = (cats: Cat[], n = 8, skip: string[] = []) => FREE().filter((s) => cats.includes(s.cat) && !skip.includes(s.k)).slice(0, n);

/** أزياء الطاقم (من home.ts — الصورة لكل زي). */
export const UNIFORMS = U_DATA.map((u) => ({ img: PHOTOS[u.image as PhotoKey].src, b: u.name, s: u.note, pos: PHOTOS[u.image as PhotoKey].focal }));

/** ما يصل إلى الضيوف: تقديمات حقيقية من أعمالنا. */
// round 4: real photos only (no AI-suspect/stock) — each picture shows exactly what its line says
export const OFFERINGS: { k: PhotoKey; t: string }[] = [
  { k: 'wa3d4b0', t: 'القهوة السعودية من الدلة' },
  { k: 'w60d63a', t: 'ستاند التمور والمكسرات' },
  { k: 'wee7fad', t: 'الشاي الأحمر وشاي الزنجبيل' },
  { k: 'wd785c0', t: 'الكركديه الترحيبي' },
  { k: 'w0f8545', t: 'العصائر بالورد' },
  { k: 'w89009f', t: 'تمور ومعمول للضيافة' },
  { k: 'wcb2e88', t: 'شوكولاته مغلفة' },
  { k: 't111', t: 'الكابتشينو' },
  { k: 't054', t: 'الحنيني والعصيدة' },
].filter((o) => o.k in PHOTOS) as { k: PhotoKey; t: string }[];

/** قسم «توثيق وإنجازات» و«مع ضيوفنا» — بالأولوية. */
export const PROOF: Shot[] = (Object.keys(PHOTOS) as PhotoKey[]).filter((k) => PHOTOS[k].cat === 'tawthiq' && !isHidden(k)).sort((a, b) => PHOTOS[b].score - PHOTOS[a].score).map(shot);
export const VIP: Shot[] = (Object.keys(PHOTOS) as PhotoKey[]).filter((k) => PHOTOS[k].cat === 'vip' && !isHidden(k)).sort((a, b) => PHOTOS[b].score - PHOTOS[a].score).map(shot);
