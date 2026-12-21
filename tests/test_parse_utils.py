from unittest.mock import patch

from src.parse_utils import are_dummy_poll_results, parse_poll_dictionary


def test_are_dummy_poll_results_none():
    assert are_dummy_poll_results(None) is True


def test_are_dummy_poll_results_empty():
    assert are_dummy_poll_results([]) is True


def test_are_dummy_poll_results_non_empty():
    poll_results = [{"id": "1", "total": 100}]
    assert are_dummy_poll_results(poll_results) is False


def test_parse_poll_dictionary_without_localizations():
    poll_data = {
        "sandbox1": [{"id": "1", "pollDefinitionId": "definition", "total": 100}],
        "sandbox2": [{"id": "1", "pollDefinitionId": "definition", "total": 50}],
    }

    with (
        patch("src.parse_utils.save_json"),
        patch("src.check_utils.logger.warning") as warning,
    ):
        result = parse_poll_dictionary(poll_data)

    assert result == {"1": {"pollDefinitionId": "definition"}}
    warning.assert_not_called()
