from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelYahoosportsWatchScheduleResponseDoc = TypedDict('ModelYahoosportsWatchScheduleResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsWatchScheduleResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsWatchScheduleResponse = TypedDict('ModelYahoosportsWatchScheduleResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'schedules': NotRequired[list[ModelYahoosportsWatchScheduleItem]],
    'source_url': NotRequired[str],
}, total=False)

ModelYahoosportsWatchScheduleItem = TypedDict('ModelYahoosportsWatchScheduleItem', {
    'contentId': NotRequired[str],
    'descriptionLang': NotRequired[str],
    'duration': NotRequired[int],
    'endTime': NotRequired[str],
    'episodeNumber': NotRequired[int],
    'episodeTitle': NotRequired[str],
    'genres': NotRequired[list[str]],
    'isLive': NotRequired[bool],
    'longDescription': NotRequired[str],
    'origAirDate': NotRequired[str],
    'programImages': NotRequired[list[ModelYahoosportsWatchScheduleImage]],
    'programType': NotRequired[str],
    'ratings': NotRequired[list[ModelYahoosportsWatchScheduleRating]],
    'releaseDate': NotRequired[str],
    'releaseYear': NotRequired[int],
    'seasonNumber': NotRequired[int],
    'seriesDescription': NotRequired[str],
    'seriesId': NotRequired[str],
    'seriesImages': NotRequired[list[ModelYahoosportsWatchScheduleImage]],
    'shortDescription': NotRequired[str],
    'sport_event_type': NotRequired[str],
    'sport_teams_name': NotRequired[str],
    'sport_type': NotRequired[str],
    'startTime': NotRequired[str],
    'title': NotRequired[str],
    'titleLang': NotRequired[str],
}, total=False)

ModelYahoosportsWatchScheduleImage = TypedDict('ModelYahoosportsWatchScheduleImage', {
    'height': NotRequired[dict[str, Any]],
    'type': NotRequired[str],
    'uri': NotRequired[str],
    'width': NotRequired[dict[str, Any]],
}, total=False)

ModelYahoosportsWatchScheduleRating = TypedDict('ModelYahoosportsWatchScheduleRating', {
    'body': NotRequired[str],
    'code': NotRequired[str],
}, total=False)

ModelYahoosportsVideoListCatalogResponseDoc = TypedDict('ModelYahoosportsVideoListCatalogResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsVideoListCatalogResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsVideoListCatalogResponse = TypedDict('ModelYahoosportsVideoListCatalogResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'lists': NotRequired[list[ModelYahoosportsVideoListDescriptor]],
    'source_url': NotRequired[str],
}, total=False)

