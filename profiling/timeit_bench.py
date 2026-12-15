"""Замеры производительности через timeit (ЛР 11, этап 3)."""
import timeit

from recipecli import create_slicer, create_marinator, create_heater, Pipeline, Recipe

INGREDIENTS = ["Kartofel", "Morkov", "Luk", "Pomidor"] * 250  # 1000 ингредиентов
NUMBER = 1000

slicer = create_slicer(5)
marinator = create_marinator("tomato")
heater = create_heater(100)
pipeline = Pipeline([slicer, marinator, heater])


def run_recipe():
    recipe = Recipe(INGREDIENTS)
    for operation in (slicer, marinator, heater):
        recipe(operation)


tests = {
    "slicer": lambda: slicer(INGREDIENTS),
    "marinator": lambda: marinator(INGREDIENTS),
    "heater": lambda: heater(INGREDIENTS),
    "Pipeline.process (3 operations)": lambda: pipeline.process(INGREDIENTS),
    "Recipe (analyze mode, 3 operations)": run_recipe,
}

for name, func in tests.items():
    total = timeit.timeit(func, number=NUMBER)
    print(f"{name}: {total:.4f} sec per {NUMBER} calls ({total / NUMBER * 1e6:.1f} us per call)")