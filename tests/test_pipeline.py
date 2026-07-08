import unittest

from src.validate import validate_products
from src.transform import transform_products


class PipelineTests(unittest.TestCase):
    def test_validate_products_removes_invalid_rows(self):
        sample = [
            {"id": 1, "title": "Laptop", "price": 1000, "category": "electronics", "rating": {"rate": 4.5, "count": 100}},
            {"id": 2, "title": "", "price": 200, "category": "books", "rating": {"rate": 4.0, "count": 50}},
            {"id": 2, "title": "Duplicate", "price": 200, "category": "books", "rating": {"rate": 4.0, "count": 50}},
            {"id": 3, "title": "Phone", "price": -10, "category": "electronics", "rating": {"rate": 4.2, "count": 90}},
            {"id": 4, "title": "Headphones", "price": 50, "category": "electronics", "rating": {"rate": 4.8, "count": 200}},
        ]

        result = validate_products(sample)

        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]["id"], 1)
        self.assertEqual(result[1]["id"], 4)

    def test_transform_products_adds_expected_columns(self):
        sample = [{"id": 1, "title": "Laptop", "price": 1000, "category": "electronics", "rating": {"rate": 4.5, "count": 100}}]

        result = transform_products(sample)

        self.assertEqual(result[0]["product_id"], 1)
        self.assertEqual(result[0]["product_name"], "Laptop")
        self.assertEqual(result[0]["price"], 1000)
        self.assertEqual(result[0]["category"], "electronics")
        self.assertEqual(result[0]["rating"], 4.5)
        self.assertTrue("load_date" in result[0])


if __name__ == "__main__":
    unittest.main()