ModelYahoosportsVideoListDescriptor = TypedDict('ModelYahoosportsVideoListDescriptor', {
    'list_id': NotRequired[str],
    'source_fields': NotRequired[list[str]],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelYahoosportsVideoHeadlinesResponseDoc = TypedDict('ModelYahoosportsVideoHeadlinesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsVideoHeadlinesResponseDataDoc],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsVideoHeadlinesResponseDataDoc = TypedDict('ModelYahoosportsVideoHeadlinesResponseDataDoc', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'items': NotRequired[list[dict[str, Any]]],
    'list_id': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelYahoosportsTopicNewsResponseDoc = TypedDict('ModelYahoosportsTopicNewsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsTopicNewsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsTopicNewsResponse = TypedDict('ModelYahoosportsTopicNewsResponse', {
    'articles': NotRequired[list[ModelYahoosportsNewsArticle]],
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'source_url': NotRequired[str],
    'topic': NotRequired[str],
    'topic_url': NotRequired[str],
}, total=False)

ModelYahoosportsNewsArticle = TypedDict('ModelYahoosportsNewsArticle', {
    'author': NotRequired[str],
    'category': NotRequired[str],
    'content_type': NotRequired[str],
    'id': NotRequired[str],
    'published': NotRequired[str],
    'summary': NotRequired[str],
    'tags': NotRequired[list[str]],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelYahoosportsTennisScoreboardResponseDoc = TypedDict('ModelYahoosportsTennisScoreboardResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsTennisScoreboardResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsTennisScoreboardResponse = TypedDict('ModelYahoosportsTennisScoreboardResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'matches': NotRequired[list[ModelYahoosportsTennisMatch]],
    'source_url': NotRequired[str],
}, total=False)

ModelYahoosportsTennisMatch = TypedDict('ModelYahoosportsTennisMatch', {
    'event': NotRequired[str],
    'id': NotRequired[str],
    'league': NotRequired[str],
    'round': NotRequired[str],
    'sets': NotRequired[list[ModelYahoosportsTennisSetScore]],
    'side1': NotRequired[list[ModelYahoosportsTennisPlayerRef]],
    'side1_seed': NotRequired[int],
    'side2': NotRequired[list[ModelYahoosportsTennisPlayerRef]],
    'side2_seed': NotRequired[int],
    'start_time': NotRequired[str],
    'status': NotRequired[str],
    'status_display': NotRequired[str],
    'surface': NotRequired[str],
    'tournament': NotRequired[str],
    'url': NotRequired[str],
    'venue': NotRequired[ModelYahoosportsVenue],
    'winner_ids': NotRequired[list[str]],
}, total=False)

ModelYahoosportsVenue = TypedDict('ModelYahoosportsVenue', {
    'city': NotRequired[str],
    'country': NotRequired[str],
    'name': NotRequired[str],
    'state': NotRequired[str],
}, total=False)

ModelYahoosportsTennisPlayerRef = TypedDict('ModelYahoosportsTennisPlayerRef', {
    'country': NotRequired[str],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'rank': NotRequired[int],
    'short_name': NotRequired[str],
}, total=False)

ModelYahoosportsTennisSetScore = TypedDict('ModelYahoosportsTennisSetScore', {
    'set': NotRequired[int],
    'side1_score': NotRequired[int],
    'side1_tiebreak': NotRequired[int],
    'side2_score': NotRequired[int],
    'side2_tiebreak': NotRequired[int],
}, total=False)

ModelYahoosportsTennisScheduleResponseDoc = TypedDict('ModelYahoosportsTennisScheduleResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsTennisScheduleResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsTennisScheduleResponse = TypedDict('ModelYahoosportsTennisScheduleResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'source_url': NotRequired[str],
    'tournaments': NotRequired[list[ModelYahoosportsTennisTournament]],
}, total=False)

ModelYahoosportsTennisTournament = TypedDict('ModelYahoosportsTennisTournament', {
    'champion': NotRequired[ModelYahoosportsTennisChampion],
    'end_time': NotRequired[str],
    'gender': NotRequired[str],
    'id': NotRequired[str],
    'match_type': NotRequired[str],
    'name': NotRequired[str],
    'start_time': NotRequired[str],
    'status': NotRequired[str],
    'surface': NotRequired[str],
    'url': NotRequired[str],
    'venue': NotRequired[ModelYahoosportsVenue],
}, total=False)

ModelYahoosportsTennisChampion = TypedDict('ModelYahoosportsTennisChampion', {
    'name': NotRequired[str],
    'player_id': NotRequired[str],
}, total=False)

ModelYahoosportsTennisRankingsResponseDoc = TypedDict('ModelYahoosportsTennisRankingsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsTennisRankingsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsTennisRankingsResponse = TypedDict('ModelYahoosportsTennisRankingsResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'rankings': NotRequired[list[ModelYahoosportsTennisRankingEntry]],
    'source_url': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelYahoosportsTennisRankingEntry = TypedDict('ModelYahoosportsTennisRankingEntry', {
    'age': NotRequired[int],
    'country': NotRequired[str],
    'name': NotRequired[str],
    'points': NotRequired[int],
    'rank': NotRequired[int],
}, total=False)

ModelYahoosportsTeamScheduleResponseDoc = TypedDict('ModelYahoosportsTeamScheduleResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsTeamScheduleResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsTeamScheduleResponse = TypedDict('ModelYahoosportsTeamScheduleResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'games': NotRequired[list[ModelYahoosportsGame]],
    'league': NotRequired[str],
    'source_url': NotRequired[str],
    'team': NotRequired[ModelYahoosportsTeamRef],
}, total=False)

ModelYahoosportsTeamRef = TypedDict('ModelYahoosportsTeamRef', {
    'abbreviation': NotRequired[str],
    'id': NotRequired[str],
    'location': NotRequired[str],
    'logo': NotRequired[str],
    'name': NotRequired[str],
    'nickname': NotRequired[str],
    'primary_color': NotRequired[str],
    'secondary_color': NotRequired[str],
    'short_name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelYahoosportsGame = TypedDict('ModelYahoosportsGame', {
    'away_score': NotRequired[int],
    'away_team': NotRequired[ModelYahoosportsTeamRef],
    'broadcasts': NotRequired[list[ModelYahoosportsBroadcast]],
    'competition': NotRequired[ModelYahoosportsSoccerCompetitionRef],
    'display_name': NotRequired[str],
    'home_score': NotRequired[int],
    'home_team': NotRequired[ModelYahoosportsTeamRef],
    'id': NotRequired[str],
    'slug': NotRequired[str],
    'start_time': NotRequired[str],
    'status': NotRequired[str],
    'status_display': NotRequired[str],
    'url': NotRequired[str],
    'venue': NotRequired[ModelYahoosportsVenue],
    'week': NotRequired[int],
}, total=False)

ModelYahoosportsSoccerCompetitionRef = TypedDict('ModelYahoosportsSoccerCompetitionRef', {
    'id': NotRequired[str],
    'logo_url': NotRequired[str],
    'name': NotRequired[str],
    'short_name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelYahoosportsBroadcast = TypedDict('ModelYahoosportsBroadcast', {
    'abbr': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelYahoosportsRosterResponseDoc = TypedDict('ModelYahoosportsRosterResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsRosterResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsRosterResponse = TypedDict('ModelYahoosportsRosterResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'league': NotRequired[str],
    'players': NotRequired[list[ModelYahoosportsRosterPlayer]],
    'source_url': NotRequired[str],
    'team': NotRequired[ModelYahoosportsTeamRef],
}, total=False)

ModelYahoosportsRosterPlayer = TypedDict('ModelYahoosportsRosterPlayer', {
    'age': NotRequired[int],
    'college': NotRequired[str],
    'experience_years': NotRequired[int],
    'height': NotRequired[str],
    'id': NotRequired[str],
    'injury': NotRequired[str],
    'name': NotRequired[str],
    'number': NotRequired[str],
    'position': NotRequired[str],
    'status': NotRequired[str],
    'url': NotRequired[str],
    'weight': NotRequired[int],
}, total=False)

ModelYahoosportsTeamResponseDoc = TypedDict('ModelYahoosportsTeamResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsTeamResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsTeamResponse = TypedDict('ModelYahoosportsTeamResponse', {
    'fetched_at': NotRequired[str],
    'league': NotRequired[str],
    'source_url': NotRequired[str],
    'team': NotRequired[ModelYahoosportsTeamDetail],
}, total=False)

ModelYahoosportsTeamDetail = TypedDict('ModelYahoosportsTeamDetail', {
    'abbreviation': NotRequired[str],
    'conference': NotRequired[str],
    'division': NotRequired[str],
    'id': NotRequired[str],
    'location': NotRequired[str],
    'logo': NotRequired[str],
    'name': NotRequired[str],
    'nickname': NotRequired[str],
    'primary_color': NotRequired[str],
    'record': NotRequired[ModelYahoosportsTeamRecord],
    'secondary_color': NotRequired[str],
    'short_name': NotRequired[str],
    'standing_summary': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelYahoosportsTeamRecord = TypedDict('ModelYahoosportsTeamRecord', {
    'display': NotRequired[str],
    'losses': NotRequired[int],
    'points': NotRequired[int],
    'ties': NotRequired[int],
    'win_pct': NotRequired[str],
    'wins': NotRequired[int],
}, total=False)

ModelYahoosportsStatsDiscoveryResponseDoc = TypedDict('ModelYahoosportsStatsDiscoveryResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsStatsDiscoveryResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsStatsDiscoveryResponse = TypedDict('ModelYahoosportsStatsDiscoveryResponse', {
    'available_page_types': NotRequired[list[str]],
    'fetched_at': NotRequired[str],
    'filter_config': NotRequired[list[ModelYahoosportsStatsFilterConfig]],
    'league': NotRequired[str],
    'page_type': NotRequired[str],
    'season': NotRequired[int],
    'sort_stat': NotRequired[str],
    'sort_stat_ids': NotRequired[list[str]],
    'source_url': NotRequired[str],
    'tabs': NotRequired[list[ModelYahoosportsStatsTab]],
}, total=False)

ModelYahoosportsStatsTab = TypedDict('ModelYahoosportsStatsTab', {
    'id': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelYahoosportsStatsFilterConfig = TypedDict('ModelYahoosportsStatsFilterConfig', {
    'default_value': NotRequired[str],
    'options': NotRequired[list[ModelYahoosportsStatsFilterOption]],
    'page_types': NotRequired[list[str]],
    'param': NotRequired[str],
}, total=False)

ModelYahoosportsStatsFilterOption = TypedDict('ModelYahoosportsStatsFilterOption', {
    'text': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelYahoosportsStatsCatalogResponseDoc = TypedDict('ModelYahoosportsStatsCatalogResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsStatsCatalogResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsStatsCatalogResponse = TypedDict('ModelYahoosportsStatsCatalogResponse', {
    'count': NotRequired[int],
    'leagues': NotRequired[list[ModelYahoosportsStatsCatalogEntry]],
    'observed_at': NotRequired[str],
}, total=False)

ModelYahoosportsStatsCatalogEntry = TypedDict('ModelYahoosportsStatsCatalogEntry', {
    'league': NotRequired[str],
    'page_types': NotRequired[list[str]],
    'path': NotRequired[str],
}, total=False)

ModelYahoosportsStatsResponseDoc = TypedDict('ModelYahoosportsStatsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsStatsResponseDataDoc],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsStatsResponseDataDoc = TypedDict('ModelYahoosportsStatsResponseDataDoc', {
    'available_page_types': NotRequired[list[str]],
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'filter_config': NotRequired[list[ModelYahoosportsStatsFilterConfig]],
    'league': NotRequired[str],
    'page_type': NotRequired[str],
    'rows': NotRequired[list[dict[str, Any]]],
    'season': NotRequired[int],
    'selected_table': NotRequired[int],
    'sort_stat': NotRequired[str],
    'sort_stat_ids': NotRequired[list[str]],
    'source_url': NotRequired[str],
    'tabs': NotRequired[list[ModelYahoosportsStatsTab]],
}, total=False)

ModelYahoosportsStandingsResponseDoc = TypedDict('ModelYahoosportsStandingsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsStandingsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsStandingsResponse = TypedDict('ModelYahoosportsStandingsResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'groups': NotRequired[list[ModelYahoosportsStandingsGroup]],
    'league': NotRequired[str],
    'season': NotRequired[int],
    'source_url': NotRequired[str],
}, total=False)

ModelYahoosportsStandingsGroup = TypedDict('ModelYahoosportsStandingsGroup', {
    'conference': NotRequired[str],
    'division': NotRequired[str],
    'entries': NotRequired[list[ModelYahoosportsStandingsEntry]],
}, total=False)

ModelYahoosportsStandingsEntry = TypedDict('ModelYahoosportsStandingsEntry', {
    'away_record': NotRequired[str],
    'clinched_division': NotRequired[bool],
    'clinched_playoff': NotRequired[bool],
    'games_back': NotRequired[float],
    'home_record': NotRequired[str],
    'last10': NotRequired[str],
    'position': NotRequired[int],
    'record': NotRequired[ModelYahoosportsTeamRecord],
    'streak': NotRequired[str],
    'team': NotRequired[ModelYahoosportsTeamRef],
}, total=False)

ModelYahoosportsSportsbookCatalogResponseDoc = TypedDict('ModelYahoosportsSportsbookCatalogResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsSportsbookCatalogResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsSportsbookCatalogResponse = TypedDict('ModelYahoosportsSportsbookCatalogResponse', {
    'fetched_at': NotRequired[str],
    'filter_count': NotRequired[int],
    'filters': NotRequired[list[ModelYahoosportsSportsbookFilterOption]],
    'graphite_league_count': NotRequired[int],
    'graphite_leagues': NotRequired[list[ModelYahoosportsOddsLeagueOption]],
    'source_url': NotRequired[str],
}, total=False)

ModelYahoosportsOddsLeagueOption = TypedDict('ModelYahoosportsOddsLeagueOption', {
    'label': NotRequired[str],
    'supported': NotRequired[bool],
    'value': NotRequired[str],
}, total=False)

ModelYahoosportsSportsbookFilterOption = TypedDict('ModelYahoosportsSportsbookFilterOption', {
    'children': NotRequired[list[str]],
    'client_side_filter': NotRequired[bool],
    'graphite_league': NotRequired[str],
    'graphite_operation': NotRequired[str],
    'kind': NotRequired[Literal['feed', 'league', 'group', 'unmapped']],
    'label': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelYahoosportsSoccerScoreboardResponseDoc = TypedDict('ModelYahoosportsSoccerScoreboardResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsSoccerScoreboardResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsSoccerScoreboardResponse = TypedDict('ModelYahoosportsSoccerScoreboardResponse', {
    'competition_id': NotRequired[str],
    'competitions': NotRequired[list[ModelYahoosportsSoccerScoreboardCompetition]],
    'count': NotRequired[int],
    'date': NotRequired[str],
    'fetched_at': NotRequired[str],
    'games': NotRequired[list[ModelYahoosportsGame]],
    'month': NotRequired[int],
    'source_url': NotRequired[str],
}, total=False)

ModelYahoosportsSoccerScoreboardCompetition = TypedDict('ModelYahoosportsSoccerScoreboardCompetition', {
    'current_season': NotRequired[int],
    'display_name': NotRequired[str],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'page_types': NotRequired[list[str]],
    'scoreboard_url': NotRequired[str],
    'seasons': NotRequired[list[ModelYahoosportsSoccerScoreboardSeason]],
    'selector_value': NotRequired[str],
    'short_name': NotRequired[str],
    'yahoo_id': NotRequired[int],
}, total=False)

ModelYahoosportsSoccerScoreboardSeason = TypedDict('ModelYahoosportsSoccerScoreboardSeason', {
    'name': NotRequired[str],
    'value': NotRequired[int],
}, total=False)

ModelYahoosportsSectionStreamResponseDoc = TypedDict('ModelYahoosportsSectionStreamResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsSectionStreamResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsSectionStreamResponse = TypedDict('ModelYahoosportsSectionStreamResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'items': NotRequired[list[dict[str, Any]]],
    'list_id': NotRequired[str],
    'page_info': NotRequired[ModelYahoosportsSectionStreamPageInfo],
    'page_offset': NotRequired[int],
    'section_url': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelYahoosportsSectionStreamPageInfo = TypedDict('ModelYahoosportsSectionStreamPageInfo', {
    'count': NotRequired[int],
    'has_next_page': NotRequired[bool],
    'has_previous_page': NotRequired[bool],
    'start': NotRequired[int],
    'total_count': NotRequired[int],
}, total=False)

ModelYahoosportsScoreboardResponseDoc = TypedDict('ModelYahoosportsScoreboardResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsScoreboardResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsScoreboardResponse = TypedDict('ModelYahoosportsScoreboardResponse', {
    'competition_id': NotRequired[str],
    'count': NotRequired[int],
    'date': NotRequired[str],
    'fetched_at': NotRequired[str],
    'games': NotRequired[list[ModelYahoosportsGame]],
    'league': NotRequired[str],
    'month': NotRequired[int],
    'season': NotRequired[int],
    'source_url': NotRequired[str],
}, total=False)

ModelYahoosportsLeagueScheduleCatalogResponseDoc = TypedDict('ModelYahoosportsLeagueScheduleCatalogResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsLeagueScheduleCatalogResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsLeagueScheduleCatalogResponse = TypedDict('ModelYahoosportsLeagueScheduleCatalogResponse', {
    'current_season': NotRequired[int],
    'date_filter_supported': NotRequired[bool],
    'fetched_at': NotRequired[str],
    'league': NotRequired[str],
    'league_filter_options': NotRequired[list[ModelYahoosportsScheduleFilterOption]],
    'season_options': NotRequired[list[ModelYahoosportsScheduleSeasonOption]],
    'season_phases': NotRequired[list[str]],
    'source_url': NotRequired[str],
    'week_filter_supported': NotRequired[bool],
    'week_options': NotRequired[list[ModelYahoosportsScheduleWeekOption]],
}, total=False)

ModelYahoosportsScheduleWeekOption = TypedDict('ModelYahoosportsScheduleWeekOption', {
    'display_name': NotRequired[str],
    'end_date': NotRequired[str],
    'season': NotRequired[int],
    'season_phase': NotRequired[str],
    'start_date': NotRequired[str],
    'week': NotRequired[int],
}, total=False)

ModelYahoosportsScheduleSeasonOption = TypedDict('ModelYahoosportsScheduleSeasonOption', {
    'label': NotRequired[str],
    'selected': NotRequired[bool],
    'value': NotRequired[int],
}, total=False)

ModelYahoosportsScheduleFilterOption = TypedDict('ModelYahoosportsScheduleFilterOption', {
    'label': NotRequired[str],
    'selected': NotRequired[bool],
    'value': NotRequired[str],
}, total=False)

ModelYahoosportsRssFeedResponseDoc = TypedDict('ModelYahoosportsRssFeedResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsRssfeedResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsRssfeedResponse = TypedDict('ModelYahoosportsRssfeedResponse', {
    'category': NotRequired[str],
    'count': NotRequired[int],
    'description': NotRequired[str],
    'feed': NotRequired[str],
    'fetched_at': NotRequired[str],
    'group': NotRequired[str],
    'items': NotRequired[list[ModelYahoosportsRssfeedItem]],
    'language': NotRequired[str],
    'last_build_date': NotRequired[str],
    'link': NotRequired[str],
    'source_url': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelYahoosportsRssfeedItem = TypedDict('ModelYahoosportsRssfeedItem', {
    'categories': NotRequired[list[str]],
    'content_html': NotRequired[str],
    'creator': NotRequired[str],
    'description': NotRequired[str],
    'guid': NotRequired[str],
    'guid_is_permalink': NotRequired[bool],
    'link': NotRequired[str],
    'published': NotRequired[str],
    'publisher': NotRequired[str],
    'source': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelYahoosportsRssCatalogResponseDoc = TypedDict('ModelYahoosportsRssCatalogResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsRsscatalogResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsRsscatalogResponse = TypedDict('ModelYahoosportsRsscatalogResponse', {
    'count': NotRequired[int],
    'feeds': NotRequired[list[ModelYahoosportsRssfeedDescriptor]],
    'observed_at': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelYahoosportsRssfeedDescriptor = TypedDict('ModelYahoosportsRssfeedDescriptor', {
    'category': NotRequired[str],
    'group': NotRequired[str],
    'key': NotRequired[str],
    'status': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelYahoosportsPlayoffBracketCatalogResponseDoc = TypedDict('ModelYahoosportsPlayoffBracketCatalogResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsPlayoffBracketCatalogResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsPlayoffBracketCatalogResponse = TypedDict('ModelYahoosportsPlayoffBracketCatalogResponse', {
    'current_season': NotRequired[int],
    'fetched_at': NotRequired[str],
    'graphite_league': NotRequired[str],
    'league': NotRequired[str],
    'seasons': NotRequired[list[ModelYahoosportsBracketSeasonOption]],
    'source_url': NotRequired[str],
    'tournaments': NotRequired[list[str]],
}, total=False)

ModelYahoosportsBracketSeasonOption = TypedDict('ModelYahoosportsBracketSeasonOption', {
    'name': NotRequired[str],
    'value': NotRequired[int],
}, total=False)

ModelYahoosportsPlayoffBracketResponseDoc = TypedDict('ModelYahoosportsPlayoffBracketResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsPlayoffBracketResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsPlayoffBracketResponse = TypedDict('ModelYahoosportsPlayoffBracketResponse', {
    'bracket': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'graphite_league': NotRequired[str],
    'league': NotRequired[str],
    'play_in_bracket': NotRequired[dict[str, Any]],
    'play_in_source_url': NotRequired[str],
    'season': NotRequired[int],
    'source_url': NotRequired[str],
}, total=False)

ModelYahoosportsPlayerSearchResponseDoc = TypedDict('ModelYahoosportsPlayerSearchResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsPlayerSearchResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsPlayerSearchResponse = TypedDict('ModelYahoosportsPlayerSearchResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'league': NotRequired[str],
    'players': NotRequired[list[ModelYahoosportsPlayerSearchEntry]],
    'query': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelYahoosportsPlayerSearchEntry = TypedDict('ModelYahoosportsPlayerSearchEntry', {
    'active': NotRequired[bool],
    'first_name': NotRequired[str],
    'headshot_url': NotRequired[str],
    'id': NotRequired[str],
    'last_name': NotRequired[str],
    'name': NotRequired[str],
    'team': NotRequired[ModelYahoosportsPlayerSearchTeam],
    'url': NotRequired[str],
}, total=False)

ModelYahoosportsPlayerSearchTeam = TypedDict('ModelYahoosportsPlayerSearchTeam', {
    'abbreviation': NotRequired[str],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelYahoosportsPlayerResponseDoc = TypedDict('ModelYahoosportsPlayerResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsPlayerResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsPlayerResponse = TypedDict('ModelYahoosportsPlayerResponse', {
    'fetched_at': NotRequired[str],
    'league': NotRequired[str],
    'player': NotRequired[ModelYahoosportsPlayerDetail],
    'source_url': NotRequired[str],
}, total=False)

ModelYahoosportsPlayerDetail = TypedDict('ModelYahoosportsPlayerDetail', {
    'age': NotRequired[int],
    'college': NotRequired[str],
    'draft_pick': NotRequired[int],
    'draft_round': NotRequired[int],
    'draft_year': NotRequired[int],
    'experience_years': NotRequired[int],
    'height': NotRequired[str],
    'id': NotRequired[str],
    'injury': NotRequired[str],
    'name': NotRequired[str],
    'number': NotRequired[str],
    'position': NotRequired[str],
    'season_stats': NotRequired[list[ModelYahoosportsSeasonStatCategory]],
    'status': NotRequired[str],
    'team': NotRequired[ModelYahoosportsTeamRef],
    'url': NotRequired[str],
    'weight': NotRequired[int],
}, total=False)

ModelYahoosportsSeasonStatCategory = TypedDict('ModelYahoosportsSeasonStatCategory', {
    'category': NotRequired[str],
    'stats': NotRequired[dict[str, str]],
}, total=False)

ModelYahoosportsOlympicsMedalsResponseDoc = TypedDict('ModelYahoosportsOlympicsMedalsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsOlympicsMedalsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsOlympicsMedalsResponse = TypedDict('ModelYahoosportsOlympicsMedalsResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'games': NotRequired[ModelYahoosportsOlympicsGames],
    'medals': NotRequired[list[ModelYahoosportsOlympicsCountryMedals]],
    'source_url': NotRequired[str],
}, total=False)

ModelYahoosportsOlympicsCountryMedals = TypedDict('ModelYahoosportsOlympicsCountryMedals', {
    'bronze': NotRequired[int],
    'country': NotRequired[str],
    'gold': NotRequired[int],
    'ioc_code': NotRequired[str],
    'iso_code': NotRequired[str],
    'rank': NotRequired[int],
    'silver': NotRequired[int],
    'total': NotRequired[int],
}, total=False)

ModelYahoosportsOlympicsGames = TypedDict('ModelYahoosportsOlympicsGames', {
    'end_date': NotRequired[str],
    'name': NotRequired[str],
    'season': NotRequired[int],
    'short_name': NotRequired[str],
    'start_date': NotRequired[str],
}, total=False)

ModelYahoosportsSportsbookOddsResponseDoc = TypedDict('ModelYahoosportsSportsbookOddsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsSportsbookOddsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsSportsbookOddsResponse = TypedDict('ModelYahoosportsSportsbookOddsResponse', {
    'data': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'game_id': NotRequired[str],
    'league': NotRequired[str],
    'source': NotRequired[str],
    'source_url': NotRequired[str],
    'tz': NotRequired[str],
}, total=False)

ModelYahoosportsNewsletterCatalogResponseDoc = TypedDict('ModelYahoosportsNewsletterCatalogResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsNewsletterCatalogResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsNewsletterCatalogResponse = TypedDict('ModelYahoosportsNewsletterCatalogResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'newsletters': NotRequired[list[ModelYahoosportsNewsletterCatalogEntry]],
    'source_url': NotRequired[str],
}, total=False)

ModelYahoosportsNewsletterCatalogEntry = TypedDict('ModelYahoosportsNewsletterCatalogEntry', {
    'details': NotRequired[list[str]],
    'image_url': NotRequired[str],
    'name': NotRequired[str],
    'slug': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelYahoosportsNewsletterArchiveResponseDoc = TypedDict('ModelYahoosportsNewsletterArchiveResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsNewsletterArchiveResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsNewsletterArchiveResponse = TypedDict('ModelYahoosportsNewsletterArchiveResponse', {
    'articles': NotRequired[list[ModelYahoosportsNewsArticle]],
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'has_next_page': NotRequired[bool],
    'newsletter': NotRequired[str],
    'page': NotRequired[int],
    'page_links': NotRequired[list[ModelYahoosportsNewsletterPageLink]],
    'page_size': NotRequired[int],
    'source_url': NotRequired[str],
}, total=False)

ModelYahoosportsNewsletterPageLink = TypedDict('ModelYahoosportsNewsletterPageLink', {
    'label': NotRequired[str],
    'page': NotRequired[int],
    'url': NotRequired[str],
}, total=False)

ModelYahoosportsNewsResponseDoc = TypedDict('ModelYahoosportsNewsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsNewsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsNewsResponse = TypedDict('ModelYahoosportsNewsResponse', {
    'articles': NotRequired[list[ModelYahoosportsNewsArticle]],
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'league': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelYahoosportsNetworkCatalogResponseDoc = TypedDict('ModelYahoosportsNetworkCatalogResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsNetworkCatalogResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsNetworkCatalogResponse = TypedDict('ModelYahoosportsNetworkCatalogResponse', {
    'fetched_at': NotRequired[str],
    'partner_count': NotRequired[int],
    'partners': NotRequired[list[ModelYahoosportsNetworkPartner]],
    'show_count': NotRequired[int],
    'shows': NotRequired[list[ModelYahoosportsNetworkShow]],
    'source_url': NotRequired[str],
}, total=False)

ModelYahoosportsNetworkShow = TypedDict('ModelYahoosportsNetworkShow', {
    'enabled': NotRequired[Literal['enabled', 'disabled']],
    'image': NotRequired[ModelYahoosportsNetworkImage],
    'list_id': NotRequired[str],
    'subtitle': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelYahoosportsNetworkImage = TypedDict('ModelYahoosportsNetworkImage', {
    'height': NotRequired[int],
    'url': NotRequired[str],
    'width': NotRequired[int],
}, total=False)

ModelYahoosportsNetworkPartner = TypedDict('ModelYahoosportsNetworkPartner', {
    'attribution_image': NotRequired[ModelYahoosportsNetworkImage],
    'attribution_image_dark': NotRequired[ModelYahoosportsNetworkImage],
    'attribution_text': NotRequired[str],
    'background_color': NotRequired[str],
    'enabled': NotRequired[Literal['enabled', 'disabled']],
    'navigation_image': NotRequired[ModelYahoosportsNetworkImage],
    'navigation_image_dark': NotRequired[ModelYahoosportsNetworkImage],
    'navigation_items': NotRequired[list[ModelYahoosportsNetworkNavigationLink]],
    'product_switcher_image': NotRequired[ModelYahoosportsNetworkImage],
    'product_switcher_label': NotRequired[str],
    'title': NotRequired[str],
    'url': NotRequired[str],
    'video_hub_image': NotRequired[ModelYahoosportsNetworkImage],
}, total=False)

ModelYahoosportsNetworkNavigationLink = TypedDict('ModelYahoosportsNetworkNavigationLink', {
    'title': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelYahoosportsNavigationResponseDoc = TypedDict('ModelYahoosportsNavigationResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsNavigationResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsNavigationResponse = TypedDict('ModelYahoosportsNavigationResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'links': NotRequired[list[ModelYahoosportsYahooSportsNavigationItem]],
    'source_url': NotRequired[str],
}, total=False)

ModelYahoosportsYahooSportsNavigationItem = TypedDict('ModelYahoosportsYahooSportsNavigationItem', {
    'group': NotRequired[str],
    'label': NotRequired[str],
    'section': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelYahoosportsMotorsportsScheduleResponseDoc = TypedDict('ModelYahoosportsMotorsportsScheduleResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsMotorsportsScheduleResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsMotorsportsScheduleResponse = TypedDict('ModelYahoosportsMotorsportsScheduleResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'races': NotRequired[list[ModelYahoosportsMotorsportsRace]],
    'season': NotRequired[int],
    'series': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelYahoosportsMotorsportsRace = TypedDict('ModelYahoosportsMotorsportsRace', {
    'distance_mi': NotRequired[str],
    'id': NotRequired[str],
    'laps': NotRequired[int],
    'laps_completed': NotRequired[int],
    'name': NotRequired[str],
    'pole_winner': NotRequired[ModelYahoosportsMotorsportsDriverRef],
    'race_winner': NotRequired[ModelYahoosportsMotorsportsDriverRef],
    'start_time': NotRequired[str],
    'status': NotRequired[str],
    'url': NotRequired[str],
    'venue': NotRequired[ModelYahoosportsVenue],
}, total=False)

ModelYahoosportsMotorsportsDriverRef = TypedDict('ModelYahoosportsMotorsportsDriverRef', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelYahoosportsMotorsportsRaceResponseDoc = TypedDict('ModelYahoosportsMotorsportsRaceResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsMotorsportsRaceResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsMotorsportsRaceResponse = TypedDict('ModelYahoosportsMotorsportsRaceResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'race': NotRequired[ModelYahoosportsMotorsportsRace],
    'results': NotRequired[list[ModelYahoosportsMotorsportsResult]],
    'season': NotRequired[int],
    'series': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelYahoosportsMotorsportsResult = TypedDict('ModelYahoosportsMotorsportsResult', {
    'bonus_points': NotRequired[int],
    'car': NotRequired[ModelYahoosportsMotorsportsCar],
    'driver': NotRequired[ModelYahoosportsMotorsportsDriverRef],
    'fastest_lap_time': NotRequired[str],
    'laps': NotRequired[int],
    'laps_led': NotRequired[int],
    'place': NotRequired[int],
    'points': NotRequired[int],
    'starting_pos': NotRequired[int],
    'status': NotRequired[str],
    'time': NotRequired[str],
}, total=False)

ModelYahoosportsMotorsportsCar = TypedDict('ModelYahoosportsMotorsportsCar', {
    'engine': NotRequired[str],
    'model': NotRequired[str],
    'number': NotRequired[int],
    'owner': NotRequired[str],
}, total=False)

ModelYahoosportsMoreNewsResponseDoc = TypedDict('ModelYahoosportsMoreNewsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsMoreNewsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsMoreNewsResponse = TypedDict('ModelYahoosportsMoreNewsResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'items': NotRequired[list[dict[str, Any]]],
    'league': NotRequired[str],
    'list_id': NotRequired[str],
    'max_count': NotRequired[int],
    'page': NotRequired[int],
    'page_info': NotRequired[ModelYahoosportsMoreNewsPageInfo],
    'page_path': NotRequired[str],
    'page_type': NotRequired[str],
    'pagination': NotRequired[ModelYahoosportsMoreNewsPagination],
    'source_url': NotRequired[str],
}, total=False)

ModelYahoosportsMoreNewsPagination = TypedDict('ModelYahoosportsMoreNewsPagination', {
    'effective_page': NotRequired[int],
    'page_size': NotRequired[int],
    'total_pages': NotRequired[int],
}, total=False)

ModelYahoosportsMoreNewsPageInfo = TypedDict('ModelYahoosportsMoreNewsPageInfo', {
    'end_cursor': NotRequired[str],
    'has_next_page': NotRequired[bool],
}, total=False)

ModelYahoosportsMmaScheduleResponseDoc = TypedDict('ModelYahoosportsMmaScheduleResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsMmascheduleResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsMmascheduleResponse = TypedDict('ModelYahoosportsMmascheduleResponse', {
    'count': NotRequired[int],
    'events': NotRequired[list[ModelYahoosportsMmaevent]],
    'fetched_at': NotRequired[str],
    'promotion': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelYahoosportsMmaevent = TypedDict('ModelYahoosportsMmaevent', {
    'id': NotRequired[str],
    'name': NotRequired[str],
    'start_time': NotRequired[str],
    'status': NotRequired[str],
}, total=False)

ModelYahoosportsMmaFightCardResponseDoc = TypedDict('ModelYahoosportsMmaFightCardResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsMmafightCardResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsMmafightCardResponse = TypedDict('ModelYahoosportsMmafightCardResponse', {
    'count': NotRequired[int],
    'event': NotRequired[ModelYahoosportsMmaevent],
    'fetched_at': NotRequired[str],
    'fights': NotRequired[list[ModelYahoosportsMmafight]],
    'promotion': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelYahoosportsMmafight = TypedDict('ModelYahoosportsMmafight', {
    'card_position': NotRequired[str],
    'current_round': NotRequired[int],
    'fighter_one': NotRequired[ModelYahoosportsMmafighterRef],
    'fighter_two': NotRequired[ModelYahoosportsMmafighterRef],
    'id': NotRequired[str],
    'start_time': NotRequired[str],
    'status': NotRequired[str],
    'weight_class': NotRequired[str],
    'winner_id': NotRequired[str],
}, total=False)

ModelYahoosportsMmafighterRef = TypedDict('ModelYahoosportsMmafighterRef', {
    'country': NotRequired[str],
    'fighting_out_of': NotRequired[str],
    'headshot_url': NotRequired[str],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'rank': NotRequired[int],
    'record': NotRequired[str],
}, total=False)

ModelYahoosportsLeagueCatalogResponseDoc = TypedDict('ModelYahoosportsLeagueCatalogResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsLeagueCatalogResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsLeagueCatalogResponse = TypedDict('ModelYahoosportsLeagueCatalogResponse', {
    'count': NotRequired[int],
    'golf_tours': NotRequired[list[str]],
    'injury_report_leagues': NotRequired[list[str]],
    'leagues': NotRequired[list[ModelYahoosportsYahooSportsLeague]],
    'motorsports_series': NotRequired[list[str]],
    'observed_at': NotRequired[str],
    'player_search_leagues': NotRequired[list[str]],
    'tennis_ranking_types': NotRequired[list[str]],
}, total=False)

ModelYahoosportsYahooSportsLeague = TypedDict('ModelYahoosportsYahooSportsLeague', {
    'draft': NotRequired[bool],
    'game_path': NotRequired[str],
    'game_url_from_scoreboard': NotRequired[bool],
    'injury_report': NotRequired[bool],
    'key': NotRequired[str],
    'league_schedule': NotRequired[bool],
    'news_path': NotRequired[str],
    'player_path': NotRequired[str],
    'player_search': NotRequired[bool],
    'playoff_bracket': NotRequired[bool],
    'rankings': NotRequired[bool],
    'roster_path': NotRequired[str],
    'schedule_path': NotRequired[str],
    'scoreboard_competition_filter': NotRequired[bool],
    'scoreboard_mode': NotRequired[str],
    'scoreboard_path': NotRequired[str],
    'standings': NotRequired[bool],
    'standings_path': NotRequired[str],
    'stats_page_types': NotRequired[list[str]],
    'team_path': NotRequired[str],
}, total=False)

ModelYahoosportsLeagueScheduleResponseDoc = TypedDict('ModelYahoosportsLeagueScheduleResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsLeagueScheduleResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsLeagueScheduleResponse = TypedDict('ModelYahoosportsLeagueScheduleResponse', {
    'count': NotRequired[int],
    'date': NotRequired[str],
    'fetched_at': NotRequired[str],
    'games': NotRequired[list[ModelYahoosportsGame]],
    'league': NotRequired[str],
    'league_filter': NotRequired[str],
    'season': NotRequired[int],
    'season_phase': NotRequired[str],
    'source_url': NotRequired[str],
    'week': NotRequired[int],
}, total=False)

ModelYahoosportsInjuryReportResponseDoc = TypedDict('ModelYahoosportsInjuryReportResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsInjuryReportResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsInjuryReportResponse = TypedDict('ModelYahoosportsInjuryReportResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'league': NotRequired[str],
    'source_url': NotRequired[str],
    'team_id': NotRequired[str],
    'teams': NotRequired[list[ModelYahoosportsInjuryReportTeam]],
}, total=False)

ModelYahoosportsInjuryReportTeam = TypedDict('ModelYahoosportsInjuryReportTeam', {
    'count': NotRequired[int],
    'id': NotRequired[str],
    'logo_url': NotRequired[str],
    'name': NotRequired[str],
    'players': NotRequired[list[ModelYahoosportsInjuryReportPlayer]],
}, total=False)

ModelYahoosportsInjuryReportPlayer = TypedDict('ModelYahoosportsInjuryReportPlayer', {
    'description': NotRequired[str],
    'headshot_url': NotRequired[str],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'positions': NotRequired[list[str]],
    'start_date': NotRequired[str],
    'status': NotRequired[str],
    'type_abbr': NotRequired[str],
    'type_id': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelYahoosportsHomeResponseDoc = TypedDict('ModelYahoosportsHomeResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsHomeResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsHomeResponse = TypedDict('ModelYahoosportsHomeResponse', {
    'articles': NotRequired[list[ModelYahoosportsNewsArticle]],
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'navigation': NotRequired[list[ModelYahoosportsYahooSportsNavigationItem]],
    'navigation_count': NotRequired[int],
    'source_url': NotRequired[str],
}, total=False)

ModelYahoosportsGolfScheduleResponseDoc = TypedDict('ModelYahoosportsGolfScheduleResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsGolfScheduleResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsGolfScheduleResponse = TypedDict('ModelYahoosportsGolfScheduleResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'season': NotRequired[int],
    'source_url': NotRequired[str],
    'tour': NotRequired[str],
    'tournaments': NotRequired[list[ModelYahoosportsGolfTournament]],
}, total=False)

ModelYahoosportsGolfTournament = TypedDict('ModelYahoosportsGolfTournament', {
    'champion': NotRequired[str],
    'display_name': NotRequired[str],
    'end_date': NotRequired[str],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'par': NotRequired[int],
    'purse': NotRequired[str],
    'season': NotRequired[int],
    'start_date': NotRequired[str],
    'start_time': NotRequired[str],
    'status': NotRequired[str],
    'status_display': NotRequired[str],
    'url': NotRequired[str],
    'venue': NotRequired[ModelYahoosportsVenue],
    'yardage': NotRequired[int],
}, total=False)

ModelYahoosportsGolfPlayersResponseDoc = TypedDict('ModelYahoosportsGolfPlayersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsGolfPlayersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsGolfPlayersResponse = TypedDict('ModelYahoosportsGolfPlayersResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'groups': NotRequired[list[ModelYahoosportsGolfPlayerGroup]],
    'source_url': NotRequired[str],
}, total=False)

ModelYahoosportsGolfPlayerGroup = TypedDict('ModelYahoosportsGolfPlayerGroup', {
    'count': NotRequired[int],
    'initial': NotRequired[str],
    'players': NotRequired[list[ModelYahoosportsGolfDirectoryPlayer]],
}, total=False)

ModelYahoosportsGolfDirectoryPlayer = TypedDict('ModelYahoosportsGolfDirectoryPlayer', {
    'active': NotRequired[bool],
    'first_name': NotRequired[str],
    'headshot_url': NotRequired[str],
    'id': NotRequired[str],
    'last_name': NotRequired[str],
    'name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelYahoosportsPlayerNewsResponseDoc = TypedDict('ModelYahoosportsPlayerNewsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsPlayerNewsResponseDataDoc],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsPlayerNewsResponseDataDoc = TypedDict('ModelYahoosportsPlayerNewsResponseDataDoc', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'has_next_page': NotRequired[bool],
    'items': NotRequired[list[dict[str, Any]]],
    'mode': NotRequired[str],
    'next_cursor': NotRequired[str],
    'player_url': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelYahoosportsGolfPlayerResponseDoc = TypedDict('ModelYahoosportsGolfPlayerResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsGolfPlayerResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsGolfPlayerResponse = TypedDict('ModelYahoosportsGolfPlayerResponse', {
    'fetched_at': NotRequired[str],
    'player': NotRequired[ModelYahoosportsGolfPlayerProfile],
    'source_url': NotRequired[str],
}, total=False)

ModelYahoosportsGolfPlayerProfile = TypedDict('ModelYahoosportsGolfPlayerProfile', {
    'active': NotRequired[bool],
    'awards': NotRequired[list[dict[str, Any]]],
    'birth_city': NotRequired[str],
    'birth_country': NotRequired[dict[str, Any]],
    'birth_date': NotRequired[str],
    'birth_state': NotRequired[str],
    'college': NotRequired[str],
    'display_height': NotRequired[str],
    'earnings': NotRequired[str],
    'first_name': NotRequired[str],
    'first_year': NotRequired[int],
    'game_log_preview': NotRequired[list[dict[str, Any]]],
    'headshot_url': NotRequired[str],
    'height': NotRequired[int],
    'id': NotRequired[str],
    'injury': NotRequired[dict[str, Any]],
    'last_name': NotRequired[str],
    'last_year': NotRequired[int],
    'name': NotRequired[str],
    'season_stats': NotRequired[list[dict[str, Any]]],
    'sport': NotRequired[str],
    'subpages': NotRequired[list[ModelYahoosportsGolfPlayerSubpage]],
    'tournament_stats': NotRequired[list[dict[str, Any]]],
    'url': NotRequired[str],
    'weight': NotRequired[int],
}, total=False)

ModelYahoosportsGolfPlayerSubpage = TypedDict('ModelYahoosportsGolfPlayerSubpage', {
    'type': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelYahoosportsGolfLeaderboardResponseDoc = TypedDict('ModelYahoosportsGolfLeaderboardResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsGolfLeaderboardResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsGolfLeaderboardResponse = TypedDict('ModelYahoosportsGolfLeaderboardResponse', {
    'count': NotRequired[int],
    'entries': NotRequired[list[ModelYahoosportsGolfLeaderboardEntry]],
    'fetched_at': NotRequired[str],
    'season': NotRequired[int],
    'source_url': NotRequired[str],
    'tour': NotRequired[str],
    'tournament': NotRequired[ModelYahoosportsGolfTournamentRef],
}, total=False)

ModelYahoosportsGolfTournamentRef = TypedDict('ModelYahoosportsGolfTournamentRef', {
    'current_round': NotRequired[int],
    'end_date': NotRequired[str],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'purse': NotRequired[str],
    'rounds': NotRequired[int],
    'start_date': NotRequired[str],
    'status': NotRequired[str],
    'url': NotRequired[str],
    'venue': NotRequired[ModelYahoosportsVenue],
}, total=False)

ModelYahoosportsGolfLeaderboardEntry = TypedDict('ModelYahoosportsGolfLeaderboardEntry', {
    'player': NotRequired[ModelYahoosportsGolfPlayerRef],
    'rank': NotRequired[str],
    'rounds': NotRequired[list[ModelYahoosportsGolfRoundResult]],
    'score': NotRequired[int],
    'score_display': NotRequired[str],
    'stats': NotRequired[ModelYahoosportsGolfPlayerStats],
    'status': NotRequired[str],
    'thru': NotRequired[int],
}, total=False)

ModelYahoosportsGolfPlayerStats = TypedDict('ModelYahoosportsGolfPlayerStats', {
    'birdies': NotRequired[int],
    'bogeys': NotRequired[int],
    'double_bogeys': NotRequired[int],
    'eagles': NotRequired[int],
    'earnings': NotRequired[str],
    'pars': NotRequired[int],
}, total=False)

ModelYahoosportsGolfRoundResult = TypedDict('ModelYahoosportsGolfRoundResult', {
    'round': NotRequired[int],
    'score': NotRequired[int],
    'score_display': NotRequired[str],
    'strokes': NotRequired[int],
}, total=False)

ModelYahoosportsGolfPlayerRef = TypedDict('ModelYahoosportsGolfPlayerRef', {
    'country': NotRequired[str],
    'id': NotRequired[str],
    'name': NotRequired[str],
    'short_name': NotRequired[str],
    'url': NotRequired[str],
}, total=False)

ModelYahoosportsGameResponseDoc = TypedDict('ModelYahoosportsGameResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsGameResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsGameResponse = TypedDict('ModelYahoosportsGameResponse', {
    'away_score': NotRequired[int],
    'away_team': NotRequired[ModelYahoosportsTeamRef],
    'broadcasts': NotRequired[list[ModelYahoosportsBroadcast]],
    'competition': NotRequired[ModelYahoosportsSoccerCompetitionRef],
    'display_name': NotRequired[str],
    'fetched_at': NotRequired[str],
    'game': NotRequired[str],
    'home_score': NotRequired[int],
    'home_team': NotRequired[ModelYahoosportsTeamRef],
    'id': NotRequired[str],
    'league': NotRequired[str],
    'line_score': NotRequired[list[ModelYahoosportsLinePeriod]],
    'play_by_play': NotRequired[list[dict[str, Any]]],
    'source_url': NotRequired[str],
    'start_time': NotRequired[str],
    'status': NotRequired[str],
    'status_display': NotRequired[str],
    'team_stats': NotRequired[list[ModelYahoosportsTeamStatLine]],
    'venue': NotRequired[ModelYahoosportsVenue],
    'week': NotRequired[int],
    'win_probability_timeline': NotRequired[list[dict[str, Any]]],
    'winning_team_id': NotRequired[str],
}, total=False)

ModelYahoosportsTeamStatLine = TypedDict('ModelYahoosportsTeamStatLine', {
    'stats': NotRequired[list[ModelYahoosportsStat]],
    'team': NotRequired[ModelYahoosportsTeamRef],
}, total=False)

ModelYahoosportsStat = TypedDict('ModelYahoosportsStat', {
    'id': NotRequired[str],
    'label': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelYahoosportsLinePeriod = TypedDict('ModelYahoosportsLinePeriod', {
    'away': NotRequired[int],
    'home': NotRequired[int],
    'label': NotRequired[str],
}, total=False)

ModelYahoosportsDropdownCatalogResponseDoc = TypedDict('ModelYahoosportsDropdownCatalogResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsDropdownCatalogResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsDropdownCatalogResponse = TypedDict('ModelYahoosportsDropdownCatalogResponse', {
    'data': NotRequired[dict[str, Any]],
    'entry_count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'source_url': NotRequired[str],
}, total=False)

ModelYahoosportsNflDraftResponseDoc = TypedDict('ModelYahoosportsNflDraftResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsNfldraftResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsNfldraftResponse = TypedDict('ModelYahoosportsNfldraftResponse', {
    'articles': NotRequired[list[ModelYahoosportsNewsArticle]],
    'boards': NotRequired[list[dict[str, Any]]],
    'count': NotRequired[int],
    'current_season': NotRequired[int],
    'draft': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'filters': NotRequired[list[ModelYahoosportsNfldraftFilter]],
    'league': NotRequired[str],
    'prospects': NotRequired[list[dict[str, Any]]],
    'source_url': NotRequired[str],
    'tabs': NotRequired[list[ModelYahoosportsNfldraftTab]],
    'view': NotRequired[str],
}, total=False)

ModelYahoosportsNfldraftTab = TypedDict('ModelYahoosportsNfldraftTab', {
    'display_id': NotRequired[str],
    'id': NotRequired[str],
    'label': NotRequired[str],
    'show_live_indicator': NotRequired[bool],
    'status_label': NotRequired[dict[str, str]],
    'url': NotRequired[str],
    'view': NotRequired[str],
}, total=False)

ModelYahoosportsNfldraftFilter = TypedDict('ModelYahoosportsNfldraftFilter', {
    'name': NotRequired[str],
    'options': NotRequired[list[ModelYahoosportsNfldraftFilterOption]],
}, total=False)

ModelYahoosportsNfldraftFilterOption = TypedDict('ModelYahoosportsNfldraftFilterOption', {
    'label': NotRequired[str],
    'selected': NotRequired[bool],
    'value': NotRequired[str],
}, total=False)

ModelYahoosportsCollegeRankingsResponseDoc = TypedDict('ModelYahoosportsCollegeRankingsResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelYahoosportsCollegeRankingsResponse],
    'msg': NotRequired[str],
}, total=False)

ModelYahoosportsCollegeRankingsResponse = TypedDict('ModelYahoosportsCollegeRankingsResponse', {
    'count': NotRequired[int],
    'current_season': NotRequired[int],
    'data': NotRequired[dict[str, Any]],
    'date': NotRequired[str],
    'fetched_at': NotRequired[str],
    'filters': NotRequired[list[ModelYahoosportsCollegeRankingsFilter]],
    'graphite_league': NotRequired[str],
    'league': NotRequired[str],
    'page_url': NotRequired[str],
    'poll_type': NotRequired[str],
    'rankings': NotRequired[list[dict[str, Any]]],
    'source_url': NotRequired[str],
    'tz': NotRequired[str],
}, total=False)

ModelYahoosportsCollegeRankingsFilter = TypedDict('ModelYahoosportsCollegeRankingsFilter', {
    'name': NotRequired[str],
    'options': NotRequired[list[ModelYahoosportsCollegeRankingsFilterOption]],
}, total=False)

ModelYahoosportsCollegeRankingsFilterOption = TypedDict('ModelYahoosportsCollegeRankingsFilterOption', {
    'label': NotRequired[str],
    'selected': NotRequired[bool],
    'value': NotRequired[str],
}, total=False)

YahooSportsCollegeRankingsResponse = ModelYahoosportsCollegeRankingsResponseDoc
YahooSportsCollegeRankingsParams = TypedDict('YahooSportsCollegeRankingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'league': Required[Literal['college-football', 'college-basketball', 'college-womens-basketball']],
    'poll_type': NotRequired[str],
    'date': NotRequired[str],
    'tz': NotRequired[str],
}, total=False)

YahooSportsDraftResponse = ModelYahoosportsNflDraftResponseDoc
YahooSportsDraftParams = TypedDict('YahooSportsDraftParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'league': Required[Literal['nfl', 'nba']],
    'view': NotRequired[Literal['results', 'mock', 'big-board', 'news']],
}, total=False)

YahooSportsDropdownCatalogResponse = ModelYahoosportsDropdownCatalogResponseDoc
YahooSportsDropdownCatalogParams = TypedDict('YahooSportsDropdownCatalogParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

YahooSportsGameResponse = ModelYahoosportsGameResponseDoc
YahooSportsGameParams = TypedDict('YahooSportsGameParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'league': Required[Literal['nfl', 'nba', 'wnba', 'mlb', 'nhl', 'college-football', 'college-basketball', 'college-womens-basketball', 'soccer', 'mls', 'premier-league', 'la-liga', 'serie-a', 'bundesliga', 'ligue-1', 'champions-league', 'nwsl', 'ligamx-apertura', 'ligamx-clausura', 'copa-america', 'club-world-cup', 'world-cup', 'concacaf-champions-cup', 'concacaf-gold-cup', 'concacaf-league', 'womens-world-cup', 'europa-league', 'euro-championship']],
    'game': NotRequired[str],
    'game_url': NotRequired[str],
}, total=False)

YahooSportsGolfLeaderboardResponse = ModelYahoosportsGolfLeaderboardResponseDoc
YahooSportsGolfLeaderboardParams = TypedDict('YahooSportsGolfLeaderboardParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'tournament': Required[str],
    'season': NotRequired[int],
}, total=False)

YahooSportsGolfPlayerResponse = ModelYahoosportsGolfPlayerResponseDoc
YahooSportsGolfPlayerParams = TypedDict('YahooSportsGolfPlayerParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'player_url': Required[str],
}, total=False)

YahooSportsGolfPlayerNewsResponse = ModelYahoosportsPlayerNewsResponseDoc
YahooSportsGolfPlayerNewsParams = TypedDict('YahooSportsGolfPlayerNewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'player_url': Required[str],
    'mode': NotRequired[Literal['top', 'latest']],
    'cursor': NotRequired[str],
}, total=False)

YahooSportsGolfPlayersResponse = ModelYahoosportsGolfPlayersResponseDoc
YahooSportsGolfPlayersParams = TypedDict('YahooSportsGolfPlayersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

YahooSportsGolfScheduleResponse = ModelYahoosportsGolfScheduleResponseDoc
YahooSportsGolfScheduleParams = TypedDict('YahooSportsGolfScheduleParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'tour': Required[Literal['pga-tour', 'pga-european-tours', 'lpga-tour', 'champions-tour', 'european-tour', 'korn-ferry-tour']],
    'season': NotRequired[int],
}, total=False)

YahooSportsHomeResponse = ModelYahoosportsHomeResponseDoc
YahooSportsHomeParams = TypedDict('YahooSportsHomeParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

YahooSportsInjuryReportResponse = ModelYahoosportsInjuryReportResponseDoc
YahooSportsInjuryReportParams = TypedDict('YahooSportsInjuryReportParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'league': Required[Literal['nfl', 'nba', 'mlb', 'nhl']],
    'team_id': NotRequired[str],
}, total=False)

YahooSportsLeagueScheduleResponse = ModelYahoosportsLeagueScheduleResponseDoc
YahooSportsLeagueScheduleParams = TypedDict('YahooSportsLeagueScheduleParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'league': Required[Literal['nfl', 'nba', 'mlb', 'nhl', 'wnba', 'college-football', 'college-basketball', 'college-womens-basketball']],
    'season': NotRequired[int],
    'date': NotRequired[str],
    'week': NotRequired[int],
    'seasonPhase': NotRequired[Literal['PRESEASON', 'REGULAR_SEASON', 'POSTSEASON']],
    'leagueFilter': NotRequired[str],
}, total=False)

YahooSportsLeaguesResponse = ModelYahoosportsLeagueCatalogResponseDoc
YahooSportsLeaguesParams = TypedDict('YahooSportsLeaguesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

YahooSportsMmaFightCardResponse = ModelYahoosportsMmaFightCardResponseDoc
YahooSportsMmaFightCardParams = TypedDict('YahooSportsMmaFightCardParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

YahooSportsMmaScheduleResponse = ModelYahoosportsMmaScheduleResponseDoc
YahooSportsMmaScheduleParams = TypedDict('YahooSportsMmaScheduleParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

YahooSportsMoreNewsResponse = ModelYahoosportsMoreNewsResponseDoc
YahooSportsMoreNewsParams = TypedDict('YahooSportsMoreNewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'page': NotRequired[int],
}, total=False)

YahooSportsMotorsportsRaceResponse = ModelYahoosportsMotorsportsRaceResponseDoc
YahooSportsMotorsportsRaceParams = TypedDict('YahooSportsMotorsportsRaceParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'series': Required[Literal['f1', 'nascar']],
    'race': Required[str],
}, total=False)

YahooSportsMotorsportsScheduleResponse = ModelYahoosportsMotorsportsScheduleResponseDoc
YahooSportsMotorsportsScheduleParams = TypedDict('YahooSportsMotorsportsScheduleParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'series': Required[Literal['f1', 'nascar']],
    'season': NotRequired[int],
}, total=False)

YahooSportsNavigationResponse = ModelYahoosportsNavigationResponseDoc
YahooSportsNavigationParams = TypedDict('YahooSportsNavigationParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'section_url': NotRequired[str],
}, total=False)

YahooSportsNetworkCatalogResponse = ModelYahoosportsNetworkCatalogResponseDoc
YahooSportsNetworkCatalogParams = TypedDict('YahooSportsNetworkCatalogParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

YahooSportsNewsResponse = ModelYahoosportsNewsResponseDoc
YahooSportsNewsParams = TypedDict('YahooSportsNewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'league': Required[Literal['nfl', 'nba', 'wnba', 'mlb', 'nhl', 'college-football', 'college-basketball', 'college-womens-basketball', 'soccer', 'mls', 'premier-league', 'la-liga', 'serie-a', 'bundesliga', 'ligue-1', 'champions-league', 'nwsl', 'ligamx-apertura', 'ligamx-clausura', 'copa-america', 'club-world-cup', 'world-cup', 'concacaf-champions-cup', 'concacaf-gold-cup', 'concacaf-league', 'womens-world-cup', 'europa-league', 'euro-championship']],
}, total=False)

YahooSportsNewsletterArchiveResponse = ModelYahoosportsNewsletterArchiveResponseDoc
YahooSportsNewsletterArchiveParams = TypedDict('YahooSportsNewsletterArchiveParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'newsletter': Required[str],
    'page': NotRequired[int],
}, total=False)

YahooSportsNewslettersResponse = ModelYahoosportsNewsletterCatalogResponseDoc
YahooSportsNewslettersParams = TypedDict('YahooSportsNewslettersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

YahooSportsOddsFeaturedResponse = ModelYahoosportsSportsbookOddsResponseDoc
YahooSportsOddsFeaturedParams = TypedDict('YahooSportsOddsFeaturedParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

YahooSportsOddsGameResponse = ModelYahoosportsSportsbookOddsResponseDoc
YahooSportsOddsGameParams = TypedDict('YahooSportsOddsGameParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'game_id': Required[str],
    'tz': NotRequired[str],
}, total=False)

YahooSportsOddsGamesResponse = ModelYahoosportsSportsbookOddsResponseDoc
YahooSportsOddsGamesParams = TypedDict('YahooSportsOddsGamesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'league': Required[Literal['nfl', 'ncaaf', 'nba', 'mlb', 'nhl', 'ncaab', 'ncaaw', 'wnba', 'soccer.l.fbgb', 'soccer.l.fbchampions', 'soccer.l.mls', 'soccer.l.fbes', 'soccer.l.fbwcup', 'golf', 'ten']],
}, total=False)

YahooSportsOddsTrendingResponse = ModelYahoosportsSportsbookOddsResponseDoc
YahooSportsOddsTrendingParams = TypedDict('YahooSportsOddsTrendingParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

YahooSportsOlympicsMedalsResponse = ModelYahoosportsOlympicsMedalsResponseDoc
YahooSportsOlympicsMedalsParams = TypedDict('YahooSportsOlympicsMedalsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

YahooSportsPlayerResponse = ModelYahoosportsPlayerResponseDoc
YahooSportsPlayerParams = TypedDict('YahooSportsPlayerParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'league': Required[Literal['nfl', 'nba', 'wnba', 'mlb', 'nhl', 'college-football', 'college-basketball', 'college-womens-basketball', 'soccer', 'mls', 'premier-league', 'la-liga', 'serie-a', 'bundesliga', 'ligue-1', 'champions-league', 'nwsl', 'ligamx-apertura', 'ligamx-clausura', 'copa-america', 'club-world-cup', 'world-cup', 'concacaf-champions-cup', 'concacaf-gold-cup', 'concacaf-league', 'womens-world-cup', 'europa-league', 'euro-championship']],
    'player': Required[str],
}, total=False)

YahooSportsPlayerSearchResponse = ModelYahoosportsPlayerSearchResponseDoc
YahooSportsPlayerSearchParams = TypedDict('YahooSportsPlayerSearchParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'league': Required[Literal['nfl', 'nba', 'mlb', 'golf']],
    'name': Required[str],
}, total=False)

YahooSportsPlayoffBracketResponse = ModelYahoosportsPlayoffBracketResponseDoc
YahooSportsPlayoffBracketParams = TypedDict('YahooSportsPlayoffBracketParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'league': Required[Literal['nfl', 'nba', 'mlb', 'wnba', 'college-football', 'college-basketball', 'college-womens-basketball']],
    'season': NotRequired[int],
}, total=False)

YahooSportsPlayoffBracketCatalogResponse = ModelYahoosportsPlayoffBracketCatalogResponseDoc
YahooSportsPlayoffBracketCatalogParams = TypedDict('YahooSportsPlayoffBracketCatalogParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'league': Required[Literal['nfl', 'nba', 'mlb', 'wnba', 'college-football', 'college-basketball', 'college-womens-basketball']],
}, total=False)

YahooSportsRssCatalogResponse = ModelYahoosportsRssCatalogResponseDoc
YahooSportsRssCatalogParams = TypedDict('YahooSportsRssCatalogParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

YahooSportsRssFeedResponse = ModelYahoosportsRssFeedResponseDoc
YahooSportsRssFeedParams = TypedDict('YahooSportsRssFeedParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'feed': Required[str],
}, total=False)

YahooSportsScheduleCatalogResponse = ModelYahoosportsLeagueScheduleCatalogResponseDoc
YahooSportsScheduleCatalogParams = TypedDict('YahooSportsScheduleCatalogParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'league': Required[Literal['nfl', 'nba', 'mlb', 'nhl', 'wnba', 'college-football', 'college-basketball', 'college-womens-basketball']],
}, total=False)

YahooSportsScoreboardResponse = ModelYahoosportsScoreboardResponseDoc
YahooSportsScoreboardParams = TypedDict('YahooSportsScoreboardParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'league': Required[Literal['nfl', 'nba', 'wnba', 'mlb', 'nhl', 'college-football', 'college-basketball', 'college-womens-basketball', 'soccer', 'mls', 'premier-league', 'la-liga', 'serie-a', 'bundesliga', 'ligue-1', 'champions-league', 'nwsl', 'ligamx-apertura', 'ligamx-clausura', 'copa-america', 'club-world-cup', 'world-cup', 'concacaf-champions-cup', 'concacaf-gold-cup', 'concacaf-league', 'womens-world-cup', 'europa-league', 'euro-championship']],
    'date': NotRequired[str],
    'month': NotRequired[int],
    'competition_id': NotRequired[str],
    'season': NotRequired[int],
}, total=False)

