import functools
import logging

import pytest
import unittest

from recipecli.decorators import log_calls, count_calls, retry


class TestDecorators(unittest.TestCase):

    def test_count_calls(self):
        @count_calls
        def example():
            return 10

        example()
        example()

        self.assertEqual(example.call_count, 2)

    def test_retry(self):
        attempts = 0

        @retry(times=3)
        def example():
            nonlocal attempts
            attempts += 1
            if attempts < 3:
                raise ValueError("Ошибка")
            return "OK"

        self.assertEqual(example(), "OK")
        self.assertEqual(attempts, 3)

    def test_log_calls(self):
        @log_calls
        def example():
            return 10

        self.assertEqual(example(), 10)

def test_log_calls_logs_call_and_returns_result(caplog: pytest.LogCaptureFixture) -> None:
    @log_calls
    def add(a: int, b: int) -> int:
        return a + b

    with caplog.at_level(logging.DEBUG, logger="recipecli"):
        result = add(2, 3)

    assert result == 5
    assert "Вызов 'add'" in caplog.text


def test_count_calls_increments_on_every_call() -> None:
    @count_calls
    def greet() -> str:
        return "hi"

    greet()
    greet()
    greet()
    assert greet.call_count == 3

def test_count_calls_keeps_separate_counters_for_different_functions() -> None:
    @count_calls
    def first() -> int:
        return 1

    @count_calls
    def second() -> int:
        return 2

    first()
    first()
    second()
    assert first.call_count == 2
    assert second.call_count == 1


def test_retry_succeeds_after_failures() -> None:
    attempts = 0

    @retry(times=3)
    def flaky() -> str:
        nonlocal attempts
        attempts += 1
        if attempts < 3:
            raise ValueError("fail")
        return "ok"

    assert flaky() == "ok"
    assert attempts == 3

def test_retry_raises_after_all_attempts_fail() -> None:
    attempts = 0

    @retry(times=3)
    def always_fails() -> None:
        nonlocal attempts
        attempts += 1
        raise ValueError("fail")

    with pytest.raises(ValueError):
        always_fails()

    assert attempts == 3


@pytest.mark.parametrize("decorator", [
    log_calls,
    count_calls,
    retry(times=2),
])
def test_decorators_preserve_function_name_and_docstring(decorator) -> None:
    @decorator
    def cook() -> None:
        """Готовит блюдо."""

    assert cook.__name__ == "cook"
    assert cook.__doc__ == "Готовит блюдо."


if __name__ == "__main__":
    unittest.main()