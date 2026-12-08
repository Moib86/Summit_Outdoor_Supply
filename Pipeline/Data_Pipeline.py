import pandas as pd
import os

from Expected_Schema import EXPECTED_SCHEMA
from Open_CSV import open_csv, check_required_files, source_file_path
from validate_schema import validate_csv


check_required_files(source_file_path)