YahooSportsSectionStreamResponse = ModelYahoosportsSectionStreamResponseDoc
YahooSportsSectionStreamParams = TypedDict('YahooSportsSectionStreamParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'section_url': Required[str],
    'page_offset': NotRequired[int],
}, total=False)

YahooSportsSoccerScoreboardResponse = ModelYahoosportsSoccerScoreboardResponseDoc
YahooSportsSoccerScoreboardParams = TypedDict('YahooSportsSoccerScoreboardParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'date': NotRequired[str],
    'month': NotRequired[int],
    'competition_id': NotRequired[str],
}, total=False)

YahooSportsSportsbookCatalogResponse = ModelYahoosportsSportsbookCatalogResponseDoc
YahooSportsSportsbookCatalogParams = TypedDict('YahooSportsSportsbookCatalogParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

YahooSportsStandingsResponse = ModelYahoosportsStandingsResponseDoc
YahooSportsStandingsParams = TypedDict('YahooSportsStandingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'league': Required[Literal['nfl', 'nba', 'wnba', 'mlb', 'nhl', 'college-football', 'college-basketball', 'mls', 'premier-league', 'la-liga', 'serie-a', 'bundesliga', 'ligue-1', 'champions-league', 'nwsl', 'ligamx-apertura', 'ligamx-clausura', 'world-cup', 'europa-league']],
    'season': NotRequired[int],
}, total=False)

YahooSportsStatsResponse = ModelYahoosportsStatsResponseDoc
YahooSportsStatsParams = TypedDict('YahooSportsStatsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'league': Required[Literal['nfl', 'nba', 'mlb', 'nhl', 'wnba', 'college-football', 'college-basketball', 'mls', 'premier-league', 'la-liga', 'serie-a', 'bundesliga', 'ligue-1', 'ligamx-clausura', 'world-cup', 'concacaf-gold-cup', 'golf']],
    'pageType': NotRequired[Literal['individual', 'weekly', 'team']],
    'selectedTable': NotRequired[int],
    'qualified': NotRequired[bool],
    'leagueStructure': NotRequired[str],
    'positionIds': NotRequired[str],
    'cutTypeIds': NotRequired[str],
    'sortStatId': NotRequired[str],
    'week': NotRequired[int],
    'weekSeasonPhase': NotRequired[str],
}, total=False)

YahooSportsStatsCatalogResponse = ModelYahoosportsStatsCatalogResponseDoc
YahooSportsStatsCatalogParams = TypedDict('YahooSportsStatsCatalogParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

YahooSportsStatsDiscoveryResponse = ModelYahoosportsStatsDiscoveryResponseDoc
YahooSportsStatsDiscoveryParams = TypedDict('YahooSportsStatsDiscoveryParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'league': Required[Literal['nfl', 'nba', 'mlb', 'nhl', 'wnba', 'college-football', 'college-basketball', 'mls', 'premier-league', 'la-liga', 'serie-a', 'bundesliga', 'ligue-1', 'ligamx-clausura', 'world-cup', 'concacaf-gold-cup', 'golf']],
    'pageType': NotRequired[Literal['individual', 'weekly', 'team']],
}, total=False)

YahooSportsTeamResponse = ModelYahoosportsTeamResponseDoc
YahooSportsTeamParams = TypedDict('YahooSportsTeamParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'league': Required[Literal['nfl', 'nba', 'wnba', 'mlb', 'nhl', 'college-football', 'college-basketball', 'college-womens-basketball', 'soccer', 'mls', 'premier-league', 'la-liga', 'serie-a', 'bundesliga', 'ligue-1', 'champions-league', 'nwsl', 'ligamx-apertura', 'ligamx-clausura', 'copa-america', 'club-world-cup', 'world-cup', 'concacaf-champions-cup', 'concacaf-gold-cup', 'concacaf-league', 'womens-world-cup', 'europa-league', 'euro-championship']],
    'team': Required[str],
}, total=False)

YahooSportsTeamRosterResponse = ModelYahoosportsRosterResponseDoc
YahooSportsTeamRosterParams = TypedDict('YahooSportsTeamRosterParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'league': Required[Literal['nfl', 'nba', 'wnba', 'mlb', 'nhl', 'college-football', 'college-basketball', 'college-womens-basketball', 'soccer', 'mls', 'premier-league', 'la-liga', 'serie-a', 'bundesliga', 'ligue-1', 'champions-league', 'nwsl', 'ligamx-apertura', 'ligamx-clausura', 'copa-america', 'club-world-cup', 'world-cup', 'concacaf-champions-cup', 'concacaf-gold-cup', 'concacaf-league', 'womens-world-cup', 'europa-league', 'euro-championship']],
    'team': Required[str],
}, total=False)

YahooSportsTeamScheduleResponse = ModelYahoosportsTeamScheduleResponseDoc
YahooSportsTeamScheduleParams = TypedDict('YahooSportsTeamScheduleParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'league': Required[Literal['nfl', 'nba', 'wnba', 'mlb', 'nhl', 'college-football', 'college-basketball', 'college-womens-basketball', 'soccer', 'mls', 'premier-league', 'la-liga', 'serie-a', 'bundesliga', 'ligue-1', 'champions-league', 'nwsl', 'ligamx-apertura', 'ligamx-clausura', 'copa-america', 'club-world-cup', 'world-cup', 'concacaf-champions-cup', 'concacaf-gold-cup', 'concacaf-league', 'womens-world-cup', 'europa-league', 'euro-championship']],
    'team': Required[str],
}, total=False)

YahooSportsTennisRankingsResponse = ModelYahoosportsTennisRankingsResponseDoc
YahooSportsTennisRankingsParams = TypedDict('YahooSportsTennisRankingsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'type': Required[Literal['mens-singles', 'womens-singles', 'mens-doubles', 'womens-doubles']],
}, total=False)

YahooSportsTennisScheduleResponse = ModelYahoosportsTennisScheduleResponseDoc
YahooSportsTennisScheduleParams = TypedDict('YahooSportsTennisScheduleParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

YahooSportsTennisScoreboardResponse = ModelYahoosportsTennisScoreboardResponseDoc
YahooSportsTennisScoreboardParams = TypedDict('YahooSportsTennisScoreboardParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

YahooSportsTopicNewsResponse = ModelYahoosportsTopicNewsResponseDoc
YahooSportsTopicNewsParams = TypedDict('YahooSportsTopicNewsParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'topic': NotRequired[str],
    'topic_url': NotRequired[str],
}, total=False)

YahooSportsVideoHeadlinesResponse = ModelYahoosportsVideoHeadlinesResponseDoc
YahooSportsVideoHeadlinesParams = TypedDict('YahooSportsVideoHeadlinesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'list_id': Required[str],
    'count': NotRequired[Literal['1', '6']],
}, total=False)

