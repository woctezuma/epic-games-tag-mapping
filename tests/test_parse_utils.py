from src.parse_utils import are_dummy_poll_results


def test_are_dummy_poll_results_none():
    assert are_dummy_poll_results(None) is True


def test_are_dummy_poll_results_empty():
    assert are_dummy_poll_results([]) is True


def test_are_dummy_poll_results_non_empty():
    poll_results = [{"id": "1", "total": 100}]
    assert are_dummy_poll_results(poll_results) is False
