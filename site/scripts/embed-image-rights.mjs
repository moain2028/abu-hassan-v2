/**
 * Post-build IPTC/XMP Image Rights Embedder (Node 22+)
 *
 * Sharp strips metadata during Astro's image optimization pipeline.
 * This script injects standard XMP/IPTC rights metadata (Google Search Central
 * Licensable Images fields: Creator, Copyright Notice, Credit Line,
 * Web Statement of Rights, Licensor URL) directly into built WebP & JPEG
 * work photos in `dist/_astro/` and `dist/og/og-default.jpg`.
 *
 * Third-party partner logos are strictly excluded by matching against
 * stems from the owned files in `src/assets/photos/` only.
 */
import fs from 'node:fs';
import { createHash } from 'node:crypto';
import sharp from 'sharp';
import path from 'node:path';
import { SITE_URL } from '../site.config.mjs';
const OWNER = 'شركة ميقاف للمناسبات — ضيافة الشيوخ';

const DIST = path.resolve('dist');
const ASTRO_DIR = path.join(DIST, '_astro');
const WORKS_DIR = path.resolve('src/assets/photos');

const XMP_PACKET = `<?xpacket begin="\uFEFF" id="W5M0MpCehiHzreSzNTczkc9d"?>
<x:xmpmeta xmlns:x="adobe:ns:meta/">
  <rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">
    <rdf:Description rdf:about=""
      xmlns:dc="http://purl.org/dc/elements/1.1/"
      xmlns:photoshop="http://ns.adobe.com/photoshop/1.0/"
      xmlns:xmpRights="http://ns.adobe.com/xap/1.0/rights/"
      xmlns:plus="http://ns.useplus.org/ldf/xmp/1.0/"
      photoshop:Credit="${OWNER} — جدة"
      xmpRights:Marked="True"
      xmpRights:WebStatement="${SITE_URL}/privacy/#image-rights">
      <dc:creator>
        <rdf:Seq>
          <rdf:li>${OWNER}</rdf:li>
        </rdf:Seq>
      </dc:creator>
      <dc:rights>
        <rdf:Alt>
          <rdf:li xml:lang="x-default">© ${OWNER}. جميع الحقوق محفوظة.</rdf:li>
        </rdf:Alt>
      </dc:rights>
      <plus:Licensor>
        <rdf:Seq>
          <rdf:li rdf:parseType="Resource">
            <plus:LicensorName>${OWNER}</plus:LicensorName>
            <plus:LicensorURL>${SITE_URL}/about/</plus:LicensorURL>
          </rdf:li>
        </rdf:Seq>
      </plus:Licensor>
    </rdf:Description>
  </rdf:RDF>
</x:xmpmeta>
<?xpacket end="w"?>`;

const XMP_BUF = Buffer.from(XMP_PACKET, 'utf8');
// صور توضيحية مولّدة (gen-*): نفس الحقوق + IPTC DigitalSourceType = trainedAlgorithmicMedia (إفصاح صريح لمحركات البحث).
const XMP_GEN_BUF = Buffer.from(
  XMP_PACKET.replace('xmlns:plus=', 'xmlns:Iptc4xmpExt="http://iptc.org/std/Iptc4xmpExt/2008-02-29/"\n      Iptc4xmpExt:DigitalSourceType="http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia"\n      xmlns:plus='),
  'utf8'
);
let CUR = XMP_BUF;

function makeChunk(fourcc, data) {
  const pad = data.length % 2 === 1 ? 1 : 0;
  const out = Buffer.alloc(8 + data.length + pad);
  out.write(fourcc, 0, 4, 'ascii');
  out.writeUInt32LE(data.length, 4);
  data.copy(out, 8);
  return out;
}

function getVp8Dimensions(data) {
  // Lossy VP8 bitstream: 3-byte frame tag + 0x9d 0x01 0x2a + 2B width + 2B height
  if (data.length < 10 || data[3] !== 0x9d || data[4] !== 0x01 || data[5] !== 0x2a) return null;
  const width = data.readUInt16LE(6) & 0x3fff;
  const height = data.readUInt16LE(8) & 0x3fff;
  return { width, height, alpha: false };
}

