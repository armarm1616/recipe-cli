import functools
import logging
from typing import Callable, Any

logger = logging.getLogger("recipecli")

def log_calls(func: Callable) -> Callable:
    """Выводит информацию о вызове функции."""
    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        logger.debug(f"Вызов '{func.__name__}' с аргументами {args}")
        result = func(*args, **kwargs)
        logger.debug(f"Результат: {result}")
        return result
    return wrapper


def count_calls(func: Callable) -> Callable:
    """Подсчитывает количество вызовов функции."""
    @functools.wraps(func)
    def wrapper(*args: Any, **kwargs: Any) -> Any:
        wrapper.call_count += 1
        return func(*args, **kwargs)

    wrapper.call_count = 0
    return wrapper


def retry(times: int = 3) -> Callable:
    """Повторяет вызов функции при ошибке."""
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:
            for attempt in range(times):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if attempt == times - 1:
                        raise
        return wrapper
    return decorator