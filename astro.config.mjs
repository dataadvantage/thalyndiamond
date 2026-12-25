import { defineConfig } from "astro/config";

export default defineConfig({
	site: "https://thalyndiamond.com",
	trailingSlash: "always",
	// The default ("jsx") removes line-break spaces between inline elements.
	compressHTML: true,
	build: { inlineStylesheets: "always" },
});
