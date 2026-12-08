import { TokopediaScraperClient } from "../node/index.mjs";

const client = new TokopediaScraperClient(process.env.APIFY_TOKEN);
const products = await client.searchProducts({ keywords: ["iphone 15"], officialStoreOnly: true, minPrice: 5000000, maxItems: 5 });
console.log(products.map((p) => ({ title: p.title, priceIdr: p.priceIdr, soldCount: p.soldCount, shop: p.shopName })));
