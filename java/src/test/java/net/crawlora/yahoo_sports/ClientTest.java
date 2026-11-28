package net.crawlora.yahoo_sports;

import com.sun.net.httpserver.HttpServer;
import org.junit.jupiter.api.AfterEach;
import org.junit.jupiter.api.BeforeEach;
import org.junit.jupiter.api.Test;

import java.net.InetSocketAddress;
import java.time.Duration;
import java.util.List;
import java.util.Map;
import java.util.concurrent.atomic.AtomicReference;

import static org.junit.jupiter.api.Assertions.*;

class ClientTest {
    private HttpServer server;
    private volatile int status = 200;
    private volatile String contentType = "application/json";
    private volatile String body = "{\"ok\":true}";
    private volatile long delayMillis;
    private final AtomicReference<String> seenKey = new AtomicReference<>();
    private final AtomicReference<String> seenUri = new AtomicReference<>();
    private String baseUrl;

    @BeforeEach void startServer() throws Exception {
        server = HttpServer.create(new InetSocketAddress("127.0.0.1", 0), 0);
        server.createContext("/", exchange -> {
            seenKey.set(exchange.getRequestHeaders().getFirst("x-api-key"));
            seenUri.set(exchange.getRequestURI().toASCIIString());
            try { if (delayMillis > 0) Thread.sleep(delayMillis); }
            catch (InterruptedException error) { Thread.currentThread().interrupt(); }
            byte[] bytes = body.getBytes(java.nio.charset.StandardCharsets.UTF_8);
            exchange.getResponseHeaders().set("Content-Type", contentType);
            exchange.sendResponseHeaders(status, bytes.length);
            try (var output = exchange.getResponseBody()) { output.write(bytes); }
        });
        server.start();
        baseUrl = "http://127.0.0.1:" + server.getAddress().getPort() + "/api/v1";
    }

    @AfterEach void stopServer() { if (server != null) server.stop(0); }

    @Test void platformCatalogIsAnExactAllowlistAndExposesDirectMethod() throws Exception {
        assertEquals(53, Client.OPERATION_IDS.size());
        assertEquals(List.of("yahoo-sports-college-rankings", "yahoo-sports-draft", "yahoo-sports-dropdown-catalog", "yahoo-sports-game", "yahoo-sports-golf-leaderboard", "yahoo-sports-golf-player", "yahoo-sports-golf-player-news", "yahoo-sports-golf-players", "yahoo-sports-golf-schedule", "yahoo-sports-home", "yahoo-sports-injury-report", "yahoo-sports-league-schedule", "yahoo-sports-leagues", "yahoo-sports-mma-fight-card", "yahoo-sports-mma-schedule", "yahoo-sports-more-news", "yahoo-sports-motorsports-race", "yahoo-sports-motorsports-schedule", "yahoo-sports-navigation", "yahoo-sports-network-catalog", "yahoo-sports-news", "yahoo-sports-newsletter-archive", "yahoo-sports-newsletters", "yahoo-sports-odds-featured", "yahoo-sports-odds-game", "yahoo-sports-odds-games", "yahoo-sports-odds-trending", "yahoo-sports-olympics-medals", "yahoo-sports-player", "yahoo-sports-player-search", "yahoo-sports-playoff-bracket", "yahoo-sports-playoff-bracket-catalog", "yahoo-sports-rss-catalog", "yahoo-sports-rss-feed", "yahoo-sports-schedule-catalog", "yahoo-sports-scoreboard", "yahoo-sports-section-stream", "yahoo-sports-soccer-scoreboard", "yahoo-sports-sportsbook-catalog", "yahoo-sports-standings", "yahoo-sports-stats", "yahoo-sports-stats-catalog", "yahoo-sports-stats-discovery", "yahoo-sports-team", "yahoo-sports-team-roster", "yahoo-sports-team-schedule", "yahoo-sports-tennis-rankings", "yahoo-sports-tennis-schedule", "yahoo-sports-tennis-scoreboard", "yahoo-sports-topic-news", "yahoo-sports-video-headlines", "yahoo-sports-video-list-catalog", "yahoo-sports-watch-schedule"), Client.OPERATION_IDS);
        assertEquals(new java.util.TreeSet<>(Client.OPERATION_IDS), new java.util.TreeSet<>(Client.operations().keySet()));
        assertEquals(Client.OPERATION_IDS.size(), new Client("key").getOperationCount());
        try (Client client = new Client("test-key", baseUrl, Duration.ofSeconds(2))) {
            assertThrows(IllegalArgumentException.class, () -> client.request("instagram-search", Map.of()));
            Object result = client.request("yahoo-sports-college-rankings", Map.ofEntries(Map.entry("league", "college-football"), Map.entry("poll_type", "value &/one")));
            assertInstanceOf(Map.class, result);
            assertEquals("test-key", seenKey.get());
            assertTrue(seenUri.get().startsWith("/api/v1/"));
            assertTrue(seenUri.get().contains("%26"), "query values should be URL encoded");
            // This operation has no path parameters to encode.
        }
    }

    @Test void directMethodUsesTheSameOperationDispatch() throws Exception {
        try (Client client = new Client("test-key", baseUrl, Duration.ofSeconds(2))) {
            Object result = Client.class.getMethod("collegeRankings", Map.class).invoke(client, Map.ofEntries(Map.entry("league", "college-football"), Map.entry("poll_type", "value &/one")));
            assertInstanceOf(Map.class, result);
        }
    }

    @Test void returnsPlainTextWhenTheHostedResponseIsText() {
        contentType = "text/plain; charset=utf-8";
        body = "line one\nline two";
        try (Client client = new Client("test-key", baseUrl, Duration.ofSeconds(2))) {
            assertEquals("line one\nline two", client.request("yahoo-sports-college-rankings", Map.ofEntries(Map.entry("league", "college-football"))));
        }
    }

    @Test void surfacesHttpErrorsAndTimeouts() {
        status = 422;
        body = "{\"code\":422,\"msg\":\"bad input\"}";
        try (Client client = new Client("test-key", baseUrl, Duration.ofSeconds(2))) {
            CrawloraException error = assertThrows(CrawloraException.class,
                    () -> client.request("yahoo-sports-college-rankings", Map.ofEntries(Map.entry("league", "college-football"), Map.entry("poll_type", "value &/one"))));
            assertEquals(422, error.statusCode());
            assertTrue(error.getMessage().contains("bad input"));
        }
        status = 200;
        delayMillis = 250;
        try (Client client = new Client("test-key", baseUrl, Duration.ofMillis(20))) {
            assertThrows(CrawloraException.class, () -> client.request("yahoo-sports-college-rankings", Map.ofEntries(Map.entry("league", "college-football"), Map.entry("poll_type", "value &/one"))));
        }
    }

    @Test void rejectsInvalidEnumsAndClosedClientCalls() {
        assertThrows(IllegalArgumentException.class, () -> new Client("key", baseUrl, Duration.ofSeconds(1)).request("yahoo-sports-college-rankings", Map.ofEntries(Map.entry("league", "__invalid_java_test_enum__"))));
        Client client = new Client("key", baseUrl, Duration.ofSeconds(1));
        client.close();
        assertThrows(IllegalStateException.class, () -> client.request("yahoo-sports-college-rankings", Map.ofEntries(Map.entry("league", "college-football"), Map.entry("poll_type", "value &/one"))));
    }
}