function getVp8lDimensions(data) {
  // Lossless VP8L: 0x2f signature + 4 bytes containing 14-bit w-1, 14-bit h-1, 1-bit alpha
  if (data.length < 5 || data[0] !== 0x2f) return null;
  const bits = data.readUInt32LE(1);
  const width = (bits & 0x3fff) + 1;
  const height = ((bits >>> 14) & 0x3fff) + 1;
  const alpha = Boolean((bits >>> 28) & 1);
  return { width, height, alpha };
}

function injectWebpXmp(buf) {
  if (buf.length < 12 || buf.toString('ascii', 0, 4) !== 'RIFF' || buf.toString('ascii', 8, 12) !== 'WEBP') {
    return null;
  }

  // Parse existing chunks
  const chunks = [];
  let offset = 12;
  while (offset + 8 <= buf.length) {
    const fourcc = buf.toString('ascii', offset, offset + 4);
    const size = buf.readUInt32LE(offset + 4);
    const dataStart = offset + 8;
    const dataEnd = dataStart + size;
    if (dataEnd > buf.length) break;
    chunks.push({ fourcc, data: buf.subarray(dataStart, dataEnd) });
    offset = dataEnd + (size % 2);
  }
  if (chunks.length === 0) return null;

  // Remove any pre-existing XMP chunk
  const filtered = chunks.filter((c) => c.fourcc !== 'XMP ');

  let vp8xChunk;
  let bodyChunks;

  if (filtered[0].fourcc === 'VP8X') {
    const vp8xData = Buffer.from(filtered[0].data);
    vp8xData[0] |= 0x04; // Set XMP metadata flag (bit 2)
    vp8xChunk = makeChunk('VP8X', vp8xData);
    bodyChunks = filtered.slice(1).map((c) => makeChunk(c.fourcc, c.data));
  } else {
    let dims = null;
    for (const c of filtered) {
      if (c.fourcc === 'VP8 ') {
        dims = getVp8Dimensions(c.data);
        break;
      }
      if (c.fourcc === 'VP8L') {
        dims = getVp8lDimensions(c.data);
        break;
      }
    }
    if (!dims) return null;
    const hasAlpha = dims.alpha || filtered.some((c) => c.fourcc === 'ALPH');
    const hasIcc = filtered.some((c) => c.fourcc === 'ICCP');
    const hasExif = filtered.some((c) => c.fourcc === 'EXIF');
    const vp8xData = Buffer.alloc(10);
    let flags = 0x04; // XMP
    if (hasAlpha) flags |= 0x10;
    if (hasIcc) flags |= 0x20;
    if (hasExif) flags |= 0x08;
    vp8xData[0] = flags;
    const wMinus1 = dims.width - 1;
    const hMinus1 = dims.height - 1;
    vp8xData[4] = wMinus1 & 0xff;
    vp8xData[5] = (wMinus1 >> 8) & 0xff;
    vp8xData[6] = (wMinus1 >> 16) & 0xff;
    vp8xData[7] = hMinus1 & 0xff;
    vp8xData[8] = (hMinus1 >> 8) & 0xff;
    vp8xData[9] = (hMinus1 >> 16) & 0xff;
    vp8xChunk = makeChunk('VP8X', vp8xData);
    bodyChunks = filtered.map((c) => makeChunk(c.fourcc, c.data));
  }

  const xmpChunk = makeChunk('XMP ', CUR);
  const payload = Buffer.concat([Buffer.from('WEBP', 'ascii'), vp8xChunk, ...bodyChunks, xmpChunk]);
  const header = Buffer.alloc(8);
  header.write('RIFF', 0, 4, 'ascii');
  header.writeUInt32LE(payload.length, 4);
  return Buffer.concat([header, payload]);
}

