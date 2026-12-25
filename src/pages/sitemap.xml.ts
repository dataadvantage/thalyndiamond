import type { APIRoute } from "astro";
import { getProducts } from "../data/products";

export const GET: APIRoute = async ({ site }) => {
	const products = await getProducts();
	const paths = [
		"/",
		"/products/",
		...products.map((product) => `/products/${product.id}/`),
		"/contact-us/",
		"/contact-us-complete/",
	];
	const lastmod = new Date().toISOString().slice(0, 10);
	const urls = paths
		.map((path) => `\t<url>\n\t\t<loc>${new URL(path, site)}</loc>\n\t\t<lastmod>${lastmod}</lastmod>\n\t</url>`)
		.join("\n");

	return new Response(
		`<?xml version="1.0" encoding="utf-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${urls}\n</urlset>\n`,
		{ headers: { "Content-Type": "application/xml" } },
	);
};
