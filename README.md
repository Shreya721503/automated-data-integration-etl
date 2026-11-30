# Automated Data Integration and ETL Pipeline

A Python-based ETL (Extract, Transform, Load) project that automates the process of collecting data from a REST API, validating records, cleaning data, transforming information, and storing processed records in an SQLite database.

## Project Overview

This project demonstrates a complete data integration workflow using Python. It extracts user information from an external API and processes it through different stages before loading it into a database.

## Features

- **Data Extraction:** Fetches user records from a REST API.
- **Data Validation:** Checks required fields, duplicate IDs, and email formats.
- **Data Cleaning:** Removes unnecessary whitespace and standardizes email addresses.
- **Data Transformation:** Selects and organizes relevant user information.
- **Data Storage:** Saves raw, cleaned, transformed, and rejected data in JSON files.
- **Database Loading:** Stores processed records in an SQLite database.
- **Logging:** Records pipeline activities and errors.
- **Automated Testing:** Tests validation and transformation functions.

## Technologies Used

- Python
- REST API
- Requests
- SQLite
- JSON
- Logging
- Unittest

## Project Structure

```text
automated-data-integration-etl/
│
├── data/
│   ├── users.json
│   ├── cleaned_users.json
│   ├── transformed_users.json
│   └── rejected_users.json
│
├── src/
│   ├── extraction.py
│   ├── validation.py
│   ├── cleaning.py
│   ├── transformation.py
│   ├── database.py
│   ├── storage.py
│   ├── test_validation.py
│   └── test_etl.py
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Shreya721503/automated-data-integration-etl.git
```

### 2. Navigate to the project folder

```bash
cd automated-data-integration-etl
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment (Windows PowerShell)

```powershell
.venv\Scripts\Activate
```

### 5. Install dependencies

```bash
python -m pip install -r requirements.txt
```

## Run the Project

```bash
python main.py
```

## Run Automated Tests

```bash
python -m unittest discover -s src -p "test_etl.py" -v
```

## Expected Results

Using the sample API dataset:

| Operation | Result |
|---|---:|
| Records extracted | 10 |
| Valid records | 10 |
| Rejected records | 0 |
| Records cleaned | 10 |
| Records transformed | 10 |
| Records loaded into SQLite | 10 |
| Automated tests passed | 4 |

## Database

The project uses SQLite to store processed user records.

- Database file: `data/etl_database.db`
- Table name: `users`

## Future Improvements

- Implement incremental data loading.
- Generate data quality reports.
- Support multiple data sources.
- Add configurable pipeline settings.
- Expand automated test coverage.

## Author

**Shreya Ravindra Phase**

- GitHub: [Shreya721503](https://github.com/Shreya721503)
- LinkedIn: [Shreya Phase](https://www.linkedin.com/in/shreya-phase-015050222/)
- LeetCode: [Shreya2154](https://leetcode.com/u/Shreya2154/)
