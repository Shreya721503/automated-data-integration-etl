
import unittest
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from src.validation import validate_data
from src.transformation import transform_data


class TestETLPipeline(unittest.TestCase):

    def test_valid_email(self):

        users = [
            {
                "id": 1,
                "name": "Shreya",
                "email": "shreya@gmail.com"
            }
        ]

        valid, rejected = validate_data(users)

        self.assertEqual(len(valid), 1)
        self.assertEqual(len(rejected), 0)


    def test_invalid_email(self):

        users = [
            {
                "id": 1,
                "name": "Shreya",
                "email": "shreya.gmail.com"
            }
        ]

        valid, rejected = validate_data(users)

        self.assertEqual(len(valid), 0)
        self.assertEqual(len(rejected), 1)


    def test_duplicate_id(self):

        users = [
            {
                "id": 1,
                "name": "Shreya",
                "email": "shreya@gmail.com"
            },
            {
                "id": 1,
                "name": "Rahul",
                "email": "rahul@gmail.com"
            }
        ]

        valid, rejected = validate_data(users)

        self.assertEqual(len(valid), 1)
        self.assertEqual(len(rejected), 1)


    def test_transform_data(self):

        users = [
            {
                "id": 1,
                "name": "Shreya",
                "username": "shreya",
                "email": "shreya@gmail.com",
                "address": {"city": "Pune"},
                "company": {"name": "ABC"}
            }
        ]

        result = transform_data(users)

        self.assertEqual(result[0]["city"], "Pune")
        self.assertEqual(result[0]["company"], "ABC")


if __name__ == "__main__":
    unittest.main()