YahooSportsVideoListCatalogResponse = ModelYahoosportsVideoListCatalogResponseDoc
YahooSportsVideoListCatalogParams = TypedDict('YahooSportsVideoListCatalogParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

YahooSportsWatchScheduleResponse = ModelYahoosportsWatchScheduleResponseDoc
YahooSportsWatchScheduleParams = TypedDict('YahooSportsWatchScheduleParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

class YahooSportsGroup:
    @overload
    def college_rankings(self, **params: Unpack[YahooSportsCollegeRankingsStreamParams]) -> BinaryIO: ...
    @overload
    def college_rankings(self, **params: Unpack[YahooSportsCollegeRankingsTextResponseParams]) -> str: ...
    @overload
    def college_rankings(self, **params: Unpack[YahooSportsCollegeRankingsDefaultParams]) -> YahooSportsCollegeRankingsResponse: ...
    @overload
    def draft(self, **params: Unpack[YahooSportsDraftStreamParams]) -> BinaryIO: ...
    @overload
    def draft(self, **params: Unpack[YahooSportsDraftTextResponseParams]) -> str: ...
    @overload
    def draft(self, **params: Unpack[YahooSportsDraftDefaultParams]) -> YahooSportsDraftResponse: ...
    @overload
    def dropdown_catalog(self, **params: Unpack[YahooSportsDropdownCatalogStreamParams]) -> BinaryIO: ...
    @overload
    def dropdown_catalog(self, **params: Unpack[YahooSportsDropdownCatalogTextResponseParams]) -> str: ...
    @overload
    def dropdown_catalog(self, **params: Unpack[YahooSportsDropdownCatalogDefaultParams]) -> YahooSportsDropdownCatalogResponse: ...
    @overload
    def game(self, **params: Unpack[YahooSportsGameStreamParams]) -> BinaryIO: ...
    @overload
    def game(self, **params: Unpack[YahooSportsGameTextResponseParams]) -> str: ...
    @overload
    def game(self, **params: Unpack[YahooSportsGameDefaultParams]) -> YahooSportsGameResponse: ...
    @overload
    def golf_leaderboard(self, **params: Unpack[YahooSportsGolfLeaderboardStreamParams]) -> BinaryIO: ...
    @overload
    def golf_leaderboard(self, **params: Unpack[YahooSportsGolfLeaderboardTextResponseParams]) -> str: ...
    @overload
    def golf_leaderboard(self, **params: Unpack[YahooSportsGolfLeaderboardDefaultParams]) -> YahooSportsGolfLeaderboardResponse: ...
    @overload
    def golf_player(self, **params: Unpack[YahooSportsGolfPlayerStreamParams]) -> BinaryIO: ...
    @overload
    def golf_player(self, **params: Unpack[YahooSportsGolfPlayerTextResponseParams]) -> str: ...
    @overload
    def golf_player(self, **params: Unpack[YahooSportsGolfPlayerDefaultParams]) -> YahooSportsGolfPlayerResponse: ...
    @overload
    def golf_player_news(self, **params: Unpack[YahooSportsGolfPlayerNewsStreamParams]) -> BinaryIO: ...
    @overload
    def golf_player_news(self, **params: Unpack[YahooSportsGolfPlayerNewsTextResponseParams]) -> str: ...
    @overload
    def golf_player_news(self, **params: Unpack[YahooSportsGolfPlayerNewsDefaultParams]) -> YahooSportsGolfPlayerNewsResponse: ...
    @overload
    def golf_players(self, **params: Unpack[YahooSportsGolfPlayersStreamParams]) -> BinaryIO: ...
    @overload
    def golf_players(self, **params: Unpack[YahooSportsGolfPlayersTextResponseParams]) -> str: ...
    @overload
    def golf_players(self, **params: Unpack[YahooSportsGolfPlayersDefaultParams]) -> YahooSportsGolfPlayersResponse: ...
    @overload
    def golf_schedule(self, **params: Unpack[YahooSportsGolfScheduleStreamParams]) -> BinaryIO: ...
    @overload
    def golf_schedule(self, **params: Unpack[YahooSportsGolfScheduleTextResponseParams]) -> str: ...
    @overload
    def golf_schedule(self, **params: Unpack[YahooSportsGolfScheduleDefaultParams]) -> YahooSportsGolfScheduleResponse: ...
    @overload
    def home(self, **params: Unpack[YahooSportsHomeStreamParams]) -> BinaryIO: ...
    @overload
    def home(self, **params: Unpack[YahooSportsHomeTextResponseParams]) -> str: ...
    @overload
    def home(self, **params: Unpack[YahooSportsHomeDefaultParams]) -> YahooSportsHomeResponse: ...
    @overload
    def injury_report(self, **params: Unpack[YahooSportsInjuryReportStreamParams]) -> BinaryIO: ...
    @overload
    def injury_report(self, **params: Unpack[YahooSportsInjuryReportTextResponseParams]) -> str: ...
    @overload
    def injury_report(self, **params: Unpack[YahooSportsInjuryReportDefaultParams]) -> YahooSportsInjuryReportResponse: ...
    @overload
    def league_schedule(self, **params: Unpack[YahooSportsLeagueScheduleStreamParams]) -> BinaryIO: ...
    @overload
    def league_schedule(self, **params: Unpack[YahooSportsLeagueScheduleTextResponseParams]) -> str: ...
    @overload
    def league_schedule(self, **params: Unpack[YahooSportsLeagueScheduleDefaultParams]) -> YahooSportsLeagueScheduleResponse: ...
    @overload
    def leagues(self, **params: Unpack[YahooSportsLeaguesStreamParams]) -> BinaryIO: ...
    @overload
    def leagues(self, **params: Unpack[YahooSportsLeaguesTextResponseParams]) -> str: ...
    @overload
    def leagues(self, **params: Unpack[YahooSportsLeaguesDefaultParams]) -> YahooSportsLeaguesResponse: ...
    @overload
    def mma_fight_card(self, **params: Unpack[YahooSportsMmaFightCardStreamParams]) -> BinaryIO: ...
    @overload
    def mma_fight_card(self, **params: Unpack[YahooSportsMmaFightCardTextResponseParams]) -> str: ...
    @overload
    def mma_fight_card(self, **params: Unpack[YahooSportsMmaFightCardDefaultParams]) -> YahooSportsMmaFightCardResponse: ...
    @overload
    def mma_schedule(self, **params: Unpack[YahooSportsMmaScheduleStreamParams]) -> BinaryIO: ...
    @overload
    def mma_schedule(self, **params: Unpack[YahooSportsMmaScheduleTextResponseParams]) -> str: ...
    @overload
    def mma_schedule(self, **params: Unpack[YahooSportsMmaScheduleDefaultParams]) -> YahooSportsMmaScheduleResponse: ...
    @overload
    def more_news(self, **params: Unpack[YahooSportsMoreNewsStreamParams]) -> BinaryIO: ...
    @overload
    def more_news(self, **params: Unpack[YahooSportsMoreNewsTextResponseParams]) -> str: ...
    @overload
    def more_news(self, **params: Unpack[YahooSportsMoreNewsDefaultParams]) -> YahooSportsMoreNewsResponse: ...
    @overload
    def motorsports_race(self, **params: Unpack[YahooSportsMotorsportsRaceStreamParams]) -> BinaryIO: ...
    @overload
    def motorsports_race(self, **params: Unpack[YahooSportsMotorsportsRaceTextResponseParams]) -> str: ...
    @overload
    def motorsports_race(self, **params: Unpack[YahooSportsMotorsportsRaceDefaultParams]) -> YahooSportsMotorsportsRaceResponse: ...
    @overload
    def motorsports_schedule(self, **params: Unpack[YahooSportsMotorsportsScheduleStreamParams]) -> BinaryIO: ...
    @overload
    def motorsports_schedule(self, **params: Unpack[YahooSportsMotorsportsScheduleTextResponseParams]) -> str: ...
    @overload
    def motorsports_schedule(self, **params: Unpack[YahooSportsMotorsportsScheduleDefaultParams]) -> YahooSportsMotorsportsScheduleResponse: ...
    @overload
    def navigation(self, **params: Unpack[YahooSportsNavigationStreamParams]) -> BinaryIO: ...
    @overload
    def navigation(self, **params: Unpack[YahooSportsNavigationTextResponseParams]) -> str: ...
    @overload
    def navigation(self, **params: Unpack[YahooSportsNavigationDefaultParams]) -> YahooSportsNavigationResponse: ...
    @overload
    def network_catalog(self, **params: Unpack[YahooSportsNetworkCatalogStreamParams]) -> BinaryIO: ...
    @overload
    def network_catalog(self, **params: Unpack[YahooSportsNetworkCatalogTextResponseParams]) -> str: ...
    @overload
    def network_catalog(self, **params: Unpack[YahooSportsNetworkCatalogDefaultParams]) -> YahooSportsNetworkCatalogResponse: ...
    @overload
    def news(self, **params: Unpack[YahooSportsNewsStreamParams]) -> BinaryIO: ...
    @overload
    def news(self, **params: Unpack[YahooSportsNewsTextResponseParams]) -> str: ...
    @overload
    def news(self, **params: Unpack[YahooSportsNewsDefaultParams]) -> YahooSportsNewsResponse: ...
    @overload
    def newsletter_archive(self, **params: Unpack[YahooSportsNewsletterArchiveStreamParams]) -> BinaryIO: ...
    @overload
    def newsletter_archive(self, **params: Unpack[YahooSportsNewsletterArchiveTextResponseParams]) -> str: ...
    @overload
    def newsletter_archive(self, **params: Unpack[YahooSportsNewsletterArchiveDefaultParams]) -> YahooSportsNewsletterArchiveResponse: ...
    @overload
    def newsletters(self, **params: Unpack[YahooSportsNewslettersStreamParams]) -> BinaryIO: ...
    @overload
    def newsletters(self, **params: Unpack[YahooSportsNewslettersTextResponseParams]) -> str: ...
    @overload
    def newsletters(self, **params: Unpack[YahooSportsNewslettersDefaultParams]) -> YahooSportsNewslettersResponse: ...
    @overload
    def odds_featured(self, **params: Unpack[YahooSportsOddsFeaturedStreamParams]) -> BinaryIO: ...
    @overload
    def odds_featured(self, **params: Unpack[YahooSportsOddsFeaturedTextResponseParams]) -> str: ...
    @overload
    def odds_featured(self, **params: Unpack[YahooSportsOddsFeaturedDefaultParams]) -> YahooSportsOddsFeaturedResponse: ...
    @overload
    def odds_game(self, **params: Unpack[YahooSportsOddsGameStreamParams]) -> BinaryIO: ...
    @overload
    def odds_game(self, **params: Unpack[YahooSportsOddsGameTextResponseParams]) -> str: ...
    @overload
    def odds_game(self, **params: Unpack[YahooSportsOddsGameDefaultParams]) -> YahooSportsOddsGameResponse: ...
    @overload
    def odds_games(self, **params: Unpack[YahooSportsOddsGamesStreamParams]) -> BinaryIO: ...
    @overload
    def odds_games(self, **params: Unpack[YahooSportsOddsGamesTextResponseParams]) -> str: ...
    @overload
    def odds_games(self, **params: Unpack[YahooSportsOddsGamesDefaultParams]) -> YahooSportsOddsGamesResponse: ...
    @overload
    def odds_trending(self, **params: Unpack[YahooSportsOddsTrendingStreamParams]) -> BinaryIO: ...
    @overload
    def odds_trending(self, **params: Unpack[YahooSportsOddsTrendingTextResponseParams]) -> str: ...
    @overload
    def odds_trending(self, **params: Unpack[YahooSportsOddsTrendingDefaultParams]) -> YahooSportsOddsTrendingResponse: ...
    @overload
    def olympics_medals(self, **params: Unpack[YahooSportsOlympicsMedalsStreamParams]) -> BinaryIO: ...
    @overload
    def olympics_medals(self, **params: Unpack[YahooSportsOlympicsMedalsTextResponseParams]) -> str: ...
    @overload
    def olympics_medals(self, **params: Unpack[YahooSportsOlympicsMedalsDefaultParams]) -> YahooSportsOlympicsMedalsResponse: ...
    @overload
    def player(self, **params: Unpack[YahooSportsPlayerStreamParams]) -> BinaryIO: ...
    @overload
    def player(self, **params: Unpack[YahooSportsPlayerTextResponseParams]) -> str: ...
    @overload
    def player(self, **params: Unpack[YahooSportsPlayerDefaultParams]) -> YahooSportsPlayerResponse: ...
    @overload
    def player_search(self, **params: Unpack[YahooSportsPlayerSearchStreamParams]) -> BinaryIO: ...
    @overload
    def player_search(self, **params: Unpack[YahooSportsPlayerSearchTextResponseParams]) -> str: ...
    @overload
    def player_search(self, **params: Unpack[YahooSportsPlayerSearchDefaultParams]) -> YahooSportsPlayerSearchResponse: ...
    @overload
    def playoff_bracket(self, **params: Unpack[YahooSportsPlayoffBracketStreamParams]) -> BinaryIO: ...
    @overload
    def playoff_bracket(self, **params: Unpack[YahooSportsPlayoffBracketTextResponseParams]) -> str: ...
    @overload
    def playoff_bracket(self, **params: Unpack[YahooSportsPlayoffBracketDefaultParams]) -> YahooSportsPlayoffBracketResponse: ...
    @overload
    def playoff_bracket_catalog(self, **params: Unpack[YahooSportsPlayoffBracketCatalogStreamParams]) -> BinaryIO: ...
    @overload
    def playoff_bracket_catalog(self, **params: Unpack[YahooSportsPlayoffBracketCatalogTextResponseParams]) -> str: ...
    @overload
    def playoff_bracket_catalog(self, **params: Unpack[YahooSportsPlayoffBracketCatalogDefaultParams]) -> YahooSportsPlayoffBracketCatalogResponse: ...
    @overload
    def rss_catalog(self, **params: Unpack[YahooSportsRssCatalogStreamParams]) -> BinaryIO: ...
    @overload
    def rss_catalog(self, **params: Unpack[YahooSportsRssCatalogTextResponseParams]) -> str: ...
    @overload
    def rss_catalog(self, **params: Unpack[YahooSportsRssCatalogDefaultParams]) -> YahooSportsRssCatalogResponse: ...
    @overload
    def rss_feed(self, **params: Unpack[YahooSportsRssFeedStreamParams]) -> BinaryIO: ...
    @overload
    def rss_feed(self, **params: Unpack[YahooSportsRssFeedTextResponseParams]) -> str: ...
    @overload
    def rss_feed(self, **params: Unpack[YahooSportsRssFeedDefaultParams]) -> YahooSportsRssFeedResponse: ...
    @overload
    def schedule_catalog(self, **params: Unpack[YahooSportsScheduleCatalogStreamParams]) -> BinaryIO: ...
    @overload
    def schedule_catalog(self, **params: Unpack[YahooSportsScheduleCatalogTextResponseParams]) -> str: ...
    @overload
    def schedule_catalog(self, **params: Unpack[YahooSportsScheduleCatalogDefaultParams]) -> YahooSportsScheduleCatalogResponse: ...
    @overload
    def scoreboard(self, **params: Unpack[YahooSportsScoreboardStreamParams]) -> BinaryIO: ...
    @overload
    def scoreboard(self, **params: Unpack[YahooSportsScoreboardTextResponseParams]) -> str: ...
    @overload
    def scoreboard(self, **params: Unpack[YahooSportsScoreboardDefaultParams]) -> YahooSportsScoreboardResponse: ...
    @overload
    def section_stream(self, **params: Unpack[YahooSportsSectionStreamStreamParams]) -> BinaryIO: ...
    @overload
    def section_stream(self, **params: Unpack[YahooSportsSectionStreamTextResponseParams]) -> str: ...
    @overload
    def section_stream(self, **params: Unpack[YahooSportsSectionStreamDefaultParams]) -> YahooSportsSectionStreamResponse: ...
    @overload
    def soccer_scoreboard(self, **params: Unpack[YahooSportsSoccerScoreboardStreamParams]) -> BinaryIO: ...
    @overload
    def soccer_scoreboard(self, **params: Unpack[YahooSportsSoccerScoreboardTextResponseParams]) -> str: ...
    @overload
    def soccer_scoreboard(self, **params: Unpack[YahooSportsSoccerScoreboardDefaultParams]) -> YahooSportsSoccerScoreboardResponse: ...
    @overload
    def sportsbook_catalog(self, **params: Unpack[YahooSportsSportsbookCatalogStreamParams]) -> BinaryIO: ...
    @overload
    def sportsbook_catalog(self, **params: Unpack[YahooSportsSportsbookCatalogTextResponseParams]) -> str: ...
    @overload
    def sportsbook_catalog(self, **params: Unpack[YahooSportsSportsbookCatalogDefaultParams]) -> YahooSportsSportsbookCatalogResponse: ...
    @overload
    def standings(self, **params: Unpack[YahooSportsStandingsStreamParams]) -> BinaryIO: ...
    @overload
    def standings(self, **params: Unpack[YahooSportsStandingsTextResponseParams]) -> str: ...
    @overload
    def standings(self, **params: Unpack[YahooSportsStandingsDefaultParams]) -> YahooSportsStandingsResponse: ...
    @overload
    def stats(self, **params: Unpack[YahooSportsStatsStreamParams]) -> BinaryIO: ...
    @overload
    def stats(self, **params: Unpack[YahooSportsStatsTextResponseParams]) -> str: ...
    @overload
    def stats(self, **params: Unpack[YahooSportsStatsDefaultParams]) -> YahooSportsStatsResponse: ...
    @overload
    def stats_catalog(self, **params: Unpack[YahooSportsStatsCatalogStreamParams]) -> BinaryIO: ...
    @overload
    def stats_catalog(self, **params: Unpack[YahooSportsStatsCatalogTextResponseParams]) -> str: ...
    @overload
    def stats_catalog(self, **params: Unpack[YahooSportsStatsCatalogDefaultParams]) -> YahooSportsStatsCatalogResponse: ...
    @overload
    def stats_discovery(self, **params: Unpack[YahooSportsStatsDiscoveryStreamParams]) -> BinaryIO: ...
    @overload
    def stats_discovery(self, **params: Unpack[YahooSportsStatsDiscoveryTextResponseParams]) -> str: ...
    @overload
    def stats_discovery(self, **params: Unpack[YahooSportsStatsDiscoveryDefaultParams]) -> YahooSportsStatsDiscoveryResponse: ...
    @overload
    def team(self, **params: Unpack[YahooSportsTeamStreamParams]) -> BinaryIO: ...
    @overload
    def team(self, **params: Unpack[YahooSportsTeamTextResponseParams]) -> str: ...
    @overload
    def team(self, **params: Unpack[YahooSportsTeamDefaultParams]) -> YahooSportsTeamResponse: ...
    @overload
    def team_roster(self, **params: Unpack[YahooSportsTeamRosterStreamParams]) -> BinaryIO: ...
    @overload
    def team_roster(self, **params: Unpack[YahooSportsTeamRosterTextResponseParams]) -> str: ...
    @overload
    def team_roster(self, **params: Unpack[YahooSportsTeamRosterDefaultParams]) -> YahooSportsTeamRosterResponse: ...
    @overload
    def team_schedule(self, **params: Unpack[YahooSportsTeamScheduleStreamParams]) -> BinaryIO: ...
    @overload
    def team_schedule(self, **params: Unpack[YahooSportsTeamScheduleTextResponseParams]) -> str: ...
    @overload
    def team_schedule(self, **params: Unpack[YahooSportsTeamScheduleDefaultParams]) -> YahooSportsTeamScheduleResponse: ...
    @overload
    def tennis_rankings(self, **params: Unpack[YahooSportsTennisRankingsStreamParams]) -> BinaryIO: ...
    @overload
    def tennis_rankings(self, **params: Unpack[YahooSportsTennisRankingsTextResponseParams]) -> str: ...
    @overload
    def tennis_rankings(self, **params: Unpack[YahooSportsTennisRankingsDefaultParams]) -> YahooSportsTennisRankingsResponse: ...
    @overload
    def tennis_schedule(self, **params: Unpack[YahooSportsTennisScheduleStreamParams]) -> BinaryIO: ...
    @overload
    def tennis_schedule(self, **params: Unpack[YahooSportsTennisScheduleTextResponseParams]) -> str: ...
    @overload
    def tennis_schedule(self, **params: Unpack[YahooSportsTennisScheduleDefaultParams]) -> YahooSportsTennisScheduleResponse: ...
    @overload
    def tennis_scoreboard(self, **params: Unpack[YahooSportsTennisScoreboardStreamParams]) -> BinaryIO: ...
    @overload
    def tennis_scoreboard(self, **params: Unpack[YahooSportsTennisScoreboardTextResponseParams]) -> str: ...
    @overload
    def tennis_scoreboard(self, **params: Unpack[YahooSportsTennisScoreboardDefaultParams]) -> YahooSportsTennisScoreboardResponse: ...
    @overload
    def topic_news(self, **params: Unpack[YahooSportsTopicNewsStreamParams]) -> BinaryIO: ...
    @overload
    def topic_news(self, **params: Unpack[YahooSportsTopicNewsTextResponseParams]) -> str: ...
    @overload
    def topic_news(self, **params: Unpack[YahooSportsTopicNewsDefaultParams]) -> YahooSportsTopicNewsResponse: ...
    @overload
    def video_headlines(self, **params: Unpack[YahooSportsVideoHeadlinesStreamParams]) -> BinaryIO: ...
    @overload
    def video_headlines(self, **params: Unpack[YahooSportsVideoHeadlinesTextResponseParams]) -> str: ...
    @overload
    def video_headlines(self, **params: Unpack[YahooSportsVideoHeadlinesDefaultParams]) -> YahooSportsVideoHeadlinesResponse: ...
    @overload
    def video_list_catalog(self, **params: Unpack[YahooSportsVideoListCatalogStreamParams]) -> BinaryIO: ...
    @overload
    def video_list_catalog(self, **params: Unpack[YahooSportsVideoListCatalogTextResponseParams]) -> str: ...
    @overload
    def video_list_catalog(self, **params: Unpack[YahooSportsVideoListCatalogDefaultParams]) -> YahooSportsVideoListCatalogResponse: ...
    @overload
    def watch_schedule(self, **params: Unpack[YahooSportsWatchScheduleStreamParams]) -> BinaryIO: ...
    @overload
    def watch_schedule(self, **params: Unpack[YahooSportsWatchScheduleTextResponseParams]) -> str: ...
    @overload
    def watch_schedule(self, **params: Unpack[YahooSportsWatchScheduleDefaultParams]) -> YahooSportsWatchScheduleResponse: ...

OperationId = Literal[
    'yahoo-sports-college-rankings',
    'yahoo-sports-draft',
    'yahoo-sports-dropdown-catalog',
    'yahoo-sports-game',
    'yahoo-sports-golf-leaderboard',
    'yahoo-sports-golf-player',
    'yahoo-sports-golf-player-news',
    'yahoo-sports-golf-players',
    'yahoo-sports-golf-schedule',
    'yahoo-sports-home',
    'yahoo-sports-injury-report',
    'yahoo-sports-league-schedule',
    'yahoo-sports-leagues',
    'yahoo-sports-mma-fight-card',
    'yahoo-sports-mma-schedule',
    'yahoo-sports-more-news',
    'yahoo-sports-motorsports-race',
    'yahoo-sports-motorsports-schedule',
    'yahoo-sports-navigation',
    'yahoo-sports-network-catalog',
    'yahoo-sports-news',
    'yahoo-sports-newsletter-archive',
    'yahoo-sports-newsletters',
    'yahoo-sports-odds-featured',
    'yahoo-sports-odds-game',
    'yahoo-sports-odds-games',
    'yahoo-sports-odds-trending',
    'yahoo-sports-olympics-medals',
    'yahoo-sports-player',
    'yahoo-sports-player-search',
    'yahoo-sports-playoff-bracket',
    'yahoo-sports-playoff-bracket-catalog',
    'yahoo-sports-rss-catalog',
    'yahoo-sports-rss-feed',
    'yahoo-sports-schedule-catalog',
    'yahoo-sports-scoreboard',
    'yahoo-sports-section-stream',
    'yahoo-sports-soccer-scoreboard',
    'yahoo-sports-sportsbook-catalog',
    'yahoo-sports-standings',
    'yahoo-sports-stats',
    'yahoo-sports-stats-catalog',
    'yahoo-sports-stats-discovery',
    'yahoo-sports-team',
    'yahoo-sports-team-roster',
    'yahoo-sports-team-schedule',
    'yahoo-sports-tennis-rankings',
    'yahoo-sports-tennis-schedule',
    'yahoo-sports-tennis-scoreboard',
    'yahoo-sports-topic-news',
    'yahoo-sports-video-headlines',
    'yahoo-sports-video-list-catalog',
    'yahoo-sports-watch-schedule',
]

class CrawloraClient:
    yahoo_sports: YahooSportsGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-college-rankings'],
        params: YahooSportsCollegeRankingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsCollegeRankingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-draft'],
        params: YahooSportsDraftParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsDraftResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-dropdown-catalog'],
        params: YahooSportsDropdownCatalogParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsDropdownCatalogResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-game'],
        params: YahooSportsGameParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsGameResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-golf-leaderboard'],
        params: YahooSportsGolfLeaderboardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsGolfLeaderboardResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-golf-player'],
        params: YahooSportsGolfPlayerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsGolfPlayerResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-golf-player-news'],
        params: YahooSportsGolfPlayerNewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsGolfPlayerNewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-golf-players'],
        params: YahooSportsGolfPlayersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsGolfPlayersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-golf-schedule'],
        params: YahooSportsGolfScheduleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsGolfScheduleResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-home'],
        params: YahooSportsHomeParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsHomeResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-injury-report'],
        params: YahooSportsInjuryReportParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsInjuryReportResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-league-schedule'],
        params: YahooSportsLeagueScheduleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsLeagueScheduleResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-leagues'],
        params: YahooSportsLeaguesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsLeaguesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-mma-fight-card'],
        params: YahooSportsMmaFightCardParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsMmaFightCardResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-mma-schedule'],
        params: YahooSportsMmaScheduleParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsMmaScheduleResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-more-news'],
        params: YahooSportsMoreNewsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsMoreNewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-motorsports-race'],
        params: YahooSportsMotorsportsRaceParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsMotorsportsRaceResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-motorsports-schedule'],
        params: YahooSportsMotorsportsScheduleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsMotorsportsScheduleResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-navigation'],
        params: YahooSportsNavigationParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsNavigationResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-network-catalog'],
        params: YahooSportsNetworkCatalogParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsNetworkCatalogResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-news'],
        params: YahooSportsNewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsNewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-newsletter-archive'],
        params: YahooSportsNewsletterArchiveParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsNewsletterArchiveResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-newsletters'],
        params: YahooSportsNewslettersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsNewslettersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-odds-featured'],
        params: YahooSportsOddsFeaturedParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsOddsFeaturedResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-odds-game'],
        params: YahooSportsOddsGameParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsOddsGameResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-odds-games'],
        params: YahooSportsOddsGamesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsOddsGamesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-odds-trending'],
        params: YahooSportsOddsTrendingParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsOddsTrendingResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-olympics-medals'],
        params: YahooSportsOlympicsMedalsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsOlympicsMedalsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-player'],
        params: YahooSportsPlayerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsPlayerResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-player-search'],
        params: YahooSportsPlayerSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsPlayerSearchResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-playoff-bracket'],
        params: YahooSportsPlayoffBracketParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsPlayoffBracketResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-playoff-bracket-catalog'],
        params: YahooSportsPlayoffBracketCatalogParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsPlayoffBracketCatalogResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-rss-catalog'],
        params: YahooSportsRssCatalogParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsRssCatalogResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-rss-feed'],
        params: YahooSportsRssFeedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsRssFeedResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-schedule-catalog'],
        params: YahooSportsScheduleCatalogParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsScheduleCatalogResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-scoreboard'],
        params: YahooSportsScoreboardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsScoreboardResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-section-stream'],
        params: YahooSportsSectionStreamParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsSectionStreamResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-soccer-scoreboard'],
        params: YahooSportsSoccerScoreboardParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsSoccerScoreboardResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-sportsbook-catalog'],
        params: YahooSportsSportsbookCatalogParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsSportsbookCatalogResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-standings'],
        params: YahooSportsStandingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsStandingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-stats'],
        params: YahooSportsStatsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsStatsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-stats-catalog'],
        params: YahooSportsStatsCatalogParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsStatsCatalogResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-stats-discovery'],
        params: YahooSportsStatsDiscoveryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsStatsDiscoveryResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-team'],
        params: YahooSportsTeamParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsTeamResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-team-roster'],
        params: YahooSportsTeamRosterParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsTeamRosterResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-team-schedule'],
        params: YahooSportsTeamScheduleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsTeamScheduleResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-tennis-rankings'],
        params: YahooSportsTennisRankingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsTennisRankingsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-tennis-schedule'],
        params: YahooSportsTennisScheduleParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsTennisScheduleResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-tennis-scoreboard'],
        params: YahooSportsTennisScoreboardParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsTennisScoreboardResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-topic-news'],
        params: YahooSportsTopicNewsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsTopicNewsResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-video-headlines'],
        params: YahooSportsVideoHeadlinesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsVideoHeadlinesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-video-list-catalog'],
        params: YahooSportsVideoListCatalogParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsVideoListCatalogResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['yahoo-sports-watch-schedule'],
        params: YahooSportsWatchScheduleParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsWatchScheduleResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-college-rankings'],
        params: YahooSportsCollegeRankingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsCollegeRankingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-draft'],
        params: YahooSportsDraftParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsDraftResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-dropdown-catalog'],
        params: YahooSportsDropdownCatalogParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsDropdownCatalogResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-game'],
        params: YahooSportsGameParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsGameResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-golf-leaderboard'],
        params: YahooSportsGolfLeaderboardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsGolfLeaderboardResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-golf-player'],
        params: YahooSportsGolfPlayerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsGolfPlayerResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-golf-player-news'],
        params: YahooSportsGolfPlayerNewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsGolfPlayerNewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-golf-players'],
        params: YahooSportsGolfPlayersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsGolfPlayersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-golf-schedule'],
        params: YahooSportsGolfScheduleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsGolfScheduleResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-home'],
        params: YahooSportsHomeParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsHomeResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-injury-report'],
        params: YahooSportsInjuryReportParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsInjuryReportResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-league-schedule'],
        params: YahooSportsLeagueScheduleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsLeagueScheduleResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-leagues'],
        params: YahooSportsLeaguesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsLeaguesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-mma-fight-card'],
        params: YahooSportsMmaFightCardParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsMmaFightCardResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-mma-schedule'],
        params: YahooSportsMmaScheduleParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsMmaScheduleResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-more-news'],
        params: YahooSportsMoreNewsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsMoreNewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-motorsports-race'],
        params: YahooSportsMotorsportsRaceParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsMotorsportsRaceResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-motorsports-schedule'],
        params: YahooSportsMotorsportsScheduleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsMotorsportsScheduleResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-navigation'],
        params: YahooSportsNavigationParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsNavigationResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-network-catalog'],
        params: YahooSportsNetworkCatalogParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsNetworkCatalogResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-news'],
        params: YahooSportsNewsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsNewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-newsletter-archive'],
        params: YahooSportsNewsletterArchiveParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsNewsletterArchiveResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-newsletters'],
        params: YahooSportsNewslettersParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsNewslettersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-odds-featured'],
        params: YahooSportsOddsFeaturedParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsOddsFeaturedResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-odds-game'],
        params: YahooSportsOddsGameParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsOddsGameResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-odds-games'],
        params: YahooSportsOddsGamesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsOddsGamesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-odds-trending'],
        params: YahooSportsOddsTrendingParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsOddsTrendingResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-olympics-medals'],
        params: YahooSportsOlympicsMedalsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsOlympicsMedalsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-player'],
        params: YahooSportsPlayerParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsPlayerResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-player-search'],
        params: YahooSportsPlayerSearchParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsPlayerSearchResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-playoff-bracket'],
        params: YahooSportsPlayoffBracketParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsPlayoffBracketResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-playoff-bracket-catalog'],
        params: YahooSportsPlayoffBracketCatalogParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsPlayoffBracketCatalogResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-rss-catalog'],
        params: YahooSportsRssCatalogParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsRssCatalogResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-rss-feed'],
        params: YahooSportsRssFeedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsRssFeedResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-schedule-catalog'],
        params: YahooSportsScheduleCatalogParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsScheduleCatalogResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-scoreboard'],
        params: YahooSportsScoreboardParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsScoreboardResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-section-stream'],
        params: YahooSportsSectionStreamParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsSectionStreamResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-soccer-scoreboard'],
        params: YahooSportsSoccerScoreboardParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsSoccerScoreboardResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-sportsbook-catalog'],
        params: YahooSportsSportsbookCatalogParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsSportsbookCatalogResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-standings'],
        params: YahooSportsStandingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsStandingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-stats'],
        params: YahooSportsStatsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsStatsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-stats-catalog'],
        params: YahooSportsStatsCatalogParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsStatsCatalogResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-stats-discovery'],
        params: YahooSportsStatsDiscoveryParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsStatsDiscoveryResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-team'],
        params: YahooSportsTeamParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsTeamResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-team-roster'],
        params: YahooSportsTeamRosterParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsTeamRosterResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-team-schedule'],
        params: YahooSportsTeamScheduleParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsTeamScheduleResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-tennis-rankings'],
        params: YahooSportsTennisRankingsParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsTennisRankingsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-tennis-schedule'],
        params: YahooSportsTennisScheduleParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsTennisScheduleResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-tennis-scoreboard'],
        params: YahooSportsTennisScoreboardParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsTennisScoreboardResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-topic-news'],
        params: YahooSportsTopicNewsParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsTopicNewsResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-video-headlines'],
        params: YahooSportsVideoHeadlinesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsVideoHeadlinesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-video-list-catalog'],
        params: YahooSportsVideoListCatalogParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsVideoListCatalogResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['yahoo-sports-watch-schedule'],
        params: YahooSportsWatchScheduleParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> YahooSportsWatchScheduleResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class YahooSportsClient(CrawloraClient):
    def __enter__(self) -> YahooSportsClient: ...
    @overload
    def college_rankings(self, **params: Unpack[YahooSportsCollegeRankingsStreamParams]) -> BinaryIO: ...
    @overload
    def college_rankings(self, **params: Unpack[YahooSportsCollegeRankingsTextResponseParams]) -> str: ...
    @overload
    def college_rankings(self, **params: Unpack[YahooSportsCollegeRankingsDefaultParams]) -> YahooSportsCollegeRankingsResponse: ...
    @overload
    def draft(self, **params: Unpack[YahooSportsDraftStreamParams]) -> BinaryIO: ...
    @overload
    def draft(self, **params: Unpack[YahooSportsDraftTextResponseParams]) -> str: ...
    @overload
    def draft(self, **params: Unpack[YahooSportsDraftDefaultParams]) -> YahooSportsDraftResponse: ...
    @overload
    def dropdown_catalog(self, **params: Unpack[YahooSportsDropdownCatalogStreamParams]) -> BinaryIO: ...
    @overload
    def dropdown_catalog(self, **params: Unpack[YahooSportsDropdownCatalogTextResponseParams]) -> str: ...
    @overload
    def dropdown_catalog(self, **params: Unpack[YahooSportsDropdownCatalogDefaultParams]) -> YahooSportsDropdownCatalogResponse: ...
    @overload
    def game(self, **params: Unpack[YahooSportsGameStreamParams]) -> BinaryIO: ...
    @overload
    def game(self, **params: Unpack[YahooSportsGameTextResponseParams]) -> str: ...
    @overload
    def game(self, **params: Unpack[YahooSportsGameDefaultParams]) -> YahooSportsGameResponse: ...
    @overload
    def golf_leaderboard(self, **params: Unpack[YahooSportsGolfLeaderboardStreamParams]) -> BinaryIO: ...
    @overload
    def golf_leaderboard(self, **params: Unpack[YahooSportsGolfLeaderboardTextResponseParams]) -> str: ...
    @overload
    def golf_leaderboard(self, **params: Unpack[YahooSportsGolfLeaderboardDefaultParams]) -> YahooSportsGolfLeaderboardResponse: ...
    @overload
    def golf_player(self, **params: Unpack[YahooSportsGolfPlayerStreamParams]) -> BinaryIO: ...
    @overload
    def golf_player(self, **params: Unpack[YahooSportsGolfPlayerTextResponseParams]) -> str: ...
    @overload
    def golf_player(self, **params: Unpack[YahooSportsGolfPlayerDefaultParams]) -> YahooSportsGolfPlayerResponse: ...
    @overload
    def golf_player_news(self, **params: Unpack[YahooSportsGolfPlayerNewsStreamParams]) -> BinaryIO: ...
    @overload
    def golf_player_news(self, **params: Unpack[YahooSportsGolfPlayerNewsTextResponseParams]) -> str: ...
    @overload
    def golf_player_news(self, **params: Unpack[YahooSportsGolfPlayerNewsDefaultParams]) -> YahooSportsGolfPlayerNewsResponse: ...
    @overload
    def golf_players(self, **params: Unpack[YahooSportsGolfPlayersStreamParams]) -> BinaryIO: ...
    @overload
    def golf_players(self, **params: Unpack[YahooSportsGolfPlayersTextResponseParams]) -> str: ...
    @overload
    def golf_players(self, **params: Unpack[YahooSportsGolfPlayersDefaultParams]) -> YahooSportsGolfPlayersResponse: ...
    @overload
    def golf_schedule(self, **params: Unpack[YahooSportsGolfScheduleStreamParams]) -> BinaryIO: ...
    @overload
    def golf_schedule(self, **params: Unpack[YahooSportsGolfScheduleTextResponseParams]) -> str: ...
    @overload
    def golf_schedule(self, **params: Unpack[YahooSportsGolfScheduleDefaultParams]) -> YahooSportsGolfScheduleResponse: ...
    @overload
    def home(self, **params: Unpack[YahooSportsHomeStreamParams]) -> BinaryIO: ...
    @overload
    def home(self, **params: Unpack[YahooSportsHomeTextResponseParams]) -> str: ...
    @overload
    def home(self, **params: Unpack[YahooSportsHomeDefaultParams]) -> YahooSportsHomeResponse: ...
    @overload
    def injury_report(self, **params: Unpack[YahooSportsInjuryReportStreamParams]) -> BinaryIO: ...
    @overload
    def injury_report(self, **params: Unpack[YahooSportsInjuryReportTextResponseParams]) -> str: ...
    @overload
    def injury_report(self, **params: Unpack[YahooSportsInjuryReportDefaultParams]) -> YahooSportsInjuryReportResponse: ...
    @overload
    def league_schedule(self, **params: Unpack[YahooSportsLeagueScheduleStreamParams]) -> BinaryIO: ...
    @overload
    def league_schedule(self, **params: Unpack[YahooSportsLeagueScheduleTextResponseParams]) -> str: ...
    @overload
    def league_schedule(self, **params: Unpack[YahooSportsLeagueScheduleDefaultParams]) -> YahooSportsLeagueScheduleResponse: ...
    @overload
    def leagues(self, **params: Unpack[YahooSportsLeaguesStreamParams]) -> BinaryIO: ...
    @overload
    def leagues(self, **params: Unpack[YahooSportsLeaguesTextResponseParams]) -> str: ...
    @overload
    def leagues(self, **params: Unpack[YahooSportsLeaguesDefaultParams]) -> YahooSportsLeaguesResponse: ...
    @overload
    def mma_fight_card(self, **params: Unpack[YahooSportsMmaFightCardStreamParams]) -> BinaryIO: ...
    @overload
    def mma_fight_card(self, **params: Unpack[YahooSportsMmaFightCardTextResponseParams]) -> str: ...
    @overload
    def mma_fight_card(self, **params: Unpack[YahooSportsMmaFightCardDefaultParams]) -> YahooSportsMmaFightCardResponse: ...
    @overload
    def mma_schedule(self, **params: Unpack[YahooSportsMmaScheduleStreamParams]) -> BinaryIO: ...
    @overload
    def mma_schedule(self, **params: Unpack[YahooSportsMmaScheduleTextResponseParams]) -> str: ...
    @overload
    def mma_schedule(self, **params: Unpack[YahooSportsMmaScheduleDefaultParams]) -> YahooSportsMmaScheduleResponse: ...
    @overload
    def more_news(self, **params: Unpack[YahooSportsMoreNewsStreamParams]) -> BinaryIO: ...
    @overload
    def more_news(self, **params: Unpack[YahooSportsMoreNewsTextResponseParams]) -> str: ...
    @overload
    def more_news(self, **params: Unpack[YahooSportsMoreNewsDefaultParams]) -> YahooSportsMoreNewsResponse: ...
    @overload
    def motorsports_race(self, **params: Unpack[YahooSportsMotorsportsRaceStreamParams]) -> BinaryIO: ...
    @overload
    def motorsports_race(self, **params: Unpack[YahooSportsMotorsportsRaceTextResponseParams]) -> str: ...
    @overload
    def motorsports_race(self, **params: Unpack[YahooSportsMotorsportsRaceDefaultParams]) -> YahooSportsMotorsportsRaceResponse: ...
    @overload
    def motorsports_schedule(self, **params: Unpack[YahooSportsMotorsportsScheduleStreamParams]) -> BinaryIO: ...
    @overload
    def motorsports_schedule(self, **params: Unpack[YahooSportsMotorsportsScheduleTextResponseParams]) -> str: ...
    @overload
    def motorsports_schedule(self, **params: Unpack[YahooSportsMotorsportsScheduleDefaultParams]) -> YahooSportsMotorsportsScheduleResponse: ...
    @overload
    def navigation(self, **params: Unpack[YahooSportsNavigationStreamParams]) -> BinaryIO: ...
    @overload
    def navigation(self, **params: Unpack[YahooSportsNavigationTextResponseParams]) -> str: ...
    @overload
    def navigation(self, **params: Unpack[YahooSportsNavigationDefaultParams]) -> YahooSportsNavigationResponse: ...
    @overload
    def network_catalog(self, **params: Unpack[YahooSportsNetworkCatalogStreamParams]) -> BinaryIO: ...
    @overload
    def network_catalog(self, **params: Unpack[YahooSportsNetworkCatalogTextResponseParams]) -> str: ...
    @overload
    def network_catalog(self, **params: Unpack[YahooSportsNetworkCatalogDefaultParams]) -> YahooSportsNetworkCatalogResponse: ...
    @overload
    def news(self, **params: Unpack[YahooSportsNewsStreamParams]) -> BinaryIO: ...
    @overload
    def news(self, **params: Unpack[YahooSportsNewsTextResponseParams]) -> str: ...
    @overload
    def news(self, **params: Unpack[YahooSportsNewsDefaultParams]) -> YahooSportsNewsResponse: ...
    @overload
    def newsletter_archive(self, **params: Unpack[YahooSportsNewsletterArchiveStreamParams]) -> BinaryIO: ...
    @overload
    def newsletter_archive(self, **params: Unpack[YahooSportsNewsletterArchiveTextResponseParams]) -> str: ...
    @overload
    def newsletter_archive(self, **params: Unpack[YahooSportsNewsletterArchiveDefaultParams]) -> YahooSportsNewsletterArchiveResponse: ...
    @overload
    def newsletters(self, **params: Unpack[YahooSportsNewslettersStreamParams]) -> BinaryIO: ...
    @overload
    def newsletters(self, **params: Unpack[YahooSportsNewslettersTextResponseParams]) -> str: ...
    @overload
    def newsletters(self, **params: Unpack[YahooSportsNewslettersDefaultParams]) -> YahooSportsNewslettersResponse: ...
    @overload
    def odds_featured(self, **params: Unpack[YahooSportsOddsFeaturedStreamParams]) -> BinaryIO: ...
    @overload
    def odds_featured(self, **params: Unpack[YahooSportsOddsFeaturedTextResponseParams]) -> str: ...
    @overload
    def odds_featured(self, **params: Unpack[YahooSportsOddsFeaturedDefaultParams]) -> YahooSportsOddsFeaturedResponse: ...
    @overload
    def odds_game(self, **params: Unpack[YahooSportsOddsGameStreamParams]) -> BinaryIO: ...
    @overload
    def odds_game(self, **params: Unpack[YahooSportsOddsGameTextResponseParams]) -> str: ...
    @overload
    def odds_game(self, **params: Unpack[YahooSportsOddsGameDefaultParams]) -> YahooSportsOddsGameResponse: ...
    @overload
    def odds_games(self, **params: Unpack[YahooSportsOddsGamesStreamParams]) -> BinaryIO: ...
    @overload
    def odds_games(self, **params: Unpack[YahooSportsOddsGamesTextResponseParams]) -> str: ...
    @overload
    def odds_games(self, **params: Unpack[YahooSportsOddsGamesDefaultParams]) -> YahooSportsOddsGamesResponse: ...
    @overload
    def odds_trending(self, **params: Unpack[YahooSportsOddsTrendingStreamParams]) -> BinaryIO: ...
    @overload
    def odds_trending(self, **params: Unpack[YahooSportsOddsTrendingTextResponseParams]) -> str: ...
    @overload
    def odds_trending(self, **params: Unpack[YahooSportsOddsTrendingDefaultParams]) -> YahooSportsOddsTrendingResponse: ...
    @overload
    def olympics_medals(self, **params: Unpack[YahooSportsOlympicsMedalsStreamParams]) -> BinaryIO: ...
    @overload
    def olympics_medals(self, **params: Unpack[YahooSportsOlympicsMedalsTextResponseParams]) -> str: ...
    @overload
    def olympics_medals(self, **params: Unpack[YahooSportsOlympicsMedalsDefaultParams]) -> YahooSportsOlympicsMedalsResponse: ...
    @overload
    def player(self, **params: Unpack[YahooSportsPlayerStreamParams]) -> BinaryIO: ...
    @overload
    def player(self, **params: Unpack[YahooSportsPlayerTextResponseParams]) -> str: ...
    @overload
    def player(self, **params: Unpack[YahooSportsPlayerDefaultParams]) -> YahooSportsPlayerResponse: ...
    @overload
    def player_search(self, **params: Unpack[YahooSportsPlayerSearchStreamParams]) -> BinaryIO: ...
    @overload
    def player_search(self, **params: Unpack[YahooSportsPlayerSearchTextResponseParams]) -> str: ...
    @overload
    def player_search(self, **params: Unpack[YahooSportsPlayerSearchDefaultParams]) -> YahooSportsPlayerSearchResponse: ...
    @overload
    def playoff_bracket(self, **params: Unpack[YahooSportsPlayoffBracketStreamParams]) -> BinaryIO: ...
    @overload
    def playoff_bracket(self, **params: Unpack[YahooSportsPlayoffBracketTextResponseParams]) -> str: ...
    @overload
    def playoff_bracket(self, **params: Unpack[YahooSportsPlayoffBracketDefaultParams]) -> YahooSportsPlayoffBracketResponse: ...
    @overload
    def playoff_bracket_catalog(self, **params: Unpack[YahooSportsPlayoffBracketCatalogStreamParams]) -> BinaryIO: ...
    @overload
    def playoff_bracket_catalog(self, **params: Unpack[YahooSportsPlayoffBracketCatalogTextResponseParams]) -> str: ...
    @overload
    def playoff_bracket_catalog(self, **params: Unpack[YahooSportsPlayoffBracketCatalogDefaultParams]) -> YahooSportsPlayoffBracketCatalogResponse: ...
    @overload
    def rss_catalog(self, **params: Unpack[YahooSportsRssCatalogStreamParams]) -> BinaryIO: ...
    @overload
    def rss_catalog(self, **params: Unpack[YahooSportsRssCatalogTextResponseParams]) -> str: ...
    @overload
    def rss_catalog(self, **params: Unpack[YahooSportsRssCatalogDefaultParams]) -> YahooSportsRssCatalogResponse: ...
    @overload
    def rss_feed(self, **params: Unpack[YahooSportsRssFeedStreamParams]) -> BinaryIO: ...
    @overload
    def rss_feed(self, **params: Unpack[YahooSportsRssFeedTextResponseParams]) -> str: ...
    @overload
    def rss_feed(self, **params: Unpack[YahooSportsRssFeedDefaultParams]) -> YahooSportsRssFeedResponse: ...
    @overload
    def schedule_catalog(self, **params: Unpack[YahooSportsScheduleCatalogStreamParams]) -> BinaryIO: ...
    @overload
    def schedule_catalog(self, **params: Unpack[YahooSportsScheduleCatalogTextResponseParams]) -> str: ...
    @overload
    def schedule_catalog(self, **params: Unpack[YahooSportsScheduleCatalogDefaultParams]) -> YahooSportsScheduleCatalogResponse: ...
    @overload
    def scoreboard(self, **params: Unpack[YahooSportsScoreboardStreamParams]) -> BinaryIO: ...
    @overload
    def scoreboard(self, **params: Unpack[YahooSportsScoreboardTextResponseParams]) -> str: ...
    @overload
    def scoreboard(self, **params: Unpack[YahooSportsScoreboardDefaultParams]) -> YahooSportsScoreboardResponse: ...
    @overload
    def section_stream(self, **params: Unpack[YahooSportsSectionStreamStreamParams]) -> BinaryIO: ...
    @overload
    def section_stream(self, **params: Unpack[YahooSportsSectionStreamTextResponseParams]) -> str: ...
    @overload
    def section_stream(self, **params: Unpack[YahooSportsSectionStreamDefaultParams]) -> YahooSportsSectionStreamResponse: ...
    @overload
    def soccer_scoreboard(self, **params: Unpack[YahooSportsSoccerScoreboardStreamParams]) -> BinaryIO: ...
    @overload
    def soccer_scoreboard(self, **params: Unpack[YahooSportsSoccerScoreboardTextResponseParams]) -> str: ...
    @overload
    def soccer_scoreboard(self, **params: Unpack[YahooSportsSoccerScoreboardDefaultParams]) -> YahooSportsSoccerScoreboardResponse: ...
    @overload
    def sportsbook_catalog(self, **params: Unpack[YahooSportsSportsbookCatalogStreamParams]) -> BinaryIO: ...
    @overload
    def sportsbook_catalog(self, **params: Unpack[YahooSportsSportsbookCatalogTextResponseParams]) -> str: ...
    @overload
    def sportsbook_catalog(self, **params: Unpack[YahooSportsSportsbookCatalogDefaultParams]) -> YahooSportsSportsbookCatalogResponse: ...
    @overload
    def standings(self, **params: Unpack[YahooSportsStandingsStreamParams]) -> BinaryIO: ...
    @overload
    def standings(self, **params: Unpack[YahooSportsStandingsTextResponseParams]) -> str: ...
    @overload
    def standings(self, **params: Unpack[YahooSportsStandingsDefaultParams]) -> YahooSportsStandingsResponse: ...
    @overload
    def stats(self, **params: Unpack[YahooSportsStatsStreamParams]) -> BinaryIO: ...
    @overload
    def stats(self, **params: Unpack[YahooSportsStatsTextResponseParams]) -> str: ...
    @overload
    def stats(self, **params: Unpack[YahooSportsStatsDefaultParams]) -> YahooSportsStatsResponse: ...
    @overload
    def stats_catalog(self, **params: Unpack[YahooSportsStatsCatalogStreamParams]) -> BinaryIO: ...
    @overload
    def stats_catalog(self, **params: Unpack[YahooSportsStatsCatalogTextResponseParams]) -> str: ...
    @overload
    def stats_catalog(self, **params: Unpack[YahooSportsStatsCatalogDefaultParams]) -> YahooSportsStatsCatalogResponse: ...
    @overload
    def stats_discovery(self, **params: Unpack[YahooSportsStatsDiscoveryStreamParams]) -> BinaryIO: ...
    @overload
    def stats_discovery(self, **params: Unpack[YahooSportsStatsDiscoveryTextResponseParams]) -> str: ...
    @overload
    def stats_discovery(self, **params: Unpack[YahooSportsStatsDiscoveryDefaultParams]) -> YahooSportsStatsDiscoveryResponse: ...
    @overload
    def team(self, **params: Unpack[YahooSportsTeamStreamParams]) -> BinaryIO: ...
    @overload
    def team(self, **params: Unpack[YahooSportsTeamTextResponseParams]) -> str: ...
    @overload
    def team(self, **params: Unpack[YahooSportsTeamDefaultParams]) -> YahooSportsTeamResponse: ...
    @overload
    def team_roster(self, **params: Unpack[YahooSportsTeamRosterStreamParams]) -> BinaryIO: ...
    @overload
    def team_roster(self, **params: Unpack[YahooSportsTeamRosterTextResponseParams]) -> str: ...
    @overload
    def team_roster(self, **params: Unpack[YahooSportsTeamRosterDefaultParams]) -> YahooSportsTeamRosterResponse: ...
    @overload
    def team_schedule(self, **params: Unpack[YahooSportsTeamScheduleStreamParams]) -> BinaryIO: ...
    @overload
    def team_schedule(self, **params: Unpack[YahooSportsTeamScheduleTextResponseParams]) -> str: ...
    @overload
    def team_schedule(self, **params: Unpack[YahooSportsTeamScheduleDefaultParams]) -> YahooSportsTeamScheduleResponse: ...
    @overload
    def tennis_rankings(self, **params: Unpack[YahooSportsTennisRankingsStreamParams]) -> BinaryIO: ...
    @overload
    def tennis_rankings(self, **params: Unpack[YahooSportsTennisRankingsTextResponseParams]) -> str: ...
    @overload
    def tennis_rankings(self, **params: Unpack[YahooSportsTennisRankingsDefaultParams]) -> YahooSportsTennisRankingsResponse: ...
    @overload
    def tennis_schedule(self, **params: Unpack[YahooSportsTennisScheduleStreamParams]) -> BinaryIO: ...
    @overload
    def tennis_schedule(self, **params: Unpack[YahooSportsTennisScheduleTextResponseParams]) -> str: ...
    @overload
    def tennis_schedule(self, **params: Unpack[YahooSportsTennisScheduleDefaultParams]) -> YahooSportsTennisScheduleResponse: ...
    @overload
    def tennis_scoreboard(self, **params: Unpack[YahooSportsTennisScoreboardStreamParams]) -> BinaryIO: ...
    @overload
    def tennis_scoreboard(self, **params: Unpack[YahooSportsTennisScoreboardTextResponseParams]) -> str: ...
    @overload
    def tennis_scoreboard(self, **params: Unpack[YahooSportsTennisScoreboardDefaultParams]) -> YahooSportsTennisScoreboardResponse: ...
    @overload
    def topic_news(self, **params: Unpack[YahooSportsTopicNewsStreamParams]) -> BinaryIO: ...
    @overload
    def topic_news(self, **params: Unpack[YahooSportsTopicNewsTextResponseParams]) -> str: ...
    @overload
    def topic_news(self, **params: Unpack[YahooSportsTopicNewsDefaultParams]) -> YahooSportsTopicNewsResponse: ...
    @overload
    def video_headlines(self, **params: Unpack[YahooSportsVideoHeadlinesStreamParams]) -> BinaryIO: ...
    @overload
    def video_headlines(self, **params: Unpack[YahooSportsVideoHeadlinesTextResponseParams]) -> str: ...
    @overload
    def video_headlines(self, **params: Unpack[YahooSportsVideoHeadlinesDefaultParams]) -> YahooSportsVideoHeadlinesResponse: ...
    @overload
    def video_list_catalog(self, **params: Unpack[YahooSportsVideoListCatalogStreamParams]) -> BinaryIO: ...
    @overload
    def video_list_catalog(self, **params: Unpack[YahooSportsVideoListCatalogTextResponseParams]) -> str: ...
    @overload
    def video_list_catalog(self, **params: Unpack[YahooSportsVideoListCatalogDefaultParams]) -> YahooSportsVideoListCatalogResponse: ...
    @overload
    def watch_schedule(self, **params: Unpack[YahooSportsWatchScheduleStreamParams]) -> BinaryIO: ...
    @overload
    def watch_schedule(self, **params: Unpack[YahooSportsWatchScheduleTextResponseParams]) -> str: ...
    @overload
    def watch_schedule(self, **params: Unpack[YahooSportsWatchScheduleDefaultParams]) -> YahooSportsWatchScheduleResponse: ...

class AsyncYahooSportsClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncYahooSportsClient: ...
    yahoo_sports: _AsyncYahooSportsGroup
    @overload
    async def college_rankings(self, **params: Unpack[YahooSportsCollegeRankingsStreamParams]) -> BinaryIO: ...
    @overload
    async def college_rankings(self, **params: Unpack[YahooSportsCollegeRankingsTextResponseParams]) -> str: ...
    @overload
    async def college_rankings(self, **params: Unpack[YahooSportsCollegeRankingsDefaultParams]) -> YahooSportsCollegeRankingsResponse: ...
    @overload
    async def draft(self, **params: Unpack[YahooSportsDraftStreamParams]) -> BinaryIO: ...
    @overload
    async def draft(self, **params: Unpack[YahooSportsDraftTextResponseParams]) -> str: ...
    @overload
    async def draft(self, **params: Unpack[YahooSportsDraftDefaultParams]) -> YahooSportsDraftResponse: ...
    @overload
    async def dropdown_catalog(self, **params: Unpack[YahooSportsDropdownCatalogStreamParams]) -> BinaryIO: ...
    @overload
    async def dropdown_catalog(self, **params: Unpack[YahooSportsDropdownCatalogTextResponseParams]) -> str: ...
    @overload
    async def dropdown_catalog(self, **params: Unpack[YahooSportsDropdownCatalogDefaultParams]) -> YahooSportsDropdownCatalogResponse: ...
    @overload
    async def game(self, **params: Unpack[YahooSportsGameStreamParams]) -> BinaryIO: ...
    @overload
    async def game(self, **params: Unpack[YahooSportsGameTextResponseParams]) -> str: ...
    @overload
    async def game(self, **params: Unpack[YahooSportsGameDefaultParams]) -> YahooSportsGameResponse: ...
    @overload
    async def golf_leaderboard(self, **params: Unpack[YahooSportsGolfLeaderboardStreamParams]) -> BinaryIO: ...
    @overload
    async def golf_leaderboard(self, **params: Unpack[YahooSportsGolfLeaderboardTextResponseParams]) -> str: ...
    @overload
    async def golf_leaderboard(self, **params: Unpack[YahooSportsGolfLeaderboardDefaultParams]) -> YahooSportsGolfLeaderboardResponse: ...
    @overload
    async def golf_player(self, **params: Unpack[YahooSportsGolfPlayerStreamParams]) -> BinaryIO: ...
    @overload
    async def golf_player(self, **params: Unpack[YahooSportsGolfPlayerTextResponseParams]) -> str: ...
    @overload
    async def golf_player(self, **params: Unpack[YahooSportsGolfPlayerDefaultParams]) -> YahooSportsGolfPlayerResponse: ...
    @overload
    async def golf_player_news(self, **params: Unpack[YahooSportsGolfPlayerNewsStreamParams]) -> BinaryIO: ...
    @overload
    async def golf_player_news(self, **params: Unpack[YahooSportsGolfPlayerNewsTextResponseParams]) -> str: ...
    @overload
    async def golf_player_news(self, **params: Unpack[YahooSportsGolfPlayerNewsDefaultParams]) -> YahooSportsGolfPlayerNewsResponse: ...
    @overload
    async def golf_players(self, **params: Unpack[YahooSportsGolfPlayersStreamParams]) -> BinaryIO: ...
    @overload
    async def golf_players(self, **params: Unpack[YahooSportsGolfPlayersTextResponseParams]) -> str: ...
    @overload
    async def golf_players(self, **params: Unpack[YahooSportsGolfPlayersDefaultParams]) -> YahooSportsGolfPlayersResponse: ...
    @overload
    async def golf_schedule(self, **params: Unpack[YahooSportsGolfScheduleStreamParams]) -> BinaryIO: ...
    @overload
    async def golf_schedule(self, **params: Unpack[YahooSportsGolfScheduleTextResponseParams]) -> str: ...
    @overload
    async def golf_schedule(self, **params: Unpack[YahooSportsGolfScheduleDefaultParams]) -> YahooSportsGolfScheduleResponse: ...
    @overload
    async def home(self, **params: Unpack[YahooSportsHomeStreamParams]) -> BinaryIO: ...
    @overload
    async def home(self, **params: Unpack[YahooSportsHomeTextResponseParams]) -> str: ...
    @overload
    async def home(self, **params: Unpack[YahooSportsHomeDefaultParams]) -> YahooSportsHomeResponse: ...
    @overload
    async def injury_report(self, **params: Unpack[YahooSportsInjuryReportStreamParams]) -> BinaryIO: ...
    @overload
    async def injury_report(self, **params: Unpack[YahooSportsInjuryReportTextResponseParams]) -> str: ...
    @overload
    async def injury_report(self, **params: Unpack[YahooSportsInjuryReportDefaultParams]) -> YahooSportsInjuryReportResponse: ...
    @overload
    async def league_schedule(self, **params: Unpack[YahooSportsLeagueScheduleStreamParams]) -> BinaryIO: ...
    @overload
    async def league_schedule(self, **params: Unpack[YahooSportsLeagueScheduleTextResponseParams]) -> str: ...
    @overload
    async def league_schedule(self, **params: Unpack[YahooSportsLeagueScheduleDefaultParams]) -> YahooSportsLeagueScheduleResponse: ...
    @overload
    async def leagues(self, **params: Unpack[YahooSportsLeaguesStreamParams]) -> BinaryIO: ...
    @overload
    async def leagues(self, **params: Unpack[YahooSportsLeaguesTextResponseParams]) -> str: ...
    @overload
    async def leagues(self, **params: Unpack[YahooSportsLeaguesDefaultParams]) -> YahooSportsLeaguesResponse: ...
    @overload
    async def mma_fight_card(self, **params: Unpack[YahooSportsMmaFightCardStreamParams]) -> BinaryIO: ...
    @overload
    async def mma_fight_card(self, **params: Unpack[YahooSportsMmaFightCardTextResponseParams]) -> str: ...
    @overload
    async def mma_fight_card(self, **params: Unpack[YahooSportsMmaFightCardDefaultParams]) -> YahooSportsMmaFightCardResponse: ...
    @overload
    async def mma_schedule(self, **params: Unpack[YahooSportsMmaScheduleStreamParams]) -> BinaryIO: ...
    @overload
    async def mma_schedule(self, **params: Unpack[YahooSportsMmaScheduleTextResponseParams]) -> str: ...
    @overload
    async def mma_schedule(self, **params: Unpack[YahooSportsMmaScheduleDefaultParams]) -> YahooSportsMmaScheduleResponse: ...
    @overload
    async def more_news(self, **params: Unpack[YahooSportsMoreNewsStreamParams]) -> BinaryIO: ...
    @overload
    async def more_news(self, **params: Unpack[YahooSportsMoreNewsTextResponseParams]) -> str: ...
    @overload
    async def more_news(self, **params: Unpack[YahooSportsMoreNewsDefaultParams]) -> YahooSportsMoreNewsResponse: ...
    @overload
    async def motorsports_race(self, **params: Unpack[YahooSportsMotorsportsRaceStreamParams]) -> BinaryIO: ...
    @overload
    async def motorsports_race(self, **params: Unpack[YahooSportsMotorsportsRaceTextResponseParams]) -> str: ...
    @overload
    async def motorsports_race(self, **params: Unpack[YahooSportsMotorsportsRaceDefaultParams]) -> YahooSportsMotorsportsRaceResponse: ...
    @overload
    async def motorsports_schedule(self, **params: Unpack[YahooSportsMotorsportsScheduleStreamParams]) -> BinaryIO: ...
    @overload
    async def motorsports_schedule(self, **params: Unpack[YahooSportsMotorsportsScheduleTextResponseParams]) -> str: ...
    @overload
    async def motorsports_schedule(self, **params: Unpack[YahooSportsMotorsportsScheduleDefaultParams]) -> YahooSportsMotorsportsScheduleResponse: ...
    @overload
    async def navigation(self, **params: Unpack[YahooSportsNavigationStreamParams]) -> BinaryIO: ...
    @overload
    async def navigation(self, **params: Unpack[YahooSportsNavigationTextResponseParams]) -> str: ...
    @overload
    async def navigation(self, **params: Unpack[YahooSportsNavigationDefaultParams]) -> YahooSportsNavigationResponse: ...
    @overload
    async def network_catalog(self, **params: Unpack[YahooSportsNetworkCatalogStreamParams]) -> BinaryIO: ...
    @overload
    async def network_catalog(self, **params: Unpack[YahooSportsNetworkCatalogTextResponseParams]) -> str: ...
    @overload
    async def network_catalog(self, **params: Unpack[YahooSportsNetworkCatalogDefaultParams]) -> YahooSportsNetworkCatalogResponse: ...
    @overload
    async def news(self, **params: Unpack[YahooSportsNewsStreamParams]) -> BinaryIO: ...
    @overload
    async def news(self, **params: Unpack[YahooSportsNewsTextResponseParams]) -> str: ...
    @overload
    async def news(self, **params: Unpack[YahooSportsNewsDefaultParams]) -> YahooSportsNewsResponse: ...
    @overload
    async def newsletter_archive(self, **params: Unpack[YahooSportsNewsletterArchiveStreamParams]) -> BinaryIO: ...
    @overload
    async def newsletter_archive(self, **params: Unpack[YahooSportsNewsletterArchiveTextResponseParams]) -> str: ...
    @overload
    async def newsletter_archive(self, **params: Unpack[YahooSportsNewsletterArchiveDefaultParams]) -> YahooSportsNewsletterArchiveResponse: ...
    @overload
    async def newsletters(self, **params: Unpack[YahooSportsNewslettersStreamParams]) -> BinaryIO: ...
    @overload
    async def newsletters(self, **params: Unpack[YahooSportsNewslettersTextResponseParams]) -> str: ...
    @overload
    async def newsletters(self, **params: Unpack[YahooSportsNewslettersDefaultParams]) -> YahooSportsNewslettersResponse: ...
    @overload
    async def odds_featured(self, **params: Unpack[YahooSportsOddsFeaturedStreamParams]) -> BinaryIO: ...
    @overload
    async def odds_featured(self, **params: Unpack[YahooSportsOddsFeaturedTextResponseParams]) -> str: ...
    @overload
    async def odds_featured(self, **params: Unpack[YahooSportsOddsFeaturedDefaultParams]) -> YahooSportsOddsFeaturedResponse: ...
    @overload
    async def odds_game(self, **params: Unpack[YahooSportsOddsGameStreamParams]) -> BinaryIO: ...
    @overload
    async def odds_game(self, **params: Unpack[YahooSportsOddsGameTextResponseParams]) -> str: ...
    @overload
    async def odds_game(self, **params: Unpack[YahooSportsOddsGameDefaultParams]) -> YahooSportsOddsGameResponse: ...
    @overload
    async def odds_games(self, **params: Unpack[YahooSportsOddsGamesStreamParams]) -> BinaryIO: ...
    @overload
    async def odds_games(self, **params: Unpack[YahooSportsOddsGamesTextResponseParams]) -> str: ...
    @overload
    async def odds_games(self, **params: Unpack[YahooSportsOddsGamesDefaultParams]) -> YahooSportsOddsGamesResponse: ...
    @overload
    async def odds_trending(self, **params: Unpack[YahooSportsOddsTrendingStreamParams]) -> BinaryIO: ...
    @overload
    async def odds_trending(self, **params: Unpack[YahooSportsOddsTrendingTextResponseParams]) -> str: ...
    @overload
    async def odds_trending(self, **params: Unpack[YahooSportsOddsTrendingDefaultParams]) -> YahooSportsOddsTrendingResponse: ...
    @overload
    async def olympics_medals(self, **params: Unpack[YahooSportsOlympicsMedalsStreamParams]) -> BinaryIO: ...
    @overload
    async def olympics_medals(self, **params: Unpack[YahooSportsOlympicsMedalsTextResponseParams]) -> str: ...
    @overload
    async def olympics_medals(self, **params: Unpack[YahooSportsOlympicsMedalsDefaultParams]) -> YahooSportsOlympicsMedalsResponse: ...
    @overload
    async def player(self, **params: Unpack[YahooSportsPlayerStreamParams]) -> BinaryIO: ...
    @overload
    async def player(self, **params: Unpack[YahooSportsPlayerTextResponseParams]) -> str: ...
    @overload
    async def player(self, **params: Unpack[YahooSportsPlayerDefaultParams]) -> YahooSportsPlayerResponse: ...
    @overload
    async def player_search(self, **params: Unpack[YahooSportsPlayerSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def player_search(self, **params: Unpack[YahooSportsPlayerSearchTextResponseParams]) -> str: ...
    @overload
    async def player_search(self, **params: Unpack[YahooSportsPlayerSearchDefaultParams]) -> YahooSportsPlayerSearchResponse: ...
    @overload
    async def playoff_bracket(self, **params: Unpack[YahooSportsPlayoffBracketStreamParams]) -> BinaryIO: ...
    @overload
    async def playoff_bracket(self, **params: Unpack[YahooSportsPlayoffBracketTextResponseParams]) -> str: ...
    @overload
    async def playoff_bracket(self, **params: Unpack[YahooSportsPlayoffBracketDefaultParams]) -> YahooSportsPlayoffBracketResponse: ...
    @overload
    async def playoff_bracket_catalog(self, **params: Unpack[YahooSportsPlayoffBracketCatalogStreamParams]) -> BinaryIO: ...
    @overload
    async def playoff_bracket_catalog(self, **params: Unpack[YahooSportsPlayoffBracketCatalogTextResponseParams]) -> str: ...
    @overload
    async def playoff_bracket_catalog(self, **params: Unpack[YahooSportsPlayoffBracketCatalogDefaultParams]) -> YahooSportsPlayoffBracketCatalogResponse: ...
    @overload
    async def rss_catalog(self, **params: Unpack[YahooSportsRssCatalogStreamParams]) -> BinaryIO: ...
    @overload
    async def rss_catalog(self, **params: Unpack[YahooSportsRssCatalogTextResponseParams]) -> str: ...
    @overload
    async def rss_catalog(self, **params: Unpack[YahooSportsRssCatalogDefaultParams]) -> YahooSportsRssCatalogResponse: ...
    @overload
    async def rss_feed(self, **params: Unpack[YahooSportsRssFeedStreamParams]) -> BinaryIO: ...
    @overload
    async def rss_feed(self, **params: Unpack[YahooSportsRssFeedTextResponseParams]) -> str: ...
    @overload
    async def rss_feed(self, **params: Unpack[YahooSportsRssFeedDefaultParams]) -> YahooSportsRssFeedResponse: ...
    @overload
    async def schedule_catalog(self, **params: Unpack[YahooSportsScheduleCatalogStreamParams]) -> BinaryIO: ...
    @overload
    async def schedule_catalog(self, **params: Unpack[YahooSportsScheduleCatalogTextResponseParams]) -> str: ...
    @overload
    async def schedule_catalog(self, **params: Unpack[YahooSportsScheduleCatalogDefaultParams]) -> YahooSportsScheduleCatalogResponse: ...
    @overload
    async def scoreboard(self, **params: Unpack[YahooSportsScoreboardStreamParams]) -> BinaryIO: ...
    @overload
    async def scoreboard(self, **params: Unpack[YahooSportsScoreboardTextResponseParams]) -> str: ...
    @overload
    async def scoreboard(self, **params: Unpack[YahooSportsScoreboardDefaultParams]) -> YahooSportsScoreboardResponse: ...
    @overload
    async def section_stream(self, **params: Unpack[YahooSportsSectionStreamStreamParams]) -> BinaryIO: ...
    @overload
    async def section_stream(self, **params: Unpack[YahooSportsSectionStreamTextResponseParams]) -> str: ...
    @overload
    async def section_stream(self, **params: Unpack[YahooSportsSectionStreamDefaultParams]) -> YahooSportsSectionStreamResponse: ...
    @overload
    async def soccer_scoreboard(self, **params: Unpack[YahooSportsSoccerScoreboardStreamParams]) -> BinaryIO: ...
    @overload
    async def soccer_scoreboard(self, **params: Unpack[YahooSportsSoccerScoreboardTextResponseParams]) -> str: ...
    @overload
    async def soccer_scoreboard(self, **params: Unpack[YahooSportsSoccerScoreboardDefaultParams]) -> YahooSportsSoccerScoreboardResponse: ...
    @overload
    async def sportsbook_catalog(self, **params: Unpack[YahooSportsSportsbookCatalogStreamParams]) -> BinaryIO: ...
    @overload
    async def sportsbook_catalog(self, **params: Unpack[YahooSportsSportsbookCatalogTextResponseParams]) -> str: ...
    @overload
    async def sportsbook_catalog(self, **params: Unpack[YahooSportsSportsbookCatalogDefaultParams]) -> YahooSportsSportsbookCatalogResponse: ...
    @overload
    async def standings(self, **params: Unpack[YahooSportsStandingsStreamParams]) -> BinaryIO: ...
    @overload
    async def standings(self, **params: Unpack[YahooSportsStandingsTextResponseParams]) -> str: ...
    @overload
    async def standings(self, **params: Unpack[YahooSportsStandingsDefaultParams]) -> YahooSportsStandingsResponse: ...
    @overload
    async def stats(self, **params: Unpack[YahooSportsStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def stats(self, **params: Unpack[YahooSportsStatsTextResponseParams]) -> str: ...
    @overload
    async def stats(self, **params: Unpack[YahooSportsStatsDefaultParams]) -> YahooSportsStatsResponse: ...
    @overload
    async def stats_catalog(self, **params: Unpack[YahooSportsStatsCatalogStreamParams]) -> BinaryIO: ...
    @overload
    async def stats_catalog(self, **params: Unpack[YahooSportsStatsCatalogTextResponseParams]) -> str: ...
    @overload
    async def stats_catalog(self, **params: Unpack[YahooSportsStatsCatalogDefaultParams]) -> YahooSportsStatsCatalogResponse: ...
    @overload
    async def stats_discovery(self, **params: Unpack[YahooSportsStatsDiscoveryStreamParams]) -> BinaryIO: ...
    @overload
    async def stats_discovery(self, **params: Unpack[YahooSportsStatsDiscoveryTextResponseParams]) -> str: ...
    @overload
    async def stats_discovery(self, **params: Unpack[YahooSportsStatsDiscoveryDefaultParams]) -> YahooSportsStatsDiscoveryResponse: ...
    @overload
    async def team(self, **params: Unpack[YahooSportsTeamStreamParams]) -> BinaryIO: ...
    @overload
    async def team(self, **params: Unpack[YahooSportsTeamTextResponseParams]) -> str: ...
    @overload
    async def team(self, **params: Unpack[YahooSportsTeamDefaultParams]) -> YahooSportsTeamResponse: ...
    @overload
    async def team_roster(self, **params: Unpack[YahooSportsTeamRosterStreamParams]) -> BinaryIO: ...
    @overload
    async def team_roster(self, **params: Unpack[YahooSportsTeamRosterTextResponseParams]) -> str: ...
    @overload
    async def team_roster(self, **params: Unpack[YahooSportsTeamRosterDefaultParams]) -> YahooSportsTeamRosterResponse: ...
    @overload
    async def team_schedule(self, **params: Unpack[YahooSportsTeamScheduleStreamParams]) -> BinaryIO: ...
    @overload
    async def team_schedule(self, **params: Unpack[YahooSportsTeamScheduleTextResponseParams]) -> str: ...
    @overload
    async def team_schedule(self, **params: Unpack[YahooSportsTeamScheduleDefaultParams]) -> YahooSportsTeamScheduleResponse: ...
    @overload
    async def tennis_rankings(self, **params: Unpack[YahooSportsTennisRankingsStreamParams]) -> BinaryIO: ...
    @overload
    async def tennis_rankings(self, **params: Unpack[YahooSportsTennisRankingsTextResponseParams]) -> str: ...
    @overload
    async def tennis_rankings(self, **params: Unpack[YahooSportsTennisRankingsDefaultParams]) -> YahooSportsTennisRankingsResponse: ...
    @overload
    async def tennis_schedule(self, **params: Unpack[YahooSportsTennisScheduleStreamParams]) -> BinaryIO: ...
    @overload
    async def tennis_schedule(self, **params: Unpack[YahooSportsTennisScheduleTextResponseParams]) -> str: ...
    @overload
    async def tennis_schedule(self, **params: Unpack[YahooSportsTennisScheduleDefaultParams]) -> YahooSportsTennisScheduleResponse: ...
    @overload
    async def tennis_scoreboard(self, **params: Unpack[YahooSportsTennisScoreboardStreamParams]) -> BinaryIO: ...
    @overload
    async def tennis_scoreboard(self, **params: Unpack[YahooSportsTennisScoreboardTextResponseParams]) -> str: ...
    @overload
    async def tennis_scoreboard(self, **params: Unpack[YahooSportsTennisScoreboardDefaultParams]) -> YahooSportsTennisScoreboardResponse: ...
    @overload
    async def topic_news(self, **params: Unpack[YahooSportsTopicNewsStreamParams]) -> BinaryIO: ...
    @overload
    async def topic_news(self, **params: Unpack[YahooSportsTopicNewsTextResponseParams]) -> str: ...
    @overload
    async def topic_news(self, **params: Unpack[YahooSportsTopicNewsDefaultParams]) -> YahooSportsTopicNewsResponse: ...
    @overload
    async def video_headlines(self, **params: Unpack[YahooSportsVideoHeadlinesStreamParams]) -> BinaryIO: ...
    @overload
    async def video_headlines(self, **params: Unpack[YahooSportsVideoHeadlinesTextResponseParams]) -> str: ...
    @overload
    async def video_headlines(self, **params: Unpack[YahooSportsVideoHeadlinesDefaultParams]) -> YahooSportsVideoHeadlinesResponse: ...
    @overload
    async def video_list_catalog(self, **params: Unpack[YahooSportsVideoListCatalogStreamParams]) -> BinaryIO: ...
    @overload
    async def video_list_catalog(self, **params: Unpack[YahooSportsVideoListCatalogTextResponseParams]) -> str: ...
    @overload
    async def video_list_catalog(self, **params: Unpack[YahooSportsVideoListCatalogDefaultParams]) -> YahooSportsVideoListCatalogResponse: ...
    @overload
    async def watch_schedule(self, **params: Unpack[YahooSportsWatchScheduleStreamParams]) -> BinaryIO: ...
    @overload
    async def watch_schedule(self, **params: Unpack[YahooSportsWatchScheduleTextResponseParams]) -> str: ...
    @overload
    async def watch_schedule(self, **params: Unpack[YahooSportsWatchScheduleDefaultParams]) -> YahooSportsWatchScheduleResponse: ...

class _AsyncYahooSportsGroup:
    @overload
    async def college_rankings(self, **params: Unpack[YahooSportsCollegeRankingsStreamParams]) -> BinaryIO: ...
    @overload
    async def college_rankings(self, **params: Unpack[YahooSportsCollegeRankingsTextResponseParams]) -> str: ...
    @overload
    async def college_rankings(self, **params: Unpack[YahooSportsCollegeRankingsDefaultParams]) -> YahooSportsCollegeRankingsResponse: ...
    @overload
    async def draft(self, **params: Unpack[YahooSportsDraftStreamParams]) -> BinaryIO: ...
    @overload
    async def draft(self, **params: Unpack[YahooSportsDraftTextResponseParams]) -> str: ...
    @overload
    async def draft(self, **params: Unpack[YahooSportsDraftDefaultParams]) -> YahooSportsDraftResponse: ...
    @overload
    async def dropdown_catalog(self, **params: Unpack[YahooSportsDropdownCatalogStreamParams]) -> BinaryIO: ...
    @overload
    async def dropdown_catalog(self, **params: Unpack[YahooSportsDropdownCatalogTextResponseParams]) -> str: ...
    @overload
    async def dropdown_catalog(self, **params: Unpack[YahooSportsDropdownCatalogDefaultParams]) -> YahooSportsDropdownCatalogResponse: ...
    @overload
    async def game(self, **params: Unpack[YahooSportsGameStreamParams]) -> BinaryIO: ...
    @overload
    async def game(self, **params: Unpack[YahooSportsGameTextResponseParams]) -> str: ...
    @overload
    async def game(self, **params: Unpack[YahooSportsGameDefaultParams]) -> YahooSportsGameResponse: ...
    @overload
    async def golf_leaderboard(self, **params: Unpack[YahooSportsGolfLeaderboardStreamParams]) -> BinaryIO: ...
    @overload
    async def golf_leaderboard(self, **params: Unpack[YahooSportsGolfLeaderboardTextResponseParams]) -> str: ...
    @overload
    async def golf_leaderboard(self, **params: Unpack[YahooSportsGolfLeaderboardDefaultParams]) -> YahooSportsGolfLeaderboardResponse: ...
    @overload
    async def golf_player(self, **params: Unpack[YahooSportsGolfPlayerStreamParams]) -> BinaryIO: ...
    @overload
    async def golf_player(self, **params: Unpack[YahooSportsGolfPlayerTextResponseParams]) -> str: ...
    @overload
    async def golf_player(self, **params: Unpack[YahooSportsGolfPlayerDefaultParams]) -> YahooSportsGolfPlayerResponse: ...
    @overload
    async def golf_player_news(self, **params: Unpack[YahooSportsGolfPlayerNewsStreamParams]) -> BinaryIO: ...
    @overload
    async def golf_player_news(self, **params: Unpack[YahooSportsGolfPlayerNewsTextResponseParams]) -> str: ...
    @overload
    async def golf_player_news(self, **params: Unpack[YahooSportsGolfPlayerNewsDefaultParams]) -> YahooSportsGolfPlayerNewsResponse: ...
    @overload
    async def golf_players(self, **params: Unpack[YahooSportsGolfPlayersStreamParams]) -> BinaryIO: ...
    @overload
    async def golf_players(self, **params: Unpack[YahooSportsGolfPlayersTextResponseParams]) -> str: ...
    @overload
    async def golf_players(self, **params: Unpack[YahooSportsGolfPlayersDefaultParams]) -> YahooSportsGolfPlayersResponse: ...
    @overload
    async def golf_schedule(self, **params: Unpack[YahooSportsGolfScheduleStreamParams]) -> BinaryIO: ...
    @overload
    async def golf_schedule(self, **params: Unpack[YahooSportsGolfScheduleTextResponseParams]) -> str: ...
    @overload
    async def golf_schedule(self, **params: Unpack[YahooSportsGolfScheduleDefaultParams]) -> YahooSportsGolfScheduleResponse: ...
    @overload
    async def home(self, **params: Unpack[YahooSportsHomeStreamParams]) -> BinaryIO: ...
    @overload
    async def home(self, **params: Unpack[YahooSportsHomeTextResponseParams]) -> str: ...
    @overload
    async def home(self, **params: Unpack[YahooSportsHomeDefaultParams]) -> YahooSportsHomeResponse: ...
    @overload
    async def injury_report(self, **params: Unpack[YahooSportsInjuryReportStreamParams]) -> BinaryIO: ...
    @overload
    async def injury_report(self, **params: Unpack[YahooSportsInjuryReportTextResponseParams]) -> str: ...
    @overload
    async def injury_report(self, **params: Unpack[YahooSportsInjuryReportDefaultParams]) -> YahooSportsInjuryReportResponse: ...
    @overload
    async def league_schedule(self, **params: Unpack[YahooSportsLeagueScheduleStreamParams]) -> BinaryIO: ...
    @overload
    async def league_schedule(self, **params: Unpack[YahooSportsLeagueScheduleTextResponseParams]) -> str: ...
    @overload
    async def league_schedule(self, **params: Unpack[YahooSportsLeagueScheduleDefaultParams]) -> YahooSportsLeagueScheduleResponse: ...
    @overload
    async def leagues(self, **params: Unpack[YahooSportsLeaguesStreamParams]) -> BinaryIO: ...
    @overload
    async def leagues(self, **params: Unpack[YahooSportsLeaguesTextResponseParams]) -> str: ...
    @overload
    async def leagues(self, **params: Unpack[YahooSportsLeaguesDefaultParams]) -> YahooSportsLeaguesResponse: ...
    @overload
    async def mma_fight_card(self, **params: Unpack[YahooSportsMmaFightCardStreamParams]) -> BinaryIO: ...
    @overload
    async def mma_fight_card(self, **params: Unpack[YahooSportsMmaFightCardTextResponseParams]) -> str: ...
    @overload
    async def mma_fight_card(self, **params: Unpack[YahooSportsMmaFightCardDefaultParams]) -> YahooSportsMmaFightCardResponse: ...
    @overload
    async def mma_schedule(self, **params: Unpack[YahooSportsMmaScheduleStreamParams]) -> BinaryIO: ...
    @overload
    async def mma_schedule(self, **params: Unpack[YahooSportsMmaScheduleTextResponseParams]) -> str: ...
    @overload
    async def mma_schedule(self, **params: Unpack[YahooSportsMmaScheduleDefaultParams]) -> YahooSportsMmaScheduleResponse: ...
    @overload
    async def more_news(self, **params: Unpack[YahooSportsMoreNewsStreamParams]) -> BinaryIO: ...
    @overload
    async def more_news(self, **params: Unpack[YahooSportsMoreNewsTextResponseParams]) -> str: ...
    @overload
    async def more_news(self, **params: Unpack[YahooSportsMoreNewsDefaultParams]) -> YahooSportsMoreNewsResponse: ...
    @overload
    async def motorsports_race(self, **params: Unpack[YahooSportsMotorsportsRaceStreamParams]) -> BinaryIO: ...
    @overload
    async def motorsports_race(self, **params: Unpack[YahooSportsMotorsportsRaceTextResponseParams]) -> str: ...
    @overload
    async def motorsports_race(self, **params: Unpack[YahooSportsMotorsportsRaceDefaultParams]) -> YahooSportsMotorsportsRaceResponse: ...
    @overload
    async def motorsports_schedule(self, **params: Unpack[YahooSportsMotorsportsScheduleStreamParams]) -> BinaryIO: ...
    @overload
    async def motorsports_schedule(self, **params: Unpack[YahooSportsMotorsportsScheduleTextResponseParams]) -> str: ...
    @overload
    async def motorsports_schedule(self, **params: Unpack[YahooSportsMotorsportsScheduleDefaultParams]) -> YahooSportsMotorsportsScheduleResponse: ...
    @overload
    async def navigation(self, **params: Unpack[YahooSportsNavigationStreamParams]) -> BinaryIO: ...
    @overload
    async def navigation(self, **params: Unpack[YahooSportsNavigationTextResponseParams]) -> str: ...
    @overload
    async def navigation(self, **params: Unpack[YahooSportsNavigationDefaultParams]) -> YahooSportsNavigationResponse: ...
    @overload
    async def network_catalog(self, **params: Unpack[YahooSportsNetworkCatalogStreamParams]) -> BinaryIO: ...
    @overload
    async def network_catalog(self, **params: Unpack[YahooSportsNetworkCatalogTextResponseParams]) -> str: ...
    @overload
    async def network_catalog(self, **params: Unpack[YahooSportsNetworkCatalogDefaultParams]) -> YahooSportsNetworkCatalogResponse: ...
    @overload
    async def news(self, **params: Unpack[YahooSportsNewsStreamParams]) -> BinaryIO: ...
    @overload
    async def news(self, **params: Unpack[YahooSportsNewsTextResponseParams]) -> str: ...
    @overload
    async def news(self, **params: Unpack[YahooSportsNewsDefaultParams]) -> YahooSportsNewsResponse: ...
    @overload
    async def newsletter_archive(self, **params: Unpack[YahooSportsNewsletterArchiveStreamParams]) -> BinaryIO: ...
    @overload
    async def newsletter_archive(self, **params: Unpack[YahooSportsNewsletterArchiveTextResponseParams]) -> str: ...
    @overload
    async def newsletter_archive(self, **params: Unpack[YahooSportsNewsletterArchiveDefaultParams]) -> YahooSportsNewsletterArchiveResponse: ...
    @overload
    async def newsletters(self, **params: Unpack[YahooSportsNewslettersStreamParams]) -> BinaryIO: ...
    @overload
    async def newsletters(self, **params: Unpack[YahooSportsNewslettersTextResponseParams]) -> str: ...
    @overload
    async def newsletters(self, **params: Unpack[YahooSportsNewslettersDefaultParams]) -> YahooSportsNewslettersResponse: ...
    @overload
    async def odds_featured(self, **params: Unpack[YahooSportsOddsFeaturedStreamParams]) -> BinaryIO: ...
    @overload
    async def odds_featured(self, **params: Unpack[YahooSportsOddsFeaturedTextResponseParams]) -> str: ...
    @overload
    async def odds_featured(self, **params: Unpack[YahooSportsOddsFeaturedDefaultParams]) -> YahooSportsOddsFeaturedResponse: ...
    @overload
    async def odds_game(self, **params: Unpack[YahooSportsOddsGameStreamParams]) -> BinaryIO: ...
    @overload
    async def odds_game(self, **params: Unpack[YahooSportsOddsGameTextResponseParams]) -> str: ...
    @overload
    async def odds_game(self, **params: Unpack[YahooSportsOddsGameDefaultParams]) -> YahooSportsOddsGameResponse: ...
    @overload
    async def odds_games(self, **params: Unpack[YahooSportsOddsGamesStreamParams]) -> BinaryIO: ...
    @overload
    async def odds_games(self, **params: Unpack[YahooSportsOddsGamesTextResponseParams]) -> str: ...
    @overload
    async def odds_games(self, **params: Unpack[YahooSportsOddsGamesDefaultParams]) -> YahooSportsOddsGamesResponse: ...
    @overload
    async def odds_trending(self, **params: Unpack[YahooSportsOddsTrendingStreamParams]) -> BinaryIO: ...
    @overload
    async def odds_trending(self, **params: Unpack[YahooSportsOddsTrendingTextResponseParams]) -> str: ...
    @overload
    async def odds_trending(self, **params: Unpack[YahooSportsOddsTrendingDefaultParams]) -> YahooSportsOddsTrendingResponse: ...
    @overload
    async def olympics_medals(self, **params: Unpack[YahooSportsOlympicsMedalsStreamParams]) -> BinaryIO: ...
    @overload
    async def olympics_medals(self, **params: Unpack[YahooSportsOlympicsMedalsTextResponseParams]) -> str: ...
    @overload
    async def olympics_medals(self, **params: Unpack[YahooSportsOlympicsMedalsDefaultParams]) -> YahooSportsOlympicsMedalsResponse: ...
    @overload
    async def player(self, **params: Unpack[YahooSportsPlayerStreamParams]) -> BinaryIO: ...
    @overload
    async def player(self, **params: Unpack[YahooSportsPlayerTextResponseParams]) -> str: ...
    @overload
    async def player(self, **params: Unpack[YahooSportsPlayerDefaultParams]) -> YahooSportsPlayerResponse: ...
    @overload
    async def player_search(self, **params: Unpack[YahooSportsPlayerSearchStreamParams]) -> BinaryIO: ...
    @overload
    async def player_search(self, **params: Unpack[YahooSportsPlayerSearchTextResponseParams]) -> str: ...
    @overload
    async def player_search(self, **params: Unpack[YahooSportsPlayerSearchDefaultParams]) -> YahooSportsPlayerSearchResponse: ...
    @overload
    async def playoff_bracket(self, **params: Unpack[YahooSportsPlayoffBracketStreamParams]) -> BinaryIO: ...
    @overload
    async def playoff_bracket(self, **params: Unpack[YahooSportsPlayoffBracketTextResponseParams]) -> str: ...
    @overload
    async def playoff_bracket(self, **params: Unpack[YahooSportsPlayoffBracketDefaultParams]) -> YahooSportsPlayoffBracketResponse: ...
    @overload
    async def playoff_bracket_catalog(self, **params: Unpack[YahooSportsPlayoffBracketCatalogStreamParams]) -> BinaryIO: ...
    @overload
    async def playoff_bracket_catalog(self, **params: Unpack[YahooSportsPlayoffBracketCatalogTextResponseParams]) -> str: ...
    @overload
    async def playoff_bracket_catalog(self, **params: Unpack[YahooSportsPlayoffBracketCatalogDefaultParams]) -> YahooSportsPlayoffBracketCatalogResponse: ...
    @overload
    async def rss_catalog(self, **params: Unpack[YahooSportsRssCatalogStreamParams]) -> BinaryIO: ...
    @overload
    async def rss_catalog(self, **params: Unpack[YahooSportsRssCatalogTextResponseParams]) -> str: ...
    @overload
    async def rss_catalog(self, **params: Unpack[YahooSportsRssCatalogDefaultParams]) -> YahooSportsRssCatalogResponse: ...
    @overload
    async def rss_feed(self, **params: Unpack[YahooSportsRssFeedStreamParams]) -> BinaryIO: ...
    @overload
    async def rss_feed(self, **params: Unpack[YahooSportsRssFeedTextResponseParams]) -> str: ...
    @overload
    async def rss_feed(self, **params: Unpack[YahooSportsRssFeedDefaultParams]) -> YahooSportsRssFeedResponse: ...
    @overload
    async def schedule_catalog(self, **params: Unpack[YahooSportsScheduleCatalogStreamParams]) -> BinaryIO: ...
    @overload
    async def schedule_catalog(self, **params: Unpack[YahooSportsScheduleCatalogTextResponseParams]) -> str: ...
    @overload
    async def schedule_catalog(self, **params: Unpack[YahooSportsScheduleCatalogDefaultParams]) -> YahooSportsScheduleCatalogResponse: ...
    @overload
    async def scoreboard(self, **params: Unpack[YahooSportsScoreboardStreamParams]) -> BinaryIO: ...
    @overload
    async def scoreboard(self, **params: Unpack[YahooSportsScoreboardTextResponseParams]) -> str: ...
    @overload
    async def scoreboard(self, **params: Unpack[YahooSportsScoreboardDefaultParams]) -> YahooSportsScoreboardResponse: ...
    @overload
    async def section_stream(self, **params: Unpack[YahooSportsSectionStreamStreamParams]) -> BinaryIO: ...
    @overload
    async def section_stream(self, **params: Unpack[YahooSportsSectionStreamTextResponseParams]) -> str: ...
    @overload
    async def section_stream(self, **params: Unpack[YahooSportsSectionStreamDefaultParams]) -> YahooSportsSectionStreamResponse: ...
    @overload
    async def soccer_scoreboard(self, **params: Unpack[YahooSportsSoccerScoreboardStreamParams]) -> BinaryIO: ...
    @overload
    async def soccer_scoreboard(self, **params: Unpack[YahooSportsSoccerScoreboardTextResponseParams]) -> str: ...
    @overload
    async def soccer_scoreboard(self, **params: Unpack[YahooSportsSoccerScoreboardDefaultParams]) -> YahooSportsSoccerScoreboardResponse: ...
    @overload
    async def sportsbook_catalog(self, **params: Unpack[YahooSportsSportsbookCatalogStreamParams]) -> BinaryIO: ...
    @overload
    async def sportsbook_catalog(self, **params: Unpack[YahooSportsSportsbookCatalogTextResponseParams]) -> str: ...
    @overload
    async def sportsbook_catalog(self, **params: Unpack[YahooSportsSportsbookCatalogDefaultParams]) -> YahooSportsSportsbookCatalogResponse: ...
    @overload
    async def standings(self, **params: Unpack[YahooSportsStandingsStreamParams]) -> BinaryIO: ...
    @overload
    async def standings(self, **params: Unpack[YahooSportsStandingsTextResponseParams]) -> str: ...
    @overload
    async def standings(self, **params: Unpack[YahooSportsStandingsDefaultParams]) -> YahooSportsStandingsResponse: ...
    @overload
    async def stats(self, **params: Unpack[YahooSportsStatsStreamParams]) -> BinaryIO: ...
    @overload
    async def stats(self, **params: Unpack[YahooSportsStatsTextResponseParams]) -> str: ...
    @overload
    async def stats(self, **params: Unpack[YahooSportsStatsDefaultParams]) -> YahooSportsStatsResponse: ...
    @overload
    async def stats_catalog(self, **params: Unpack[YahooSportsStatsCatalogStreamParams]) -> BinaryIO: ...
    @overload
    async def stats_catalog(self, **params: Unpack[YahooSportsStatsCatalogTextResponseParams]) -> str: ...
    @overload
    async def stats_catalog(self, **params: Unpack[YahooSportsStatsCatalogDefaultParams]) -> YahooSportsStatsCatalogResponse: ...
    @overload
    async def stats_discovery(self, **params: Unpack[YahooSportsStatsDiscoveryStreamParams]) -> BinaryIO: ...
    @overload
    async def stats_discovery(self, **params: Unpack[YahooSportsStatsDiscoveryTextResponseParams]) -> str: ...
    @overload
    async def stats_discovery(self, **params: Unpack[YahooSportsStatsDiscoveryDefaultParams]) -> YahooSportsStatsDiscoveryResponse: ...
    @overload
    async def team(self, **params: Unpack[YahooSportsTeamStreamParams]) -> BinaryIO: ...
    @overload
    async def team(self, **params: Unpack[YahooSportsTeamTextResponseParams]) -> str: ...
    @overload
    async def team(self, **params: Unpack[YahooSportsTeamDefaultParams]) -> YahooSportsTeamResponse: ...
    @overload
    async def team_roster(self, **params: Unpack[YahooSportsTeamRosterStreamParams]) -> BinaryIO: ...
    @overload
    async def team_roster(self, **params: Unpack[YahooSportsTeamRosterTextResponseParams]) -> str: ...
    @overload
    async def team_roster(self, **params: Unpack[YahooSportsTeamRosterDefaultParams]) -> YahooSportsTeamRosterResponse: ...
    @overload
    async def team_schedule(self, **params: Unpack[YahooSportsTeamScheduleStreamParams]) -> BinaryIO: ...
    @overload
    async def team_schedule(self, **params: Unpack[YahooSportsTeamScheduleTextResponseParams]) -> str: ...
    @overload
    async def team_schedule(self, **params: Unpack[YahooSportsTeamScheduleDefaultParams]) -> YahooSportsTeamScheduleResponse: ...
    @overload
    async def tennis_rankings(self, **params: Unpack[YahooSportsTennisRankingsStreamParams]) -> BinaryIO: ...
    @overload
    async def tennis_rankings(self, **params: Unpack[YahooSportsTennisRankingsTextResponseParams]) -> str: ...
    @overload
    async def tennis_rankings(self, **params: Unpack[YahooSportsTennisRankingsDefaultParams]) -> YahooSportsTennisRankingsResponse: ...
    @overload
    async def tennis_schedule(self, **params: Unpack[YahooSportsTennisScheduleStreamParams]) -> BinaryIO: ...
    @overload
    async def tennis_schedule(self, **params: Unpack[YahooSportsTennisScheduleTextResponseParams]) -> str: ...
    @overload
    async def tennis_schedule(self, **params: Unpack[YahooSportsTennisScheduleDefaultParams]) -> YahooSportsTennisScheduleResponse: ...
    @overload
    async def tennis_scoreboard(self, **params: Unpack[YahooSportsTennisScoreboardStreamParams]) -> BinaryIO: ...
    @overload
    async def tennis_scoreboard(self, **params: Unpack[YahooSportsTennisScoreboardTextResponseParams]) -> str: ...
    @overload
    async def tennis_scoreboard(self, **params: Unpack[YahooSportsTennisScoreboardDefaultParams]) -> YahooSportsTennisScoreboardResponse: ...
    @overload
    async def topic_news(self, **params: Unpack[YahooSportsTopicNewsStreamParams]) -> BinaryIO: ...
    @overload
    async def topic_news(self, **params: Unpack[YahooSportsTopicNewsTextResponseParams]) -> str: ...
    @overload
    async def topic_news(self, **params: Unpack[YahooSportsTopicNewsDefaultParams]) -> YahooSportsTopicNewsResponse: ...
    @overload
    async def video_headlines(self, **params: Unpack[YahooSportsVideoHeadlinesStreamParams]) -> BinaryIO: ...
    @overload
    async def video_headlines(self, **params: Unpack[YahooSportsVideoHeadlinesTextResponseParams]) -> str: ...
    @overload
    async def video_headlines(self, **params: Unpack[YahooSportsVideoHeadlinesDefaultParams]) -> YahooSportsVideoHeadlinesResponse: ...
    @overload
    async def video_list_catalog(self, **params: Unpack[YahooSportsVideoListCatalogStreamParams]) -> BinaryIO: ...
    @overload
    async def video_list_catalog(self, **params: Unpack[YahooSportsVideoListCatalogTextResponseParams]) -> str: ...
    @overload
    async def video_list_catalog(self, **params: Unpack[YahooSportsVideoListCatalogDefaultParams]) -> YahooSportsVideoListCatalogResponse: ...
    @overload
    async def watch_schedule(self, **params: Unpack[YahooSportsWatchScheduleStreamParams]) -> BinaryIO: ...
    @overload
    async def watch_schedule(self, **params: Unpack[YahooSportsWatchScheduleTextResponseParams]) -> str: ...
    @overload
    async def watch_schedule(self, **params: Unpack[YahooSportsWatchScheduleDefaultParams]) -> YahooSportsWatchScheduleResponse: ...

YahooSportsCollegeRankingsDefaultParams = TypedDict('YahooSportsCollegeRankingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'league': Required[Literal['college-football', 'college-basketball', 'college-womens-basketball']],
    'poll_type': NotRequired[str],
    'date': NotRequired[str],
    'tz': NotRequired[str],
}, total=False)

YahooSportsCollegeRankingsTextResponseParams = TypedDict('YahooSportsCollegeRankingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'league': Required[Literal['college-football', 'college-basketball', 'college-womens-basketball']],
    'poll_type': NotRequired[str],
    'date': NotRequired[str],
    'tz': NotRequired[str],
}, total=False)

YahooSportsCollegeRankingsStreamParams = TypedDict('YahooSportsCollegeRankingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'league': Required[Literal['college-football', 'college-basketball', 'college-womens-basketball']],
    'poll_type': NotRequired[str],
    'date': NotRequired[str],
    'tz': NotRequired[str],
}, total=False)

YahooSportsDraftDefaultParams = TypedDict('YahooSportsDraftDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'league': Required[Literal['nfl', 'nba']],
    'view': NotRequired[Literal['results', 'mock', 'big-board', 'news']],
}, total=False)

YahooSportsDraftTextResponseParams = TypedDict('YahooSportsDraftTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'league': Required[Literal['nfl', 'nba']],
    'view': NotRequired[Literal['results', 'mock', 'big-board', 'news']],
}, total=False)

YahooSportsDraftStreamParams = TypedDict('YahooSportsDraftStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'league': Required[Literal['nfl', 'nba']],
    'view': NotRequired[Literal['results', 'mock', 'big-board', 'news']],
}, total=False)

