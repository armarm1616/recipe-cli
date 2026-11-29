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


if __name__ == "__main__":
    unittest.main()