import logging
from typing import Any

import backoff
import requests

logger = logging.getLogger(__name__)

GRAPHQL_API_URL = "https://graphql.epicgames.com/ue/graphql"
DEFAULT_TIMEOUT_SECONDS = 10.0


def send_post_request_to_api(
    json_data: dict[str, Any],
    verbose: bool = True,
    timeout: float = DEFAULT_TIMEOUT_SECONDS,
) -> dict[str, Any] | None:
    r = to_response(json_data, timeout=timeout)
    return to_data(r, verbose=verbose)


@backoff.on_predicate(backoff.expo, lambda r: not r.ok, max_tries=3)
@backoff.on_exception(backoff.expo, requests.RequestException, max_tries=3)
def to_response(
    json_data: dict[str, Any], timeout: float = DEFAULT_TIMEOUT_SECONDS
) -> requests.Response:
    return requests.post(GRAPHQL_API_URL, json=json_data, timeout=timeout)


def to_data(response: requests.Response, verbose: bool = True) -> dict[str, Any] | None:
    if response.ok:
        data = response.json()
    else:
        data = None
        if verbose:
            logger.warning("Status code = %s", response.status_code)
    return data
