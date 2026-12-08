import pandas as pd

from Expected_Schema import EXPECTED_SCHEMA



def validate_csv(file_path, file_name, EXPECTED_SCHEMAS=EXPECTED_SCHEMA):

    #file_name = file_path.split("/")[-1]
    #print(file_name)

    if file_name not in EXPECTED_SCHEMAS:
        raise ValueError(f"No schema defined for {file_name}")

    expected_schema = EXPECTED_SCHEMAS[file_name]

    # Read CSV
    df = pd.read_csv(file_path)

    # Check columns
    expected_columns = set(expected_schema.keys())
    actual_columns = set(df.columns)

    missing = expected_columns - actual_columns
    unexpected = actual_columns - expected_columns

    errors = []

    if missing:
        errors.append(f"Missing columns: {sorted(missing)}")

    if unexpected:
        errors.append(f"Unexpected columns: {sorted(unexpected)}")

    # Check data types
    for column, expected_type in expected_schema.items():

        if column not in df.columns:
            continue

        try:
            if expected_type == "datetime64[ns]":
                converted = pd.to_datetime(
                    df[column],
                    errors="raise"
                )

            elif expected_type == "int64":
                converted = pd.to_numeric(
                    df[column],
                    errors="raise"
                )

                if converted.isna().any():
                    raise ValueError("Null values found")

                if not (converted % 1 == 0).all():
                    raise ValueError("Non-integer values found")

            elif expected_type == "float64":
                converted = pd.to_numeric(
                    df[column],
                    errors="raise"
                )

            elif expected_type == "string":
                converted = df[column].astype("string")

            else:
                raise ValueError(
                    f"Unsupported type: {expected_type}"
                )

        except (ValueError, TypeError) as error:
            errors.append(
                f"Column '{column}' failed type validation. "
                f"Expected {expected_type}. Error: {error}"
            )

    # Final result
    if errors:
        print(f"VALIDATION FAILED: {file_name}")

        for error in errors:
            print(f" - {error}")

        return False

    print(f"VALIDATION PASSED: {file_name}")

    return True