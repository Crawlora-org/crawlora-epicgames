import { EpicGamesClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new EpicGamesClient({ apiKey });

  const search = await client.search({ keywords: "Hades", count: 5 });
  console.log("search", search);
  const categories = await client.categories({ locale: "en-US" });
  console.log("categories", categories);
