// Conversion tracking (Google Ads + GA4 ready) — every WhatsApp / call tap anywhere on the site is a conversion.
// • Always pushes to window.dataLayer (works with Google Tag Manager if added later).
// • If PUBLIC_GTAG_ID is set at build time, gtag.js loads AFTER the first user interaction or 4 s idle (protects LCP/INP),
//   and taps are sent as GA4 events + Google Ads conversions (PUBLIC_GADS_WA / PUBLIC_GADS_CALL = 'AW-XXXX/label').
// • No IDs set → nothing external loads; zero cost. IDs come from the client's Google Ads account (Goals → Conversions).
type W = Window & { dataLayer?: unknown[]; gtag?: (...a: unknown[]) => void };
const w = window as W;
w.dataLayer = w.dataLayer || [];
const ID = import.meta.env.PUBLIC_GTAG_ID as string | undefined;
const ADS_WA = import.meta.env.PUBLIC_GADS_WA as string | undefined;
const ADS_CALL = import.meta.env.PUBLIC_GADS_CALL as string | undefined;

function gtag(..._args: unknown[]) { w.dataLayer!.push(arguments); }
let loaded = false;
const load = () => {
  if (loaded || !ID) return; loaded = true;
  w.gtag = gtag; gtag('js', new Date()); gtag('config', ID, { anonymize_ip: true, page_location: location.origin + location.pathname, page_referrer: document.referrer.split(/[?#]/)[0] });
  const s = document.createElement('script'); s.async = true; s.src = `https://www.googletagmanager.com/gtag/js?id=${ID}`; document.head.appendChild(s);
};
if (ID) {
  ['pointerdown', 'keydown', 'scroll'].forEach((e) => addEventListener(e, load, { once: true, passive: true }));
  setTimeout(load, 4000);
}

document.addEventListener('click', (e) => {
  const a = (e.target as HTMLElement).closest<HTMLAnchorElement>('a[href]');
  if (!a) return;
  const href = a.getAttribute('href')!;
  const kind = /^https:\/\/wa\.me\//.test(href) ? 'whatsapp' : href.startsWith('tel:') ? 'call' : '';
  if (!kind) return;
  const where = a.dataset.ev || a.closest('section,header,footer,dialog')?.id || a.closest('section,header,footer,dialog')?.tagName.toLowerCase() || 'page';
  conversion(kind, where);
}, { capture: true });

document.addEventListener('migaaf:order', () => conversion('whatsapp', 'order_form'));
function conversion(kind: 'call' | 'whatsapp', where: string) {
  w.dataLayer!.push({ event: `${kind}_click`, cta_place: where, page_path: location.pathname });
  if (ID) {
    load();
    gtag('event', `${kind}_click`, { cta_place: where, page_path: location.pathname, transport_type: 'beacon' });
    const conv = kind === 'whatsapp' ? ADS_WA : ADS_CALL;
    if (conv) gtag('event', 'conversion', { send_to: conv, transport_type: 'beacon' });
  }
}
