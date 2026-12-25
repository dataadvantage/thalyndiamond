import { getCollection } from "astro:content";

export async function getProducts() {
	const products = await getCollection("products");
	return products.sort((a, b) => (a.id < b.id ? -1 : 1));
}
