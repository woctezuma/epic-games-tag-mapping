from src.data_utils import POLL_DATA_FNAME, get_poll_data_fname


def test_get_poll_data_fname_defaults():
    assert get_poll_data_fname("en", include_localizations=True) == POLL_DATA_FNAME


def test_get_poll_data_fname_separates_query_options():
    fnames = {
        get_poll_data_fname(locale, include_localizations)
        for locale in ("en", "fr")
        for include_localizations in (True, False)
    }

    assert len(fnames) == 4


def test_get_poll_data_fname_escapes_path_separators():
    fname = get_poll_data_fname("../fr", include_localizations=False)

    assert fname.count("/") == 1
    assert "..%2Ffr" in fname
