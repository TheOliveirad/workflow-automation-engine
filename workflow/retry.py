from __future__ import annotations

import random
import time
from typing import Callable, TypeVar

T = TypeVar("T")


class RetryableError(Exception):
    """Raised for transient errors worth retrying."""


def retry(
    fn: Callable[[], T],
    *,
    retries: int,
    backoff_base_s: float,
    backoff_max_s: float,
    is_retryable: Callable[[Exception], bool],
    on_retry: Callable[[int, Exception, float], None] | None = None,
) -> T:
    attempt = 0
    while True:
        try:
            return fn()
        except Exception as e:
            attempt += 1
            if attempt > retries or not is_retryable(e):
                raise
            # exponential backoff with jitter
            sleep_s = min(backoff_max_s, backoff_base_s * (2 ** (attempt - 1)))
            sleep_s = sleep_s * (0.7 + random.random() * 0.6)  # jitter 0.7–1.3x
            if on_retry:
                on_retry(attempt, e, sleep_s)
            time.sleep(sleep_s)