"""Platform-specific convenience clients."""
from __future__ import annotations
from typing import Any
from .client import CrawloraClient
from .async_client import AsyncCrawloraClient

class YahooSportsClient(CrawloraClient):
    """Synchronous Yahoo Sports API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-yahoo-sports-python/0.1.0')
        super().__init__(*args, **kwargs)

    def college_rankings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-college-rankings', params, response_type=response_type, timeout=timeout, headers=headers)

    def draft(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-draft', params, response_type=response_type, timeout=timeout, headers=headers)

    def dropdown_catalog(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-dropdown-catalog', params, response_type=response_type, timeout=timeout, headers=headers)

    def game(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-game', params, response_type=response_type, timeout=timeout, headers=headers)

    def golf_leaderboard(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-golf-leaderboard', params, response_type=response_type, timeout=timeout, headers=headers)

    def golf_player(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-golf-player', params, response_type=response_type, timeout=timeout, headers=headers)

    def golf_player_news(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-golf-player-news', params, response_type=response_type, timeout=timeout, headers=headers)

    def golf_players(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-golf-players', params, response_type=response_type, timeout=timeout, headers=headers)

    def golf_schedule(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-golf-schedule', params, response_type=response_type, timeout=timeout, headers=headers)

    def home(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-home', params, response_type=response_type, timeout=timeout, headers=headers)

    def injury_report(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-injury-report', params, response_type=response_type, timeout=timeout, headers=headers)

    def league_schedule(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-league-schedule', params, response_type=response_type, timeout=timeout, headers=headers)

    def leagues(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-leagues', params, response_type=response_type, timeout=timeout, headers=headers)

    def mma_fight_card(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-mma-fight-card', params, response_type=response_type, timeout=timeout, headers=headers)

    def mma_schedule(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-mma-schedule', params, response_type=response_type, timeout=timeout, headers=headers)

    def more_news(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-more-news', params, response_type=response_type, timeout=timeout, headers=headers)

    def motorsports_race(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-motorsports-race', params, response_type=response_type, timeout=timeout, headers=headers)

    def motorsports_schedule(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-motorsports-schedule', params, response_type=response_type, timeout=timeout, headers=headers)

    def navigation(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-navigation', params, response_type=response_type, timeout=timeout, headers=headers)

    def network_catalog(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-network-catalog', params, response_type=response_type, timeout=timeout, headers=headers)

    def news(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-news', params, response_type=response_type, timeout=timeout, headers=headers)

    def newsletter_archive(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-newsletter-archive', params, response_type=response_type, timeout=timeout, headers=headers)

    def newsletters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-newsletters', params, response_type=response_type, timeout=timeout, headers=headers)

    def odds_featured(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-odds-featured', params, response_type=response_type, timeout=timeout, headers=headers)

    def odds_game(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-odds-game', params, response_type=response_type, timeout=timeout, headers=headers)

    def odds_games(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-odds-games', params, response_type=response_type, timeout=timeout, headers=headers)

    def odds_trending(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-odds-trending', params, response_type=response_type, timeout=timeout, headers=headers)

    def olympics_medals(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-olympics-medals', params, response_type=response_type, timeout=timeout, headers=headers)

    def player(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-player', params, response_type=response_type, timeout=timeout, headers=headers)

    def player_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-player-search', params, response_type=response_type, timeout=timeout, headers=headers)

    def playoff_bracket(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-playoff-bracket', params, response_type=response_type, timeout=timeout, headers=headers)

    def playoff_bracket_catalog(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-playoff-bracket-catalog', params, response_type=response_type, timeout=timeout, headers=headers)

    def rss_catalog(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-rss-catalog', params, response_type=response_type, timeout=timeout, headers=headers)

    def rss_feed(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-rss-feed', params, response_type=response_type, timeout=timeout, headers=headers)

    def schedule_catalog(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-schedule-catalog', params, response_type=response_type, timeout=timeout, headers=headers)

    def scoreboard(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-scoreboard', params, response_type=response_type, timeout=timeout, headers=headers)

    def section_stream(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-section-stream', params, response_type=response_type, timeout=timeout, headers=headers)

    def soccer_scoreboard(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-soccer-scoreboard', params, response_type=response_type, timeout=timeout, headers=headers)

    def sportsbook_catalog(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-sportsbook-catalog', params, response_type=response_type, timeout=timeout, headers=headers)

    def standings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-standings', params, response_type=response_type, timeout=timeout, headers=headers)

    def stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    def stats_catalog(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-stats-catalog', params, response_type=response_type, timeout=timeout, headers=headers)

    def stats_discovery(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-stats-discovery', params, response_type=response_type, timeout=timeout, headers=headers)

    def team(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-team', params, response_type=response_type, timeout=timeout, headers=headers)

    def team_roster(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-team-roster', params, response_type=response_type, timeout=timeout, headers=headers)

    def team_schedule(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-team-schedule', params, response_type=response_type, timeout=timeout, headers=headers)

    def tennis_rankings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-tennis-rankings', params, response_type=response_type, timeout=timeout, headers=headers)

    def tennis_schedule(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-tennis-schedule', params, response_type=response_type, timeout=timeout, headers=headers)

    def tennis_scoreboard(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-tennis-scoreboard', params, response_type=response_type, timeout=timeout, headers=headers)

    def topic_news(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-topic-news', params, response_type=response_type, timeout=timeout, headers=headers)

    def video_headlines(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-video-headlines', params, response_type=response_type, timeout=timeout, headers=headers)

    def video_list_catalog(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-video-list-catalog', params, response_type=response_type, timeout=timeout, headers=headers)

    def watch_schedule(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return self.request('yahoo-sports-watch-schedule', params, response_type=response_type, timeout=timeout, headers=headers)

class AsyncYahooSportsClient(AsyncCrawloraClient):
    """Asynchronous Yahoo Sports API client."""
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        kwargs.setdefault('user_agent', 'crawlora-yahoo-sports-python/0.1.0')
        super().__init__(*args, **kwargs)

    async def college_rankings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-college-rankings', params, response_type=response_type, timeout=timeout, headers=headers)

    async def draft(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-draft', params, response_type=response_type, timeout=timeout, headers=headers)

    async def dropdown_catalog(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-dropdown-catalog', params, response_type=response_type, timeout=timeout, headers=headers)

    async def game(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-game', params, response_type=response_type, timeout=timeout, headers=headers)

    async def golf_leaderboard(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-golf-leaderboard', params, response_type=response_type, timeout=timeout, headers=headers)

    async def golf_player(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-golf-player', params, response_type=response_type, timeout=timeout, headers=headers)

    async def golf_player_news(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-golf-player-news', params, response_type=response_type, timeout=timeout, headers=headers)

    async def golf_players(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-golf-players', params, response_type=response_type, timeout=timeout, headers=headers)

    async def golf_schedule(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-golf-schedule', params, response_type=response_type, timeout=timeout, headers=headers)

    async def home(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-home', params, response_type=response_type, timeout=timeout, headers=headers)

    async def injury_report(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-injury-report', params, response_type=response_type, timeout=timeout, headers=headers)

    async def league_schedule(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-league-schedule', params, response_type=response_type, timeout=timeout, headers=headers)

    async def leagues(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-leagues', params, response_type=response_type, timeout=timeout, headers=headers)

    async def mma_fight_card(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-mma-fight-card', params, response_type=response_type, timeout=timeout, headers=headers)

    async def mma_schedule(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-mma-schedule', params, response_type=response_type, timeout=timeout, headers=headers)

    async def more_news(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-more-news', params, response_type=response_type, timeout=timeout, headers=headers)

    async def motorsports_race(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-motorsports-race', params, response_type=response_type, timeout=timeout, headers=headers)

    async def motorsports_schedule(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-motorsports-schedule', params, response_type=response_type, timeout=timeout, headers=headers)

    async def navigation(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-navigation', params, response_type=response_type, timeout=timeout, headers=headers)

    async def network_catalog(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-network-catalog', params, response_type=response_type, timeout=timeout, headers=headers)

    async def news(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-news', params, response_type=response_type, timeout=timeout, headers=headers)

    async def newsletter_archive(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-newsletter-archive', params, response_type=response_type, timeout=timeout, headers=headers)

    async def newsletters(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-newsletters', params, response_type=response_type, timeout=timeout, headers=headers)

    async def odds_featured(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-odds-featured', params, response_type=response_type, timeout=timeout, headers=headers)

    async def odds_game(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-odds-game', params, response_type=response_type, timeout=timeout, headers=headers)

    async def odds_games(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-odds-games', params, response_type=response_type, timeout=timeout, headers=headers)

    async def odds_trending(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-odds-trending', params, response_type=response_type, timeout=timeout, headers=headers)

    async def olympics_medals(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-olympics-medals', params, response_type=response_type, timeout=timeout, headers=headers)

    async def player(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-player', params, response_type=response_type, timeout=timeout, headers=headers)

    async def player_search(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-player-search', params, response_type=response_type, timeout=timeout, headers=headers)

    async def playoff_bracket(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-playoff-bracket', params, response_type=response_type, timeout=timeout, headers=headers)

    async def playoff_bracket_catalog(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-playoff-bracket-catalog', params, response_type=response_type, timeout=timeout, headers=headers)

    async def rss_catalog(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-rss-catalog', params, response_type=response_type, timeout=timeout, headers=headers)

    async def rss_feed(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-rss-feed', params, response_type=response_type, timeout=timeout, headers=headers)

    async def schedule_catalog(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-schedule-catalog', params, response_type=response_type, timeout=timeout, headers=headers)

    async def scoreboard(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-scoreboard', params, response_type=response_type, timeout=timeout, headers=headers)

    async def section_stream(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-section-stream', params, response_type=response_type, timeout=timeout, headers=headers)

    async def soccer_scoreboard(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-soccer-scoreboard', params, response_type=response_type, timeout=timeout, headers=headers)

    async def sportsbook_catalog(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-sportsbook-catalog', params, response_type=response_type, timeout=timeout, headers=headers)

    async def standings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-standings', params, response_type=response_type, timeout=timeout, headers=headers)

    async def stats(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-stats', params, response_type=response_type, timeout=timeout, headers=headers)

    async def stats_catalog(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-stats-catalog', params, response_type=response_type, timeout=timeout, headers=headers)

    async def stats_discovery(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-stats-discovery', params, response_type=response_type, timeout=timeout, headers=headers)

    async def team(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-team', params, response_type=response_type, timeout=timeout, headers=headers)

    async def team_roster(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-team-roster', params, response_type=response_type, timeout=timeout, headers=headers)

    async def team_schedule(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-team-schedule', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tennis_rankings(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-tennis-rankings', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tennis_schedule(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-tennis-schedule', params, response_type=response_type, timeout=timeout, headers=headers)

    async def tennis_scoreboard(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-tennis-scoreboard', params, response_type=response_type, timeout=timeout, headers=headers)

    async def topic_news(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-topic-news', params, response_type=response_type, timeout=timeout, headers=headers)

    async def video_headlines(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-video-headlines', params, response_type=response_type, timeout=timeout, headers=headers)

    async def video_list_catalog(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-video-list-catalog', params, response_type=response_type, timeout=timeout, headers=headers)

    async def watch_schedule(self, **params: Any) -> Any:
        response_type = params.pop('_response_type', 'auto')
        timeout = params.pop('_timeout', None)
        headers = params.pop('_headers', None)
        return await self.request('yahoo-sports-watch-schedule', params, response_type=response_type, timeout=timeout, headers=headers)
