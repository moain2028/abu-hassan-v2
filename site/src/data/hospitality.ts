import type { Photo } from './photos';
import belt from '../assets/photos/hospitality-ivory-waist-belt.webp';
import dallah from '../assets/photos/hospitality-ivory-dallah.webp';
import trim from '../assets/photos/hospitality-white-incense-trim.webp';
import pour from '../assets/photos/hospitality-lace-coffee-pour.webp';
import incense from '../assets/photos/hospitality-pearl-incense-pair.webp';
import coffee from '../assets/photos/hospitality-white-coffee-service.webp';
import tray from '../assets/photos/hospitality-tea-rose-tray.webp';
import cart from '../assets/photos/hospitality-silver-dallah-cart.webp';
import hall from '../assets/photos/hospitality-ivory-team-hall.webp';
import sleeve from '../assets/photos/hospitality-lace-sleeve-detail.webp';
import full from '../assets/photos/hospitality-lace-dallah-full.webp';

// وصف ما يظهر في الصورة. لا ننسب زي العمل إلى منطقة أو طراز تراثي دون توثيق.
export const HOSPITALITY = {
  ivoryDallah: {
    src: dallah, cat: 'qahwajiyat', title: 'الفستان العاجي بالشال الأسود',
    alt: 'صبابة بفستان عاجي وشال أسود وقفازات فاتحة تحمل دلة قهوة ذهبية',
    focal: '45% 40%', orient: 'v', score: 4.8, hero: false,
  },
  ivoryBelt: {
    src: belt, cat: 'qahwajiyat', title: 'الفستان العاجي بالحزام العريض',
    alt: 'مضيفتان بفستانين عاجيين بحزام عريض وثنية جانبية عند الخصر وقفازات سوداء',
    focal: '50% 42%', orient: 'v', score: 4.5, hero: false,
  },
  whiteTrim: {
    src: trim, cat: 'qahwajiyat', title: 'الفستان الأبيض بالحواف الذهبية',
    alt: 'مضيفة تحمل مبخرة ذهبية وترتدي فستانًا أبيض بحواف ذهبية عند الخصر والأكمام',
    focal: '45% 36%', orient: 'v', score: 3.9, hero: false,
  },
  lacePour: {
    src: pour, cat: 'qahwajiyat', title: 'فستان الدانتيل بالقفازات السوداء',
    alt: 'صبابة بفستان دانتيل فاتح وقفازات سوداء تصب القهوة من دلة ذهبية في كأس زجاجية',
    focal: '50% 30%', orient: 'v', score: 4.2, hero: false, video: true,
  },
  pearlIncense: {
    src: incense, cat: 'qahwajiyat', title: 'استقبال الضيفات بالمباخر',
    alt: 'مضيفتان بزي أبيض لؤلؤي تحملان مبخرتين باللونين الأبيض والذهبي',
    focal: '50% 28%', orient: 'v', score: 4.1, hero: false, video: true,
  },
  coffeeService: {
    src: coffee, cat: 'qahwajiyat', title: 'الدلال وحوامل الفناجين',
    alt: 'صبابتان بالزي الأبيض والشال الأسود تحملان دلال القهوة وحوامل الفناجين البيضاء',
    focal: '50% 34%', orient: 'v', score: 3.8, hero: false, video: true,
  },
  ivoryTeam: {
    src: hall, cat: 'qahwajiyat', title: 'الزي العاجي الموحّد في القاعة',
    alt: 'تفاصيل الفساتين العاجية الطويلة والشالات السوداء والقفازات الفاتحة لطاقم الضيافة',
    focal: '50% 50%', orient: 's', score: 3.9, hero: false,
  },
  laceSleeve: {
    src: sleeve, cat: 'qahwajiyat', title: 'الفستان السكري بالأكمام المطرزة',
    alt: 'تفاصيل التطريز على أكمام الفستان السكري مع شال أسود وحزام عند الخصر',
    focal: '50% 43%', orient: 'v', score: 3.4, hero: false,
  },
  laceFull: {
    src: full, cat: 'qahwajiyat', title: 'فستان الدانتيل الطويل مع الدلة',
    alt: 'صبابة بدانتيل طويل وحزام فاتح وشال أسود تحمل دلة ذهبية وكأس قهوة',
    focal: '50% 42%', orient: 'v', score: 4.0, hero: false, video: true,
  },
  teaRose: {
    src: tray, cat: 'idda', title: 'صينية الشاي بالورد',
    alt: 'بيالات شاي زجاجية على صينية فضية مزينة ببتلات الورد الأحمر',
    focal: '50% 50%', orient: 'h', score: 4.2, hero: false,
  },
  silverCart: {
    src: cart, cat: 'idda', title: 'عربة الدلال الفضية',
    alt: 'أربع دلال فضية على عربة ضيافة من طابقين مع صواني بيالات الشاي',
    focal: '50% 50%', orient: 'h', score: 4.7, hero: false,
  },
} satisfies Record<string, Photo>;

// تُعرض صور الأزياء ولقطات الخدمة في الكتالوج. تبقى صور العُدّة في التقديمات.
const uniformDetails = {
  ivoryDallah: 'شال أسود وقفازات فاتحة لتقديم القهوة',
  ivoryBelt: 'حزام عريض وثنية جانبية عند الخصر',
  whiteTrim: 'حواف ذهبية عند الخصر والأكمام لاستقبال الضيفات',
  lacePour: 'دانتيل فاتح وقفازات سوداء لصب القهوة',
  pearlIncense: 'الزي الأبيض اللؤلؤي مع المباخر الذهبية',
  coffeeService: 'الزي الأبيض والشال الأسود لتقديم القهوة',
  ivoryTeam: 'فساتين طويلة متناسقة لطاقم الضيافة',
  laceSleeve: 'تطريز الأكمام مع الشال الأسود',
  laceFull: 'قصة الفستان الطويل والحزام الفاتح',
} satisfies Partial<Record<keyof typeof HOSPITALITY, string>>;

export const WOMENS_UNIFORMS = (Object.keys(uniformDetails) as (keyof typeof uniformDetails)[]).map(k => ({
  k, t: HOSPITALITY[k].title, s: uniformDetails[k], cat: 'nisai',
  href: '/services/qahwajiyat/', hrefT: 'مع القهوجيات والصبابات',
}));
