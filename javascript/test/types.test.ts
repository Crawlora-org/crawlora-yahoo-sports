import { YahooSportsClient } from "../src/index.js";

const client = new YahooSportsClient({ apiKey: "test-key" });
void client.collegeRankings({"league": "college-football"});
void client.request("yahoo-sports-college-rankings", {"league": "college-football"});
const streamResponse: Promise<Response> = client.request("yahoo-sports-college-rankings", {"league": "college-football"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("yahoo-sports-college-rankings", {"league": "college-football"}, { responseType: "stream" });
const directStream: Promise<Response> = client.collegeRankings({"league": "college-football"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("yahoo-sports-college-rankings", {"league": "college-football", "poll_type": "sample", "date": "sample", "tz": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("yahoo-sports-college-rankings", {"league": "college-football"}, { responseType: "text" });
void rawText;


void client.dropdownCatalog();
void client.request("yahoo-sports-dropdown-catalog");
// @ts-expect-error The selected operation requires its documented params.
void client.collegeRankings();
