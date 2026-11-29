from typing import Callable

class Recipe:
    """Представляет рецепт и хранит историю обработки ингредиентов."""

    def __init__(self, ingredients: list[str]) -> None:
        self._ingredients = ingredients
        self._history = []

    def __call__(self, operation: Callable) -> None:
        self._ingredients = operation(self._ingredients)
        self._history.append(operation.__name__)

    def __len__(self) -> int:
        return len(self._ingredients)

    def __str__(self) -> str:
        return f"Рецепт: {self._ingredients[:3]}"

    def history(self) -> list[str]:
        """Возвращает историю выполненных операций."""
        return self._history