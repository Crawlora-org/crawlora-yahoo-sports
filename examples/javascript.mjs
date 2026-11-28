import { YahooSportsClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new YahooSportsClient({ apiKey });

  const dropdownCatalog = await client.dropdownCatalog({  });
  console.log("dropdownCatalog", dropdownCatalog);
  const game = await client.game({ league: "nfl" });
  console.log("game", game);
