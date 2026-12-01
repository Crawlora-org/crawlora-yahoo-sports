# Crawlora Yahoo Sports API client for Java

The official Java client for Crawlora's hosted Yahoo Sports API. It exposes 53 endpoints covering league, team, player, game, schedule, standings, rankings, and fantasy sports data. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=yahoo-sports-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=yahoo-sports-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=yahoo-sports-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=yahoo-sports-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-yahoo-sports</artifactId>
  <version>0.1.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=yahoo-sports-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=yahoo-sports-java-console) to get an API key.

```java
import net.crawlora.yahoo-sports.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.collegeRankings(Map.ofEntries(Map.entry("league", "college-football")));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Yahoo Sports API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-yahoo-sports/blob/main/docs/usage.md) also lists parameters and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/yahoo-sports/college-rankings` | `yahoo-sports-college-rankings` | Yahoo Sports college football and basketball rankings |
| `GET` | `/yahoo-sports/draft` | `yahoo-sports-draft` | Yahoo Sports NFL and NBA Draft hub |
| `GET` | `/yahoo-sports/dropdown-catalog` | `yahoo-sports-dropdown-catalog` | Yahoo Sports team and category dropdown data |
| `GET` | `/yahoo-sports/game` | `yahoo-sports-game` | Yahoo Sports game boxscore |
| `GET` | `/yahoo-sports/golf-leaderboard` | `yahoo-sports-golf-leaderboard` | Yahoo Sports golf tournament leaderboard |
| `GET` | `/yahoo-sports/golf-player` | `yahoo-sports-golf-player` | Yahoo Sports golf player profile |
| `GET` | `/yahoo-sports/golf-player-news` | `yahoo-sports-golf-player-news` | Yahoo Sports golf player news |
| `GET` | `/yahoo-sports/golf-players` | `yahoo-sports-golf-players` | Yahoo Sports golf player directory |
| `GET` | `/yahoo-sports/golf-schedule` | `yahoo-sports-golf-schedule` | Yahoo Sports golf tournament schedule |
| `GET` | `/yahoo-sports/home` | `yahoo-sports-home` | Yahoo Sports home-page stories |
| `GET` | `/yahoo-sports/injury-report` | `yahoo-sports-injury-report` | Yahoo Sports injury report |
| `GET` | `/yahoo-sports/league-schedule` | `yahoo-sports-league-schedule` | Yahoo Sports league schedule games |
| `GET` | `/yahoo-sports/leagues` | `yahoo-sports-leagues` | Yahoo Sports league catalog |
| `GET` | `/yahoo-sports/mma-fight-card` | `yahoo-sports-mma-fight-card` | Yahoo Sports MMA fight card |
| `GET` | `/yahoo-sports/mma-schedule` | `yahoo-sports-mma-schedule` | Yahoo Sports MMA event schedule |
| `GET` | `/yahoo-sports/more-news` | `yahoo-sports-more-news` | Yahoo Sports More News feed |
| `GET` | `/yahoo-sports/motorsports-race` | `yahoo-sports-motorsports-race` | Yahoo Sports motorsports race results |
| `GET` | `/yahoo-sports/motorsports-schedule` | `yahoo-sports-motorsports-schedule` | Yahoo Sports motorsports season schedule |
| `GET` | `/yahoo-sports/navigation` | `yahoo-sports-navigation` | Yahoo Sports section navigation |
| `GET` | `/yahoo-sports/network-catalog` | `yahoo-sports-network-catalog` | Yahoo Sports Network and Watch catalog |
| `GET` | `/yahoo-sports/news` | `yahoo-sports-news` | Yahoo Sports league news |
| `GET` | `/yahoo-sports/newsletter-archive` | `yahoo-sports-newsletter-archive` | Yahoo Sports newsletter article archive |
| `GET` | `/yahoo-sports/newsletters` | `yahoo-sports-newsletters` | Yahoo Sports newsletter catalog |
| `GET` | `/yahoo-sports/odds-featured` | `yahoo-sports-odds-featured` | Yahoo Sports featured odds games |
| `GET` | `/yahoo-sports/odds-game` | `yahoo-sports-odds-game` | Yahoo Sports game odds markets |
| `GET` | `/yahoo-sports/odds-games` | `yahoo-sports-odds-games` | Yahoo Sports current game IDs for an odds league |
| `GET` | `/yahoo-sports/odds-trending` | `yahoo-sports-odds-trending` | Yahoo Sports trending odds games |
| `GET` | `/yahoo-sports/olympics-medals` | `yahoo-sports-olympics-medals` | Yahoo Sports Olympics medal count |
| `GET` | `/yahoo-sports/player` | `yahoo-sports-player` | Yahoo Sports player detail |
| `GET` | `/yahoo-sports/player-search` | `yahoo-sports-player-search` | Yahoo Sports player search |
| `GET` | `/yahoo-sports/playoff-bracket` | `yahoo-sports-playoff-bracket` | Yahoo Sports playoff bracket data |
| `GET` | `/yahoo-sports/playoff-bracket-catalog` | `yahoo-sports-playoff-bracket-catalog` | Yahoo Sports playoff bracket season options |
| `GET` | `/yahoo-sports/rss-catalog` | `yahoo-sports-rss-catalog` | Yahoo Sports RSS feed catalog |
| `GET` | `/yahoo-sports/rss-feed` | `yahoo-sports-rss-feed` | Yahoo Sports RSS feed |
| `GET` | `/yahoo-sports/schedule-catalog` | `yahoo-sports-schedule-catalog` | Yahoo Sports league schedule filter catalog |
| `GET` | `/yahoo-sports/scoreboard` | `yahoo-sports-scoreboard` | Yahoo Sports scoreboard |
| `GET` | `/yahoo-sports/section-stream` | `yahoo-sports-section-stream` | Yahoo Sports public section article stream |
| `GET` | `/yahoo-sports/soccer-scoreboard` | `yahoo-sports-soccer-scoreboard` | Yahoo Sports all-competition soccer scoreboard |
| `GET` | `/yahoo-sports/sportsbook-catalog` | `yahoo-sports-sportsbook-catalog` | Yahoo Sports odds page filter catalog |
| `GET` | `/yahoo-sports/standings` | `yahoo-sports-standings` | Yahoo Sports standings |
| `GET` | `/yahoo-sports/stats` | `yahoo-sports-stats` | Yahoo Sports league stats table |
| `GET` | `/yahoo-sports/stats-catalog` | `yahoo-sports-stats-catalog` | Yahoo Sports stats league catalog |
| `GET` | `/yahoo-sports/stats-discovery` | `yahoo-sports-stats-discovery` | Yahoo Sports stats tabs and filters |
| `GET` | `/yahoo-sports/team` | `yahoo-sports-team` | Yahoo Sports team detail |
| `GET` | `/yahoo-sports/team-roster` | `yahoo-sports-team-roster` | Yahoo Sports team roster |
| `GET` | `/yahoo-sports/team-schedule` | `yahoo-sports-team-schedule` | Yahoo Sports team schedule |
| `GET` | `/yahoo-sports/tennis-rankings` | `yahoo-sports-tennis-rankings` | Yahoo Sports tennis rankings |
| `GET` | `/yahoo-sports/tennis-schedule` | `yahoo-sports-tennis-schedule` | Yahoo Sports tennis tournament schedule |
| `GET` | `/yahoo-sports/tennis-scoreboard` | `yahoo-sports-tennis-scoreboard` | Yahoo Sports tennis scoreboard |
| `GET` | `/yahoo-sports/topic-news` | `yahoo-sports-topic-news` | Yahoo Sports topic news |
| `GET` | `/yahoo-sports/video-headlines` | `yahoo-sports-video-headlines` | Yahoo Sports video headlines |
| `GET` | `/yahoo-sports/video-list-catalog` | `yahoo-sports-video-list-catalog` | Yahoo Sports video-list catalog |
| `GET` | `/yahoo-sports/watch-schedule` | `yahoo-sports-watch-schedule` | Yahoo Sports TV schedule |

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=yahoo-sports-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-yahoo-sports)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=yahoo-sports-java-api-docs)
