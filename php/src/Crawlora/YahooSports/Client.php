<?php

declare(strict_types=1);

namespace Crawlora\YahooSports;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'yahoo-sports';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 53;
    public const OPERATION_IDS = ["yahoo-sports-college-rankings", "yahoo-sports-draft", "yahoo-sports-dropdown-catalog", "yahoo-sports-game", "yahoo-sports-golf-leaderboard", "yahoo-sports-golf-player", "yahoo-sports-golf-player-news", "yahoo-sports-golf-players", "yahoo-sports-golf-schedule", "yahoo-sports-home", "yahoo-sports-injury-report", "yahoo-sports-league-schedule", "yahoo-sports-leagues", "yahoo-sports-mma-fight-card", "yahoo-sports-mma-schedule", "yahoo-sports-more-news", "yahoo-sports-motorsports-race", "yahoo-sports-motorsports-schedule", "yahoo-sports-navigation", "yahoo-sports-network-catalog", "yahoo-sports-news", "yahoo-sports-newsletter-archive", "yahoo-sports-newsletters", "yahoo-sports-odds-featured", "yahoo-sports-odds-game", "yahoo-sports-odds-games", "yahoo-sports-odds-trending", "yahoo-sports-olympics-medals", "yahoo-sports-player", "yahoo-sports-player-search", "yahoo-sports-playoff-bracket", "yahoo-sports-playoff-bracket-catalog", "yahoo-sports-rss-catalog", "yahoo-sports-rss-feed", "yahoo-sports-schedule-catalog", "yahoo-sports-scoreboard", "yahoo-sports-section-stream", "yahoo-sports-soccer-scoreboard", "yahoo-sports-sportsbook-catalog", "yahoo-sports-standings", "yahoo-sports-stats", "yahoo-sports-stats-catalog", "yahoo-sports-stats-discovery", "yahoo-sports-team", "yahoo-sports-team-roster", "yahoo-sports-team-schedule", "yahoo-sports-tennis-rankings", "yahoo-sports-tennis-schedule", "yahoo-sports-tennis-scoreboard", "yahoo-sports-topic-news", "yahoo-sports-video-headlines", "yahoo-sports-video-list-catalog", "yahoo-sports-watch-schedule"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"yahoo-sports-college-rankings": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-college-rankings", "method": "GET", "params": [{"description": "College ranking league", "enum": ["college-football", "college-basketball", "college-womens-basketball"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "college-football"}, {"description": "Exact Poll Type value from the live rankings filter catalog; defaults to the page's current poll", "in": "query", "name": "poll_type", "type": "string", "x-example": "AP_TOP_25"}, {"description": "Exact Poll Date selector value from the live catalog (college football only)", "in": "query", "name": "date", "type": "string", "x-example": "2026-10-25-07:00"}, {"description": "Optional IANA timezone for game times embedded in ranking rows; defaults to UTC", "in": "query", "name": "tz", "type": "string", "x-example": "Asia/Shanghai"}], "path": "/yahoo-sports/college-rankings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["college-football", "college-basketball", "college-womens-basketball"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "poll_type", "type": "string"}, {"in": "query", "name": "date", "type": "string"}, {"in": "query", "name": "tz", "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-draft": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-draft", "method": "GET", "params": [{"description": "Yahoo draft league; use yahoo-sports-leagues (draft=true)", "enum": ["nfl", "nba"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nfl"}, {"description": "Yahoo Draft page: results, mock, big-board, or news; defaults to results", "enum": ["results", "mock", "big-board", "news"], "in": "query", "name": "view", "type": "string", "x-example": "results"}], "path": "/yahoo-sports/draft", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["nfl", "nba"], "in": "query", "name": "league", "required": true, "type": "string"}, {"enum": ["results", "mock", "big-board", "news"], "in": "query", "name": "view", "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-dropdown-catalog": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-dropdown-catalog", "method": "GET", "params": [], "path": "/yahoo-sports/dropdown-catalog", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-sports-game": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-game", "method": "GET", "params": [{"description": "League key", "enum": ["nfl", "nba", "wnba", "mlb", "nhl", "college-football", "college-basketball", "college-womens-basketball", "soccer", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "champions-league", "nwsl", "ligamx-apertura", "ligamx-clausura", "copa-america", "club-world-cup", "world-cup", "concacaf-champions-cup", "concacaf-gold-cup", "concacaf-league", "womens-world-cup", "europa-league", "euro-championship"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "mlb"}, {"description": "Yahoo game slug for direct league pages; supply game or game_url", "in": "query", "name": "game", "type": "string", "x-example": "cleveland-guardians-detroit-tigers-460811106"}, {"description": "Exact game.url from a soccer scoreboard; requires league=soccer and cannot be combined with game", "in": "query", "name": "game_url", "type": "string", "x-example": "https://sports.yahoo.com/soccer/european-championship-finals/belgium-france-13514469/"}], "path": "/yahoo-sports/game", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["nfl", "nba", "wnba", "mlb", "nhl", "college-football", "college-basketball", "college-womens-basketball", "soccer", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "champions-league", "nwsl", "ligamx-apertura", "ligamx-clausura", "copa-america", "club-world-cup", "world-cup", "concacaf-champions-cup", "concacaf-gold-cup", "concacaf-league", "womens-world-cup", "europa-league", "euro-championship"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "game", "type": "string"}, {"in": "query", "name": "game_url", "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-golf-leaderboard": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-golf-leaderboard", "method": "GET", "params": [{"description": "Yahoo Sports golf tournament id from a golf-schedule response's id field", "in": "query", "name": "tournament", "required": true, "type": "string", "x-example": "golf.e.23"}, {"description": "4-digit season year (a tournament id is reused across years); defaults to the tournament's most recent season", "in": "query", "name": "season", "type": "integer", "x-example": 2026}], "path": "/yahoo-sports/golf-leaderboard", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "tournament", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "integer"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-golf-player": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-golf-player", "method": "GET", "params": [{"description": "Canonical Yahoo Golf player profile URL", "in": "query", "name": "player_url", "required": true, "type": "string", "x-example": "https://sports.yahoo.com/golf/players/Ludvig+Aberg/22880/"}], "path": "/yahoo-sports/golf-player", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "player_url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-golf-player-news": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-golf-player-news", "method": "GET", "params": [{"description": "Canonical Yahoo Golf player URL", "in": "query", "name": "player_url", "required": true, "type": "string", "x-example": "https://sports.yahoo.com/golf/players/Ludvig+Aberg/22880/"}, {"description": "Top News or Latest", "enum": ["top", "latest"], "in": "query", "name": "mode", "type": "string", "x-example": "latest"}, {"description": "Opaque next_cursor returned by a previous latest response", "in": "query", "name": "cursor", "type": "string"}], "path": "/yahoo-sports/golf-player-news", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "player_url", "required": true, "type": "string"}, {"enum": ["top", "latest"], "in": "query", "name": "mode", "type": "string"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-golf-players": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-golf-players", "method": "GET", "params": [], "path": "/yahoo-sports/golf-players", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-sports-golf-schedule": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-golf-schedule", "method": "GET", "params": [{"description": "Golf tour key", "enum": ["pga-tour", "pga-european-tours", "lpga-tour", "champions-tour", "european-tour", "korn-ferry-tour"], "in": "query", "name": "tour", "required": true, "type": "string", "x-example": "pga-tour"}, {"description": "4-digit season year; defaults to the tour's current season", "in": "query", "name": "season", "type": "integer", "x-example": 2026}], "path": "/yahoo-sports/golf-schedule", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["pga-tour", "pga-european-tours", "lpga-tour", "champions-tour", "european-tour", "korn-ferry-tour"], "in": "query", "name": "tour", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "integer"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-home": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-home", "method": "GET", "params": [], "path": "/yahoo-sports/home", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-sports-injury-report": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-injury-report", "method": "GET", "params": [{"description": "League with an injury page", "enum": ["nfl", "nba", "mlb", "nhl"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nba"}, {"description": "Optional Yahoo team ID from yahoo-sports-dropdown-catalog; omit for All Teams", "in": "query", "name": "team_id", "type": "string", "x-example": "nba.t.21"}], "path": "/yahoo-sports/injury-report", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["nfl", "nba", "mlb", "nhl"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "team_id", "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-league-schedule": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-league-schedule", "method": "GET", "params": [{"description": "Yahoo league key", "enum": ["nfl", "nba", "mlb", "nhl", "wnba", "college-football", "college-basketball", "college-womens-basketball"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nfl"}, {"description": "Optional season year from yahoo-sports-schedule-catalog", "in": "query", "name": "season", "type": "integer", "x-example": 2026}, {"description": "Optional date filter in YYYY-MM-DD form; for schedule pages with date tabs", "in": "query", "name": "date", "type": "string", "x-example": "2026-10-04"}, {"description": "Optional week value from yahoo-sports-schedule-catalog", "in": "query", "name": "week", "type": "integer", "x-example": 9}, {"description": "Optional week phase from the catalog", "enum": ["PRESEASON", "REGULAR_SEASON", "POSTSEASON"], "in": "query", "name": "seasonPhase", "type": "string", "x-example": "REGULAR_SEASON"}, {"description": "Exact leagueFilter value from the schedule catalog (NCAAF/NCAAB/NCAAW conference, division or Top 25 option)", "in": "query", "name": "leagueFilter", "type": "string"}], "path": "/yahoo-sports/league-schedule", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["nfl", "nba", "mlb", "nhl", "wnba", "college-football", "college-basketball", "college-womens-basketball"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "integer"}, {"in": "query", "name": "date", "type": "string"}, {"in": "query", "name": "week", "type": "integer"}, {"enum": ["PRESEASON", "REGULAR_SEASON", "POSTSEASON"], "in": "query", "name": "seasonPhase", "type": "string"}, {"in": "query", "name": "leagueFilter", "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-leagues": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-leagues", "method": "GET", "params": [], "path": "/yahoo-sports/leagues", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-sports-mma-fight-card": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-mma-fight-card", "method": "GET", "params": [], "path": "/yahoo-sports/mma-fight-card", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-sports-mma-schedule": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-mma-schedule", "method": "GET", "params": [], "path": "/yahoo-sports/mma-schedule", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-sports-more-news": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-more-news", "method": "GET", "params": [{"default": 1, "description": "1-based Yahoo More News page number; defaults to 1", "in": "query", "minimum": 1, "name": "page", "type": "integer", "x-example": 2}], "path": "/yahoo-sports/more-news", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-motorsports-race": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-motorsports-race", "method": "GET", "params": [{"description": "Motorsports series key", "enum": ["f1", "nascar"], "in": "query", "name": "series", "required": true, "type": "string", "x-example": "f1"}, {"description": "Yahoo Sports race slug from a motorsports-schedule response's race url", "in": "query", "name": "race", "required": true, "type": "string", "x-example": "australian-grand-prix-2026-2961"}], "path": "/yahoo-sports/motorsports-race", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["f1", "nascar"], "in": "query", "name": "series", "required": true, "type": "string"}, {"in": "query", "name": "race", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-motorsports-schedule": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-motorsports-schedule", "method": "GET", "params": [{"description": "Motorsports series key", "enum": ["f1", "nascar"], "in": "query", "name": "series", "required": true, "type": "string", "x-example": "f1"}, {"description": "4-digit season year; defaults to the current season", "in": "query", "name": "season", "type": "integer", "x-example": 2026}], "path": "/yahoo-sports/motorsports-schedule", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["f1", "nascar"], "in": "query", "name": "series", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "integer"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-navigation": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-navigation", "method": "GET", "params": [{"description": "Full Yahoo Sports page URL; leave blank for home navigation", "in": "query", "name": "section_url", "type": "string", "x-example": "https://sports.yahoo.com/golf/"}], "path": "/yahoo-sports/navigation", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "section_url", "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-network-catalog": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-network-catalog", "method": "GET", "params": [], "path": "/yahoo-sports/network-catalog", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-sports-news": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-news", "method": "GET", "params": [{"description": "League key", "enum": ["nfl", "nba", "wnba", "mlb", "nhl", "college-football", "college-basketball", "college-womens-basketball", "soccer", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "champions-league", "nwsl", "ligamx-apertura", "ligamx-clausura", "copa-america", "club-world-cup", "world-cup", "concacaf-champions-cup", "concacaf-gold-cup", "concacaf-league", "womens-world-cup", "europa-league", "euro-championship"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nfl"}], "path": "/yahoo-sports/news", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["nfl", "nba", "wnba", "mlb", "nhl", "college-football", "college-basketball", "college-womens-basketball", "soccer", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "champions-league", "nwsl", "ligamx-apertura", "ligamx-clausura", "copa-america", "club-world-cup", "world-cup", "concacaf-champions-cup", "concacaf-gold-cup", "concacaf-league", "womens-world-cup", "europa-league", "euro-championship"], "in": "query", "name": "league", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-newsletter-archive": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-newsletter-archive", "method": "GET", "params": [{"description": "Newsletter slug from yahoo-sports-newsletters", "in": "query", "name": "newsletter", "required": true, "type": "string", "x-example": "yahoo-sports-am"}, {"default": 1, "description": "1-based Yahoo archive page number; defaults to 1", "in": "query", "minimum": 1, "name": "page", "type": "integer", "x-example": 2}], "path": "/yahoo-sports/newsletter-archive", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "newsletter", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-newsletters": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-newsletters", "method": "GET", "params": [], "path": "/yahoo-sports/newsletters", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-sports-odds-featured": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-odds-featured", "method": "GET", "params": [], "path": "/yahoo-sports/odds-featured", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-sports-odds-game": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-odds-game", "method": "GET", "params": [{"description": "Yahoo game ID from an odds game list", "in": "query", "name": "game_id", "required": true, "type": "string", "x-example": "nfl.g.20261101002"}, {"description": "Optional IANA timezone for game time display; defaults to UTC", "in": "query", "name": "tz", "type": "string", "x-example": "Asia/Shanghai"}], "path": "/yahoo-sports/odds-game", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "game_id", "required": true, "type": "string"}, {"in": "query", "name": "tz", "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-odds-games": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-odds-games", "method": "GET", "params": [{"description": "Exact Graphite league value from yahoo-sports-sportsbook-catalog", "enum": ["nfl", "ncaaf", "nba", "mlb", "nhl", "ncaab", "ncaaw", "wnba", "soccer.l.fbgb", "soccer.l.fbchampions", "soccer.l.mls", "soccer.l.fbes", "soccer.l.fbwcup", "golf", "ten"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nfl"}], "path": "/yahoo-sports/odds-games", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["nfl", "ncaaf", "nba", "mlb", "nhl", "ncaab", "ncaaw", "wnba", "soccer.l.fbgb", "soccer.l.fbchampions", "soccer.l.mls", "soccer.l.fbes", "soccer.l.fbwcup", "golf", "ten"], "in": "query", "name": "league", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-odds-trending": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-odds-trending", "method": "GET", "params": [], "path": "/yahoo-sports/odds-trending", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-sports-olympics-medals": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-olympics-medals", "method": "GET", "params": [], "path": "/yahoo-sports/olympics-medals", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-sports-player": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-player", "method": "GET", "params": [{"description": "League key", "enum": ["nfl", "nba", "wnba", "mlb", "nhl", "college-football", "college-basketball", "college-womens-basketball", "soccer", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "champions-league", "nwsl", "ligamx-apertura", "ligamx-clausura", "copa-america", "club-world-cup", "world-cup", "concacaf-champions-cup", "concacaf-gold-cup", "concacaf-league", "womens-world-cup", "europa-league", "euro-championship"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nfl"}, {"description": "Numeric Yahoo Sports player id", "in": "query", "name": "player", "required": true, "type": "string", "x-example": "42019"}], "path": "/yahoo-sports/player", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["nfl", "nba", "wnba", "mlb", "nhl", "college-football", "college-basketball", "college-womens-basketball", "soccer", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "champions-league", "nwsl", "ligamx-apertura", "ligamx-clausura", "copa-america", "club-world-cup", "world-cup", "concacaf-champions-cup", "concacaf-gold-cup", "concacaf-league", "womens-world-cup", "europa-league", "euro-championship"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "player", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-player-search": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-player-search", "method": "GET", "params": [{"description": "Player-search page key", "enum": ["nfl", "nba", "mlb", "golf"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nba"}, {"description": "Player name or prefix (at least three characters)", "in": "query", "name": "name", "required": true, "type": "string", "x-example": "LeBron"}], "path": "/yahoo-sports/player-search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["nfl", "nba", "mlb", "golf"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "name", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-playoff-bracket": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-playoff-bracket", "method": "GET", "params": [{"description": "Yahoo league key", "enum": ["nfl", "nba", "mlb", "wnba", "college-football", "college-basketball", "college-womens-basketball"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nba"}, {"description": "Optional season year from yahoo-sports-playoff-bracket-catalog; defaults to Yahoo's current season", "in": "query", "name": "season", "type": "integer", "x-example": 2025}], "path": "/yahoo-sports/playoff-bracket", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["nfl", "nba", "mlb", "wnba", "college-football", "college-basketball", "college-womens-basketball"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "integer"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-playoff-bracket-catalog": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-playoff-bracket-catalog", "method": "GET", "params": [{"description": "Yahoo league key", "enum": ["nfl", "nba", "mlb", "wnba", "college-football", "college-basketball", "college-womens-basketball"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nba"}], "path": "/yahoo-sports/playoff-bracket-catalog", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["nfl", "nba", "mlb", "wnba", "college-football", "college-basketball", "college-womens-basketball"], "in": "query", "name": "league", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-rss-catalog": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-rss-catalog", "method": "GET", "params": [], "path": "/yahoo-sports/rss-catalog", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-sports-rss-feed": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-rss-feed", "method": "GET", "params": [{"description": "Feed key from yahoo-sports-rss-catalog", "in": "query", "name": "feed", "required": true, "type": "string", "x-example": "general-news"}], "path": "/yahoo-sports/rss-feed", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "feed", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-schedule-catalog": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-schedule-catalog", "method": "GET", "params": [{"description": "Yahoo league key", "enum": ["nfl", "nba", "mlb", "nhl", "wnba", "college-football", "college-basketball", "college-womens-basketball"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nfl"}], "path": "/yahoo-sports/schedule-catalog", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["nfl", "nba", "mlb", "nhl", "wnba", "college-football", "college-basketball", "college-womens-basketball"], "in": "query", "name": "league", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-scoreboard": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-scoreboard", "method": "GET", "params": [{"description": "League key", "enum": ["nfl", "nba", "wnba", "mlb", "nhl", "college-football", "college-basketball", "college-womens-basketball", "soccer", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "champions-league", "nwsl", "ligamx-apertura", "ligamx-clausura", "copa-america", "club-world-cup", "world-cup", "concacaf-champions-cup", "concacaf-gold-cup", "concacaf-league", "womens-world-cup", "europa-league", "euro-championship"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nfl"}, {"description": "Date as YYYY-MM-DD; defaults to Yahoo Sports' current scoreboard date", "in": "query", "name": "date", "type": "string", "x-example": "2026-08-13"}, {"description": "Optional root soccer scoreboard month from 1 to 12; only with league=soccer", "in": "query", "name": "month", "type": "integer", "x-example": 11}, {"description": "Exact source competition id from yahoo-sports-soccer-scoreboard; only with league=soccer", "in": "query", "name": "competition_id", "type": "string", "x-example": "soccer.l.fbgb"}, {"description": "Optional season year for a direct soccer competition page; discover values from yahoo-sports-soccer-scoreboard", "in": "query", "name": "season", "type": "integer", "x-example": 2025}], "path": "/yahoo-sports/scoreboard", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["nfl", "nba", "wnba", "mlb", "nhl", "college-football", "college-basketball", "college-womens-basketball", "soccer", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "champions-league", "nwsl", "ligamx-apertura", "ligamx-clausura", "copa-america", "club-world-cup", "world-cup", "concacaf-champions-cup", "concacaf-gold-cup", "concacaf-league", "womens-world-cup", "europa-league", "euro-championship"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "date", "type": "string"}, {"in": "query", "name": "month", "type": "integer"}, {"in": "query", "name": "competition_id", "type": "string"}, {"in": "query", "name": "season", "type": "integer"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-section-stream": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-section-stream", "method": "GET", "params": [{"description": "Full HTTPS Yahoo Sports article-list URL from yahoo-sports-navigation", "in": "query", "name": "section_url", "required": true, "type": "string", "x-example": "https://sports.yahoo.com/indycar/"}, {"description": "Exact upstream pageOffset. Defaults to the section page's initial offset; use page_info.start + page_info.count for the next page", "in": "query", "name": "page_offset", "type": "integer", "x-example": 10}], "path": "/yahoo-sports/section-stream", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "section_url", "required": true, "type": "string"}, {"in": "query", "name": "page_offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-soccer-scoreboard": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-soccer-scoreboard", "method": "GET", "params": [{"description": "Date as YYYY-MM-DD; defaults to Yahoo Sports' current soccer scoreboard date", "in": "query", "name": "date", "type": "string", "x-example": "2026-11-01"}, {"description": "Optional Yahoo soccer scoreboard month number (1–12); may be combined with date", "in": "query", "name": "month", "type": "integer", "x-example": 10}, {"description": "Exact source competition id from this response's competitions catalog; mirrors the page's client-side selector", "in": "query", "name": "competition_id", "type": "string", "x-example": "soccer.l.fbgb"}], "path": "/yahoo-sports/soccer-scoreboard", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "date", "type": "string"}, {"in": "query", "name": "month", "type": "integer"}, {"in": "query", "name": "competition_id", "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-sportsbook-catalog": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-sportsbook-catalog", "method": "GET", "params": [], "path": "/yahoo-sports/sportsbook-catalog", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-sports-standings": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-standings", "method": "GET", "params": [{"description": "League key", "enum": ["nfl", "nba", "wnba", "mlb", "nhl", "college-football", "college-basketball", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "champions-league", "nwsl", "ligamx-apertura", "ligamx-clausura", "world-cup", "europa-league"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "mlb"}, {"description": "Optional soccer standings season from yahoo-sports-soccer-scoreboard", "in": "query", "name": "season", "type": "integer", "x-example": 2026}], "path": "/yahoo-sports/standings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["nfl", "nba", "wnba", "mlb", "nhl", "college-football", "college-basketball", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "champions-league", "nwsl", "ligamx-apertura", "ligamx-clausura", "world-cup", "europa-league"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "integer"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-stats": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-stats", "method": "GET", "params": [{"description": "Stats league key", "enum": ["nfl", "nba", "mlb", "nhl", "wnba", "college-football", "college-basketball", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "ligamx-clausura", "world-cup", "concacaf-gold-cup", "golf"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nba"}, {"description": "Stats page type; defaults to individual", "enum": ["individual", "weekly", "team"], "in": "query", "name": "pageType", "type": "string", "x-example": "individual"}, {"description": "Tab id from the response's tabs list; defaults to 0", "in": "query", "name": "selectedTable", "type": "integer", "x-example": 0}, {"description": "Qualified leaders filter, when listed by stats-discovery", "in": "query", "name": "qualified", "type": "boolean", "x-example": false}, {"description": "Structure id from stats-discovery, e.g. nba.struct.conf.1", "in": "query", "name": "leagueStructure", "type": "string"}, {"description": "Position id from stats-discovery, e.g. POINT_GUARD", "in": "query", "name": "positionIds", "type": "string"}, {"description": "Split/situation id from stats-discovery, e.g. HOME", "in": "query", "name": "cutTypeIds", "type": "string"}, {"description": "Sort id from the response's sort_stat_ids, e.g. TOTAL_REBOUNDS_PER_GAME", "in": "query", "name": "sortStatId", "type": "string"}, {"description": "Week number from stats-discovery; pair with weekSeasonPhase", "in": "query", "name": "week", "type": "integer"}, {"description": "Phase value paired with week, e.g. REGULAR_SEASON or POSTSEASON", "in": "query", "name": "weekSeasonPhase", "type": "string"}], "path": "/yahoo-sports/stats", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["nfl", "nba", "mlb", "nhl", "wnba", "college-football", "college-basketball", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "ligamx-clausura", "world-cup", "concacaf-gold-cup", "golf"], "in": "query", "name": "league", "required": true, "type": "string"}, {"enum": ["individual", "weekly", "team"], "in": "query", "name": "pageType", "type": "string"}, {"in": "query", "name": "selectedTable", "type": "integer"}, {"in": "query", "name": "qualified", "type": "boolean"}, {"in": "query", "name": "leagueStructure", "type": "string"}, {"in": "query", "name": "positionIds", "type": "string"}, {"in": "query", "name": "cutTypeIds", "type": "string"}, {"in": "query", "name": "sortStatId", "type": "string"}, {"in": "query", "name": "week", "type": "integer"}, {"in": "query", "name": "weekSeasonPhase", "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-stats-catalog": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-stats-catalog", "method": "GET", "params": [], "path": "/yahoo-sports/stats-catalog", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-sports-stats-discovery": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-stats-discovery", "method": "GET", "params": [{"description": "Stats league key", "enum": ["nfl", "nba", "mlb", "nhl", "wnba", "college-football", "college-basketball", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "ligamx-clausura", "world-cup", "concacaf-gold-cup", "golf"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nba"}, {"description": "Stats page type; defaults to individual", "enum": ["individual", "weekly", "team"], "in": "query", "name": "pageType", "type": "string", "x-example": "individual"}], "path": "/yahoo-sports/stats-discovery", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["nfl", "nba", "mlb", "nhl", "wnba", "college-football", "college-basketball", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "ligamx-clausura", "world-cup", "concacaf-gold-cup", "golf"], "in": "query", "name": "league", "required": true, "type": "string"}, {"enum": ["individual", "weekly", "team"], "in": "query", "name": "pageType", "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-team": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-team", "method": "GET", "params": [{"description": "League key", "enum": ["nfl", "nba", "wnba", "mlb", "nhl", "college-football", "college-basketball", "college-womens-basketball", "soccer", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "champions-league", "nwsl", "ligamx-apertura", "ligamx-clausura", "copa-america", "club-world-cup", "world-cup", "concacaf-champions-cup", "concacaf-gold-cup", "concacaf-league", "womens-world-cup", "europa-league", "euro-championship"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nfl"}, {"description": "Yahoo Sports team slug", "in": "query", "name": "team", "required": true, "type": "string", "x-example": "green-bay"}], "path": "/yahoo-sports/team", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["nfl", "nba", "wnba", "mlb", "nhl", "college-football", "college-basketball", "college-womens-basketball", "soccer", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "champions-league", "nwsl", "ligamx-apertura", "ligamx-clausura", "copa-america", "club-world-cup", "world-cup", "concacaf-champions-cup", "concacaf-gold-cup", "concacaf-league", "womens-world-cup", "europa-league", "euro-championship"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "team", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-team-roster": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-team-roster", "method": "GET", "params": [{"description": "League key", "enum": ["nfl", "nba", "wnba", "mlb", "nhl", "college-football", "college-basketball", "college-womens-basketball", "soccer", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "champions-league", "nwsl", "ligamx-apertura", "ligamx-clausura", "copa-america", "club-world-cup", "world-cup", "concacaf-champions-cup", "concacaf-gold-cup", "concacaf-league", "womens-world-cup", "europa-league", "euro-championship"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nfl"}, {"description": "Yahoo Sports team slug", "in": "query", "name": "team", "required": true, "type": "string", "x-example": "green-bay"}], "path": "/yahoo-sports/team-roster", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["nfl", "nba", "wnba", "mlb", "nhl", "college-football", "college-basketball", "college-womens-basketball", "soccer", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "champions-league", "nwsl", "ligamx-apertura", "ligamx-clausura", "copa-america", "club-world-cup", "world-cup", "concacaf-champions-cup", "concacaf-gold-cup", "concacaf-league", "womens-world-cup", "europa-league", "euro-championship"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "team", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-team-schedule": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-team-schedule", "method": "GET", "params": [{"description": "League key", "enum": ["nfl", "nba", "wnba", "mlb", "nhl", "college-football", "college-basketball", "college-womens-basketball", "soccer", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "champions-league", "nwsl", "ligamx-apertura", "ligamx-clausura", "copa-america", "club-world-cup", "world-cup", "concacaf-champions-cup", "concacaf-gold-cup", "concacaf-league", "womens-world-cup", "europa-league", "euro-championship"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nfl"}, {"description": "Yahoo Sports team slug", "in": "query", "name": "team", "required": true, "type": "string", "x-example": "green-bay"}], "path": "/yahoo-sports/team-schedule", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["nfl", "nba", "wnba", "mlb", "nhl", "college-football", "college-basketball", "college-womens-basketball", "soccer", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "champions-league", "nwsl", "ligamx-apertura", "ligamx-clausura", "copa-america", "club-world-cup", "world-cup", "concacaf-champions-cup", "concacaf-gold-cup", "concacaf-league", "womens-world-cup", "europa-league", "euro-championship"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "team", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-tennis-rankings": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-tennis-rankings", "method": "GET", "params": [{"description": "Rankings type", "enum": ["mens-singles", "womens-singles", "mens-doubles", "womens-doubles"], "in": "query", "name": "type", "required": true, "type": "string", "x-example": "mens-singles"}], "path": "/yahoo-sports/tennis-rankings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["mens-singles", "womens-singles", "mens-doubles", "womens-doubles"], "in": "query", "name": "type", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-tennis-schedule": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-tennis-schedule", "method": "GET", "params": [], "path": "/yahoo-sports/tennis-schedule", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-sports-tennis-scoreboard": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-tennis-scoreboard", "method": "GET", "params": [], "path": "/yahoo-sports/tennis-scoreboard", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-sports-topic-news": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-topic-news", "method": "GET", "params": [{"description": "Open-ended root topic slug", "in": "query", "name": "topic", "type": "string", "x-example": "how-to-watch"}, {"description": "Full Yahoo Sports topic URL, including sport-scoped topic pages such as /golf/topic/lpga-tour/", "in": "query", "name": "topic_url", "type": "string"}], "path": "/yahoo-sports/topic-news", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "topic", "type": "string"}, {"in": "query", "name": "topic_url", "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-video-headlines": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-video-headlines", "method": "GET", "params": [{"description": "Yahoo video list UUID from a Watch or video-show page", "in": "query", "name": "list_id", "required": true, "type": "string", "x-example": "dcb9fa54-438f-4388-ab6c-4ac34fea3df9"}, {"description": "Yahoo page request count: 1 or 6. Defaults to 6.", "enum": [1, 6], "in": "query", "name": "count", "type": "integer", "x-example": 6}], "path": "/yahoo-sports/video-headlines", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "list_id", "required": true, "type": "string"}, {"enum": ["1", "6"], "in": "query", "name": "count", "type": "integer"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-video-list-catalog": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-video-list-catalog", "method": "GET", "params": [], "path": "/yahoo-sports/video-list-catalog", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-sports-watch-schedule": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-watch-schedule", "method": "GET", "params": [], "path": "/yahoo-sports/watch-schedule", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-yahoo-sports-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function college_rankings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-college-rankings", $params, $responseType);
    }
    public function draft(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-draft", $params, $responseType);
    }
    public function dropdown_catalog(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-dropdown-catalog", $params, $responseType);
    }
    public function game(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-game", $params, $responseType);
    }
    public function golf_leaderboard(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-golf-leaderboard", $params, $responseType);
    }
    public function golf_player(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-golf-player", $params, $responseType);
    }
    public function golf_player_news(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-golf-player-news", $params, $responseType);
    }
    public function golf_players(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-golf-players", $params, $responseType);
    }
    public function golf_schedule(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-golf-schedule", $params, $responseType);
    }
    public function home(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-home", $params, $responseType);
    }
    public function injury_report(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-injury-report", $params, $responseType);
    }
    public function league_schedule(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-league-schedule", $params, $responseType);
    }
    public function leagues(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-leagues", $params, $responseType);
    }
    public function mma_fight_card(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-mma-fight-card", $params, $responseType);
    }
    public function mma_schedule(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-mma-schedule", $params, $responseType);
    }
    public function more_news(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-more-news", $params, $responseType);
    }
    public function motorsports_race(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-motorsports-race", $params, $responseType);
    }
    public function motorsports_schedule(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-motorsports-schedule", $params, $responseType);
    }
    public function navigation(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-navigation", $params, $responseType);
    }
    public function network_catalog(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-network-catalog", $params, $responseType);
    }
    public function news(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-news", $params, $responseType);
    }
    public function newsletter_archive(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-newsletter-archive", $params, $responseType);
    }
    public function newsletters(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-newsletters", $params, $responseType);
    }
    public function odds_featured(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-odds-featured", $params, $responseType);
    }
    public function odds_game(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-odds-game", $params, $responseType);
    }
    public function odds_games(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-odds-games", $params, $responseType);
    }
    public function odds_trending(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-odds-trending", $params, $responseType);
    }
    public function olympics_medals(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-olympics-medals", $params, $responseType);
    }
    public function player(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-player", $params, $responseType);
    }
    public function player_search(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-player-search", $params, $responseType);
    }
    public function playoff_bracket(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-playoff-bracket", $params, $responseType);
    }
    public function playoff_bracket_catalog(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-playoff-bracket-catalog", $params, $responseType);
    }
    public function rss_catalog(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-rss-catalog", $params, $responseType);
    }
    public function rss_feed(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-rss-feed", $params, $responseType);
    }
    public function schedule_catalog(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-schedule-catalog", $params, $responseType);
    }
    public function scoreboard(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-scoreboard", $params, $responseType);
    }
    public function section_stream(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-section-stream", $params, $responseType);
    }
    public function soccer_scoreboard(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-soccer-scoreboard", $params, $responseType);
    }
    public function sportsbook_catalog(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-sportsbook-catalog", $params, $responseType);
    }
    public function standings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-standings", $params, $responseType);
    }
    public function stats(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-stats", $params, $responseType);
    }
    public function stats_catalog(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-stats-catalog", $params, $responseType);
    }
    public function stats_discovery(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-stats-discovery", $params, $responseType);
    }
    public function team(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-team", $params, $responseType);
    }
    public function team_roster(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-team-roster", $params, $responseType);
    }
    public function team_schedule(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-team-schedule", $params, $responseType);
    }
    public function tennis_rankings(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-tennis-rankings", $params, $responseType);
    }
    public function tennis_schedule(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-tennis-schedule", $params, $responseType);
    }
    public function tennis_scoreboard(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-tennis-scoreboard", $params, $responseType);
    }
    public function topic_news(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-topic-news", $params, $responseType);
    }
    public function video_headlines(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-video-headlines", $params, $responseType);
    }
    public function video_list_catalog(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-video-list-catalog", $params, $responseType);
    }
    public function watch_schedule(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("yahoo-sports-watch-schedule", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
