// @ts-check
import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';
import tailwindcss from '@tailwindcss/vite';

export default defineConfig({
  site: 'https://keifshuyukh.com',
  trailingSlash: 'ignore',
  build: { inlineStylesheets: 'always', format: 'directory' },
  compressHTML: true,
  // draft service×city pages (noindex) stay out of the sitemap until approved — keep in sync with CITY_SERVICES.draft
  integrations: [sitemap({ filter: (u) => !/\/(links|404)\/?$/.test(u) && !/\/cities\/makkah\/qahwajiyat\/?$/.test(u) })],
  image: { responsiveStyles: false },
  vite: {
    plugins: [tailwindcss()],
    server: { allowedHosts: true },
    preview: { allowedHosts: true },
  },
  server: { host: '0.0.0.0', port: 4321 },
});