YahooSportsDropdownCatalogDefaultParams = TypedDict('YahooSportsDropdownCatalogDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

YahooSportsDropdownCatalogTextResponseParams = TypedDict('YahooSportsDropdownCatalogTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

YahooSportsDropdownCatalogStreamParams = TypedDict('YahooSportsDropdownCatalogStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

YahooSportsGameDefaultParams = TypedDict('YahooSportsGameDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'league': Required[Literal['nfl', 'nba', 'wnba', 'mlb', 'nhl', 'college-football', 'college-basketball', 'college-womens-basketball', 'soccer', 'mls', 'premier-league', 'la-liga', 'serie-a', 'bundesliga', 'ligue-1', 'champions-league', 'nwsl', 'ligamx-apertura', 'ligamx-clausura', 'copa-america', 'club-world-cup', 'world-cup', 'concacaf-champions-cup', 'concacaf-gold-cup', 'concacaf-league', 'womens-world-cup', 'europa-league', 'euro-championship']],
    'game': NotRequired[str],
    'game_url': NotRequired[str],
}, total=False)

YahooSportsGameTextResponseParams = TypedDict('YahooSportsGameTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'league': Required[Literal['nfl', 'nba', 'wnba', 'mlb', 'nhl', 'college-football', 'college-basketball', 'college-womens-basketball', 'soccer', 'mls', 'premier-league', 'la-liga', 'serie-a', 'bundesliga', 'ligue-1', 'champions-league', 'nwsl', 'ligamx-apertura', 'ligamx-clausura', 'copa-america', 'club-world-cup', 'world-cup', 'concacaf-champions-cup', 'concacaf-gold-cup', 'concacaf-league', 'womens-world-cup', 'europa-league', 'euro-championship']],
    'game': NotRequired[str],
    'game_url': NotRequired[str],
}, total=False)

YahooSportsGameStreamParams = TypedDict('YahooSportsGameStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'league': Required[Literal['nfl', 'nba', 'wnba', 'mlb', 'nhl', 'college-football', 'college-basketball', 'college-womens-basketball', 'soccer', 'mls', 'premier-league', 'la-liga', 'serie-a', 'bundesliga', 'ligue-1', 'champions-league', 'nwsl', 'ligamx-apertura', 'ligamx-clausura', 'copa-america', 'club-world-cup', 'world-cup', 'concacaf-champions-cup', 'concacaf-gold-cup', 'concacaf-league', 'womens-world-cup', 'europa-league', 'euro-championship']],
    'game': NotRequired[str],
    'game_url': NotRequired[str],
}, total=False)

