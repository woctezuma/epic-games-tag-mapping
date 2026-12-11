import logging
from typing import Any

from src.api import send_post_request_to_api
from src.query_utils import get_query_str_for_polls

logger = logging.getLogger(__name__)


def get_params_to_query_game_polls(
    sandbox_id: str,
    locale: str = "en",
    include_localizations: bool = True,
) -> dict[str, str]:
    query_str = "{"
    query_str += get_query_str_for_polls(sandbox_id, locale, include_localizations)
    query_str += "}"

    params = {"query": query_str}

    return params


def to_game_polls(
    sandbox_id: str,
    locale: str = "en",
    include_localizations: bool = True,
    verbose: bool = True,
) -> list[dict[str, Any]] | None:
    params = get_params_to_query_game_polls(sandbox_id, locale, include_localizations)
    data = send_post_request_to_api(params, verbose=verbose)
    try:
        game_polls = data["data"]["RatingsPolls"]["getProductResult"]["pollResult"]
    except (TypeError, KeyError) as e:
        logger.debug("Failed to parse poll results for %s: %s", sandbox_id, e)
        game_polls = None
    return game_polls
