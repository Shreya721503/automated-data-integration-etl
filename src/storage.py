
import json
import logging
import os

logger = logging.getLogger(__name__)


def save_data(data, filename):

    folder = os.path.dirname(filename)

    if folder:
        os.makedirs(folder, exist_ok=True)

    with open(filename, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4)

    print("Data saved:", filename)

    logger.info("Data saved to %s", filename)
