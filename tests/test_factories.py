import unittest

from recipecli.factories import (
    create_slicer,
    create_marinator,
    create_heater,
    create_pipeline
)


class TestFactories(unittest.TestCase):

    def test_slicer(self):
        slicer = create_slicer(5)
        result = slicer(["potato"])
        self.assertEqual(result, ["potato_sliced_5mm"])

    def test_marinator(self):
        marinator = create_marinator("tomato")
        result = marinator(["potato"])
        self.assertEqual(result, ["potato_in_tomato"])

    def test_heater(self):
        heater = create_heater(100)
        result = heater(["potato"])
        self.assertEqual(result, ["potato_heated_100C"])

    def test_pipeline(self):
        slicer = create_slicer(5)
        heater = create_heater(100)

        pipeline = create_pipeline([slicer, heater])
        result = pipeline(["potato"])

        self.assertEqual(
            result,
            ["potato_sliced_5mm_heated_100C"]
        )


if __name__ == "__main__":
    unittest.main()