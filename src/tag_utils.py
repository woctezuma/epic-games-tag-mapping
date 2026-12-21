import logging

from src.data_utils import TAG_LIST_FNAME
from src.json_utils import load_json, save_json

logger = logging.getLogger(__name__)


def sort_tags(
    tag_dictionary: dict[str, dict], verbose: bool = True
) -> tuple[list[str], list[str]]:
    tags = sorted(set(tag_dictionary), key=int)
    tag_names = [tag_dictionary[tag].get("resultTitle") or tag for tag in tags]

    if verbose:
        for tag_index, tag_title in zip(tags, tag_names, strict=True):
            logger.info("- %s -> %s", tag_index.rjust(2), tag_title)

    save_json(tag_names, TAG_LIST_FNAME, prettify=True)

    return tags, tag_names


def load_tag_names(fname: str = TAG_LIST_FNAME) -> list[str]:
    return load_json(fname)
