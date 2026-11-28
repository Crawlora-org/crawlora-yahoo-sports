import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class YahooSportsClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-yahoo-sports-js/0.1.0" });
    this["collegeRankings"] = (...args) => this.request("yahoo-sports-college-rankings", ...args);
    this["draft"] = (...args) => this.request("yahoo-sports-draft", ...args);
    this["dropdownCatalog"] = (...args) => this.request("yahoo-sports-dropdown-catalog", ...args);
    this["game"] = (...args) => this.request("yahoo-sports-game", ...args);
    this["golfLeaderboard"] = (...args) => this.request("yahoo-sports-golf-leaderboard", ...args);
    this["golfPlayer"] = (...args) => this.request("yahoo-sports-golf-player", ...args);
    this["golfPlayerNews"] = (...args) => this.request("yahoo-sports-golf-player-news", ...args);
    this["golfPlayers"] = (...args) => this.request("yahoo-sports-golf-players", ...args);
    this["golfSchedule"] = (...args) => this.request("yahoo-sports-golf-schedule", ...args);
    this["home"] = (...args) => this.request("yahoo-sports-home", ...args);
    this["injuryReport"] = (...args) => this.request("yahoo-sports-injury-report", ...args);
    this["leagueSchedule"] = (...args) => this.request("yahoo-sports-league-schedule", ...args);
    this["leagues"] = (...args) => this.request("yahoo-sports-leagues", ...args);
    this["mmaFightCard"] = (...args) => this.request("yahoo-sports-mma-fight-card", ...args);
    this["mmaSchedule"] = (...args) => this.request("yahoo-sports-mma-schedule", ...args);
    this["moreNews"] = (...args) => this.request("yahoo-sports-more-news", ...args);
    this["motorsportsRace"] = (...args) => this.request("yahoo-sports-motorsports-race", ...args);
    this["motorsportsSchedule"] = (...args) => this.request("yahoo-sports-motorsports-schedule", ...args);
    this["navigation"] = (...args) => this.request("yahoo-sports-navigation", ...args);
    this["networkCatalog"] = (...args) => this.request("yahoo-sports-network-catalog", ...args);
    this["news"] = (...args) => this.request("yahoo-sports-news", ...args);
    this["newsletterArchive"] = (...args) => this.request("yahoo-sports-newsletter-archive", ...args);
    this["newsletters"] = (...args) => this.request("yahoo-sports-newsletters", ...args);
    this["oddsFeatured"] = (...args) => this.request("yahoo-sports-odds-featured", ...args);
    this["oddsGame"] = (...args) => this.request("yahoo-sports-odds-game", ...args);
    this["oddsGames"] = (...args) => this.request("yahoo-sports-odds-games", ...args);
    this["oddsTrending"] = (...args) => this.request("yahoo-sports-odds-trending", ...args);
    this["olympicsMedals"] = (...args) => this.request("yahoo-sports-olympics-medals", ...args);
    this["player"] = (...args) => this.request("yahoo-sports-player", ...args);
    this["playerSearch"] = (...args) => this.request("yahoo-sports-player-search", ...args);
    this["playoffBracket"] = (...args) => this.request("yahoo-sports-playoff-bracket", ...args);
    this["playoffBracketCatalog"] = (...args) => this.request("yahoo-sports-playoff-bracket-catalog", ...args);
    this["rssCatalog"] = (...args) => this.request("yahoo-sports-rss-catalog", ...args);
    this["rssFeed"] = (...args) => this.request("yahoo-sports-rss-feed", ...args);
    this["scheduleCatalog"] = (...args) => this.request("yahoo-sports-schedule-catalog", ...args);
    this["scoreboard"] = (...args) => this.request("yahoo-sports-scoreboard", ...args);
    this["sectionStream"] = (...args) => this.request("yahoo-sports-section-stream", ...args);
    this["soccerScoreboard"] = (...args) => this.request("yahoo-sports-soccer-scoreboard", ...args);
    this["sportsbookCatalog"] = (...args) => this.request("yahoo-sports-sportsbook-catalog", ...args);
    this["standings"] = (...args) => this.request("yahoo-sports-standings", ...args);
    this["stats"] = (...args) => this.request("yahoo-sports-stats", ...args);
    this["statsCatalog"] = (...args) => this.request("yahoo-sports-stats-catalog", ...args);
    this["statsDiscovery"] = (...args) => this.request("yahoo-sports-stats-discovery", ...args);
    this["team"] = (...args) => this.request("yahoo-sports-team", ...args);
    this["teamRoster"] = (...args) => this.request("yahoo-sports-team-roster", ...args);
    this["teamSchedule"] = (...args) => this.request("yahoo-sports-team-schedule", ...args);
    this["tennisRankings"] = (...args) => this.request("yahoo-sports-tennis-rankings", ...args);
    this["tennisSchedule"] = (...args) => this.request("yahoo-sports-tennis-schedule", ...args);
    this["tennisScoreboard"] = (...args) => this.request("yahoo-sports-tennis-scoreboard", ...args);
    this["topicNews"] = (...args) => this.request("yahoo-sports-topic-news", ...args);
    this["videoHeadlines"] = (...args) => this.request("yahoo-sports-video-headlines", ...args);
    this["videoListCatalog"] = (...args) => this.request("yahoo-sports-video-list-catalog", ...args);
    this["watchSchedule"] = (...args) => this.request("yahoo-sports-watch-schedule", ...args);
  }
}

export { YahooSportsClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default YahooSportsClient;
