import json
from unittest.mock import patch

from src.download_utils import download_poll_data


def test_failed_download_is_not_cached(tmp_path):
    fname = tmp_path / "poll_data.json"
    poll_results = [{"id": "1", "total": 100}]

    with (
        patch("src.download_utils.get_poll_data_fname", return_value=str(fname)),
        patch(
            "src.download_utils.to_game_polls", side_effect=[None, poll_results]
        ) as query,
    ):
        first_result = download_poll_data(["sandbox"], verbose=False)
        second_result = download_poll_data(["sandbox"], verbose=False)

    assert first_result == {}
    assert second_result == {"sandbox": poll_results}
    assert query.call_count == 2
    assert json.loads(fname.read_text(encoding="utf8")) == {"sandbox": poll_results}


def test_cached_download_skips_query(tmp_path):
    fname = tmp_path / "poll_data.json"
    poll_results = [{"id": "1", "total": 100}]
    fname.write_text(json.dumps({"sandbox": poll_results}), encoding="utf8")

    with (
        patch("src.download_utils.get_poll_data_fname", return_value=str(fname)),
        patch("src.download_utils.to_game_polls") as query,
    ):
        result = download_poll_data(["sandbox"], verbose=False)

    assert result == {"sandbox": poll_results}
    query.assert_not_called()


def test_download_uses_query_options_for_cache_fname(tmp_path):
    fname = tmp_path / "poll_data.json"

    with (
        patch(
            "src.download_utils.get_poll_data_fname", return_value=str(fname)
        ) as get_fname,
        patch("src.download_utils.to_game_polls", return_value=[]),
    ):
        download_poll_data(
            ["sandbox"],
            locale="fr",
            include_localizations=False,
            verbose=False,
        )

    get_fname.assert_called_once_with("fr", False)
