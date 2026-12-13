import logging
from typing import Callable

logger = logging.getLogger("recipecli")

class Pipeline:
    """Выполняет последовательность операций над ингредиентами."""
    def __init__(self, operations: list[Callable]) -> None:
        self.operations = operations

    def process(self, ingredients: list[str]) -> list[str]:
        """Последовательно обрабатывает ингредиенты."""
        for operation in self.operations:
            ingredients = operation(ingredients)
            logger.debug(f"Шаг {operation.__name__}: ингредиентов {len(ingredients)}")
        return ingredients

    def __len__(self) -> int:
        return len(self.operations)

    def __iter__(self):
        return iter(self.operations)