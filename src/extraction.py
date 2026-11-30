
import logging
import requests

logger = logging.getLogger(__name__)


def extract_data():

    url = "https://jsonplaceholder.typicode.com/users"

    response = requests.get(url, timeout=10)
    response.raise_for_status()

    data = response.json()

    print("\nData extraction completed!")
    print("Total users extracted:", len(data))

    logger.info(
        "Data extraction completed. Records: %s",
        len(data)
    )

    return data
