
import sqlite3
import logging
import os

logger = logging.getLogger(__name__)


def load_data(data):

    os.makedirs("data", exist_ok=True)

    connection = sqlite3.connect("data/etl_database.db")

    try:

        cursor = connection.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY,
                name TEXT,
                username TEXT,
                email TEXT,
                city TEXT,
                company TEXT
            )
        """)

        for user in data:

            cursor.execute("""
                INSERT OR REPLACE INTO users
                (id, name, username, email, city, company)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                user["id"],
                user["name"],
                user["username"],
                user["email"],
                user["city"],
                user["company"]
            ))

        connection.commit()

        print("\nData loaded into SQLite database successfully!")

        logger.info(
            "Data loaded into SQLite database. Records: %s",
            len(data)
        )

    finally:
        connection.close()


def verify_data():

    connection = sqlite3.connect("data/etl_database.db")

    try:

        cursor = connection.cursor()

        cursor.execute("SELECT COUNT(*) FROM users")

        total_records = cursor.fetchone()[0]

        print("\nDatabase verification completed!")
        print("Total records in database:", total_records)

        logger.info(
            "Database verification completed. Records: %s",
            total_records
        )

        cursor.execute("""
            SELECT id, name, email, city
            FROM users
            LIMIT 5
        """)

        records = cursor.fetchall()

        print("\nSample database records:")

        for record in records:
            print(record)

    finally:
        connection.close()

