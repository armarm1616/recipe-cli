import pytest
import unittest

from recipecli.analyzers import Recipe
from recipecli.factories import create_slicer, create_heater


class TestRecipe(unittest.TestCase):

    def test_len(self):
        recipe = Recipe(["potato", "carrot", "onion"])
        self.assertEqual(len(recipe), 3)

    def test_str(self):
        recipe = Recipe(["potato", "carrot", "onion"])
        self.assertIn("Рецепт:", str(recipe))

    def test_history(self):
        recipe = Recipe(["potato"])

        slicer = lambda ingredients: ingredients + ["sliced"]
        recipe(slicer)

        self.assertEqual(recipe.history(), ["<lambda>"])

@pytest.fixture
def recipe() -> Recipe:
    return Recipe(["potato", "carrot", "onion"])

def test_call_applies_operation_to_ingredients(recipe: Recipe) -> None:
    recipe(create_slicer(5))

    assert str(recipe) == (
        "Рецепт: ['potato_sliced_5mm', 'carrot_sliced_5mm', 'onion_sliced_5mm']")


def test_history_accumulates_operation_names_in_order(recipe: Recipe) -> None:
    recipe(create_slicer(5))
    recipe(create_heater(100))

    assert recipe.history() == ["slicer", "heater"]

def test_str_shows_readable_text_not_memory_address(recipe: Recipe) -> None:
    text = str(recipe)

    assert text.startswith("Рецепт:")
    assert "object at 0x" not in text


if __name__ == "__main__":
    unittest.main()