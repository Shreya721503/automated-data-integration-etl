
import logging

logger = logging.getLogger(__name__)


def clean_data(data):

    cleaned_data = []

    for user in data:

        user["name"] = user["name"].strip()
        user["email"] = user["email"].strip().lower()

        cleaned_data.append(user)

    print("\nData cleaning completed!")
    print("Clean records:", len(cleaned_data))

    logger.info("Data cleaning completed.")

    return cleaned_data
