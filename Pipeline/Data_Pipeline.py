import pandas as pd
import os

from Expected_Schema import EXPECTED_SCHEMA
from Open_CSV import open_csv, check_required_files, source_file_path
from validate_schema import validate_csv

required_files = ["customers.csv", "order_items.csv", "orders.csv", "products.csv", "payments.csv", "returns.csv"]

check_required_files(source_file_path)


for files in required_files:
    file_path = os.path.join(source_file_path, files)
    df = open_csv(file_path)

    if df is not None:
        try:
            validate_csv(file_path, files)
            print(f"{files} has been validated successfully.")
        except ValueError as e:
            print(f"Validation error in {files}: {e}")
