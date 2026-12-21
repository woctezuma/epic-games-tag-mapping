import logging
from typing import Any

logger = logging.getLogger(__name__)

POLL_DEFINITION_FIELD = "pollDefinitionId"
LOCALIZATION_FIELDS = ["text", "emoji", "resultEmoji", "resultTitle", "resultText"]


def check_fields(
    sandbox_id: str,
    poll_description: dict[str, Any],
    poll_definition_id: str,
    poll_localizations: dict[str, Any],
) -> None:
    if poll_description[POLL_DEFINITION_FIELD] != poll_definition_id:
        logger.warning(
            "[%s] %s -> %s != %s",
            sandbox_id,
            POLL_DEFINITION_FIELD,
            poll_description[POLL_DEFINITION_FIELD],
            poll_definition_id,
        )

    for field in LOCALIZATION_FIELDS:
        if field not in poll_description and field not in poll_localizations:
            continue
        if poll_description.get(field) != poll_localizations.get(field):
            logger.warning(
                "[%s] %s -> %s != %s",
                sandbox_id,
                field,
                poll_description.get(field),
                poll_localizations.get(field),
            )
