require "json"
require "net/http"
require "uri"

module Crawlora
  module YahooSports
    module Errors
      class Error < StandardError
        attr_reader :status, :operation_id, :body

        def initialize(message, status: nil, operation_id: nil, body: nil)
          super(message)
          @status, @operation_id, @body = status, operation_id, body
        end
      end
      class ClientError < Error; end
      class ServerError < Error; end
      class NetworkError < Error; end
    end

    OPERATIONS = JSON.parse(<<~'JSON').freeze
      {"yahoo-sports-college-rankings": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-college-rankings", "method": "GET", "params": [{"description": "College ranking league", "enum": ["college-football", "college-basketball", "college-womens-basketball"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "college-football"}, {"description": "Exact Poll Type value from the live rankings filter catalog; defaults to the page's current poll", "in": "query", "name": "poll_type", "type": "string", "x-example": "AP_TOP_25"}, {"description": "Exact Poll Date selector value from the live catalog (college football only)", "in": "query", "name": "date", "type": "string", "x-example": "2026-10-25-07:00"}, {"description": "Optional IANA timezone for game times embedded in ranking rows; defaults to UTC", "in": "query", "name": "tz", "type": "string", "x-example": "Asia/Shanghai"}], "path": "/yahoo-sports/college-rankings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["college-football", "college-basketball", "college-womens-basketball"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "poll_type", "type": "string"}, {"in": "query", "name": "date", "type": "string"}, {"in": "query", "name": "tz", "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-draft": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-draft", "method": "GET", "params": [{"description": "Yahoo draft league; use yahoo-sports-leagues (draft=true)", "enum": ["nfl", "nba"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nfl"}, {"description": "Yahoo Draft page: results, mock, big-board, or news; defaults to results", "enum": ["results", "mock", "big-board", "news"], "in": "query", "name": "view", "type": "string", "x-example": "results"}], "path": "/yahoo-sports/draft", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["nfl", "nba"], "in": "query", "name": "league", "required": true, "type": "string"}, {"enum": ["results", "mock", "big-board", "news"], "in": "query", "name": "view", "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-dropdown-catalog": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-dropdown-catalog", "method": "GET", "params": [], "path": "/yahoo-sports/dropdown-catalog", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-sports-game": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-game", "method": "GET", "params": [{"description": "League key", "enum": ["nfl", "nba", "wnba", "mlb", "nhl", "college-football", "college-basketball", "college-womens-basketball", "soccer", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "champions-league", "nwsl", "ligamx-apertura", "ligamx-clausura", "copa-america", "club-world-cup", "world-cup", "concacaf-champions-cup", "concacaf-gold-cup", "concacaf-league", "womens-world-cup", "europa-league", "euro-championship"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "mlb"}, {"description": "Yahoo game slug for direct league pages; supply game or game_url", "in": "query", "name": "game", "type": "string", "x-example": "cleveland-guardians-detroit-tigers-460811106"}, {"description": "Exact game.url from a soccer scoreboard; requires league=soccer and cannot be combined with game", "in": "query", "name": "game_url", "type": "string", "x-example": "https://sports.yahoo.com/soccer/european-championship-finals/belgium-france-13514469/"}], "path": "/yahoo-sports/game", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["nfl", "nba", "wnba", "mlb", "nhl", "college-football", "college-basketball", "college-womens-basketball", "soccer", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "champions-league", "nwsl", "ligamx-apertura", "ligamx-clausura", "copa-america", "club-world-cup", "world-cup", "concacaf-champions-cup", "concacaf-gold-cup", "concacaf-league", "womens-world-cup", "europa-league", "euro-championship"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "game", "type": "string"}, {"in": "query", "name": "game_url", "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-golf-leaderboard": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-golf-leaderboard", "method": "GET", "params": [{"description": "Yahoo Sports golf tournament id from a golf-schedule response's id field", "in": "query", "name": "tournament", "required": true, "type": "string", "x-example": "golf.e.23"}, {"description": "4-digit season year (a tournament id is reused across years); defaults to the tournament's most recent season", "in": "query", "name": "season", "type": "integer", "x-example": 2026}], "path": "/yahoo-sports/golf-leaderboard", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "tournament", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "integer"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-golf-player": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-golf-player", "method": "GET", "params": [{"description": "Canonical Yahoo Golf player profile URL", "in": "query", "name": "player_url", "required": true, "type": "string", "x-example": "https://sports.yahoo.com/golf/players/Ludvig+Aberg/22880/"}], "path": "/yahoo-sports/golf-player", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "player_url", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-golf-player-news": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-golf-player-news", "method": "GET", "params": [{"description": "Canonical Yahoo Golf player URL", "in": "query", "name": "player_url", "required": true, "type": "string", "x-example": "https://sports.yahoo.com/golf/players/Ludvig+Aberg/22880/"}, {"description": "Top News or Latest", "enum": ["top", "latest"], "in": "query", "name": "mode", "type": "string", "x-example": "latest"}, {"description": "Opaque next_cursor returned by a previous latest response", "in": "query", "name": "cursor", "type": "string"}], "path": "/yahoo-sports/golf-player-news", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "player_url", "required": true, "type": "string"}, {"enum": ["top", "latest"], "in": "query", "name": "mode", "type": "string"}, {"in": "query", "name": "cursor", "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-golf-players": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-golf-players", "method": "GET", "params": [], "path": "/yahoo-sports/golf-players", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-sports-golf-schedule": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-golf-schedule", "method": "GET", "params": [{"description": "Golf tour key", "enum": ["pga-tour", "pga-european-tours", "lpga-tour", "champions-tour", "european-tour", "korn-ferry-tour"], "in": "query", "name": "tour", "required": true, "type": "string", "x-example": "pga-tour"}, {"description": "4-digit season year; defaults to the tour's current season", "in": "query", "name": "season", "type": "integer", "x-example": 2026}], "path": "/yahoo-sports/golf-schedule", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["pga-tour", "pga-european-tours", "lpga-tour", "champions-tour", "european-tour", "korn-ferry-tour"], "in": "query", "name": "tour", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "integer"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-home": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-home", "method": "GET", "params": [], "path": "/yahoo-sports/home", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-sports-injury-report": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-injury-report", "method": "GET", "params": [{"description": "League with an injury page", "enum": ["nfl", "nba", "mlb", "nhl"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nba"}, {"description": "Optional Yahoo team ID from yahoo-sports-dropdown-catalog; omit for All Teams", "in": "query", "name": "team_id", "type": "string", "x-example": "nba.t.21"}], "path": "/yahoo-sports/injury-report", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["nfl", "nba", "mlb", "nhl"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "team_id", "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-league-schedule": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-league-schedule", "method": "GET", "params": [{"description": "Yahoo league key", "enum": ["nfl", "nba", "mlb", "nhl", "wnba", "college-football", "college-basketball", "college-womens-basketball"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nfl"}, {"description": "Optional season year from yahoo-sports-schedule-catalog", "in": "query", "name": "season", "type": "integer", "x-example": 2026}, {"description": "Optional date filter in YYYY-MM-DD form; for schedule pages with date tabs", "in": "query", "name": "date", "type": "string", "x-example": "2026-10-04"}, {"description": "Optional week value from yahoo-sports-schedule-catalog", "in": "query", "name": "week", "type": "integer", "x-example": 9}, {"description": "Optional week phase from the catalog", "enum": ["PRESEASON", "REGULAR_SEASON", "POSTSEASON"], "in": "query", "name": "seasonPhase", "type": "string", "x-example": "REGULAR_SEASON"}, {"description": "Exact leagueFilter value from the schedule catalog (NCAAF/NCAAB/NCAAW conference, division or Top 25 option)", "in": "query", "name": "leagueFilter", "type": "string"}], "path": "/yahoo-sports/league-schedule", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["nfl", "nba", "mlb", "nhl", "wnba", "college-football", "college-basketball", "college-womens-basketball"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "integer"}, {"in": "query", "name": "date", "type": "string"}, {"in": "query", "name": "week", "type": "integer"}, {"enum": ["PRESEASON", "REGULAR_SEASON", "POSTSEASON"], "in": "query", "name": "seasonPhase", "type": "string"}, {"in": "query", "name": "leagueFilter", "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-leagues": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-leagues", "method": "GET", "params": [], "path": "/yahoo-sports/leagues", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-sports-mma-fight-card": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-mma-fight-card", "method": "GET", "params": [], "path": "/yahoo-sports/mma-fight-card", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-sports-mma-schedule": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-mma-schedule", "method": "GET", "params": [], "path": "/yahoo-sports/mma-schedule", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-sports-more-news": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-more-news", "method": "GET", "params": [{"default": 1, "description": "1-based Yahoo More News page number; defaults to 1", "in": "query", "minimum": 1, "name": "page", "type": "integer", "x-example": 2}], "path": "/yahoo-sports/more-news", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-motorsports-race": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-motorsports-race", "method": "GET", "params": [{"description": "Motorsports series key", "enum": ["f1", "nascar"], "in": "query", "name": "series", "required": true, "type": "string", "x-example": "f1"}, {"description": "Yahoo Sports race slug from a motorsports-schedule response's race url", "in": "query", "name": "race", "required": true, "type": "string", "x-example": "australian-grand-prix-2026-2961"}], "path": "/yahoo-sports/motorsports-race", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["f1", "nascar"], "in": "query", "name": "series", "required": true, "type": "string"}, {"in": "query", "name": "race", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-motorsports-schedule": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-motorsports-schedule", "method": "GET", "params": [{"description": "Motorsports series key", "enum": ["f1", "nascar"], "in": "query", "name": "series", "required": true, "type": "string", "x-example": "f1"}, {"description": "4-digit season year; defaults to the current season", "in": "query", "name": "season", "type": "integer", "x-example": 2026}], "path": "/yahoo-sports/motorsports-schedule", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["f1", "nascar"], "in": "query", "name": "series", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "integer"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-navigation": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-navigation", "method": "GET", "params": [{"description": "Full Yahoo Sports page URL; leave blank for home navigation", "in": "query", "name": "section_url", "type": "string", "x-example": "https://sports.yahoo.com/golf/"}], "path": "/yahoo-sports/navigation", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "section_url", "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-network-catalog": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-network-catalog", "method": "GET", "params": [], "path": "/yahoo-sports/network-catalog", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-sports-news": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-news", "method": "GET", "params": [{"description": "League key", "enum": ["nfl", "nba", "wnba", "mlb", "nhl", "college-football", "college-basketball", "college-womens-basketball", "soccer", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "champions-league", "nwsl", "ligamx-apertura", "ligamx-clausura", "copa-america", "club-world-cup", "world-cup", "concacaf-champions-cup", "concacaf-gold-cup", "concacaf-league", "womens-world-cup", "europa-league", "euro-championship"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nfl"}], "path": "/yahoo-sports/news", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["nfl", "nba", "wnba", "mlb", "nhl", "college-football", "college-basketball", "college-womens-basketball", "soccer", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "champions-league", "nwsl", "ligamx-apertura", "ligamx-clausura", "copa-america", "club-world-cup", "world-cup", "concacaf-champions-cup", "concacaf-gold-cup", "concacaf-league", "womens-world-cup", "europa-league", "euro-championship"], "in": "query", "name": "league", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-newsletter-archive": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-newsletter-archive", "method": "GET", "params": [{"description": "Newsletter slug from yahoo-sports-newsletters", "in": "query", "name": "newsletter", "required": true, "type": "string", "x-example": "yahoo-sports-am"}, {"default": 1, "description": "1-based Yahoo archive page number; defaults to 1", "in": "query", "minimum": 1, "name": "page", "type": "integer", "x-example": 2}], "path": "/yahoo-sports/newsletter-archive", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "newsletter", "required": true, "type": "string"}, {"in": "query", "name": "page", "type": "integer"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-newsletters": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-newsletters", "method": "GET", "params": [], "path": "/yahoo-sports/newsletters", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-sports-odds-featured": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-odds-featured", "method": "GET", "params": [], "path": "/yahoo-sports/odds-featured", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-sports-odds-game": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-odds-game", "method": "GET", "params": [{"description": "Yahoo game ID from an odds game list", "in": "query", "name": "game_id", "required": true, "type": "string", "x-example": "nfl.g.20261101002"}, {"description": "Optional IANA timezone for game time display; defaults to UTC", "in": "query", "name": "tz", "type": "string", "x-example": "Asia/Shanghai"}], "path": "/yahoo-sports/odds-game", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "game_id", "required": true, "type": "string"}, {"in": "query", "name": "tz", "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-odds-games": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-odds-games", "method": "GET", "params": [{"description": "Exact Graphite league value from yahoo-sports-sportsbook-catalog", "enum": ["nfl", "ncaaf", "nba", "mlb", "nhl", "ncaab", "ncaaw", "wnba", "soccer.l.fbgb", "soccer.l.fbchampions", "soccer.l.mls", "soccer.l.fbes", "soccer.l.fbwcup", "golf", "ten"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nfl"}], "path": "/yahoo-sports/odds-games", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["nfl", "ncaaf", "nba", "mlb", "nhl", "ncaab", "ncaaw", "wnba", "soccer.l.fbgb", "soccer.l.fbchampions", "soccer.l.mls", "soccer.l.fbes", "soccer.l.fbwcup", "golf", "ten"], "in": "query", "name": "league", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-odds-trending": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-odds-trending", "method": "GET", "params": [], "path": "/yahoo-sports/odds-trending", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-sports-olympics-medals": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-olympics-medals", "method": "GET", "params": [], "path": "/yahoo-sports/olympics-medals", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-sports-player": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-player", "method": "GET", "params": [{"description": "League key", "enum": ["nfl", "nba", "wnba", "mlb", "nhl", "college-football", "college-basketball", "college-womens-basketball", "soccer", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "champions-league", "nwsl", "ligamx-apertura", "ligamx-clausura", "copa-america", "club-world-cup", "world-cup", "concacaf-champions-cup", "concacaf-gold-cup", "concacaf-league", "womens-world-cup", "europa-league", "euro-championship"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nfl"}, {"description": "Numeric Yahoo Sports player id", "in": "query", "name": "player", "required": true, "type": "string", "x-example": "42019"}], "path": "/yahoo-sports/player", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["nfl", "nba", "wnba", "mlb", "nhl", "college-football", "college-basketball", "college-womens-basketball", "soccer", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "champions-league", "nwsl", "ligamx-apertura", "ligamx-clausura", "copa-america", "club-world-cup", "world-cup", "concacaf-champions-cup", "concacaf-gold-cup", "concacaf-league", "womens-world-cup", "europa-league", "euro-championship"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "player", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-player-search": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-player-search", "method": "GET", "params": [{"description": "Player-search page key", "enum": ["nfl", "nba", "mlb", "golf"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nba"}, {"description": "Player name or prefix (at least three characters)", "in": "query", "name": "name", "required": true, "type": "string", "x-example": "LeBron"}], "path": "/yahoo-sports/player-search", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["nfl", "nba", "mlb", "golf"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "name", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-playoff-bracket": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-playoff-bracket", "method": "GET", "params": [{"description": "Yahoo league key", "enum": ["nfl", "nba", "mlb", "wnba", "college-football", "college-basketball", "college-womens-basketball"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nba"}, {"description": "Optional season year from yahoo-sports-playoff-bracket-catalog; defaults to Yahoo's current season", "in": "query", "name": "season", "type": "integer", "x-example": 2025}], "path": "/yahoo-sports/playoff-bracket", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["nfl", "nba", "mlb", "wnba", "college-football", "college-basketball", "college-womens-basketball"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "integer"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-playoff-bracket-catalog": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-playoff-bracket-catalog", "method": "GET", "params": [{"description": "Yahoo league key", "enum": ["nfl", "nba", "mlb", "wnba", "college-football", "college-basketball", "college-womens-basketball"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nba"}], "path": "/yahoo-sports/playoff-bracket-catalog", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["nfl", "nba", "mlb", "wnba", "college-football", "college-basketball", "college-womens-basketball"], "in": "query", "name": "league", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-rss-catalog": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-rss-catalog", "method": "GET", "params": [], "path": "/yahoo-sports/rss-catalog", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-sports-rss-feed": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-rss-feed", "method": "GET", "params": [{"description": "Feed key from yahoo-sports-rss-catalog", "in": "query", "name": "feed", "required": true, "type": "string", "x-example": "general-news"}], "path": "/yahoo-sports/rss-feed", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "feed", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-schedule-catalog": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-schedule-catalog", "method": "GET", "params": [{"description": "Yahoo league key", "enum": ["nfl", "nba", "mlb", "nhl", "wnba", "college-football", "college-basketball", "college-womens-basketball"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nfl"}], "path": "/yahoo-sports/schedule-catalog", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["nfl", "nba", "mlb", "nhl", "wnba", "college-football", "college-basketball", "college-womens-basketball"], "in": "query", "name": "league", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-scoreboard": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-scoreboard", "method": "GET", "params": [{"description": "League key", "enum": ["nfl", "nba", "wnba", "mlb", "nhl", "college-football", "college-basketball", "college-womens-basketball", "soccer", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "champions-league", "nwsl", "ligamx-apertura", "ligamx-clausura", "copa-america", "club-world-cup", "world-cup", "concacaf-champions-cup", "concacaf-gold-cup", "concacaf-league", "womens-world-cup", "europa-league", "euro-championship"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nfl"}, {"description": "Date as YYYY-MM-DD; defaults to Yahoo Sports' current scoreboard date", "in": "query", "name": "date", "type": "string", "x-example": "2026-08-13"}, {"description": "Optional root soccer scoreboard month from 1 to 12; only with league=soccer", "in": "query", "name": "month", "type": "integer", "x-example": 11}, {"description": "Exact source competition id from yahoo-sports-soccer-scoreboard; only with league=soccer", "in": "query", "name": "competition_id", "type": "string", "x-example": "soccer.l.fbgb"}, {"description": "Optional season year for a direct soccer competition page; discover values from yahoo-sports-soccer-scoreboard", "in": "query", "name": "season", "type": "integer", "x-example": 2025}], "path": "/yahoo-sports/scoreboard", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["nfl", "nba", "wnba", "mlb", "nhl", "college-football", "college-basketball", "college-womens-basketball", "soccer", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "champions-league", "nwsl", "ligamx-apertura", "ligamx-clausura", "copa-america", "club-world-cup", "world-cup", "concacaf-champions-cup", "concacaf-gold-cup", "concacaf-league", "womens-world-cup", "europa-league", "euro-championship"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "date", "type": "string"}, {"in": "query", "name": "month", "type": "integer"}, {"in": "query", "name": "competition_id", "type": "string"}, {"in": "query", "name": "season", "type": "integer"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-section-stream": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-section-stream", "method": "GET", "params": [{"description": "Full HTTPS Yahoo Sports article-list URL from yahoo-sports-navigation", "in": "query", "name": "section_url", "required": true, "type": "string", "x-example": "https://sports.yahoo.com/indycar/"}, {"description": "Exact upstream pageOffset. Defaults to the section page's initial offset; use page_info.start + page_info.count for the next page", "in": "query", "name": "page_offset", "type": "integer", "x-example": 10}], "path": "/yahoo-sports/section-stream", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "section_url", "required": true, "type": "string"}, {"in": "query", "name": "page_offset", "type": "integer"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-soccer-scoreboard": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-soccer-scoreboard", "method": "GET", "params": [{"description": "Date as YYYY-MM-DD; defaults to Yahoo Sports' current soccer scoreboard date", "in": "query", "name": "date", "type": "string", "x-example": "2026-11-01"}, {"description": "Optional Yahoo soccer scoreboard month number (1–12); may be combined with date", "in": "query", "name": "month", "type": "integer", "x-example": 10}, {"description": "Exact source competition id from this response's competitions catalog; mirrors the page's client-side selector", "in": "query", "name": "competition_id", "type": "string", "x-example": "soccer.l.fbgb"}], "path": "/yahoo-sports/soccer-scoreboard", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "date", "type": "string"}, {"in": "query", "name": "month", "type": "integer"}, {"in": "query", "name": "competition_id", "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-sportsbook-catalog": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-sportsbook-catalog", "method": "GET", "params": [], "path": "/yahoo-sports/sportsbook-catalog", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-sports-standings": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-standings", "method": "GET", "params": [{"description": "League key", "enum": ["nfl", "nba", "wnba", "mlb", "nhl", "college-football", "college-basketball", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "champions-league", "nwsl", "ligamx-apertura", "ligamx-clausura", "world-cup", "europa-league"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "mlb"}, {"description": "Optional soccer standings season from yahoo-sports-soccer-scoreboard", "in": "query", "name": "season", "type": "integer", "x-example": 2026}], "path": "/yahoo-sports/standings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["nfl", "nba", "wnba", "mlb", "nhl", "college-football", "college-basketball", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "champions-league", "nwsl", "ligamx-apertura", "ligamx-clausura", "world-cup", "europa-league"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "season", "type": "integer"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-stats": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-stats", "method": "GET", "params": [{"description": "Stats league key", "enum": ["nfl", "nba", "mlb", "nhl", "wnba", "college-football", "college-basketball", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "ligamx-clausura", "world-cup", "concacaf-gold-cup", "golf"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nba"}, {"description": "Stats page type; defaults to individual", "enum": ["individual", "weekly", "team"], "in": "query", "name": "pageType", "type": "string", "x-example": "individual"}, {"description": "Tab id from the response's tabs list; defaults to 0", "in": "query", "name": "selectedTable", "type": "integer", "x-example": 0}, {"description": "Qualified leaders filter, when listed by stats-discovery", "in": "query", "name": "qualified", "type": "boolean", "x-example": false}, {"description": "Structure id from stats-discovery, e.g. nba.struct.conf.1", "in": "query", "name": "leagueStructure", "type": "string"}, {"description": "Position id from stats-discovery, e.g. POINT_GUARD", "in": "query", "name": "positionIds", "type": "string"}, {"description": "Split/situation id from stats-discovery, e.g. HOME", "in": "query", "name": "cutTypeIds", "type": "string"}, {"description": "Sort id from the response's sort_stat_ids, e.g. TOTAL_REBOUNDS_PER_GAME", "in": "query", "name": "sortStatId", "type": "string"}, {"description": "Week number from stats-discovery; pair with weekSeasonPhase", "in": "query", "name": "week", "type": "integer"}, {"description": "Phase value paired with week, e.g. REGULAR_SEASON or POSTSEASON", "in": "query", "name": "weekSeasonPhase", "type": "string"}], "path": "/yahoo-sports/stats", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["nfl", "nba", "mlb", "nhl", "wnba", "college-football", "college-basketball", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "ligamx-clausura", "world-cup", "concacaf-gold-cup", "golf"], "in": "query", "name": "league", "required": true, "type": "string"}, {"enum": ["individual", "weekly", "team"], "in": "query", "name": "pageType", "type": "string"}, {"in": "query", "name": "selectedTable", "type": "integer"}, {"in": "query", "name": "qualified", "type": "boolean"}, {"in": "query", "name": "leagueStructure", "type": "string"}, {"in": "query", "name": "positionIds", "type": "string"}, {"in": "query", "name": "cutTypeIds", "type": "string"}, {"in": "query", "name": "sortStatId", "type": "string"}, {"in": "query", "name": "week", "type": "integer"}, {"in": "query", "name": "weekSeasonPhase", "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-stats-catalog": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-stats-catalog", "method": "GET", "params": [], "path": "/yahoo-sports/stats-catalog", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-sports-stats-discovery": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-stats-discovery", "method": "GET", "params": [{"description": "Stats league key", "enum": ["nfl", "nba", "mlb", "nhl", "wnba", "college-football", "college-basketball", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "ligamx-clausura", "world-cup", "concacaf-gold-cup", "golf"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nba"}, {"description": "Stats page type; defaults to individual", "enum": ["individual", "weekly", "team"], "in": "query", "name": "pageType", "type": "string", "x-example": "individual"}], "path": "/yahoo-sports/stats-discovery", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["nfl", "nba", "mlb", "nhl", "wnba", "college-football", "college-basketball", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "ligamx-clausura", "world-cup", "concacaf-gold-cup", "golf"], "in": "query", "name": "league", "required": true, "type": "string"}, {"enum": ["individual", "weekly", "team"], "in": "query", "name": "pageType", "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-team": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-team", "method": "GET", "params": [{"description": "League key", "enum": ["nfl", "nba", "wnba", "mlb", "nhl", "college-football", "college-basketball", "college-womens-basketball", "soccer", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "champions-league", "nwsl", "ligamx-apertura", "ligamx-clausura", "copa-america", "club-world-cup", "world-cup", "concacaf-champions-cup", "concacaf-gold-cup", "concacaf-league", "womens-world-cup", "europa-league", "euro-championship"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nfl"}, {"description": "Yahoo Sports team slug", "in": "query", "name": "team", "required": true, "type": "string", "x-example": "green-bay"}], "path": "/yahoo-sports/team", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["nfl", "nba", "wnba", "mlb", "nhl", "college-football", "college-basketball", "college-womens-basketball", "soccer", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "champions-league", "nwsl", "ligamx-apertura", "ligamx-clausura", "copa-america", "club-world-cup", "world-cup", "concacaf-champions-cup", "concacaf-gold-cup", "concacaf-league", "womens-world-cup", "europa-league", "euro-championship"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "team", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-team-roster": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-team-roster", "method": "GET", "params": [{"description": "League key", "enum": ["nfl", "nba", "wnba", "mlb", "nhl", "college-football", "college-basketball", "college-womens-basketball", "soccer", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "champions-league", "nwsl", "ligamx-apertura", "ligamx-clausura", "copa-america", "club-world-cup", "world-cup", "concacaf-champions-cup", "concacaf-gold-cup", "concacaf-league", "womens-world-cup", "europa-league", "euro-championship"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nfl"}, {"description": "Yahoo Sports team slug", "in": "query", "name": "team", "required": true, "type": "string", "x-example": "green-bay"}], "path": "/yahoo-sports/team-roster", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["nfl", "nba", "wnba", "mlb", "nhl", "college-football", "college-basketball", "college-womens-basketball", "soccer", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "champions-league", "nwsl", "ligamx-apertura", "ligamx-clausura", "copa-america", "club-world-cup", "world-cup", "concacaf-champions-cup", "concacaf-gold-cup", "concacaf-league", "womens-world-cup", "europa-league", "euro-championship"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "team", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-team-schedule": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-team-schedule", "method": "GET", "params": [{"description": "League key", "enum": ["nfl", "nba", "wnba", "mlb", "nhl", "college-football", "college-basketball", "college-womens-basketball", "soccer", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "champions-league", "nwsl", "ligamx-apertura", "ligamx-clausura", "copa-america", "club-world-cup", "world-cup", "concacaf-champions-cup", "concacaf-gold-cup", "concacaf-league", "womens-world-cup", "europa-league", "euro-championship"], "in": "query", "name": "league", "required": true, "type": "string", "x-example": "nfl"}, {"description": "Yahoo Sports team slug", "in": "query", "name": "team", "required": true, "type": "string", "x-example": "green-bay"}], "path": "/yahoo-sports/team-schedule", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["nfl", "nba", "wnba", "mlb", "nhl", "college-football", "college-basketball", "college-womens-basketball", "soccer", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "champions-league", "nwsl", "ligamx-apertura", "ligamx-clausura", "copa-america", "club-world-cup", "world-cup", "concacaf-champions-cup", "concacaf-gold-cup", "concacaf-league", "womens-world-cup", "europa-league", "euro-championship"], "in": "query", "name": "league", "required": true, "type": "string"}, {"in": "query", "name": "team", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-tennis-rankings": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-tennis-rankings", "method": "GET", "params": [{"description": "Rankings type", "enum": ["mens-singles", "womens-singles", "mens-doubles", "womens-doubles"], "in": "query", "name": "type", "required": true, "type": "string", "x-example": "mens-singles"}], "path": "/yahoo-sports/tennis-rankings", "pathParams": [], "produces": ["application/json"], "queryParams": [{"enum": ["mens-singles", "womens-singles", "mens-doubles", "womens-doubles"], "in": "query", "name": "type", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-tennis-schedule": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-tennis-schedule", "method": "GET", "params": [], "path": "/yahoo-sports/tennis-schedule", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-sports-tennis-scoreboard": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-tennis-scoreboard", "method": "GET", "params": [], "path": "/yahoo-sports/tennis-scoreboard", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-sports-topic-news": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-topic-news", "method": "GET", "params": [{"description": "Open-ended root topic slug", "in": "query", "name": "topic", "type": "string", "x-example": "how-to-watch"}, {"description": "Full Yahoo Sports topic URL, including sport-scoped topic pages such as /golf/topic/lpga-tour/", "in": "query", "name": "topic_url", "type": "string"}], "path": "/yahoo-sports/topic-news", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "topic", "type": "string"}, {"in": "query", "name": "topic_url", "type": "string"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-video-headlines": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-video-headlines", "method": "GET", "params": [{"description": "Yahoo video list UUID from a Watch or video-show page", "in": "query", "name": "list_id", "required": true, "type": "string", "x-example": "dcb9fa54-438f-4388-ab6c-4ac34fea3df9"}, {"description": "Yahoo page request count: 1 or 6. Defaults to 6.", "enum": [1, 6], "in": "query", "name": "count", "type": "integer", "x-example": 6}], "path": "/yahoo-sports/video-headlines", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "list_id", "required": true, "type": "string"}, {"enum": ["1", "6"], "in": "query", "name": "count", "type": "integer"}], "security": ["ApiKeyAuth"]}, "yahoo-sports-video-list-catalog": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-video-list-catalog", "method": "GET", "params": [], "path": "/yahoo-sports/video-list-catalog", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}, "yahoo-sports-watch-schedule": {"bodyParam": null, "bodyRequired": false, "id": "yahoo-sports-watch-schedule", "method": "GET", "params": [], "path": "/yahoo-sports/watch-schedule", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}}
    JSON
    OPERATION_IDS = JSON.parse(<<~'JSON').freeze
      ["yahoo-sports-college-rankings", "yahoo-sports-draft", "yahoo-sports-dropdown-catalog", "yahoo-sports-game", "yahoo-sports-golf-leaderboard", "yahoo-sports-golf-player", "yahoo-sports-golf-player-news", "yahoo-sports-golf-players", "yahoo-sports-golf-schedule", "yahoo-sports-home", "yahoo-sports-injury-report", "yahoo-sports-league-schedule", "yahoo-sports-leagues", "yahoo-sports-mma-fight-card", "yahoo-sports-mma-schedule", "yahoo-sports-more-news", "yahoo-sports-motorsports-race", "yahoo-sports-motorsports-schedule", "yahoo-sports-navigation", "yahoo-sports-network-catalog", "yahoo-sports-news", "yahoo-sports-newsletter-archive", "yahoo-sports-newsletters", "yahoo-sports-odds-featured", "yahoo-sports-odds-game", "yahoo-sports-odds-games", "yahoo-sports-odds-trending", "yahoo-sports-olympics-medals", "yahoo-sports-player", "yahoo-sports-player-search", "yahoo-sports-playoff-bracket", "yahoo-sports-playoff-bracket-catalog", "yahoo-sports-rss-catalog", "yahoo-sports-rss-feed", "yahoo-sports-schedule-catalog", "yahoo-sports-scoreboard", "yahoo-sports-section-stream", "yahoo-sports-soccer-scoreboard", "yahoo-sports-sportsbook-catalog", "yahoo-sports-standings", "yahoo-sports-stats", "yahoo-sports-stats-catalog", "yahoo-sports-stats-discovery", "yahoo-sports-team", "yahoo-sports-team-roster", "yahoo-sports-team-schedule", "yahoo-sports-tennis-rankings", "yahoo-sports-tennis-schedule", "yahoo-sports-tennis-scoreboard", "yahoo-sports-topic-news", "yahoo-sports-video-headlines", "yahoo-sports-video-list-catalog", "yahoo-sports-watch-schedule"]
    JSON
    OPERATION_COUNT = OPERATION_IDS.length

    class Client
      attr_reader :base_url

      def initialize(api_key: ENV["CRAWLORA_API_KEY"], base_url: "https://api.crawlora.net/api/v1", timeout: 30, user_agent: "crawlora-yahoo-sports-ruby/0.1.0", transport: nil)
        @api_key = api_key
        @base_url = base_url.to_s.sub(%r{/+$}, "")
        @timeout = Float(timeout)
        @user_agent = user_agent
        @transport = transport
        @closed = false
      end

      def request(operation_id, params = {}, response_type: :auto)
        raise Errors::ClientError, "client is closed" if @closed
        operation_id = operation_id.to_s
        operation = OPERATIONS[operation_id]
        raise Errors::ClientError.new("unknown operation: #{operation_id}", operation_id: operation_id) unless operation
        raise Errors::ClientError.new("Crawlora API key is required", operation_id: operation_id) if @api_key.nil? || @api_key.to_s.empty?
        normalized = params.each_with_object({}) { |(key, value), out| out[key.to_s] = value }
        payload = request_body(operation, normalized)
        url = build_url(operation, normalized)
        uri = URI.parse(url)
        request = operation["method"] == "POST" ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
        unless payload.nil?
          request.body = payload
          request["Content-Type"] = "application/json"
        end
        request["x-api-key"] = @api_key
        request["User-Agent"] = @user_agent
        request["Accept"] = operation["produces"].include?("text/plain") ? "application/json, text/plain" : "application/json"
        begin
          if @transport
            response = if operation["method"] == "POST"
              @transport.call(url, request.to_hash, @timeout, "POST", payload)
            else
              @transport.call(url, request.to_hash, @timeout)
            end
            status = Integer(response.fetch(:status) { response.fetch("status") })
            body = response.fetch(:body) { response.fetch("body", "") }
            headers = response.fetch(:headers) { response.fetch("headers", {}) }
            content_type = headers["content-type"] || headers["Content-Type"]
          else
            http = Net::HTTP.new(uri.host, uri.port)
            http.use_ssl = uri.scheme == "https"
            http.open_timeout = @timeout
            http.read_timeout = @timeout
            response = http.start { |connection| connection.request(request) }
            status = response.code.to_i
            body = response.body
            content_type = response["content-type"]
          end
        rescue Timeout::Error, SocketError, SystemCallError, IOError, EOFError, Net::HTTPBadResponse, Net::ProtocolError, OpenSSL::SSL::SSLError => error
          raise Errors::NetworkError.new("Crawlora request failed: #{error.message}", operation_id: operation_id)
        end
        unless status >= 200 && status < 300
          klass = status >= 500 ? Errors::ServerError : Errors::ClientError
          raise klass.new("Crawlora returned HTTP #{status}", status: status, operation_id: operation_id, body: body)
        end
        parse_response(body, content_type, operation, normalized, response_type)
      end

      def close
        @closed = true
      end

      def closed?
        @closed
      end

      def with
        return self unless block_given?
        yield self
      ensure
        close if block_given?
      end

      def self.operation_count
        OPERATION_COUNT
      end

      def self.operation_ids
        OPERATION_IDS
      end

      def self.operations
        OPERATIONS
      end

            define_method('college_rankings') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-college-rankings', params, response_type: response_type)
      end
      define_method('draft') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-draft', params, response_type: response_type)
      end
      define_method('dropdown_catalog') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-dropdown-catalog', params, response_type: response_type)
      end
      define_method('game') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-game', params, response_type: response_type)
      end
      define_method('golf_leaderboard') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-golf-leaderboard', params, response_type: response_type)
      end
      define_method('golf_player') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-golf-player', params, response_type: response_type)
      end
      define_method('golf_player_news') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-golf-player-news', params, response_type: response_type)
      end
      define_method('golf_players') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-golf-players', params, response_type: response_type)
      end
      define_method('golf_schedule') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-golf-schedule', params, response_type: response_type)
      end
      define_method('home') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-home', params, response_type: response_type)
      end
      define_method('injury_report') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-injury-report', params, response_type: response_type)
      end
      define_method('league_schedule') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-league-schedule', params, response_type: response_type)
      end
      define_method('leagues') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-leagues', params, response_type: response_type)
      end
      define_method('mma_fight_card') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-mma-fight-card', params, response_type: response_type)
      end
      define_method('mma_schedule') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-mma-schedule', params, response_type: response_type)
      end
      define_method('more_news') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-more-news', params, response_type: response_type)
      end
      define_method('motorsports_race') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-motorsports-race', params, response_type: response_type)
      end
      define_method('motorsports_schedule') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-motorsports-schedule', params, response_type: response_type)
      end
      define_method('navigation') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-navigation', params, response_type: response_type)
      end
      define_method('network_catalog') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-network-catalog', params, response_type: response_type)
      end
      define_method('news') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-news', params, response_type: response_type)
      end
      define_method('newsletter_archive') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-newsletter-archive', params, response_type: response_type)
      end
      define_method('newsletters') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-newsletters', params, response_type: response_type)
      end
      define_method('odds_featured') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-odds-featured', params, response_type: response_type)
      end
      define_method('odds_game') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-odds-game', params, response_type: response_type)
      end
      define_method('odds_games') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-odds-games', params, response_type: response_type)
      end
      define_method('odds_trending') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-odds-trending', params, response_type: response_type)
      end
      define_method('olympics_medals') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-olympics-medals', params, response_type: response_type)
      end
      define_method('player') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-player', params, response_type: response_type)
      end
      define_method('player_search') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-player-search', params, response_type: response_type)
      end
      define_method('playoff_bracket') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-playoff-bracket', params, response_type: response_type)
      end
      define_method('playoff_bracket_catalog') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-playoff-bracket-catalog', params, response_type: response_type)
      end
      define_method('rss_catalog') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-rss-catalog', params, response_type: response_type)
      end
      define_method('rss_feed') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-rss-feed', params, response_type: response_type)
      end
      define_method('schedule_catalog') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-schedule-catalog', params, response_type: response_type)
      end
      define_method('scoreboard') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-scoreboard', params, response_type: response_type)
      end
      define_method('section_stream') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-section-stream', params, response_type: response_type)
      end
      define_method('soccer_scoreboard') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-soccer-scoreboard', params, response_type: response_type)
      end
      define_method('sportsbook_catalog') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-sportsbook-catalog', params, response_type: response_type)
      end
      define_method('standings') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-standings', params, response_type: response_type)
      end
      define_method('stats') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-stats', params, response_type: response_type)
      end
      define_method('stats_catalog') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-stats-catalog', params, response_type: response_type)
      end
      define_method('stats_discovery') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-stats-discovery', params, response_type: response_type)
      end
      define_method('team') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-team', params, response_type: response_type)
      end
      define_method('team_roster') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-team-roster', params, response_type: response_type)
      end
      define_method('team_schedule') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-team-schedule', params, response_type: response_type)
      end
      define_method('tennis_rankings') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-tennis-rankings', params, response_type: response_type)
      end
      define_method('tennis_schedule') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-tennis-schedule', params, response_type: response_type)
      end
      define_method('tennis_scoreboard') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-tennis-scoreboard', params, response_type: response_type)
      end
      define_method('topic_news') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-topic-news', params, response_type: response_type)
      end
      define_method('video_headlines') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-video-headlines', params, response_type: response_type)
      end
      define_method('video_list_catalog') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-video-list-catalog', params, response_type: response_type)
      end
      define_method('watch_schedule') do |**params|
        response_type = params.delete(:response_type) || params.delete(:_response_type) || :auto
        request('yahoo-sports-watch-schedule', params, response_type: response_type)
      end

      private

      # POST operations take their JSON body under the body parameter name or "body".
      def request_body(operation, params)
        name = operation["bodyParam"]
        return nil if name.nil?
        value = params.key?(name) ? params[name] : params["body"]
        if value.nil?
          raise Errors::ClientError.new("missing request body: #{name}", operation_id: operation["id"]) if operation["bodyRequired"]
          return nil
        end
        value.is_a?(String) ? value : JSON.generate(value)
      end

      def build_url(operation, params)
        known = operation["params"].map { |param| param["name"] }
        known << "body" if operation["bodyParam"]
        unknown = params.keys - known
        raise Errors::ClientError.new("unknown parameters: #{unknown.join(', ')}", operation_id: operation["id"]) unless unknown.empty?
        path = operation["path"].dup
        operation["params"].select { |param| param["in"] == "path" }.each do |param|
          value = params[param["name"]]
          raise Errors::ClientError.new("missing path parameter: #{param['name']}", operation_id: operation["id"]) if value.nil?
          path.sub!("{" + param["name"] + "}", percent_encode(value.to_s))
        end
        pairs = []
        operation["queryParams"].each do |param|
          name = param["name"]
          value = params.key?(name) ? params[name] : param["default"]
          if value.nil?
            raise Errors::ClientError.new("missing query parameter: #{name}", operation_id: operation["id"]) if param["required"]
            next
          end
          enum_values = param["enum"] || (param["items"] && param["items"]["enum"])
          if enum_values && !(value.is_a?(Array) ? value : [value]).all? { |item| enum_values.map(&:to_s).include?(item.to_s) }
            raise Errors::ClientError.new("invalid value for #{name}", operation_id: operation["id"])
          end
          if value.is_a?(Array)
            format = param["collectionFormat"] || "csv"
            if format == "multi"
              value.each { |item| pairs << [name, scalar(item)] }
            else
              separator = {"csv" => ",", "ssv" => " ", "tsv" => "\t", "pipes" => "|"}[format] || ","
              pairs << [name, value.map { |item| scalar(item) }.join(separator)]
            end
          else
            pairs << [name, scalar(value)]
          end
        end
        query = pairs.map { |name, value| "#{percent_encode(name)}=#{percent_encode(value)}" }.join("&")
        @base_url + path + (query.empty? ? "" : "?" + query)
      end

      def scalar(value)
        value == true ? "true" : (value == false ? "false" : value.to_s)
      end

      def percent_encode(value)
        URI::DEFAULT_PARSER.escape(value.to_s, /[^A-Za-z0-9\-._~]/)
      end

      def parse_response(body, content_type, operation, params, response_type)
        type = response_type.to_s
        raise Errors::ClientError.new("response_type must be auto, json, or text", operation_id: operation["id"]) unless %w[auto json text].include?(type)
        format = operation["params"].find { |param| param["name"] == "format" }
        text_formats = format && format["enum"] ? format["enum"].reject { |value| %w[json application/json].include?(value.to_s.downcase) } : []
        raw_format = params["format"] && text_formats.include?(params["format"].to_s)
        json_format = format && format["enum"] && format["enum"].any? { |value| %w[json application/json].include?(value.to_s.downcase) } && %w[json application/json].include?(params["format"].to_s.downcase)
        is_json = json_format || content_type.to_s.downcase.include?("json") || operation["produces"] == ["application/json"]
        return body if type == "text" || raw_format || (type == "auto" && !is_json)
        JSON.parse(body)
      rescue JSON::ParserError => error
        raise Errors::Error.new("invalid JSON response from Crawlora: #{error.message}", operation_id: operation["id"], body: body)
      end

      public
    end
  end
end
