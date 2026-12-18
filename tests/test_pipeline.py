import pytest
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

@pytest.fixture
def pipeline() -> Pipeline:
    return Pipeline([create_slicer(5), create_heater(100)])

def test_process_applies_operations_sequentially(pipeline: Pipeline) -> None:
    result = pipeline.process(["potato", "carrot"])

    assert result == ["potato_sliced_5mm_heated_100C", "carrot_sliced_5mm_heated_100C"]

def test_iter_yields_operations_in_given_order(pipeline: Pipeline) -> None:
    names = [operation.__name__ for operation in pipeline]

    assert names == ["slicer", "heater"]

def test_len_counts_operations(pipeline: Pipeline) -> None:
    assert len(pipeline) == 2


if __name__ == "__main__":
    unittest.main()