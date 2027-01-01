import logging
import time

import requests

from config import REQUEST_RETRIES, REQUEST_DELAY


logger = logging.getLogger(__name__)


class RequestManager:

    RETRYABLE_STATUS_CODES = {500, 502, 503, 504}

    def __init__(
        self,
        retries=REQUEST_RETRIES,
        delay=REQUEST_DELAY,
        proxy=None,
        timeout=10
    ):
        if retries < 1:
            raise ValueError("Retries must be at least 1")

        if delay < 0:
            raise ValueError("Delay cannot be negative")

        if timeout <= 0:
            raise ValueError("Timeout must be positive")

        self.retries = retries
        self.delay = delay
        self.proxy = proxy
        self.timeout = timeout

        self._has_requested = False
        self._paused = False

        self.headers = {
            "User-Agent": "HybridDataExtractionEngine/1.0",
            "Accept-Language": "en-US,en;q=0.9"
        }

    def get(self, url):

        if self._paused:
            logger.warning(
                "Requests paused after server rate-limit response."
            )
            return None

        proxies = (
            {"http": self.proxy, "https": self.proxy}
            if self.proxy
            else None
        )

        for attempt in range(self.retries):

            if self._has_requested:
                wait = min(
                    self.delay * (2 ** max(attempt - 1, 0)),
                    30
                )
                time.sleep(wait)

            self._has_requested = True

            try:
                response = requests.get(
                    url,
                    headers=self.headers,
                    timeout=self.timeout,
                    proxies=proxies
                )

                if response.status_code == 429:
                    self._paused = True
                    logger.warning(
                        "HTTP 429: Rate limit reached. "
                        "Stopping further requests."
                    )
                    return None

                if (
                    response.status_code == 503
                    and response.headers.get("Retry-After")
                ):
                    self._paused = True
                    logger.warning(
                        "Server requested a retry delay. "
                        "Stopping further requests."
                    )
                    return None

                if response.status_code in self.RETRYABLE_STATUS_CODES:
                    logger.warning(
                        "HTTP %s on attempt %s of %s",
                        response.status_code,
                        attempt + 1,
                        self.retries
                    )
                    continue

                response.raise_for_status()

                return response

            except requests.exceptions.HTTPError as error:
                status = (
                    error.response.status_code
                    if error.response is not None
                    else "unknown"
                )

                logger.warning(
                    "Non-retryable HTTP error: %s",
                    status
                )
                return None

            except (
                requests.exceptions.SSLError,
                requests.exceptions.ProxyError
            ):
                logger.error("SSL or proxy connection error.")
                return None

            except (
                requests.exceptions.Timeout,
                requests.exceptions.ConnectionError
            ) as error:

                logger.warning(
                    "%s on attempt %s of %s",
                    type(error).__name__,
                    attempt + 1,
                    self.retries
                )

            except requests.exceptions.RequestException as error:
                logger.error(
                    "Request failed: %s",
                    type(error).__name__
                )
                return None

        logger.error("All request attempts exhausted.")

        return None