function injectJpegXmp(buf) {
  if (buf.length < 4 || buf[0] !== 0xff || buf[1] !== 0xd8) return null;
  const xmpHeader = Buffer.from('http://ns.adobe.com/xap/1.0/\0', 'ascii');
  const segLen = 2 + xmpHeader.length + CUR.length;
  if (segLen > 0xffff) return null;

  const app1 = Buffer.alloc(4 + xmpHeader.length + CUR.length);
  app1[0] = 0xff;
  app1[1] = 0xe1;
  app1.writeUInt16BE(segLen, 2);
  xmpHeader.copy(app1, 4);
  CUR.copy(app1, 4 + xmpHeader.length);

  // Skip SOI; if APP0 (FF E0) follows immediately, keep APP0 first, and strip any existing XMP APP1
  const parts = [buf.subarray(0, 2)];
  let pos = 2;
  let inserted = false;

  while (pos + 4 <= buf.length && buf[pos] === 0xff) {
    const marker = buf[pos + 1];
    if (marker === 0xda || marker === 0xd9) break; // SOS or EOI
    const len = buf.readUInt16BE(pos + 2);
    const segEnd = pos + 2 + len;
    if (segEnd > buf.length) break;

    if (marker === 0xe0 && !inserted) {
      parts.push(buf.subarray(pos, segEnd));
      parts.push(app1);
      inserted = true;
    } else if (
      marker === 0xe1 &&
      buf.subarray(pos + 4, pos + 4 + xmpHeader.length).equals(xmpHeader)
    ) {
      // Drop pre-existing XMP APP1
    } else {
      if (!inserted) {
        parts.push(app1);
        inserted = true;
      }
      parts.push(buf.subarray(pos, segEnd));
    }
    pos = segEnd;
  }

  if (!inserted) parts.push(app1);
  parts.push(buf.subarray(pos));
  return Buffer.concat(parts);
}

// Build exact set of owned work photo stems (excluding third-party partner logos)
const workStems = new Set(
  fs
    .readdirSync(WORKS_DIR)
    .filter((f) => /\.(jpe?g|png|webp)$/i.test(f))
    .map((f) => f.replace(/\.[^.]+$/, ''))
);

// Stamp only publication copies. Strip location/device metadata before adding rights.
const seal = fs.readFileSync('public/brand/seal-512.png');
// Width fraction, fraction of available vertical travel, luminance above 145 at the seal.
const positions = JSON.parse(fs.readFileSync(new URL('./seal-positions.json', import.meta.url), 'utf8'));
const marks = new Map();
const published = new Set();
for (const file of fs.readdirSync(DIST,{recursive:true}).filter(f => f.endsWith('.html'))) {
  const html = fs.readFileSync(path.join(DIST,file),'utf8');
  for (const m of html.matchAll(/\/_astro\/([\w.-]+\.(?:webp|jpe?g))/gi)) published.add(m[1]);
}
async function makeMark(size, light) {
  const pad = Math.ceil(size * .08);
  const side = size + 2 * pad;
  const logo = await sharp(seal).resize(size).png().toBuffer();
  const shade = Buffer.alloc(side * side * 4);
  for (let y = 0; y < side; y++) for (let x = 0; x < side; x++) {
    const r = Math.hypot(x + .5 - side/2, y + .5 - side/2) / (size * .57);
    if (r >= 1) continue;
    const opacity = r < .85 ? .12 + .16 * r / .85 : .28 * (1 - r) / .15;
    const p = (y * side + x) * 4;
    shade[p] = 5; shade[p+1] = 13; shade[p+2] = 28;
    shade[p+3] = Math.round(255 * opacity * (light ? 1.72 : 1));
  }
  const shadow = await sharp(logo).ensureAlpha().linear([0,0,0,.85],[6,10,18,0])
    .extend({top:pad,bottom:pad,left:pad,right:pad,background:'#00000000'})
    .blur(Math.max(1, size / 70)).png().toBuffer();
  return sharp(shade, {raw:{width:side,height:side,channels:4}})
    .composite([{input:shadow}, {input:logo}, {input:logo}]).png().toBuffer();
}
async function protect(raw, ext, stem) {
  const img = sharp(raw);
  const { width, height } = await img.metadata();
  const [fraction, travel, light] = positions[stem] ?? [.22,.86,false];
  const size = Math.round(Math.min(width * fraction, height * .36));
  const key = size + ':' + light;
  if (!marks.has(key)) marks.set(key, makeMark(size, light));
  const side = size + 2 * Math.ceil(size * .08);
  const left = Math.floor((width - side) / 2);
  const top = Math.max(0, Math.min(height - side, Math.round((height-size) * travel) - (side-size)/2));
  const stamped = img.autoOrient().composite([{input:await marks.get(key), left, top}]);
  if (ext !== '.webp') return stamped.jpeg({quality:92}).toBuffer();
  // WebP inputs are already compressed. Avoid inflating them when adding the seal.
  const webpSource = fs.existsSync(path.join(WORKS_DIR, stem + '.webp'));
  return stamped.webp(webpSource ? {quality:82, effort:5} : {quality:88, effort:3}).toBuffer();
}
let webpCount = 0;
let jpgCount = 0;
let skipped = 0;

