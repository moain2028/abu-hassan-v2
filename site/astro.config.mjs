// @ts-check
import { defineConfig } from 'astro/config';
import tailwindcss from '@tailwindcss/vite';
import sitemap from '@astrojs/sitemap';

export default defineConfig({
  site: 'https://keifshuyukh.com',
  trailingSlash: 'ignore',
  build: { inlineStylesheets: 'always', format: 'directory' },
  compressHTML: true,
  integrations: [sitemap({ filter: (p) => !p.includes('404'), i18n: { defaultLocale: 'ar', locales: { ar: 'ar-SA' } } })],
  image: { responsiveStyles: false },
  vite: { plugins: [tailwindcss()] },
});
