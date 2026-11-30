
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from src.validation import validate_data


test_users = [
    {
        "id": 1,
        "name": "Shreya",
        "email": "shreya@gmail.com"
    },
    {
        "id": 2,
        "name": "Rahul",
        "email": "rahul.gmail.com"
    },
    {
        "id": 3,
        "name": "",
        "email": "test@gmail.com"
    },
    {
        "id": 1,
        "name": "Duplicate",
        "email": "duplicate@gmail.com"
    }
]


valid_users, rejected_users = validate_data(test_users)

print("\nVALID RECORDS:")
print(valid_users)

print("\nREJECTED RECORDS:")
print(rejected_users)
