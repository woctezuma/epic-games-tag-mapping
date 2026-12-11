from unittest.mock import patch

from src.tag_utils import sort_tags


def test_sort_tags():
    tag_dictionary = {
        "10": {"resultTitle": "Action"},
        "2": {"resultTitle": "Adventure"},
        "1": {"resultTitle": "Strategy"},
    }

    with patch("src.tag_utils.save_json"):
        tags, tag_names = sort_tags(tag_dictionary, verbose=False)

    assert tags == ["1", "2", "10"]
    assert tag_names == ["Strategy", "Adventure", "Action"]
