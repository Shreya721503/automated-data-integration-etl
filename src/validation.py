
import logging
import re

logger = logging.getLogger(__name__)


def validate_data(data):

    valid_data = []
    rejected_data = []
    seen_ids = set()

    for user in data:

        if not isinstance(user, dict):
            rejected_data.append(user)
            continue

        user_id = user.get("id")
        name = user.get("name")
        email = user.get("email")

        # Check required fields
        if (
            user_id is None
            or str(user_id).strip() == ""
            or not isinstance(name, str)
            or not name.strip()
            or not isinstance(email, str)
            or not email.strip()
        ):
            rejected_data.append(user)
            continue

        # Check duplicate IDs
        if user_id in seen_ids:
            rejected_data.append(user)
            continue

        # Check email format
        email = email.strip()
        email_pattern = r"[^@\s]+@[^@\s]+\.[^@\s]+"

        if not re.fullmatch(email_pattern, email):
            rejected_data.append(user)
            continue

        seen_ids.add(user_id)
        valid_data.append(user)

    print("\nData validation completed!")
    print("Valid records:", len(valid_data))
    print("Rejected records:", len(rejected_data))

    logger.info(
        "Validation completed. Valid: %s, Rejected: %s",
        len(valid_data),
        len(rejected_data)
    )

    return valid_data, rejected_data
