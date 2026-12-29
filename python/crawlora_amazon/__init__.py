"""Typed Amazon client for the Crawlora hosted API."""

from .platform import AmazonClient, AsyncAmazonClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = AmazonClient
AsyncClient = AsyncAmazonClient
__version__ = '0.2.0'
DISPLAY_NAME = 'Amazon'
PLATFORM = 'amazon'
CONTRACT_REVISION = 'sha256:cb62b87feb9adfb530a31adf8d5cb49da94938bda2af00b39d0304704fb7b9ac'

__all__ = [
    "AmazonClient", "AsyncAmazonClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
