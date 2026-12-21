from unittest.mock import patch

import pytest

import download_tags


@pytest.mark.parametrize(
    ("argv", "expected_verbose"),
    [(["download_tags.py"], False), (["download_tags.py", "--verbose"], True)],
)
def test_main_forwards_verbose(argv, expected_verbose):
    with (
        patch("download_tags.load_json", return_value={}),
        patch("download_tags.download_poll_data", return_value={}) as download,
        patch("download_tags.parse_poll_summary"),
        patch("download_tags.parse_poll_dictionary"),
        patch("sys.argv", argv),
    ):
        download_tags.main()

    assert download.call_args.kwargs["verbose"] is expected_verbose
