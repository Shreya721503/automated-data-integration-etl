
import logging

logger = logging.getLogger(__name__)


def transform_data(data):

    transformed_data = []

    for user in data:

        transformed_user = {
            "id": user["id"],
            "name": user["name"],
            "username": user.get("username", ""),
            "email": user["email"],
            "city": user.get("address", {}).get("city", ""),
            "company": user.get("company", {}).get("name", "")
        }

        transformed_data.append(transformed_user)

    print("\nData transformation completed!")

    logger.info("Data transformation completed.")

    return transformed_data
