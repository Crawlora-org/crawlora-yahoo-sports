import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class YahooSportsClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  collegeRankings(params: OperationParamsMap["yahoo-sports-college-rankings"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  draft(params: OperationParamsMap["yahoo-sports-draft"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  dropdownCatalog(params?: OperationParamsMap["yahoo-sports-dropdown-catalog"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  game(params: OperationParamsMap["yahoo-sports-game"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  golfLeaderboard(params: OperationParamsMap["yahoo-sports-golf-leaderboard"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  golfPlayer(params: OperationParamsMap["yahoo-sports-golf-player"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  golfPlayerNews(params: OperationParamsMap["yahoo-sports-golf-player-news"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  golfPlayers(params?: OperationParamsMap["yahoo-sports-golf-players"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  golfSchedule(params: OperationParamsMap["yahoo-sports-golf-schedule"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  home(params?: OperationParamsMap["yahoo-sports-home"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  injuryReport(params: OperationParamsMap["yahoo-sports-injury-report"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  leagueSchedule(params: OperationParamsMap["yahoo-sports-league-schedule"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  leagues(params?: OperationParamsMap["yahoo-sports-leagues"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  mmaFightCard(params?: OperationParamsMap["yahoo-sports-mma-fight-card"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  mmaSchedule(params?: OperationParamsMap["yahoo-sports-mma-schedule"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  moreNews(params?: OperationParamsMap["yahoo-sports-more-news"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  motorsportsRace(params: OperationParamsMap["yahoo-sports-motorsports-race"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  motorsportsSchedule(params: OperationParamsMap["yahoo-sports-motorsports-schedule"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  navigation(params?: OperationParamsMap["yahoo-sports-navigation"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  networkCatalog(params?: OperationParamsMap["yahoo-sports-network-catalog"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  news(params: OperationParamsMap["yahoo-sports-news"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  newsletterArchive(params: OperationParamsMap["yahoo-sports-newsletter-archive"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  newsletters(params?: OperationParamsMap["yahoo-sports-newsletters"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  oddsFeatured(params?: OperationParamsMap["yahoo-sports-odds-featured"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  oddsGame(params: OperationParamsMap["yahoo-sports-odds-game"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  oddsGames(params: OperationParamsMap["yahoo-sports-odds-games"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  oddsTrending(params?: OperationParamsMap["yahoo-sports-odds-trending"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  olympicsMedals(params?: OperationParamsMap["yahoo-sports-olympics-medals"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  player(params: OperationParamsMap["yahoo-sports-player"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  playerSearch(params: OperationParamsMap["yahoo-sports-player-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  playoffBracket(params: OperationParamsMap["yahoo-sports-playoff-bracket"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  playoffBracketCatalog(params: OperationParamsMap["yahoo-sports-playoff-bracket-catalog"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  rssCatalog(params?: OperationParamsMap["yahoo-sports-rss-catalog"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  rssFeed(params: OperationParamsMap["yahoo-sports-rss-feed"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  scheduleCatalog(params: OperationParamsMap["yahoo-sports-schedule-catalog"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  scoreboard(params: OperationParamsMap["yahoo-sports-scoreboard"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  sectionStream(params: OperationParamsMap["yahoo-sports-section-stream"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  soccerScoreboard(params?: OperationParamsMap["yahoo-sports-soccer-scoreboard"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  sportsbookCatalog(params?: OperationParamsMap["yahoo-sports-sportsbook-catalog"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  standings(params: OperationParamsMap["yahoo-sports-standings"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  stats(params: OperationParamsMap["yahoo-sports-stats"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statsCatalog(params?: OperationParamsMap["yahoo-sports-stats-catalog"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  statsDiscovery(params: OperationParamsMap["yahoo-sports-stats-discovery"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  team(params: OperationParamsMap["yahoo-sports-team"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  teamRoster(params: OperationParamsMap["yahoo-sports-team-roster"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  teamSchedule(params: OperationParamsMap["yahoo-sports-team-schedule"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tennisRankings(params: OperationParamsMap["yahoo-sports-tennis-rankings"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tennisSchedule(params?: OperationParamsMap["yahoo-sports-tennis-schedule"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  tennisScoreboard(params?: OperationParamsMap["yahoo-sports-tennis-scoreboard"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  topicNews(params?: OperationParamsMap["yahoo-sports-topic-news"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  videoHeadlines(params: OperationParamsMap["yahoo-sports-video-headlines"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  videoListCatalog(params?: OperationParamsMap["yahoo-sports-video-list-catalog"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  watchSchedule(params?: OperationParamsMap["yahoo-sports-watch-schedule"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  collegeRankings(params: OperationParamsMap["yahoo-sports-college-rankings"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  draft(params: OperationParamsMap["yahoo-sports-draft"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  dropdownCatalog(params?: OperationParamsMap["yahoo-sports-dropdown-catalog"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  game(params: OperationParamsMap["yahoo-sports-game"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  golfLeaderboard(params: OperationParamsMap["yahoo-sports-golf-leaderboard"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  golfPlayer(params: OperationParamsMap["yahoo-sports-golf-player"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  golfPlayerNews(params: OperationParamsMap["yahoo-sports-golf-player-news"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  golfPlayers(params?: OperationParamsMap["yahoo-sports-golf-players"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  golfSchedule(params: OperationParamsMap["yahoo-sports-golf-schedule"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  home(params?: OperationParamsMap["yahoo-sports-home"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  injuryReport(params: OperationParamsMap["yahoo-sports-injury-report"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  leagueSchedule(params: OperationParamsMap["yahoo-sports-league-schedule"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  leagues(params?: OperationParamsMap["yahoo-sports-leagues"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  mmaFightCard(params?: OperationParamsMap["yahoo-sports-mma-fight-card"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  mmaSchedule(params?: OperationParamsMap["yahoo-sports-mma-schedule"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  moreNews(params?: OperationParamsMap["yahoo-sports-more-news"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  motorsportsRace(params: OperationParamsMap["yahoo-sports-motorsports-race"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  motorsportsSchedule(params: OperationParamsMap["yahoo-sports-motorsports-schedule"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  navigation(params?: OperationParamsMap["yahoo-sports-navigation"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  networkCatalog(params?: OperationParamsMap["yahoo-sports-network-catalog"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  news(params: OperationParamsMap["yahoo-sports-news"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  newsletterArchive(params: OperationParamsMap["yahoo-sports-newsletter-archive"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  newsletters(params?: OperationParamsMap["yahoo-sports-newsletters"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  oddsFeatured(params?: OperationParamsMap["yahoo-sports-odds-featured"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  oddsGame(params: OperationParamsMap["yahoo-sports-odds-game"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  oddsGames(params: OperationParamsMap["yahoo-sports-odds-games"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  oddsTrending(params?: OperationParamsMap["yahoo-sports-odds-trending"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  olympicsMedals(params?: OperationParamsMap["yahoo-sports-olympics-medals"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  player(params: OperationParamsMap["yahoo-sports-player"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  playerSearch(params: OperationParamsMap["yahoo-sports-player-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  playoffBracket(params: OperationParamsMap["yahoo-sports-playoff-bracket"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  playoffBracketCatalog(params: OperationParamsMap["yahoo-sports-playoff-bracket-catalog"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  rssCatalog(params?: OperationParamsMap["yahoo-sports-rss-catalog"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  rssFeed(params: OperationParamsMap["yahoo-sports-rss-feed"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  scheduleCatalog(params: OperationParamsMap["yahoo-sports-schedule-catalog"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  scoreboard(params: OperationParamsMap["yahoo-sports-scoreboard"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  sectionStream(params: OperationParamsMap["yahoo-sports-section-stream"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  soccerScoreboard(params?: OperationParamsMap["yahoo-sports-soccer-scoreboard"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  sportsbookCatalog(params?: OperationParamsMap["yahoo-sports-sportsbook-catalog"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  standings(params: OperationParamsMap["yahoo-sports-standings"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  stats(params: OperationParamsMap["yahoo-sports-stats"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statsCatalog(params?: OperationParamsMap["yahoo-sports-stats-catalog"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  statsDiscovery(params: OperationParamsMap["yahoo-sports-stats-discovery"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  team(params: OperationParamsMap["yahoo-sports-team"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  teamRoster(params: OperationParamsMap["yahoo-sports-team-roster"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  teamSchedule(params: OperationParamsMap["yahoo-sports-team-schedule"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tennisRankings(params: OperationParamsMap["yahoo-sports-tennis-rankings"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tennisSchedule(params?: OperationParamsMap["yahoo-sports-tennis-schedule"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  tennisScoreboard(params?: OperationParamsMap["yahoo-sports-tennis-scoreboard"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  topicNews(params?: OperationParamsMap["yahoo-sports-topic-news"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  videoHeadlines(params: OperationParamsMap["yahoo-sports-video-headlines"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  videoListCatalog(params?: OperationParamsMap["yahoo-sports-video-list-catalog"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  watchSchedule(params?: OperationParamsMap["yahoo-sports-watch-schedule"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  collegeRankings(...args: OperationRequestArgs<"yahoo-sports-college-rankings">): Promise<OperationResponseMap["yahoo-sports-college-rankings"]>;
  draft(...args: OperationRequestArgs<"yahoo-sports-draft">): Promise<OperationResponseMap["yahoo-sports-draft"]>;
  dropdownCatalog(...args: OperationRequestArgs<"yahoo-sports-dropdown-catalog">): Promise<OperationResponseMap["yahoo-sports-dropdown-catalog"]>;
  game(...args: OperationRequestArgs<"yahoo-sports-game">): Promise<OperationResponseMap["yahoo-sports-game"]>;
  golfLeaderboard(...args: OperationRequestArgs<"yahoo-sports-golf-leaderboard">): Promise<OperationResponseMap["yahoo-sports-golf-leaderboard"]>;
  golfPlayer(...args: OperationRequestArgs<"yahoo-sports-golf-player">): Promise<OperationResponseMap["yahoo-sports-golf-player"]>;
  golfPlayerNews(...args: OperationRequestArgs<"yahoo-sports-golf-player-news">): Promise<OperationResponseMap["yahoo-sports-golf-player-news"]>;
  golfPlayers(...args: OperationRequestArgs<"yahoo-sports-golf-players">): Promise<OperationResponseMap["yahoo-sports-golf-players"]>;
  golfSchedule(...args: OperationRequestArgs<"yahoo-sports-golf-schedule">): Promise<OperationResponseMap["yahoo-sports-golf-schedule"]>;
  home(...args: OperationRequestArgs<"yahoo-sports-home">): Promise<OperationResponseMap["yahoo-sports-home"]>;
  injuryReport(...args: OperationRequestArgs<"yahoo-sports-injury-report">): Promise<OperationResponseMap["yahoo-sports-injury-report"]>;
  leagueSchedule(...args: OperationRequestArgs<"yahoo-sports-league-schedule">): Promise<OperationResponseMap["yahoo-sports-league-schedule"]>;
  leagues(...args: OperationRequestArgs<"yahoo-sports-leagues">): Promise<OperationResponseMap["yahoo-sports-leagues"]>;
  mmaFightCard(...args: OperationRequestArgs<"yahoo-sports-mma-fight-card">): Promise<OperationResponseMap["yahoo-sports-mma-fight-card"]>;
  mmaSchedule(...args: OperationRequestArgs<"yahoo-sports-mma-schedule">): Promise<OperationResponseMap["yahoo-sports-mma-schedule"]>;
  moreNews(...args: OperationRequestArgs<"yahoo-sports-more-news">): Promise<OperationResponseMap["yahoo-sports-more-news"]>;
  motorsportsRace(...args: OperationRequestArgs<"yahoo-sports-motorsports-race">): Promise<OperationResponseMap["yahoo-sports-motorsports-race"]>;
  motorsportsSchedule(...args: OperationRequestArgs<"yahoo-sports-motorsports-schedule">): Promise<OperationResponseMap["yahoo-sports-motorsports-schedule"]>;
  navigation(...args: OperationRequestArgs<"yahoo-sports-navigation">): Promise<OperationResponseMap["yahoo-sports-navigation"]>;
  networkCatalog(...args: OperationRequestArgs<"yahoo-sports-network-catalog">): Promise<OperationResponseMap["yahoo-sports-network-catalog"]>;
  news(...args: OperationRequestArgs<"yahoo-sports-news">): Promise<OperationResponseMap["yahoo-sports-news"]>;
  newsletterArchive(...args: OperationRequestArgs<"yahoo-sports-newsletter-archive">): Promise<OperationResponseMap["yahoo-sports-newsletter-archive"]>;
  newsletters(...args: OperationRequestArgs<"yahoo-sports-newsletters">): Promise<OperationResponseMap["yahoo-sports-newsletters"]>;
  oddsFeatured(...args: OperationRequestArgs<"yahoo-sports-odds-featured">): Promise<OperationResponseMap["yahoo-sports-odds-featured"]>;
  oddsGame(...args: OperationRequestArgs<"yahoo-sports-odds-game">): Promise<OperationResponseMap["yahoo-sports-odds-game"]>;
  oddsGames(...args: OperationRequestArgs<"yahoo-sports-odds-games">): Promise<OperationResponseMap["yahoo-sports-odds-games"]>;
  oddsTrending(...args: OperationRequestArgs<"yahoo-sports-odds-trending">): Promise<OperationResponseMap["yahoo-sports-odds-trending"]>;
  olympicsMedals(...args: OperationRequestArgs<"yahoo-sports-olympics-medals">): Promise<OperationResponseMap["yahoo-sports-olympics-medals"]>;
  player(...args: OperationRequestArgs<"yahoo-sports-player">): Promise<OperationResponseMap["yahoo-sports-player"]>;
  playerSearch(...args: OperationRequestArgs<"yahoo-sports-player-search">): Promise<OperationResponseMap["yahoo-sports-player-search"]>;
  playoffBracket(...args: OperationRequestArgs<"yahoo-sports-playoff-bracket">): Promise<OperationResponseMap["yahoo-sports-playoff-bracket"]>;
  playoffBracketCatalog(...args: OperationRequestArgs<"yahoo-sports-playoff-bracket-catalog">): Promise<OperationResponseMap["yahoo-sports-playoff-bracket-catalog"]>;
  rssCatalog(...args: OperationRequestArgs<"yahoo-sports-rss-catalog">): Promise<OperationResponseMap["yahoo-sports-rss-catalog"]>;
  rssFeed(...args: OperationRequestArgs<"yahoo-sports-rss-feed">): Promise<OperationResponseMap["yahoo-sports-rss-feed"]>;
  scheduleCatalog(...args: OperationRequestArgs<"yahoo-sports-schedule-catalog">): Promise<OperationResponseMap["yahoo-sports-schedule-catalog"]>;
  scoreboard(...args: OperationRequestArgs<"yahoo-sports-scoreboard">): Promise<OperationResponseMap["yahoo-sports-scoreboard"]>;
  sectionStream(...args: OperationRequestArgs<"yahoo-sports-section-stream">): Promise<OperationResponseMap["yahoo-sports-section-stream"]>;
  soccerScoreboard(...args: OperationRequestArgs<"yahoo-sports-soccer-scoreboard">): Promise<OperationResponseMap["yahoo-sports-soccer-scoreboard"]>;
  sportsbookCatalog(...args: OperationRequestArgs<"yahoo-sports-sportsbook-catalog">): Promise<OperationResponseMap["yahoo-sports-sportsbook-catalog"]>;
  standings(...args: OperationRequestArgs<"yahoo-sports-standings">): Promise<OperationResponseMap["yahoo-sports-standings"]>;
  stats(...args: OperationRequestArgs<"yahoo-sports-stats">): Promise<OperationResponseMap["yahoo-sports-stats"]>;
  statsCatalog(...args: OperationRequestArgs<"yahoo-sports-stats-catalog">): Promise<OperationResponseMap["yahoo-sports-stats-catalog"]>;
  statsDiscovery(...args: OperationRequestArgs<"yahoo-sports-stats-discovery">): Promise<OperationResponseMap["yahoo-sports-stats-discovery"]>;
  team(...args: OperationRequestArgs<"yahoo-sports-team">): Promise<OperationResponseMap["yahoo-sports-team"]>;
  teamRoster(...args: OperationRequestArgs<"yahoo-sports-team-roster">): Promise<OperationResponseMap["yahoo-sports-team-roster"]>;
  teamSchedule(...args: OperationRequestArgs<"yahoo-sports-team-schedule">): Promise<OperationResponseMap["yahoo-sports-team-schedule"]>;
  tennisRankings(...args: OperationRequestArgs<"yahoo-sports-tennis-rankings">): Promise<OperationResponseMap["yahoo-sports-tennis-rankings"]>;
  tennisSchedule(...args: OperationRequestArgs<"yahoo-sports-tennis-schedule">): Promise<OperationResponseMap["yahoo-sports-tennis-schedule"]>;
  tennisScoreboard(...args: OperationRequestArgs<"yahoo-sports-tennis-scoreboard">): Promise<OperationResponseMap["yahoo-sports-tennis-scoreboard"]>;
  topicNews(...args: OperationRequestArgs<"yahoo-sports-topic-news">): Promise<OperationResponseMap["yahoo-sports-topic-news"]>;
  videoHeadlines(...args: OperationRequestArgs<"yahoo-sports-video-headlines">): Promise<OperationResponseMap["yahoo-sports-video-headlines"]>;
  videoListCatalog(...args: OperationRequestArgs<"yahoo-sports-video-list-catalog">): Promise<OperationResponseMap["yahoo-sports-video-list-catalog"]>;
  watchSchedule(...args: OperationRequestArgs<"yahoo-sports-watch-schedule">): Promise<OperationResponseMap["yahoo-sports-watch-schedule"]>;
}
export { YahooSportsClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default YahooSportsClient;
