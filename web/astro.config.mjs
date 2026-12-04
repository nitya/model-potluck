import { defineConfig } from 'astro/config';

// SITE_URL + BASE_PATH make share links and og:image absolute on the hosted site.
// Defaults target GitHub Pages: https://nitya.github.io/model-potluck
const site = process.env.SITE_URL ?? 'https://nitya.github.io';
const base = process.env.BASE_PATH ?? '/model-potluck';

export default defineConfig({
  site,
  base,
  trailingSlash: 'ignore',
  server: { port: 4321 },
});
