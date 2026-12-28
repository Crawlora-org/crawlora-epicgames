"""Typed Epic Games Store client for the Crawlora hosted API."""

from .platform import EpicGamesClient, AsyncEpicGamesClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = EpicGamesClient
AsyncClient = AsyncEpicGamesClient
__version__ = '0.1.0'
DISPLAY_NAME = 'Epic Games Store'
PLATFORM = 'epicgames'
CONTRACT_REVISION = '6173d79ccc431ffcfb76db944da2003093bd9899'

__all__ = [
    "EpicGamesClient", "AsyncEpicGamesClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
