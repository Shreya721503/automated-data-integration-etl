
import os
import logging

from src.extraction import extract_data
from src.validation import validate_data
from src.cleaning import clean_data
from src.transformation import transform_data
from src.database import load_data, verify_data
from src.storage import save_data


# CREATE REQUIRED FOLDERS

os.makedirs("data", exist_ok=True)
os.makedirs("logs", exist_ok=True)


# CONFIGURE LOGGING

logging.basicConfig(
    filename="logs/etl.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


# MAIN ETL PIPELINE

def run_pipeline():

    print("================================")
    print(" AUTOMATED ETL PIPELINE")
    print("================================")

    logger.info("ETL pipeline started.")

    users = extract_data()

    if users:

        # Save original data
        save_data(users, "data/users.json")

        # Validate data
        valid_users, rejected_users = validate_data(users)

        save_data(
            rejected_users,
            "data/rejected_users.json"
        )

        # Clean data
        cleaned_users = clean_data(valid_users)

        save_data(
            cleaned_users,
            "data/cleaned_users.json"
        )

        # Transform data
        transformed_users = transform_data(cleaned_users)

        save_data(
            transformed_users,
            "data/transformed_users.json"
        )

        # Load data into SQLite
        load_data(transformed_users)

        # Verify database
        verify_data()

        print("\n================================")
        print(" ETL PIPELINE COMPLETED!")
        print("================================")

        logger.info("ETL pipeline completed successfully.")

    else:

        print("ETL pipeline stopped. No data available.")

        logger.warning("ETL pipeline stopped. No data available.")


# PROGRAM ENTRY POINT

if __name__ == "__main__":

    try:
        run_pipeline()

    except Exception as error:

        print("\nAn error occurred:", error)

        logger.exception("ETL pipeline failed.")
