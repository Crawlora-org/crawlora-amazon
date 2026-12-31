"""Typed Amazon client for the Crawlora hosted API."""

from .platform import AmazonClient, AsyncAmazonClient
from .client import CrawloraClientError, CrawloraError, CrawloraNetworkError, CrawloraServerError
from .operations import OPERATION_COUNT, OPERATION_IDS, PLATFORM

Client = AmazonClient
AsyncClient = AsyncAmazonClient
__version__ = '0.3.0'
DISPLAY_NAME = 'Amazon'
PLATFORM = 'amazon'
CONTRACT_REVISION = 'sha256:bf6cf094b2d94694fd49897c610e78cdcd44cb492ebd6fd3dbab9750909cc8c0'

__all__ = [
    "AmazonClient", "AsyncAmazonClient", "Client", "AsyncClient",
    "CrawloraError", "CrawloraClientError", "CrawloraServerError", "CrawloraNetworkError",
    "DISPLAY_NAME", "PLATFORM", "CONTRACT_REVISION", "OPERATION_COUNT", "OPERATION_IDS", "__version__",
]
