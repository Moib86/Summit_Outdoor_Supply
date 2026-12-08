import pandas as pd
import os



# Here we are going to set the variables that are going to be used in the pipeline. This is a good practice to avoid hardcoding values in the code and make it more flexible and easier to maintain.

source_file_path = "C:\\Users\\karl\\Documents\\Practical Data Guy\\Summit Outdoor Supply\\CSV Files\\"  # Path to the source CSV file


def open_csv(file_path):
    """
    Opens a CSV file and returns a pandas DataFrame.

    Parameters:
    file_path (str): The path to the CSV file.

    Returns:
    pd.DataFrame: A DataFrame containing the data from the CSV file.
    """
    try:
        df = pd.read_csv(file_path)
        return df
    except FileNotFoundError:
        print(f"Error: The file at {file_path} was not found.")
        return None
    except pd.errors.EmptyDataError:
        print("Error: The file is empty.")
        return None
    except pd.errors.ParserError:
        print("Error: There was a parsing error while reading the file.")
        return None




# We need to check if we have all of the files in the source_file_path. If we don't have all of the files, we need to raise an error and stop the pipeline. files needed are customers.csv, order_items.csv, orders.csv, products.csv, payments.csv and returns.csv. We can use the os library to check if the files exist in the source_file_path.

def check_required_files(source_file_path):
    """
    Checks if all required CSV files are present in the source file path.

    Parameters:
    source_file_path (str): The path to the directory containing the CSV files.

    Raises:
    FileNotFoundError: If any of the required files are missing.
    """
    required_files = ["customers.csv", "order_items.csv", "orders.csv", "products.csv", "payments.csv", "returns.csv"]

    for file in required_files:
        if not os.path.isfile(os.path.join(source_file_path, file)):
            raise FileNotFoundError(f"Error: The required file {file} was not found in the source path {source_file_path}. Please ensure all required files are present before running the pipeline.")
        else:
            print(f"Found required file: {file}")