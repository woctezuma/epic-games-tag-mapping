import json
from pathlib import Path
from typing import Any


def load_json(fname: str | Path) -> Any:
    with Path(fname).open(encoding="utf8") as f:
        data = json.load(f)
    return data


def load_json_failsafe(fname: str | Path) -> dict[str, Any]:
    try:
        data = load_json(fname)
    except FileNotFoundError:
        data = {}
    return data


def save_json(
    data: Any, fname: str | Path, prettify: bool = False, indent: int = 4
) -> None:
    path = Path(fname)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf8") as f:
        if prettify:
            json.dump(data, f, indent=indent)
        else:
            json.dump(data, f)