if (fs.existsSync(ASTRO_DIR)) {
  const queue = fs.readdirSync(ASTRO_DIR);
  async function worker() {
    while (queue.length) {
      const name = queue.pop();
      const ext = path.extname(name).toLowerCase();
      if (ext !== '.webp' && ext !== '.jpg' && ext !== '.jpeg') continue;
      const stem = name.split('.')[0];
      if (!published.has(name) || !workStems.has(stem)) {
        skipped++;
        continue;
      }
      const fullPath = path.join(ASTRO_DIR, name);
      if (stem === 'hero-majlis-navy' || /mannequin|stock|mockup|catalog-suit/.test(stem)) continue;
      const original = fs.readFileSync(fullPath);
      if (original.includes(XMP_BUF) || original.includes(XMP_GEN_BUF)) continue;
      const raw = await protect(original, ext, stem);
      CUR = stem.startsWith('gen-') ? XMP_GEN_BUF : XMP_BUF;
      const updated = ext === '.webp' ? injectWebpXmp(raw) : injectJpegXmp(raw);
      if (updated) {
        fs.writeFileSync(fullPath, updated);
        if (ext === '.webp') webpCount++;
        else jpgCount++;
      }
    }
  }
  await Promise.all(Array.from({length: 4}, worker));

  // Astro fingerprints the source before this pass, but /_astro is immutable for a year.
  // Fingerprint the final bytes as well. Retain old links for already cached HTML.
  const stamped = new Map();
  for (const name of published) {
    if (!workStems.has(name.split('.')[0]) || /\.seal-[a-f0-9]{16}\./.test(name)) continue;
    const bytes = fs.readFileSync(path.join(ASTRO_DIR, name));
    if (!bytes.includes(XMP_BUF) && !bytes.includes(XMP_GEN_BUF)) continue;
    const digest = createHash('sha256').update(bytes).digest('hex').slice(0, 16);
    const next = name.replace(/(\.(?:webp|jpe?g))$/i, '.seal-' + digest + '$1');
    fs.writeFileSync(path.join(ASTRO_DIR, next), bytes);
    stamped.set(name, next);
  }
  for (const file of fs.readdirSync(DIST, {recursive: true}).filter(f => /\.(html|xml|json)$/.test(f))) {
    const target = path.join(DIST, file);
    const before = fs.readFileSync(target, 'utf8');
    const after = before.replace(/\/_astro\/([\w.-]+\.(?:webp|jpe?g))/gi,
      (url, name) => stamped.has(name) ? '/_astro/' + stamped.get(name) : url);
    if (after !== before) fs.writeFileSync(target, after);
  }
  console.log('[seal] Content-versioned images: ' + stamped.size);
}

// Also embed rights into dist/og/og-default.jpg
CUR = XMP_BUF;
const ogPath = path.join(DIST, 'og/og-default.jpg');
if (fs.existsSync(ogPath)) {
  const raw = fs.readFileSync(ogPath);
  const updated = injectJpegXmp(raw);
  if (updated) {
    fs.writeFileSync(ogPath, updated);
    jpgCount++;
  }
}

console.log(
  `[embed-image-rights] Injected IPTC/XMP rights into ${webpCount} WebP + ${jpgCount} JPEG owned work images (skipped ${skipped} non-work assets).`
);
