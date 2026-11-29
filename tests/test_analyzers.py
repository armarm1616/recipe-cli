import unittest

from recipecli.analyzers import Recipe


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


if __name__ == "__main__":
    unittest.main()