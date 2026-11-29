from typing import Callable


class Pipeline:
    """Выполняет последовательность операций над ингредиентами."""
    def __init__(self, operations: list[Callable]) -> None:
        self.operations = operations

    def process(self, ingredients: list[str]) -> list[str]:
        """Последовательно обрабатывает ингредиенты."""
        for operation in self.operations:
            ingredients = operation(ingredients)
        return ingredients

    def __len__(self) -> int:
        return len(self.operations)

    def __iter__(self):
        return iter(self.operations)