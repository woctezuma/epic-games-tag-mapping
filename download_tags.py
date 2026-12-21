import argparse
import logging

from src.data_utils import SANDBOX_FNAME
from src.download_utils import download_poll_data
from src.json_utils import load_json
from src.parse_utils import parse_poll_dictionary, parse_poll_summary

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
        description="Download tags from the Epic Games store."
    )
    parser.add_argument(
        "-v",
        "--verbose",
        action="store_true",
        help="Enable debug logging and progress output.",
    )
    parser.add_argument(
        "--locale", type=str, default="en", help="Locale for API queries (default: en)."
    )
    parser.add_argument(
        "--no-localizations",
        action="store_true",
        help="Skip localizations in API queries.",
    )
    args = parser.parse_args()

    setup_logging(args.verbose)

    page_mappings = load_json(SANDBOX_FNAME)

    poll_data = download_poll_data(
        sandbox_ids=page_mappings.values(),
        locale=args.locale,
        include_localizations=not args.no_localizations,
        verbose=args.verbose,
    )

    parse_poll_summary(poll_data)
    parse_poll_dictionary(poll_data)


if __name__ == "__main__":
    main()
