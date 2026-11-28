"""Typed Yahoo Sports client for the Crawlora hosted API."""

from .platform import YahooSportsClient, AsyncYahooSportsClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = YahooSportsClient
AsyncClient = AsyncYahooSportsClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Yahoo Sports'
PLATFORM = 'yahoo-sports'
CONTRACT_REVISION = 'sha256:68c31a885013016b34c3543e8d113520d2e4f81337556db13af8c5cce4d08e7f'

__all__ = [
    "YahooSportsClient", "AsyncYahooSportsClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
