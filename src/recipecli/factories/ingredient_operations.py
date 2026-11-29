from typing import Callable


def create_slicer(thickness: int) -> Callable:
    """Создаёт функцию для нарезки ингредиентов."""
    def slicer(ingredients: list[str]) -> list[str]:
        return [item + f'_sliced_{thickness}mm' for item in ingredients]

    return slicer


def create_marinator(sauce: str) -> Callable:
    """Создаёт функцию для маринования ингредиентов."""
    def marinator(ingredients: list[str]) -> list[str]:
        return [item + f'_in_{sauce}' for item in ingredients]

    return marinator


def create_heater(temperature: int) -> Callable:
    """Создаёт функцию для нагрева ингредиентов."""
    def heater(ingredients: list[str]) -> list[str]:
        return [item + f'_heated_{temperature}C' for item in ingredients]

    return heater


def create_pipeline(operations: list[Callable]) -> Callable:
    """Создаёт последовательность операций над ингредиентами."""
    def pipeline(ingredients: list[str]) -> list[str]:
        for operation in operations:
            ingredients = operation(ingredients)
        return ingredients

    return pipeline