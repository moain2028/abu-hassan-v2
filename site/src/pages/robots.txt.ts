// robots.txt — generated so the site URL lives in one place (site.config.mjs → SITE.url).
import type { APIRoute } from 'astro';
import { SITE } from '../lib/site';

export const GET: APIRoute = () => new Response(
`# ${SITE.fullName} — سياسة الزحف
# نرحب بمحركات البحث وزواحف البحث والاستشهاد بالذكاء الاصطناعي

User-agent: Googlebot
Allow: /

User-agent: Bingbot
Allow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: Claude-SearchBot
Allow: /

User-agent: *
Allow: /

Sitemap: ${SITE.url}/sitemap-index.xml
Sitemap: ${SITE.url}/sitemap-images.xml
`, { headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