YahooSportsGolfLeaderboardDefaultParams = TypedDict('YahooSportsGolfLeaderboardDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'tournament': Required[str],
    'season': NotRequired[int],
}, total=False)

YahooSportsGolfLeaderboardTextResponseParams = TypedDict('YahooSportsGolfLeaderboardTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'tournament': Required[str],
    'season': NotRequired[int],
}, total=False)

YahooSportsGolfLeaderboardStreamParams = TypedDict('YahooSportsGolfLeaderboardStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'tournament': Required[str],
    'season': NotRequired[int],
}, total=False)

YahooSportsGolfPlayerDefaultParams = TypedDict('YahooSportsGolfPlayerDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'player_url': Required[str],
}, total=False)

YahooSportsGolfPlayerTextResponseParams = TypedDict('YahooSportsGolfPlayerTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'player_url': Required[str],
}, total=False)

YahooSportsGolfPlayerStreamParams = TypedDict('YahooSportsGolfPlayerStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'player_url': Required[str],
}, total=False)

YahooSportsGolfPlayerNewsDefaultParams = TypedDict('YahooSportsGolfPlayerNewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'player_url': Required[str],
    'mode': NotRequired[Literal['top', 'latest']],
    'cursor': NotRequired[str],
}, total=False)

YahooSportsGolfPlayerNewsTextResponseParams = TypedDict('YahooSportsGolfPlayerNewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'player_url': Required[str],
    'mode': NotRequired[Literal['top', 'latest']],
    'cursor': NotRequired[str],
}, total=False)

