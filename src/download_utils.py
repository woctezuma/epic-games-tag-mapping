import logging
from collections.abc import Iterable

import tqdm

from src.data_utils import get_poll_data_fname
from src.json_utils import load_json_failsafe, save_json
from src.parse_utils import are_dummy_poll_results
from src.query_game_polls import to_game_polls

logger = logging.getLogger(__name__)


def download_poll_data(
    sandbox_ids: Iterable[str],
    locale: str = "en",
    include_localizations: bool = True,
    num_steps_between_saves: int = 100,
    verbose: bool = True,
) -> dict[str, list | None]:
    poll_data_fname = get_poll_data_fname(locale, include_localizations)
    poll_data = load_json_failsafe(poll_data_fname)

    sandbox_ids = list(sandbox_ids)
    num_sandboxes = len(sandbox_ids)

    for counter, sandbox_id in enumerate(
        tqdm.tqdm(sandbox_ids, desc="Downloading polls", disable=not verbose), start=1
    ):
        if poll_data.get(sandbox_id) is not None:
            continue

        poll_results = to_game_polls(
            sandbox_id,
            locale=locale,
            include_localizations=include_localizations,
            verbose=verbose,
        )

        if verbose and not are_dummy_poll_results(poll_results):
            logger.info(
                "[%d/%d] %s -> %s", counter, num_sandboxes, sandbox_id, poll_results
            )

        if poll_results is None:
            poll_data.pop(sandbox_id, None)
        else:
            poll_data[sandbox_id] = poll_results

        if counter % num_steps_between_saves == 0:
            save_json(poll_data, poll_data_fname, prettify=True)

    save_json(poll_data, poll_data_fname, prettify=True)

    return poll_data
