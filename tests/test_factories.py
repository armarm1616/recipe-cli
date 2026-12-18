import unittest
import pytest

from recipecli.factories import (
    create_slicer,
    create_marinator,
    create_heater,
    create_pipeline
)


class TestFactories(unittest.TestCase):

    def test_slicer(self):
        slicer = create_slicer(5)
        result = slicer(["potato"])
        self.assertEqual(result, ["potato_sliced_5mm"])

    def test_marinator(self):
        marinator = create_marinator("tomato")
        result = marinator(["potato"])
        self.assertEqual(result, ["potato_in_tomato"])

    def test_heater(self):
        heater = create_heater(100)
        result = heater(["potato"])
        self.assertEqual(result, ["potato_heated_100C"])

    def test_pipeline(self):
        slicer = create_slicer(5)
        heater = create_heater(100)

        pipeline = create_pipeline([slicer, heater])
        result = pipeline(["potato"])

        self.assertEqual(
            result,
            ["potato_sliced_5mm_heated_100C"]
        )

@pytest.fixture
def ingredients() -> list[str]:
    return ["potato", "carrot"]

def test_slicer_adds_thickness_to_every_item(ingredients: list[str]) -> None:
    result = create_slicer(5)(ingredients)
    assert result == ["potato_sliced_5mm", "carrot_sliced_5mm"]


@pytest.mark.parametrize("factory, suffix", [
    (create_slicer(5), "_sliced_5mm"),
    (create_marinator("tomato"), "_in_tomato"),
    (create_heater(100), "_heated_100C"),])
def test_factory_appends_suffix_to_item(factory, suffix) -> None:
    assert factory(["potato"]) == ["potato" + suffix]


@pytest.mark.parametrize("factory", [
    create_slicer(5),
    create_marinator("tomato"),
    create_heater(100),])
def test_factory_returns_empty_list_for_empty_input(factory) -> None:
    assert factory([]) == []


def test_factories_with_different_params_work_independently(ingredients: list[str]) -> None:
    thin = create_slicer(2)
    thick = create_slicer(10)
    assert thin(ingredients) == ["potato_sliced_2mm", "carrot_sliced_2mm"]
    assert thick(ingredients) == ["potato_sliced_10mm", "carrot_sliced_10mm"]


def test_create_pipeline_applies_operations_in_given_order(ingredients: list[str]) -> None:
    slicer = create_slicer(5)
    heater = create_heater(100)

    slice_then_heat = create_pipeline([slicer, heater])
    heat_then_slice = create_pipeline([heater, slicer])

    assert slice_then_heat(ingredients)[0] == "potato_sliced_5mm_heated_100C"
    assert heat_then_slice(ingredients)[0] == "potato_heated_100C_sliced_5mm"

if __name__ == "__main__":
    unittest.main()