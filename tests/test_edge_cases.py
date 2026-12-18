import pytest

from main import read_ingredients
from recipecli.factories import create_slicer
from recipecli.pipeline import Pipeline


def test_empty_input_returns_empty_result_in_pipeline() -> None:
    pipeline = Pipeline([create_slicer(5)])

    assert pipeline.process([]) == []

def test_read_ingredients_raises_file_not_found_for_missing_file(tmp_path) -> None:
    with pytest.raises(FileNotFoundError):
        read_ingredients(tmp_path / "missing.txt")


def test_read_ingredients_raises_unicode_error_for_binary_file(tmp_path) -> None:
    bad_file = tmp_path / "bad.txt"
    bad_file.write_bytes(b"\xff\xfe\xfa")

    with pytest.raises(UnicodeDecodeError):
        read_ingredients(bad_file)

def test_single_ingredient_is_processed_correctly() -> None:
    pipeline = Pipeline([create_slicer(5)])

    assert pipeline.process(["potato"]) == ["potato_sliced_5mm"]