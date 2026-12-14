// «جهات ورعاية خدمناها» — قرار المالك (round 3، 2026-12-14): الجهات الكبرى فقط، مرتبة بالأولوية (الأكبر أولاً).
// الشعارات رسمية من مصدر كل جهة أو من ويكيميديا (docs/research/gemini-2026-12-14/partners-report.json) — لا قصّ من الصور.
// محذوف بطلب المالك: الجهات الصغيرة الثلاث (انظر round-3-notes.md) + القائمة المحظورة في round-3-notes.md.
// «where» = ما يثبته الأرشيف فقط (رسائل أبو محسن/الصور)، بدون ادعاء عقد أو رعاية حصرية.
export const SHOW_PARTNERS = true;
export type Partner = { slug: string; name: string; logo?: string; w: number; h: number; where: string };
export const PARTNERS: Partner[] = [
  { slug: 'saudi-aramco', name: 'أرامكو السعودية', logo: '/partners/saudi-aramco.svg', w: 1024, h: 294, where: 'ضيافة فعالية' },
  { slug: 'ministry-of-sport', name: 'وزارة الرياضة', logo: '/partners/ministry-of-sport.png', w: 380, h: 124, where: 'كأس العالم للأندية 2023' },
  { slug: 'fifa-club-world-cup', name: 'كأس العالم للأندية FIFA', logo: '/partners/fifa-club-world-cup.svg', w: 150, h: 145, where: 'ضيافة البطولة بجدة 2023' },
  { slug: 'ministry-hajj-umrah', name: 'وزارة الحج والعمرة', logo: '/partners/ministry-hajj-umrah.svg', w: 382, h: 117, where: 'مؤتمر ومعرض الحج' },
  { slug: 'formula-1', name: 'فورمولا 1 — جائزة السعودية الكبرى', logo: '/partners/formula-1.svg', w: 120, h: 30, where: 'فورمولا 1 جدة' },
  { slug: 'roshn', name: 'مجموعة روشن', logo: '/partners/roshn.svg', w: 208, h: 182, where: 'ضيافة في المقر والمكاتب' },
  { slug: 'roshn-saudi-league', name: 'دوري روشن السعودي', logo: '/partners/roshn-saudi-league.png', w: 240, h: 240, where: 'حفل التتويج والجوائز' },
  { slug: 'kaec', name: 'مدينة الملك عبدالله الاقتصادية', logo: '/partners/kaec.svg', w: 830, h: 286, where: 'فعاليات الراليات' },
  { slug: 'saudi-binladin-group', name: 'مجموعة بن لادن السعودية', logo: '/partners/saudi-binladin-group.svg', w: 600, h: 312, where: 'ضيافة الشركة' },
  { slug: 'saudia-hajj-umrah', name: 'السعودية للحج والعمرة', logo: '/partners/saudia-hajj-umrah.svg', w: 289, h: 346, where: 'جناح في مؤتمر ومعرض الحج' },
  { slug: 'ittihad-club', name: 'نادي الاتحاد', logo: '/partners/ittihad-club.svg', w: 258, h: 300, where: 'ضيافة كبار الشخصيات' },
  { slug: 'king-abdullah-medical-complex', name: 'مجمع الملك عبدالله الطبي بجدة', logo: '/partners/king-abdullah-medical-complex.png', w: 685, h: 496, where: 'درع شكر وتقدير' },
  { slug: 'jeddah-superdome', name: 'جدة سوبر دوم', logo: '/partners/jeddah-superdome.svg', w: 152, h: 48, where: 'مؤتمر ومعرض الحج' },
  { slug: 'effat-university', name: 'جامعة عفت', logo: '/partners/effat-university.svg', w: 358, h: 486, where: 'ركن تراثي وطاقم استقبال' },
  { slug: 'afia', name: 'عافية — موسوعة غينيس', logo: '/partners/afia.png', w: 416, h: 290, where: 'أطول سفرة إفطار في العالم' },
  { slug: 'bbc', name: 'BBC', logo: '/partners/bbc.svg', w: 560, h: 160, where: 'لقاء إعلامي' },
];
