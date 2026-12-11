from src.query_utils import format_params_for_query_str, get_query_str_for_polls


def test_format_params_for_query_str_default_locale():
    result = format_params_for_query_str("abc123")
    assert result == '(sandboxId: "abc123", locale: "en") '


def test_format_params_for_query_str_custom_locale():
    result = format_params_for_query_str("abc123", locale="fr")
    assert result == '(sandboxId: "abc123", locale: "fr") '


def test_get_query_str_for_polls_with_localizations():
    result = get_query_str_for_polls("sandbox1", include_localizations=True)
    assert "localizations {text emoji resultEmoji resultTitle resultText}" in result
    assert "pollResult {id pollDefinitionId total" in result


def test_get_query_str_for_polls_without_localizations():
    result = get_query_str_for_polls("sandbox1", include_localizations=False)
    assert "localizations" not in result
    assert "pollResult {id pollDefinitionId total" in result


def test_get_query_str_for_polls_structure():
    result = get_query_str_for_polls("test123")
    assert result.startswith("RatingsPolls {getProductResult")
    assert result.endswith("}} ")
