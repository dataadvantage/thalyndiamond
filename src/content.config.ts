import { defineCollection } from "astro:content";
import { glob } from "astro/loaders";
import { z } from "astro/zod";

const products = defineCollection({
	// The file name is the product URL: halo-ring.md -> /products/halo-ring/
	loader: glob({ base: "./src/content/products", pattern: "*.md" }),
	schema: ({ image }) =>
		z.object({
			name: z.string(),
			description: z.string().optional(),
			thumbnail: image(),
			images: z.array(image()).default([]),
		}),
});

export const collections = { products };
