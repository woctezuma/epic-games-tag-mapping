import json

from src.json_utils import load_json, load_json_failsafe, save_json


def test_save_and_load_json(tmp_path):
    data = {"key": "value", "number": 42}
    fname = tmp_path / "test.json"

    save_json(data, fname, prettify=True)
    loaded = load_json(fname)

    assert loaded == data


def test_save_json_creates_parent_directories(tmp_path):
    fname = tmp_path / "nested" / "test.json"

    save_json({"key": "value"}, fname)

    assert load_json(fname) == {"key": "value"}


def test_load_json_failsafe_missing_file(tmp_path):
    fname = tmp_path / "nonexistent.json"
    result = load_json_failsafe(fname)
    assert result == {}


def test_load_json_failsafe_existing_file(tmp_path):
    data = {"a": 1}
    fname = tmp_path / "test.json"
    fname.write_text(json.dumps(data), encoding="utf8")

    result = load_json_failsafe(fname)
    assert result == data
