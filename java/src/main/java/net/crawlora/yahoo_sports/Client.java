package net.crawlora.yahoo_sports;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the Yahoo Sports endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 53;
    public static final List<String> OPERATION_IDS = List.of(
            "yahoo-sports-college-rankings",
            "yahoo-sports-draft",
            "yahoo-sports-dropdown-catalog",
            "yahoo-sports-game",
            "yahoo-sports-golf-leaderboard",
            "yahoo-sports-golf-player",
            "yahoo-sports-golf-player-news",
            "yahoo-sports-golf-players",
            "yahoo-sports-golf-schedule",
            "yahoo-sports-home",
            "yahoo-sports-injury-report",
            "yahoo-sports-league-schedule",
            "yahoo-sports-leagues",
            "yahoo-sports-mma-fight-card",
            "yahoo-sports-mma-schedule",
            "yahoo-sports-more-news",
            "yahoo-sports-motorsports-race",
            "yahoo-sports-motorsports-schedule",
            "yahoo-sports-navigation",
            "yahoo-sports-network-catalog",
            "yahoo-sports-news",
            "yahoo-sports-newsletter-archive",
            "yahoo-sports-newsletters",
            "yahoo-sports-odds-featured",
            "yahoo-sports-odds-game",
            "yahoo-sports-odds-games",
            "yahoo-sports-odds-trending",
            "yahoo-sports-olympics-medals",
            "yahoo-sports-player",
            "yahoo-sports-player-search",
            "yahoo-sports-playoff-bracket",
            "yahoo-sports-playoff-bracket-catalog",
            "yahoo-sports-rss-catalog",
            "yahoo-sports-rss-feed",
            "yahoo-sports-schedule-catalog",
            "yahoo-sports-scoreboard",
            "yahoo-sports-section-stream",
            "yahoo-sports-soccer-scoreboard",
            "yahoo-sports-sportsbook-catalog",
            "yahoo-sports-standings",
            "yahoo-sports-stats",
            "yahoo-sports-stats-catalog",
            "yahoo-sports-stats-discovery",
            "yahoo-sports-team",
            "yahoo-sports-team-roster",
            "yahoo-sports-team-schedule",
            "yahoo-sports-tennis-rankings",
            "yahoo-sports-tennis-schedule",
            "yahoo-sports-tennis-scoreboard",
            "yahoo-sports-topic-news",
            "yahoo-sports-video-headlines",
            "yahoo-sports-video-list-catalog",
            "yahoo-sports-watch-schedule"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("yahoo-sports-college-rankings", new Operation("yahoo-sports-college-rankings", "GET", "/yahoo-sports/college-rankings", Map.ofEntries(Map.entry("league", new Param("league", "query", true, "string", List.of("college-football", "college-basketball", "college-womens-basketball"), "csv")), Map.entry("poll_type", new Param("poll_type", "query", false, "string", List.of(), "csv")), Map.entry("date", new Param("date", "query", false, "string", List.of(), "csv")), Map.entry("tz", new Param("tz", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-sports-draft", new Operation("yahoo-sports-draft", "GET", "/yahoo-sports/draft", Map.ofEntries(Map.entry("league", new Param("league", "query", true, "string", List.of("nfl", "nba"), "csv")), Map.entry("view", new Param("view", "query", false, "string", List.of("results", "mock", "big-board", "news"), "csv"))), List.of("application/json")));
        operations.put("yahoo-sports-dropdown-catalog", new Operation("yahoo-sports-dropdown-catalog", "GET", "/yahoo-sports/dropdown-catalog", Map.of(), List.of("application/json")));
        operations.put("yahoo-sports-game", new Operation("yahoo-sports-game", "GET", "/yahoo-sports/game", Map.ofEntries(Map.entry("league", new Param("league", "query", true, "string", List.of("nfl", "nba", "wnba", "mlb", "nhl", "college-football", "college-basketball", "college-womens-basketball", "soccer", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "champions-league", "nwsl", "ligamx-apertura", "ligamx-clausura", "copa-america", "club-world-cup", "world-cup", "concacaf-champions-cup", "concacaf-gold-cup", "concacaf-league", "womens-world-cup", "europa-league", "euro-championship"), "csv")), Map.entry("game", new Param("game", "query", false, "string", List.of(), "csv")), Map.entry("game_url", new Param("game_url", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-sports-golf-leaderboard", new Operation("yahoo-sports-golf-leaderboard", "GET", "/yahoo-sports/golf-leaderboard", Map.ofEntries(Map.entry("tournament", new Param("tournament", "query", true, "string", List.of(), "csv")), Map.entry("season", new Param("season", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-sports-golf-player", new Operation("yahoo-sports-golf-player", "GET", "/yahoo-sports/golf-player", Map.ofEntries(Map.entry("player_url", new Param("player_url", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-sports-golf-player-news", new Operation("yahoo-sports-golf-player-news", "GET", "/yahoo-sports/golf-player-news", Map.ofEntries(Map.entry("player_url", new Param("player_url", "query", true, "string", List.of(), "csv")), Map.entry("mode", new Param("mode", "query", false, "string", List.of("top", "latest"), "csv")), Map.entry("cursor", new Param("cursor", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-sports-golf-players", new Operation("yahoo-sports-golf-players", "GET", "/yahoo-sports/golf-players", Map.of(), List.of("application/json")));
        operations.put("yahoo-sports-golf-schedule", new Operation("yahoo-sports-golf-schedule", "GET", "/yahoo-sports/golf-schedule", Map.ofEntries(Map.entry("tour", new Param("tour", "query", true, "string", List.of("pga-tour", "pga-european-tours", "lpga-tour", "champions-tour", "european-tour", "korn-ferry-tour"), "csv")), Map.entry("season", new Param("season", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-sports-home", new Operation("yahoo-sports-home", "GET", "/yahoo-sports/home", Map.of(), List.of("application/json")));
        operations.put("yahoo-sports-injury-report", new Operation("yahoo-sports-injury-report", "GET", "/yahoo-sports/injury-report", Map.ofEntries(Map.entry("league", new Param("league", "query", true, "string", List.of("nfl", "nba", "mlb", "nhl"), "csv")), Map.entry("team_id", new Param("team_id", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-sports-league-schedule", new Operation("yahoo-sports-league-schedule", "GET", "/yahoo-sports/league-schedule", Map.ofEntries(Map.entry("league", new Param("league", "query", true, "string", List.of("nfl", "nba", "mlb", "nhl", "wnba", "college-football", "college-basketball", "college-womens-basketball"), "csv")), Map.entry("season", new Param("season", "query", false, "integer", List.of(), "csv")), Map.entry("date", new Param("date", "query", false, "string", List.of(), "csv")), Map.entry("week", new Param("week", "query", false, "integer", List.of(), "csv")), Map.entry("seasonPhase", new Param("seasonPhase", "query", false, "string", List.of("PRESEASON", "REGULAR_SEASON", "POSTSEASON"), "csv")), Map.entry("leagueFilter", new Param("leagueFilter", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-sports-leagues", new Operation("yahoo-sports-leagues", "GET", "/yahoo-sports/leagues", Map.of(), List.of("application/json")));
        operations.put("yahoo-sports-mma-fight-card", new Operation("yahoo-sports-mma-fight-card", "GET", "/yahoo-sports/mma-fight-card", Map.of(), List.of("application/json")));
        operations.put("yahoo-sports-mma-schedule", new Operation("yahoo-sports-mma-schedule", "GET", "/yahoo-sports/mma-schedule", Map.of(), List.of("application/json")));
        operations.put("yahoo-sports-more-news", new Operation("yahoo-sports-more-news", "GET", "/yahoo-sports/more-news", Map.ofEntries(Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-sports-motorsports-race", new Operation("yahoo-sports-motorsports-race", "GET", "/yahoo-sports/motorsports-race", Map.ofEntries(Map.entry("series", new Param("series", "query", true, "string", List.of("f1", "nascar"), "csv")), Map.entry("race", new Param("race", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-sports-motorsports-schedule", new Operation("yahoo-sports-motorsports-schedule", "GET", "/yahoo-sports/motorsports-schedule", Map.ofEntries(Map.entry("series", new Param("series", "query", true, "string", List.of("f1", "nascar"), "csv")), Map.entry("season", new Param("season", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-sports-navigation", new Operation("yahoo-sports-navigation", "GET", "/yahoo-sports/navigation", Map.ofEntries(Map.entry("section_url", new Param("section_url", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-sports-network-catalog", new Operation("yahoo-sports-network-catalog", "GET", "/yahoo-sports/network-catalog", Map.of(), List.of("application/json")));
        operations.put("yahoo-sports-news", new Operation("yahoo-sports-news", "GET", "/yahoo-sports/news", Map.ofEntries(Map.entry("league", new Param("league", "query", true, "string", List.of("nfl", "nba", "wnba", "mlb", "nhl", "college-football", "college-basketball", "college-womens-basketball", "soccer", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "champions-league", "nwsl", "ligamx-apertura", "ligamx-clausura", "copa-america", "club-world-cup", "world-cup", "concacaf-champions-cup", "concacaf-gold-cup", "concacaf-league", "womens-world-cup", "europa-league", "euro-championship"), "csv"))), List.of("application/json")));
        operations.put("yahoo-sports-newsletter-archive", new Operation("yahoo-sports-newsletter-archive", "GET", "/yahoo-sports/newsletter-archive", Map.ofEntries(Map.entry("newsletter", new Param("newsletter", "query", true, "string", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-sports-newsletters", new Operation("yahoo-sports-newsletters", "GET", "/yahoo-sports/newsletters", Map.of(), List.of("application/json")));
        operations.put("yahoo-sports-odds-featured", new Operation("yahoo-sports-odds-featured", "GET", "/yahoo-sports/odds-featured", Map.of(), List.of("application/json")));
        operations.put("yahoo-sports-odds-game", new Operation("yahoo-sports-odds-game", "GET", "/yahoo-sports/odds-game", Map.ofEntries(Map.entry("game_id", new Param("game_id", "query", true, "string", List.of(), "csv")), Map.entry("tz", new Param("tz", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-sports-odds-games", new Operation("yahoo-sports-odds-games", "GET", "/yahoo-sports/odds-games", Map.ofEntries(Map.entry("league", new Param("league", "query", true, "string", List.of("nfl", "ncaaf", "nba", "mlb", "nhl", "ncaab", "ncaaw", "wnba", "soccer.l.fbgb", "soccer.l.fbchampions", "soccer.l.mls", "soccer.l.fbes", "soccer.l.fbwcup", "golf", "ten"), "csv"))), List.of("application/json")));
        operations.put("yahoo-sports-odds-trending", new Operation("yahoo-sports-odds-trending", "GET", "/yahoo-sports/odds-trending", Map.of(), List.of("application/json")));
        operations.put("yahoo-sports-olympics-medals", new Operation("yahoo-sports-olympics-medals", "GET", "/yahoo-sports/olympics-medals", Map.of(), List.of("application/json")));
        operations.put("yahoo-sports-player", new Operation("yahoo-sports-player", "GET", "/yahoo-sports/player", Map.ofEntries(Map.entry("league", new Param("league", "query", true, "string", List.of("nfl", "nba", "wnba", "mlb", "nhl", "college-football", "college-basketball", "college-womens-basketball", "soccer", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "champions-league", "nwsl", "ligamx-apertura", "ligamx-clausura", "copa-america", "club-world-cup", "world-cup", "concacaf-champions-cup", "concacaf-gold-cup", "concacaf-league", "womens-world-cup", "europa-league", "euro-championship"), "csv")), Map.entry("player", new Param("player", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-sports-player-search", new Operation("yahoo-sports-player-search", "GET", "/yahoo-sports/player-search", Map.ofEntries(Map.entry("league", new Param("league", "query", true, "string", List.of("nfl", "nba", "mlb", "golf"), "csv")), Map.entry("name", new Param("name", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-sports-playoff-bracket", new Operation("yahoo-sports-playoff-bracket", "GET", "/yahoo-sports/playoff-bracket", Map.ofEntries(Map.entry("league", new Param("league", "query", true, "string", List.of("nfl", "nba", "mlb", "wnba", "college-football", "college-basketball", "college-womens-basketball"), "csv")), Map.entry("season", new Param("season", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-sports-playoff-bracket-catalog", new Operation("yahoo-sports-playoff-bracket-catalog", "GET", "/yahoo-sports/playoff-bracket-catalog", Map.ofEntries(Map.entry("league", new Param("league", "query", true, "string", List.of("nfl", "nba", "mlb", "wnba", "college-football", "college-basketball", "college-womens-basketball"), "csv"))), List.of("application/json")));
        operations.put("yahoo-sports-rss-catalog", new Operation("yahoo-sports-rss-catalog", "GET", "/yahoo-sports/rss-catalog", Map.of(), List.of("application/json")));
        operations.put("yahoo-sports-rss-feed", new Operation("yahoo-sports-rss-feed", "GET", "/yahoo-sports/rss-feed", Map.ofEntries(Map.entry("feed", new Param("feed", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-sports-schedule-catalog", new Operation("yahoo-sports-schedule-catalog", "GET", "/yahoo-sports/schedule-catalog", Map.ofEntries(Map.entry("league", new Param("league", "query", true, "string", List.of("nfl", "nba", "mlb", "nhl", "wnba", "college-football", "college-basketball", "college-womens-basketball"), "csv"))), List.of("application/json")));
        operations.put("yahoo-sports-scoreboard", new Operation("yahoo-sports-scoreboard", "GET", "/yahoo-sports/scoreboard", Map.ofEntries(Map.entry("league", new Param("league", "query", true, "string", List.of("nfl", "nba", "wnba", "mlb", "nhl", "college-football", "college-basketball", "college-womens-basketball", "soccer", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "champions-league", "nwsl", "ligamx-apertura", "ligamx-clausura", "copa-america", "club-world-cup", "world-cup", "concacaf-champions-cup", "concacaf-gold-cup", "concacaf-league", "womens-world-cup", "europa-league", "euro-championship"), "csv")), Map.entry("date", new Param("date", "query", false, "string", List.of(), "csv")), Map.entry("month", new Param("month", "query", false, "integer", List.of(), "csv")), Map.entry("competition_id", new Param("competition_id", "query", false, "string", List.of(), "csv")), Map.entry("season", new Param("season", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-sports-section-stream", new Operation("yahoo-sports-section-stream", "GET", "/yahoo-sports/section-stream", Map.ofEntries(Map.entry("section_url", new Param("section_url", "query", true, "string", List.of(), "csv")), Map.entry("page_offset", new Param("page_offset", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-sports-soccer-scoreboard", new Operation("yahoo-sports-soccer-scoreboard", "GET", "/yahoo-sports/soccer-scoreboard", Map.ofEntries(Map.entry("date", new Param("date", "query", false, "string", List.of(), "csv")), Map.entry("month", new Param("month", "query", false, "integer", List.of(), "csv")), Map.entry("competition_id", new Param("competition_id", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-sports-sportsbook-catalog", new Operation("yahoo-sports-sportsbook-catalog", "GET", "/yahoo-sports/sportsbook-catalog", Map.of(), List.of("application/json")));
        operations.put("yahoo-sports-standings", new Operation("yahoo-sports-standings", "GET", "/yahoo-sports/standings", Map.ofEntries(Map.entry("league", new Param("league", "query", true, "string", List.of("nfl", "nba", "wnba", "mlb", "nhl", "college-football", "college-basketball", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "champions-league", "nwsl", "ligamx-apertura", "ligamx-clausura", "world-cup", "europa-league"), "csv")), Map.entry("season", new Param("season", "query", false, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-sports-stats", new Operation("yahoo-sports-stats", "GET", "/yahoo-sports/stats", Map.ofEntries(Map.entry("league", new Param("league", "query", true, "string", List.of("nfl", "nba", "mlb", "nhl", "wnba", "college-football", "college-basketball", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "ligamx-clausura", "world-cup", "concacaf-gold-cup", "golf"), "csv")), Map.entry("pageType", new Param("pageType", "query", false, "string", List.of("individual", "weekly", "team"), "csv")), Map.entry("selectedTable", new Param("selectedTable", "query", false, "integer", List.of(), "csv")), Map.entry("qualified", new Param("qualified", "query", false, "boolean", List.of(), "csv")), Map.entry("leagueStructure", new Param("leagueStructure", "query", false, "string", List.of(), "csv")), Map.entry("positionIds", new Param("positionIds", "query", false, "string", List.of(), "csv")), Map.entry("cutTypeIds", new Param("cutTypeIds", "query", false, "string", List.of(), "csv")), Map.entry("sortStatId", new Param("sortStatId", "query", false, "string", List.of(), "csv")), Map.entry("week", new Param("week", "query", false, "integer", List.of(), "csv")), Map.entry("weekSeasonPhase", new Param("weekSeasonPhase", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-sports-stats-catalog", new Operation("yahoo-sports-stats-catalog", "GET", "/yahoo-sports/stats-catalog", Map.of(), List.of("application/json")));
        operations.put("yahoo-sports-stats-discovery", new Operation("yahoo-sports-stats-discovery", "GET", "/yahoo-sports/stats-discovery", Map.ofEntries(Map.entry("league", new Param("league", "query", true, "string", List.of("nfl", "nba", "mlb", "nhl", "wnba", "college-football", "college-basketball", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "ligamx-clausura", "world-cup", "concacaf-gold-cup", "golf"), "csv")), Map.entry("pageType", new Param("pageType", "query", false, "string", List.of("individual", "weekly", "team"), "csv"))), List.of("application/json")));
        operations.put("yahoo-sports-team", new Operation("yahoo-sports-team", "GET", "/yahoo-sports/team", Map.ofEntries(Map.entry("league", new Param("league", "query", true, "string", List.of("nfl", "nba", "wnba", "mlb", "nhl", "college-football", "college-basketball", "college-womens-basketball", "soccer", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "champions-league", "nwsl", "ligamx-apertura", "ligamx-clausura", "copa-america", "club-world-cup", "world-cup", "concacaf-champions-cup", "concacaf-gold-cup", "concacaf-league", "womens-world-cup", "europa-league", "euro-championship"), "csv")), Map.entry("team", new Param("team", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-sports-team-roster", new Operation("yahoo-sports-team-roster", "GET", "/yahoo-sports/team-roster", Map.ofEntries(Map.entry("league", new Param("league", "query", true, "string", List.of("nfl", "nba", "wnba", "mlb", "nhl", "college-football", "college-basketball", "college-womens-basketball", "soccer", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "champions-league", "nwsl", "ligamx-apertura", "ligamx-clausura", "copa-america", "club-world-cup", "world-cup", "concacaf-champions-cup", "concacaf-gold-cup", "concacaf-league", "womens-world-cup", "europa-league", "euro-championship"), "csv")), Map.entry("team", new Param("team", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-sports-team-schedule", new Operation("yahoo-sports-team-schedule", "GET", "/yahoo-sports/team-schedule", Map.ofEntries(Map.entry("league", new Param("league", "query", true, "string", List.of("nfl", "nba", "wnba", "mlb", "nhl", "college-football", "college-basketball", "college-womens-basketball", "soccer", "mls", "premier-league", "la-liga", "serie-a", "bundesliga", "ligue-1", "champions-league", "nwsl", "ligamx-apertura", "ligamx-clausura", "copa-america", "club-world-cup", "world-cup", "concacaf-champions-cup", "concacaf-gold-cup", "concacaf-league", "womens-world-cup", "europa-league", "euro-championship"), "csv")), Map.entry("team", new Param("team", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-sports-tennis-rankings", new Operation("yahoo-sports-tennis-rankings", "GET", "/yahoo-sports/tennis-rankings", Map.ofEntries(Map.entry("type", new Param("type", "query", true, "string", List.of("mens-singles", "womens-singles", "mens-doubles", "womens-doubles"), "csv"))), List.of("application/json")));
        operations.put("yahoo-sports-tennis-schedule", new Operation("yahoo-sports-tennis-schedule", "GET", "/yahoo-sports/tennis-schedule", Map.of(), List.of("application/json")));
        operations.put("yahoo-sports-tennis-scoreboard", new Operation("yahoo-sports-tennis-scoreboard", "GET", "/yahoo-sports/tennis-scoreboard", Map.of(), List.of("application/json")));
        operations.put("yahoo-sports-topic-news", new Operation("yahoo-sports-topic-news", "GET", "/yahoo-sports/topic-news", Map.ofEntries(Map.entry("topic", new Param("topic", "query", false, "string", List.of(), "csv")), Map.entry("topic_url", new Param("topic_url", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("yahoo-sports-video-headlines", new Operation("yahoo-sports-video-headlines", "GET", "/yahoo-sports/video-headlines", Map.ofEntries(Map.entry("list_id", new Param("list_id", "query", true, "string", List.of(), "csv")), Map.entry("count", new Param("count", "query", false, "integer", List.of("1", "6"), "csv"))), List.of("application/json")));
        operations.put("yahoo-sports-video-list-catalog", new Operation("yahoo-sports-video-list-catalog", "GET", "/yahoo-sports/video-list-catalog", Map.of(), List.of("application/json")));
        operations.put("yahoo-sports-watch-schedule", new Operation("yahoo-sports-watch-schedule", "GET", "/yahoo-sports/watch-schedule", Map.of(), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown Yahoo Sports operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (post) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (post) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object collegeRankings(Map<String, ?> params) { return request("yahoo-sports-college-rankings", params); }
    public Object draft(Map<String, ?> params) { return request("yahoo-sports-draft", params); }
    public Object dropdownCatalog(Map<String, ?> params) { return request("yahoo-sports-dropdown-catalog", params); }
    public Object game(Map<String, ?> params) { return request("yahoo-sports-game", params); }
    public Object golfLeaderboard(Map<String, ?> params) { return request("yahoo-sports-golf-leaderboard", params); }
    public Object golfPlayer(Map<String, ?> params) { return request("yahoo-sports-golf-player", params); }
    public Object golfPlayerNews(Map<String, ?> params) { return request("yahoo-sports-golf-player-news", params); }
    public Object golfPlayers(Map<String, ?> params) { return request("yahoo-sports-golf-players", params); }
    public Object golfSchedule(Map<String, ?> params) { return request("yahoo-sports-golf-schedule", params); }
    public Object home(Map<String, ?> params) { return request("yahoo-sports-home", params); }
    public Object injuryReport(Map<String, ?> params) { return request("yahoo-sports-injury-report", params); }
    public Object leagueSchedule(Map<String, ?> params) { return request("yahoo-sports-league-schedule", params); }
    public Object leagues(Map<String, ?> params) { return request("yahoo-sports-leagues", params); }
    public Object mmaFightCard(Map<String, ?> params) { return request("yahoo-sports-mma-fight-card", params); }
    public Object mmaSchedule(Map<String, ?> params) { return request("yahoo-sports-mma-schedule", params); }
    public Object moreNews(Map<String, ?> params) { return request("yahoo-sports-more-news", params); }
    public Object motorsportsRace(Map<String, ?> params) { return request("yahoo-sports-motorsports-race", params); }
    public Object motorsportsSchedule(Map<String, ?> params) { return request("yahoo-sports-motorsports-schedule", params); }
    public Object navigation(Map<String, ?> params) { return request("yahoo-sports-navigation", params); }
    public Object networkCatalog(Map<String, ?> params) { return request("yahoo-sports-network-catalog", params); }
    public Object news(Map<String, ?> params) { return request("yahoo-sports-news", params); }
    public Object newsletterArchive(Map<String, ?> params) { return request("yahoo-sports-newsletter-archive", params); }
    public Object newsletters(Map<String, ?> params) { return request("yahoo-sports-newsletters", params); }
    public Object oddsFeatured(Map<String, ?> params) { return request("yahoo-sports-odds-featured", params); }
    public Object oddsGame(Map<String, ?> params) { return request("yahoo-sports-odds-game", params); }
    public Object oddsGames(Map<String, ?> params) { return request("yahoo-sports-odds-games", params); }
    public Object oddsTrending(Map<String, ?> params) { return request("yahoo-sports-odds-trending", params); }
    public Object olympicsMedals(Map<String, ?> params) { return request("yahoo-sports-olympics-medals", params); }
    public Object player(Map<String, ?> params) { return request("yahoo-sports-player", params); }
    public Object playerSearch(Map<String, ?> params) { return request("yahoo-sports-player-search", params); }
    public Object playoffBracket(Map<String, ?> params) { return request("yahoo-sports-playoff-bracket", params); }
    public Object playoffBracketCatalog(Map<String, ?> params) { return request("yahoo-sports-playoff-bracket-catalog", params); }
    public Object rssCatalog(Map<String, ?> params) { return request("yahoo-sports-rss-catalog", params); }
    public Object rssFeed(Map<String, ?> params) { return request("yahoo-sports-rss-feed", params); }
    public Object scheduleCatalog(Map<String, ?> params) { return request("yahoo-sports-schedule-catalog", params); }
    public Object scoreboard(Map<String, ?> params) { return request("yahoo-sports-scoreboard", params); }
    public Object sectionStream(Map<String, ?> params) { return request("yahoo-sports-section-stream", params); }
    public Object soccerScoreboard(Map<String, ?> params) { return request("yahoo-sports-soccer-scoreboard", params); }
    public Object sportsbookCatalog(Map<String, ?> params) { return request("yahoo-sports-sportsbook-catalog", params); }
    public Object standings(Map<String, ?> params) { return request("yahoo-sports-standings", params); }
    public Object stats(Map<String, ?> params) { return request("yahoo-sports-stats", params); }
    public Object statsCatalog(Map<String, ?> params) { return request("yahoo-sports-stats-catalog", params); }
    public Object statsDiscovery(Map<String, ?> params) { return request("yahoo-sports-stats-discovery", params); }
    public Object team(Map<String, ?> params) { return request("yahoo-sports-team", params); }
    public Object teamRoster(Map<String, ?> params) { return request("yahoo-sports-team-roster", params); }
    public Object teamSchedule(Map<String, ?> params) { return request("yahoo-sports-team-schedule", params); }
    public Object tennisRankings(Map<String, ?> params) { return request("yahoo-sports-tennis-rankings", params); }
    public Object tennisSchedule(Map<String, ?> params) { return request("yahoo-sports-tennis-schedule", params); }
    public Object tennisScoreboard(Map<String, ?> params) { return request("yahoo-sports-tennis-scoreboard", params); }
    public Object topicNews(Map<String, ?> params) { return request("yahoo-sports-topic-news", params); }
    public Object videoHeadlines(Map<String, ?> params) { return request("yahoo-sports-video-headlines", params); }
    public Object videoListCatalog(Map<String, ?> params) { return request("yahoo-sports-video-list-catalog", params); }
    public Object watchSchedule(Map<String, ?> params) { return request("yahoo-sports-watch-schedule", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