YahooSportsGolfPlayerNewsStreamParams = TypedDict('YahooSportsGolfPlayerNewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'player_url': Required[str],
    'mode': NotRequired[Literal['top', 'latest']],
    'cursor': NotRequired[str],
}, total=False)

YahooSportsGolfPlayersDefaultParams = TypedDict('YahooSportsGolfPlayersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

YahooSportsGolfPlayersTextResponseParams = TypedDict('YahooSportsGolfPlayersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

YahooSportsGolfPlayersStreamParams = TypedDict('YahooSportsGolfPlayersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

YahooSportsGolfScheduleDefaultParams = TypedDict('YahooSportsGolfScheduleDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'tour': Required[Literal['pga-tour', 'pga-european-tours', 'lpga-tour', 'champions-tour', 'european-tour', 'korn-ferry-tour']],
    'season': NotRequired[int],
}, total=False)

YahooSportsGolfScheduleTextResponseParams = TypedDict('YahooSportsGolfScheduleTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'tour': Required[Literal['pga-tour', 'pga-european-tours', 'lpga-tour', 'champions-tour', 'european-tour', 'korn-ferry-tour']],
    'season': NotRequired[int],
}, total=False)

YahooSportsGolfScheduleStreamParams = TypedDict('YahooSportsGolfScheduleStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'tour': Required[Literal['pga-tour', 'pga-european-tours', 'lpga-tour', 'champions-tour', 'european-tour', 'korn-ferry-tour']],
    'season': NotRequired[int],
}, total=False)

YahooSportsHomeDefaultParams = TypedDict('YahooSportsHomeDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

YahooSportsHomeTextResponseParams = TypedDict('YahooSportsHomeTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

YahooSportsHomeStreamParams = TypedDict('YahooSportsHomeStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

YahooSportsInjuryReportDefaultParams = TypedDict('YahooSportsInjuryReportDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'league': Required[Literal['nfl', 'nba', 'mlb', 'nhl']],
    'team_id': NotRequired[str],
}, total=False)

YahooSportsInjuryReportTextResponseParams = TypedDict('YahooSportsInjuryReportTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'league': Required[Literal['nfl', 'nba', 'mlb', 'nhl']],
    'team_id': NotRequired[str],
}, total=False)

YahooSportsInjuryReportStreamParams = TypedDict('YahooSportsInjuryReportStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'league': Required[Literal['nfl', 'nba', 'mlb', 'nhl']],
    'team_id': NotRequired[str],
}, total=False)

YahooSportsLeagueScheduleDefaultParams = TypedDict('YahooSportsLeagueScheduleDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'league': Required[Literal['nfl', 'nba', 'mlb', 'nhl', 'wnba', 'college-football', 'college-basketball', 'college-womens-basketball']],
    'season': NotRequired[int],
    'date': NotRequired[str],
    'week': NotRequired[int],
    'seasonPhase': NotRequired[Literal['PRESEASON', 'REGULAR_SEASON', 'POSTSEASON']],
    'leagueFilter': NotRequired[str],
}, total=False)

YahooSportsLeagueScheduleTextResponseParams = TypedDict('YahooSportsLeagueScheduleTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'league': Required[Literal['nfl', 'nba', 'mlb', 'nhl', 'wnba', 'college-football', 'college-basketball', 'college-womens-basketball']],
    'season': NotRequired[int],
    'date': NotRequired[str],
    'week': NotRequired[int],
    'seasonPhase': NotRequired[Literal['PRESEASON', 'REGULAR_SEASON', 'POSTSEASON']],
    'leagueFilter': NotRequired[str],
}, total=False)

YahooSportsLeagueScheduleStreamParams = TypedDict('YahooSportsLeagueScheduleStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'league': Required[Literal['nfl', 'nba', 'mlb', 'nhl', 'wnba', 'college-football', 'college-basketball', 'college-womens-basketball']],
    'season': NotRequired[int],
    'date': NotRequired[str],
    'week': NotRequired[int],
    'seasonPhase': NotRequired[Literal['PRESEASON', 'REGULAR_SEASON', 'POSTSEASON']],
    'leagueFilter': NotRequired[str],
}, total=False)

YahooSportsLeaguesDefaultParams = TypedDict('YahooSportsLeaguesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

YahooSportsLeaguesTextResponseParams = TypedDict('YahooSportsLeaguesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

YahooSportsLeaguesStreamParams = TypedDict('YahooSportsLeaguesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

YahooSportsMmaFightCardDefaultParams = TypedDict('YahooSportsMmaFightCardDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

YahooSportsMmaFightCardTextResponseParams = TypedDict('YahooSportsMmaFightCardTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

YahooSportsMmaFightCardStreamParams = TypedDict('YahooSportsMmaFightCardStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

YahooSportsMmaScheduleDefaultParams = TypedDict('YahooSportsMmaScheduleDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

YahooSportsMmaScheduleTextResponseParams = TypedDict('YahooSportsMmaScheduleTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

YahooSportsMmaScheduleStreamParams = TypedDict('YahooSportsMmaScheduleStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

YahooSportsMoreNewsDefaultParams = TypedDict('YahooSportsMoreNewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'page': NotRequired[int],
}, total=False)

YahooSportsMoreNewsTextResponseParams = TypedDict('YahooSportsMoreNewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'page': NotRequired[int],
}, total=False)

YahooSportsMoreNewsStreamParams = TypedDict('YahooSportsMoreNewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'page': NotRequired[int],
}, total=False)

YahooSportsMotorsportsRaceDefaultParams = TypedDict('YahooSportsMotorsportsRaceDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'series': Required[Literal['f1', 'nascar']],
    'race': Required[str],
}, total=False)

YahooSportsMotorsportsRaceTextResponseParams = TypedDict('YahooSportsMotorsportsRaceTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'series': Required[Literal['f1', 'nascar']],
    'race': Required[str],
}, total=False)

YahooSportsMotorsportsRaceStreamParams = TypedDict('YahooSportsMotorsportsRaceStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'series': Required[Literal['f1', 'nascar']],
    'race': Required[str],
}, total=False)

YahooSportsMotorsportsScheduleDefaultParams = TypedDict('YahooSportsMotorsportsScheduleDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'series': Required[Literal['f1', 'nascar']],
    'season': NotRequired[int],
}, total=False)

YahooSportsMotorsportsScheduleTextResponseParams = TypedDict('YahooSportsMotorsportsScheduleTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'series': Required[Literal['f1', 'nascar']],
    'season': NotRequired[int],
}, total=False)

YahooSportsMotorsportsScheduleStreamParams = TypedDict('YahooSportsMotorsportsScheduleStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'series': Required[Literal['f1', 'nascar']],
    'season': NotRequired[int],
}, total=False)

YahooSportsNavigationDefaultParams = TypedDict('YahooSportsNavigationDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'section_url': NotRequired[str],
}, total=False)

YahooSportsNavigationTextResponseParams = TypedDict('YahooSportsNavigationTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'section_url': NotRequired[str],
}, total=False)

YahooSportsNavigationStreamParams = TypedDict('YahooSportsNavigationStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'section_url': NotRequired[str],
}, total=False)

YahooSportsNetworkCatalogDefaultParams = TypedDict('YahooSportsNetworkCatalogDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

YahooSportsNetworkCatalogTextResponseParams = TypedDict('YahooSportsNetworkCatalogTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

YahooSportsNetworkCatalogStreamParams = TypedDict('YahooSportsNetworkCatalogStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

YahooSportsNewsDefaultParams = TypedDict('YahooSportsNewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'league': Required[Literal['nfl', 'nba', 'wnba', 'mlb', 'nhl', 'college-football', 'college-basketball', 'college-womens-basketball', 'soccer', 'mls', 'premier-league', 'la-liga', 'serie-a', 'bundesliga', 'ligue-1', 'champions-league', 'nwsl', 'ligamx-apertura', 'ligamx-clausura', 'copa-america', 'club-world-cup', 'world-cup', 'concacaf-champions-cup', 'concacaf-gold-cup', 'concacaf-league', 'womens-world-cup', 'europa-league', 'euro-championship']],
}, total=False)

YahooSportsNewsTextResponseParams = TypedDict('YahooSportsNewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'league': Required[Literal['nfl', 'nba', 'wnba', 'mlb', 'nhl', 'college-football', 'college-basketball', 'college-womens-basketball', 'soccer', 'mls', 'premier-league', 'la-liga', 'serie-a', 'bundesliga', 'ligue-1', 'champions-league', 'nwsl', 'ligamx-apertura', 'ligamx-clausura', 'copa-america', 'club-world-cup', 'world-cup', 'concacaf-champions-cup', 'concacaf-gold-cup', 'concacaf-league', 'womens-world-cup', 'europa-league', 'euro-championship']],
}, total=False)

YahooSportsNewsStreamParams = TypedDict('YahooSportsNewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'league': Required[Literal['nfl', 'nba', 'wnba', 'mlb', 'nhl', 'college-football', 'college-basketball', 'college-womens-basketball', 'soccer', 'mls', 'premier-league', 'la-liga', 'serie-a', 'bundesliga', 'ligue-1', 'champions-league', 'nwsl', 'ligamx-apertura', 'ligamx-clausura', 'copa-america', 'club-world-cup', 'world-cup', 'concacaf-champions-cup', 'concacaf-gold-cup', 'concacaf-league', 'womens-world-cup', 'europa-league', 'euro-championship']],
}, total=False)

YahooSportsNewsletterArchiveDefaultParams = TypedDict('YahooSportsNewsletterArchiveDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'newsletter': Required[str],
    'page': NotRequired[int],
}, total=False)

YahooSportsNewsletterArchiveTextResponseParams = TypedDict('YahooSportsNewsletterArchiveTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'newsletter': Required[str],
    'page': NotRequired[int],
}, total=False)

YahooSportsNewsletterArchiveStreamParams = TypedDict('YahooSportsNewsletterArchiveStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'newsletter': Required[str],
    'page': NotRequired[int],
}, total=False)

