from urllib.parse import quote

DATA_FOLDER_NAME = "data"
SANDBOX_FNAME = f"{DATA_FOLDER_NAME}/page_mappings.json"
POLL_DATA_FNAME = f"{DATA_FOLDER_NAME}/poll_data.json"
POLL_SUMMARY_FNAME = f"{DATA_FOLDER_NAME}/poll_summary.json"
POLL_DICTIONARY_FNAME = f"{DATA_FOLDER_NAME}/poll_dictionary.json"
TAG_LIST_FNAME = f"{DATA_FOLDER_NAME}/tag_names.json"
JOINT_MATRIX_FNAME = f"{DATA_FOLDER_NAME}/tag_joint_game_matrix.txt"


def get_poll_data_fname(locale: str, include_localizations: bool) -> str:
    if locale == "en" and include_localizations:
        return POLL_DATA_FNAME

    locale_slug = quote(locale, safe="")
    localization_slug = (
        "with_localizations" if include_localizations else "without_localizations"
    )
    return f"{DATA_FOLDER_NAME}/poll_data_{locale_slug}_{localization_slug}.json"
