import argparse
import logging

from src.data_utils import POLL_DICTIONARY_FNAME, POLL_SUMMARY_FNAME
from src.json_utils import load_json
from src.matrix_utils import get_adjacency_matrix, get_tag_joint_game_matrix
from src.tag_utils import sort_tags

logger = logging.getLogger(__name__)


def setup_logging(verbose: bool = False) -> None:
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Analyze joint occurrences of tags for each game."
    )
    parser.add_argument(
        "-v", "--verbose", action="store_true", help="Enable debug logging."
    )
    args = parser.parse_args()

    setup_logging(args.verbose)

    games = load_json(POLL_SUMMARY_FNAME)
    tag_dictionary = load_json(POLL_DICTIONARY_FNAME)

    tags, tag_names = sort_tags(tag_dictionary)

    tag_joint_game_matrix = get_tag_joint_game_matrix(games, tags)
    get_adjacency_matrix(tag_joint_game_matrix)


if __name__ == "__main__":
    main()
