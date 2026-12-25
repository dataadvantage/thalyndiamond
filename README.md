# thalyndiamond.com

Static site built with [Astro](https://astro.build/) and Tailwind CSS 3. Netlify deploys it.

## Develop

Use the Node version in `.nvmrc`.

```
npm install
npm start        # dev server
npm run build    # production build in dist/
npm run preview  # serve dist/
```

## Edit

- Products: `src/content/products/*.md`. The file name is the URL.
- Images: `src/static/img/`. The build makes the resized WebP and fallback files.
- Contact details and navigation: `src/data/site.ts`.
- Pages: `src/pages/`.
