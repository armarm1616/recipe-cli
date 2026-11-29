import unittest

from recipecli.pipeline import Pipeline
from recipecli.factories import create_slicer, create_heater


class TestPipeline(unittest.TestCase):

    def test_process(self):
        operations = [
            create_slicer(5),
            create_heater(100)
        ]

        pipeline = Pipeline(operations)
        result = pipeline.process(["potato"])

        self.assertEqual(
            result,
            ["potato_sliced_5mm_heated_100C"]
        )

    def test_len(self):
        pipeline = Pipeline([
            create_slicer(5),
            create_heater(100)
        ])

        self.assertEqual(len(pipeline), 2)

    def test_iter(self):
        operations = [create_slicer(5), create_heater(100)]
        pipeline = Pipeline(operations)

        self.assertEqual(list(pipeline), operations)


if __name__ == "__main__":
    unittest.main()