YahooSportsNewslettersDefaultParams = TypedDict('YahooSportsNewslettersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

YahooSportsNewslettersTextResponseParams = TypedDict('YahooSportsNewslettersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

YahooSportsNewslettersStreamParams = TypedDict('YahooSportsNewslettersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

YahooSportsOddsFeaturedDefaultParams = TypedDict('YahooSportsOddsFeaturedDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

YahooSportsOddsFeaturedTextResponseParams = TypedDict('YahooSportsOddsFeaturedTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

YahooSportsOddsFeaturedStreamParams = TypedDict('YahooSportsOddsFeaturedStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

YahooSportsOddsGameDefaultParams = TypedDict('YahooSportsOddsGameDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'game_id': Required[str],
    'tz': NotRequired[str],
}, total=False)

YahooSportsOddsGameTextResponseParams = TypedDict('YahooSportsOddsGameTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'game_id': Required[str],
    'tz': NotRequired[str],
}, total=False)

YahooSportsOddsGameStreamParams = TypedDict('YahooSportsOddsGameStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'game_id': Required[str],
    'tz': NotRequired[str],
}, total=False)

YahooSportsOddsGamesDefaultParams = TypedDict('YahooSportsOddsGamesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'league': Required[Literal['nfl', 'ncaaf', 'nba', 'mlb', 'nhl', 'ncaab', 'ncaaw', 'wnba', 'soccer.l.fbgb', 'soccer.l.fbchampions', 'soccer.l.mls', 'soccer.l.fbes', 'soccer.l.fbwcup', 'golf', 'ten']],
}, total=False)

YahooSportsOddsGamesTextResponseParams = TypedDict('YahooSportsOddsGamesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'league': Required[Literal['nfl', 'ncaaf', 'nba', 'mlb', 'nhl', 'ncaab', 'ncaaw', 'wnba', 'soccer.l.fbgb', 'soccer.l.fbchampions', 'soccer.l.mls', 'soccer.l.fbes', 'soccer.l.fbwcup', 'golf', 'ten']],
}, total=False)

YahooSportsOddsGamesStreamParams = TypedDict('YahooSportsOddsGamesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'league': Required[Literal['nfl', 'ncaaf', 'nba', 'mlb', 'nhl', 'ncaab', 'ncaaw', 'wnba', 'soccer.l.fbgb', 'soccer.l.fbchampions', 'soccer.l.mls', 'soccer.l.fbes', 'soccer.l.fbwcup', 'golf', 'ten']],
}, total=False)

YahooSportsOddsTrendingDefaultParams = TypedDict('YahooSportsOddsTrendingDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

YahooSportsOddsTrendingTextResponseParams = TypedDict('YahooSportsOddsTrendingTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

YahooSportsOddsTrendingStreamParams = TypedDict('YahooSportsOddsTrendingStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

YahooSportsOlympicsMedalsDefaultParams = TypedDict('YahooSportsOlympicsMedalsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

YahooSportsOlympicsMedalsTextResponseParams = TypedDict('YahooSportsOlympicsMedalsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

YahooSportsOlympicsMedalsStreamParams = TypedDict('YahooSportsOlympicsMedalsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

YahooSportsPlayerDefaultParams = TypedDict('YahooSportsPlayerDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'league': Required[Literal['nfl', 'nba', 'wnba', 'mlb', 'nhl', 'college-football', 'college-basketball', 'college-womens-basketball', 'soccer', 'mls', 'premier-league', 'la-liga', 'serie-a', 'bundesliga', 'ligue-1', 'champions-league', 'nwsl', 'ligamx-apertura', 'ligamx-clausura', 'copa-america', 'club-world-cup', 'world-cup', 'concacaf-champions-cup', 'concacaf-gold-cup', 'concacaf-league', 'womens-world-cup', 'europa-league', 'euro-championship']],
    'player': Required[str],
}, total=False)

YahooSportsPlayerTextResponseParams = TypedDict('YahooSportsPlayerTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'league': Required[Literal['nfl', 'nba', 'wnba', 'mlb', 'nhl', 'college-football', 'college-basketball', 'college-womens-basketball', 'soccer', 'mls', 'premier-league', 'la-liga', 'serie-a', 'bundesliga', 'ligue-1', 'champions-league', 'nwsl', 'ligamx-apertura', 'ligamx-clausura', 'copa-america', 'club-world-cup', 'world-cup', 'concacaf-champions-cup', 'concacaf-gold-cup', 'concacaf-league', 'womens-world-cup', 'europa-league', 'euro-championship']],
    'player': Required[str],
}, total=False)

YahooSportsPlayerStreamParams = TypedDict('YahooSportsPlayerStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'league': Required[Literal['nfl', 'nba', 'wnba', 'mlb', 'nhl', 'college-football', 'college-basketball', 'college-womens-basketball', 'soccer', 'mls', 'premier-league', 'la-liga', 'serie-a', 'bundesliga', 'ligue-1', 'champions-league', 'nwsl', 'ligamx-apertura', 'ligamx-clausura', 'copa-america', 'club-world-cup', 'world-cup', 'concacaf-champions-cup', 'concacaf-gold-cup', 'concacaf-league', 'womens-world-cup', 'europa-league', 'euro-championship']],
    'player': Required[str],
}, total=False)

YahooSportsPlayerSearchDefaultParams = TypedDict('YahooSportsPlayerSearchDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'league': Required[Literal['nfl', 'nba', 'mlb', 'golf']],
    'name': Required[str],
}, total=False)

YahooSportsPlayerSearchTextResponseParams = TypedDict('YahooSportsPlayerSearchTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'league': Required[Literal['nfl', 'nba', 'mlb', 'golf']],
    'name': Required[str],
}, total=False)

YahooSportsPlayerSearchStreamParams = TypedDict('YahooSportsPlayerSearchStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'league': Required[Literal['nfl', 'nba', 'mlb', 'golf']],
    'name': Required[str],
}, total=False)

YahooSportsPlayoffBracketDefaultParams = TypedDict('YahooSportsPlayoffBracketDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'league': Required[Literal['nfl', 'nba', 'mlb', 'wnba', 'college-football', 'college-basketball', 'college-womens-basketball']],
    'season': NotRequired[int],
}, total=False)

YahooSportsPlayoffBracketTextResponseParams = TypedDict('YahooSportsPlayoffBracketTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'league': Required[Literal['nfl', 'nba', 'mlb', 'wnba', 'college-football', 'college-basketball', 'college-womens-basketball']],
    'season': NotRequired[int],
}, total=False)

YahooSportsPlayoffBracketStreamParams = TypedDict('YahooSportsPlayoffBracketStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'league': Required[Literal['nfl', 'nba', 'mlb', 'wnba', 'college-football', 'college-basketball', 'college-womens-basketball']],
    'season': NotRequired[int],
}, total=False)

YahooSportsPlayoffBracketCatalogDefaultParams = TypedDict('YahooSportsPlayoffBracketCatalogDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'league': Required[Literal['nfl', 'nba', 'mlb', 'wnba', 'college-football', 'college-basketball', 'college-womens-basketball']],
}, total=False)

YahooSportsPlayoffBracketCatalogTextResponseParams = TypedDict('YahooSportsPlayoffBracketCatalogTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'league': Required[Literal['nfl', 'nba', 'mlb', 'wnba', 'college-football', 'college-basketball', 'college-womens-basketball']],
}, total=False)

YahooSportsPlayoffBracketCatalogStreamParams = TypedDict('YahooSportsPlayoffBracketCatalogStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'league': Required[Literal['nfl', 'nba', 'mlb', 'wnba', 'college-football', 'college-basketball', 'college-womens-basketball']],
}, total=False)

YahooSportsRssCatalogDefaultParams = TypedDict('YahooSportsRssCatalogDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

YahooSportsRssCatalogTextResponseParams = TypedDict('YahooSportsRssCatalogTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

YahooSportsRssCatalogStreamParams = TypedDict('YahooSportsRssCatalogStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

YahooSportsRssFeedDefaultParams = TypedDict('YahooSportsRssFeedDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'feed': Required[str],
}, total=False)

YahooSportsRssFeedTextResponseParams = TypedDict('YahooSportsRssFeedTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'feed': Required[str],
}, total=False)

YahooSportsRssFeedStreamParams = TypedDict('YahooSportsRssFeedStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'feed': Required[str],
}, total=False)

YahooSportsScheduleCatalogDefaultParams = TypedDict('YahooSportsScheduleCatalogDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'league': Required[Literal['nfl', 'nba', 'mlb', 'nhl', 'wnba', 'college-football', 'college-basketball', 'college-womens-basketball']],
}, total=False)

YahooSportsScheduleCatalogTextResponseParams = TypedDict('YahooSportsScheduleCatalogTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'league': Required[Literal['nfl', 'nba', 'mlb', 'nhl', 'wnba', 'college-football', 'college-basketball', 'college-womens-basketball']],
}, total=False)

YahooSportsScheduleCatalogStreamParams = TypedDict('YahooSportsScheduleCatalogStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'league': Required[Literal['nfl', 'nba', 'mlb', 'nhl', 'wnba', 'college-football', 'college-basketball', 'college-womens-basketball']],
}, total=False)

YahooSportsScoreboardDefaultParams = TypedDict('YahooSportsScoreboardDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'league': Required[Literal['nfl', 'nba', 'wnba', 'mlb', 'nhl', 'college-football', 'college-basketball', 'college-womens-basketball', 'soccer', 'mls', 'premier-league', 'la-liga', 'serie-a', 'bundesliga', 'ligue-1', 'champions-league', 'nwsl', 'ligamx-apertura', 'ligamx-clausura', 'copa-america', 'club-world-cup', 'world-cup', 'concacaf-champions-cup', 'concacaf-gold-cup', 'concacaf-league', 'womens-world-cup', 'europa-league', 'euro-championship']],
    'date': NotRequired[str],
    'month': NotRequired[int],
    'competition_id': NotRequired[str],
    'season': NotRequired[int],
}, total=False)

YahooSportsScoreboardTextResponseParams = TypedDict('YahooSportsScoreboardTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'league': Required[Literal['nfl', 'nba', 'wnba', 'mlb', 'nhl', 'college-football', 'college-basketball', 'college-womens-basketball', 'soccer', 'mls', 'premier-league', 'la-liga', 'serie-a', 'bundesliga', 'ligue-1', 'champions-league', 'nwsl', 'ligamx-apertura', 'ligamx-clausura', 'copa-america', 'club-world-cup', 'world-cup', 'concacaf-champions-cup', 'concacaf-gold-cup', 'concacaf-league', 'womens-world-cup', 'europa-league', 'euro-championship']],
    'date': NotRequired[str],
    'month': NotRequired[int],
    'competition_id': NotRequired[str],
    'season': NotRequired[int],
}, total=False)

YahooSportsScoreboardStreamParams = TypedDict('YahooSportsScoreboardStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'league': Required[Literal['nfl', 'nba', 'wnba', 'mlb', 'nhl', 'college-football', 'college-basketball', 'college-womens-basketball', 'soccer', 'mls', 'premier-league', 'la-liga', 'serie-a', 'bundesliga', 'ligue-1', 'champions-league', 'nwsl', 'ligamx-apertura', 'ligamx-clausura', 'copa-america', 'club-world-cup', 'world-cup', 'concacaf-champions-cup', 'concacaf-gold-cup', 'concacaf-league', 'womens-world-cup', 'europa-league', 'euro-championship']],
    'date': NotRequired[str],
    'month': NotRequired[int],
    'competition_id': NotRequired[str],
    'season': NotRequired[int],
}, total=False)

YahooSportsSectionStreamDefaultParams = TypedDict('YahooSportsSectionStreamDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'section_url': Required[str],
    'page_offset': NotRequired[int],
}, total=False)

YahooSportsSectionStreamTextResponseParams = TypedDict('YahooSportsSectionStreamTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'section_url': Required[str],
    'page_offset': NotRequired[int],
}, total=False)

YahooSportsSectionStreamStreamParams = TypedDict('YahooSportsSectionStreamStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'section_url': Required[str],
    'page_offset': NotRequired[int],
}, total=False)

YahooSportsSoccerScoreboardDefaultParams = TypedDict('YahooSportsSoccerScoreboardDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'date': NotRequired[str],
    'month': NotRequired[int],
    'competition_id': NotRequired[str],
}, total=False)

YahooSportsSoccerScoreboardTextResponseParams = TypedDict('YahooSportsSoccerScoreboardTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'date': NotRequired[str],
    'month': NotRequired[int],
    'competition_id': NotRequired[str],
}, total=False)

YahooSportsSoccerScoreboardStreamParams = TypedDict('YahooSportsSoccerScoreboardStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'date': NotRequired[str],
    'month': NotRequired[int],
    'competition_id': NotRequired[str],
}, total=False)

YahooSportsSportsbookCatalogDefaultParams = TypedDict('YahooSportsSportsbookCatalogDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

YahooSportsSportsbookCatalogTextResponseParams = TypedDict('YahooSportsSportsbookCatalogTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

YahooSportsSportsbookCatalogStreamParams = TypedDict('YahooSportsSportsbookCatalogStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

YahooSportsStandingsDefaultParams = TypedDict('YahooSportsStandingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'league': Required[Literal['nfl', 'nba', 'wnba', 'mlb', 'nhl', 'college-football', 'college-basketball', 'mls', 'premier-league', 'la-liga', 'serie-a', 'bundesliga', 'ligue-1', 'champions-league', 'nwsl', 'ligamx-apertura', 'ligamx-clausura', 'world-cup', 'europa-league']],
    'season': NotRequired[int],
}, total=False)

YahooSportsStandingsTextResponseParams = TypedDict('YahooSportsStandingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'league': Required[Literal['nfl', 'nba', 'wnba', 'mlb', 'nhl', 'college-football', 'college-basketball', 'mls', 'premier-league', 'la-liga', 'serie-a', 'bundesliga', 'ligue-1', 'champions-league', 'nwsl', 'ligamx-apertura', 'ligamx-clausura', 'world-cup', 'europa-league']],
    'season': NotRequired[int],
}, total=False)

YahooSportsStandingsStreamParams = TypedDict('YahooSportsStandingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'league': Required[Literal['nfl', 'nba', 'wnba', 'mlb', 'nhl', 'college-football', 'college-basketball', 'mls', 'premier-league', 'la-liga', 'serie-a', 'bundesliga', 'ligue-1', 'champions-league', 'nwsl', 'ligamx-apertura', 'ligamx-clausura', 'world-cup', 'europa-league']],
    'season': NotRequired[int],
}, total=False)

YahooSportsStatsDefaultParams = TypedDict('YahooSportsStatsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'league': Required[Literal['nfl', 'nba', 'mlb', 'nhl', 'wnba', 'college-football', 'college-basketball', 'mls', 'premier-league', 'la-liga', 'serie-a', 'bundesliga', 'ligue-1', 'ligamx-clausura', 'world-cup', 'concacaf-gold-cup', 'golf']],
    'pageType': NotRequired[Literal['individual', 'weekly', 'team']],
    'selectedTable': NotRequired[int],
    'qualified': NotRequired[bool],
    'leagueStructure': NotRequired[str],
    'positionIds': NotRequired[str],
    'cutTypeIds': NotRequired[str],
    'sortStatId': NotRequired[str],
    'week': NotRequired[int],
    'weekSeasonPhase': NotRequired[str],
}, total=False)

YahooSportsStatsTextResponseParams = TypedDict('YahooSportsStatsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'league': Required[Literal['nfl', 'nba', 'mlb', 'nhl', 'wnba', 'college-football', 'college-basketball', 'mls', 'premier-league', 'la-liga', 'serie-a', 'bundesliga', 'ligue-1', 'ligamx-clausura', 'world-cup', 'concacaf-gold-cup', 'golf']],
    'pageType': NotRequired[Literal['individual', 'weekly', 'team']],
    'selectedTable': NotRequired[int],
    'qualified': NotRequired[bool],
    'leagueStructure': NotRequired[str],
    'positionIds': NotRequired[str],
    'cutTypeIds': NotRequired[str],
    'sortStatId': NotRequired[str],
    'week': NotRequired[int],
    'weekSeasonPhase': NotRequired[str],
}, total=False)

YahooSportsStatsStreamParams = TypedDict('YahooSportsStatsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'league': Required[Literal['nfl', 'nba', 'mlb', 'nhl', 'wnba', 'college-football', 'college-basketball', 'mls', 'premier-league', 'la-liga', 'serie-a', 'bundesliga', 'ligue-1', 'ligamx-clausura', 'world-cup', 'concacaf-gold-cup', 'golf']],
    'pageType': NotRequired[Literal['individual', 'weekly', 'team']],
    'selectedTable': NotRequired[int],
    'qualified': NotRequired[bool],
    'leagueStructure': NotRequired[str],
    'positionIds': NotRequired[str],
    'cutTypeIds': NotRequired[str],
    'sortStatId': NotRequired[str],
    'week': NotRequired[int],
    'weekSeasonPhase': NotRequired[str],
}, total=False)

YahooSportsStatsCatalogDefaultParams = TypedDict('YahooSportsStatsCatalogDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

YahooSportsStatsCatalogTextResponseParams = TypedDict('YahooSportsStatsCatalogTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

YahooSportsStatsCatalogStreamParams = TypedDict('YahooSportsStatsCatalogStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

YahooSportsStatsDiscoveryDefaultParams = TypedDict('YahooSportsStatsDiscoveryDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'league': Required[Literal['nfl', 'nba', 'mlb', 'nhl', 'wnba', 'college-football', 'college-basketball', 'mls', 'premier-league', 'la-liga', 'serie-a', 'bundesliga', 'ligue-1', 'ligamx-clausura', 'world-cup', 'concacaf-gold-cup', 'golf']],
    'pageType': NotRequired[Literal['individual', 'weekly', 'team']],
}, total=False)

YahooSportsStatsDiscoveryTextResponseParams = TypedDict('YahooSportsStatsDiscoveryTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'league': Required[Literal['nfl', 'nba', 'mlb', 'nhl', 'wnba', 'college-football', 'college-basketball', 'mls', 'premier-league', 'la-liga', 'serie-a', 'bundesliga', 'ligue-1', 'ligamx-clausura', 'world-cup', 'concacaf-gold-cup', 'golf']],
    'pageType': NotRequired[Literal['individual', 'weekly', 'team']],
}, total=False)

YahooSportsStatsDiscoveryStreamParams = TypedDict('YahooSportsStatsDiscoveryStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'league': Required[Literal['nfl', 'nba', 'mlb', 'nhl', 'wnba', 'college-football', 'college-basketball', 'mls', 'premier-league', 'la-liga', 'serie-a', 'bundesliga', 'ligue-1', 'ligamx-clausura', 'world-cup', 'concacaf-gold-cup', 'golf']],
    'pageType': NotRequired[Literal['individual', 'weekly', 'team']],
}, total=False)

YahooSportsTeamDefaultParams = TypedDict('YahooSportsTeamDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'league': Required[Literal['nfl', 'nba', 'wnba', 'mlb', 'nhl', 'college-football', 'college-basketball', 'college-womens-basketball', 'soccer', 'mls', 'premier-league', 'la-liga', 'serie-a', 'bundesliga', 'ligue-1', 'champions-league', 'nwsl', 'ligamx-apertura', 'ligamx-clausura', 'copa-america', 'club-world-cup', 'world-cup', 'concacaf-champions-cup', 'concacaf-gold-cup', 'concacaf-league', 'womens-world-cup', 'europa-league', 'euro-championship']],
    'team': Required[str],
}, total=False)

YahooSportsTeamTextResponseParams = TypedDict('YahooSportsTeamTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'league': Required[Literal['nfl', 'nba', 'wnba', 'mlb', 'nhl', 'college-football', 'college-basketball', 'college-womens-basketball', 'soccer', 'mls', 'premier-league', 'la-liga', 'serie-a', 'bundesliga', 'ligue-1', 'champions-league', 'nwsl', 'ligamx-apertura', 'ligamx-clausura', 'copa-america', 'club-world-cup', 'world-cup', 'concacaf-champions-cup', 'concacaf-gold-cup', 'concacaf-league', 'womens-world-cup', 'europa-league', 'euro-championship']],
    'team': Required[str],
}, total=False)

YahooSportsTeamStreamParams = TypedDict('YahooSportsTeamStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'league': Required[Literal['nfl', 'nba', 'wnba', 'mlb', 'nhl', 'college-football', 'college-basketball', 'college-womens-basketball', 'soccer', 'mls', 'premier-league', 'la-liga', 'serie-a', 'bundesliga', 'ligue-1', 'champions-league', 'nwsl', 'ligamx-apertura', 'ligamx-clausura', 'copa-america', 'club-world-cup', 'world-cup', 'concacaf-champions-cup', 'concacaf-gold-cup', 'concacaf-league', 'womens-world-cup', 'europa-league', 'euro-championship']],
    'team': Required[str],
}, total=False)

YahooSportsTeamRosterDefaultParams = TypedDict('YahooSportsTeamRosterDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'league': Required[Literal['nfl', 'nba', 'wnba', 'mlb', 'nhl', 'college-football', 'college-basketball', 'college-womens-basketball', 'soccer', 'mls', 'premier-league', 'la-liga', 'serie-a', 'bundesliga', 'ligue-1', 'champions-league', 'nwsl', 'ligamx-apertura', 'ligamx-clausura', 'copa-america', 'club-world-cup', 'world-cup', 'concacaf-champions-cup', 'concacaf-gold-cup', 'concacaf-league', 'womens-world-cup', 'europa-league', 'euro-championship']],
    'team': Required[str],
}, total=False)

YahooSportsTeamRosterTextResponseParams = TypedDict('YahooSportsTeamRosterTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'league': Required[Literal['nfl', 'nba', 'wnba', 'mlb', 'nhl', 'college-football', 'college-basketball', 'college-womens-basketball', 'soccer', 'mls', 'premier-league', 'la-liga', 'serie-a', 'bundesliga', 'ligue-1', 'champions-league', 'nwsl', 'ligamx-apertura', 'ligamx-clausura', 'copa-america', 'club-world-cup', 'world-cup', 'concacaf-champions-cup', 'concacaf-gold-cup', 'concacaf-league', 'womens-world-cup', 'europa-league', 'euro-championship']],
    'team': Required[str],
}, total=False)

YahooSportsTeamRosterStreamParams = TypedDict('YahooSportsTeamRosterStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'league': Required[Literal['nfl', 'nba', 'wnba', 'mlb', 'nhl', 'college-football', 'college-basketball', 'college-womens-basketball', 'soccer', 'mls', 'premier-league', 'la-liga', 'serie-a', 'bundesliga', 'ligue-1', 'champions-league', 'nwsl', 'ligamx-apertura', 'ligamx-clausura', 'copa-america', 'club-world-cup', 'world-cup', 'concacaf-champions-cup', 'concacaf-gold-cup', 'concacaf-league', 'womens-world-cup', 'europa-league', 'euro-championship']],
    'team': Required[str],
}, total=False)

YahooSportsTeamScheduleDefaultParams = TypedDict('YahooSportsTeamScheduleDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'league': Required[Literal['nfl', 'nba', 'wnba', 'mlb', 'nhl', 'college-football', 'college-basketball', 'college-womens-basketball', 'soccer', 'mls', 'premier-league', 'la-liga', 'serie-a', 'bundesliga', 'ligue-1', 'champions-league', 'nwsl', 'ligamx-apertura', 'ligamx-clausura', 'copa-america', 'club-world-cup', 'world-cup', 'concacaf-champions-cup', 'concacaf-gold-cup', 'concacaf-league', 'womens-world-cup', 'europa-league', 'euro-championship']],
    'team': Required[str],
}, total=False)

YahooSportsTeamScheduleTextResponseParams = TypedDict('YahooSportsTeamScheduleTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'league': Required[Literal['nfl', 'nba', 'wnba', 'mlb', 'nhl', 'college-football', 'college-basketball', 'college-womens-basketball', 'soccer', 'mls', 'premier-league', 'la-liga', 'serie-a', 'bundesliga', 'ligue-1', 'champions-league', 'nwsl', 'ligamx-apertura', 'ligamx-clausura', 'copa-america', 'club-world-cup', 'world-cup', 'concacaf-champions-cup', 'concacaf-gold-cup', 'concacaf-league', 'womens-world-cup', 'europa-league', 'euro-championship']],
    'team': Required[str],
}, total=False)

YahooSportsTeamScheduleStreamParams = TypedDict('YahooSportsTeamScheduleStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'league': Required[Literal['nfl', 'nba', 'wnba', 'mlb', 'nhl', 'college-football', 'college-basketball', 'college-womens-basketball', 'soccer', 'mls', 'premier-league', 'la-liga', 'serie-a', 'bundesliga', 'ligue-1', 'champions-league', 'nwsl', 'ligamx-apertura', 'ligamx-clausura', 'copa-america', 'club-world-cup', 'world-cup', 'concacaf-champions-cup', 'concacaf-gold-cup', 'concacaf-league', 'womens-world-cup', 'europa-league', 'euro-championship']],
    'team': Required[str],
}, total=False)

YahooSportsTennisRankingsDefaultParams = TypedDict('YahooSportsTennisRankingsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'type': Required[Literal['mens-singles', 'womens-singles', 'mens-doubles', 'womens-doubles']],
}, total=False)

YahooSportsTennisRankingsTextResponseParams = TypedDict('YahooSportsTennisRankingsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'type': Required[Literal['mens-singles', 'womens-singles', 'mens-doubles', 'womens-doubles']],
}, total=False)

YahooSportsTennisRankingsStreamParams = TypedDict('YahooSportsTennisRankingsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'type': Required[Literal['mens-singles', 'womens-singles', 'mens-doubles', 'womens-doubles']],
}, total=False)

YahooSportsTennisScheduleDefaultParams = TypedDict('YahooSportsTennisScheduleDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

YahooSportsTennisScheduleTextResponseParams = TypedDict('YahooSportsTennisScheduleTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

YahooSportsTennisScheduleStreamParams = TypedDict('YahooSportsTennisScheduleStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

YahooSportsTennisScoreboardDefaultParams = TypedDict('YahooSportsTennisScoreboardDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

YahooSportsTennisScoreboardTextResponseParams = TypedDict('YahooSportsTennisScoreboardTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

YahooSportsTennisScoreboardStreamParams = TypedDict('YahooSportsTennisScoreboardStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

YahooSportsTopicNewsDefaultParams = TypedDict('YahooSportsTopicNewsDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'topic': NotRequired[str],
    'topic_url': NotRequired[str],
}, total=False)

YahooSportsTopicNewsTextResponseParams = TypedDict('YahooSportsTopicNewsTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'topic': NotRequired[str],
    'topic_url': NotRequired[str],
}, total=False)

YahooSportsTopicNewsStreamParams = TypedDict('YahooSportsTopicNewsStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'topic': NotRequired[str],
    'topic_url': NotRequired[str],
}, total=False)

YahooSportsVideoHeadlinesDefaultParams = TypedDict('YahooSportsVideoHeadlinesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'list_id': Required[str],
    'count': NotRequired[Literal['1', '6']],
}, total=False)

YahooSportsVideoHeadlinesTextResponseParams = TypedDict('YahooSportsVideoHeadlinesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'list_id': Required[str],
    'count': NotRequired[Literal['1', '6']],
}, total=False)

YahooSportsVideoHeadlinesStreamParams = TypedDict('YahooSportsVideoHeadlinesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'list_id': Required[str],
    'count': NotRequired[Literal['1', '6']],
}, total=False)

YahooSportsVideoListCatalogDefaultParams = TypedDict('YahooSportsVideoListCatalogDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

YahooSportsVideoListCatalogTextResponseParams = TypedDict('YahooSportsVideoListCatalogTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

YahooSportsVideoListCatalogStreamParams = TypedDict('YahooSportsVideoListCatalogStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)

YahooSportsWatchScheduleDefaultParams = TypedDict('YahooSportsWatchScheduleDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

YahooSportsWatchScheduleTextResponseParams = TypedDict('YahooSportsWatchScheduleTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

YahooSportsWatchScheduleStreamParams = TypedDict('YahooSportsWatchScheduleStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)
