from __future__ import annotations

from redis import Redis
from redis import from_url

from .config import REDIS_URL


def get_redis() -> Redis:
    # RESP2 for compatibility with Redis < 6 and some managed proxies.
    # socket_timeout=None allows BLPOP to block without raising socket timeouts.
    return from_url(REDIS_URL, decode_responses=True, protocol=2, socket_timeout=None)

