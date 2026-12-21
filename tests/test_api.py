from unittest.mock import Mock, patch

import requests

from src.api import DEFAULT_TIMEOUT_SECONDS, GRAPHQL_API_URL, to_response


@patch("src.api.requests.post")
def test_to_response_uses_timeout(mock_post):
    mock_post.return_value = Mock(ok=True)
    json_data = {"query": "test"}

    response = to_response(json_data)

    assert response is mock_post.return_value
    mock_post.assert_called_once_with(
        GRAPHQL_API_URL, json=json_data, timeout=DEFAULT_TIMEOUT_SECONDS
    )


@patch("src.api.requests.post")
def test_to_response_retries_request_exceptions(mock_post):
    successful_response = Mock(ok=True)
    mock_post.side_effect = [requests.Timeout(), successful_response]

    with patch("time.sleep"):
        response = to_response({})

    assert response is successful_response
    assert mock_post.call_count == 2
