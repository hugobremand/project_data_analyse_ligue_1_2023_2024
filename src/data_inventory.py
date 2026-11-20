import pandas as pd
from pathlib import Path


# --------------------------------------------------
# 1. Récupération des fichiers CSV
# --------------------------------------------------

def get_csv_files(directory):
    """
    Retrieve all CSV files from a directory.

    Parameters:
    directory (str): Path to the directory containing CSV files.

    Returns:
    list: List of CSV file paths.
    """

    directory = Path(directory)
    
    if not directory.exists():
        raise FileNotFoundError(f"The directory {directory} does not exist.")

    csv_files = list(directory.glob("*.csv"))

    if not csv_files:
        print(f"No CSV files found in {directory}")

    return csv_files


# --------------------------------------------------
# 2. Chargement des données
# --------------------------------------------------

def load_data(file_path):
    """
    Load a CSV file into a pandas DataFrame.

    Parameters:
    file_path (str or Path): Path to the CSV file.

    Returns:
    pd.DataFrame: Loaded DataFrame.
    """

    try:
        data = pd.read_csv(file_path)
        return data
    except (pd.errors.ParserError, UnicodeDecodeError, OSError) as e:
        raise RuntimeError(
            f"Error while loading {file_path}: {e}"
        ) from e


# --------------------------------------------------
# 3. Inventaire d'un dataset
# --------------------------------------------------

def inventory_data(data, file_name):
    """
    Display an inventory of a DataFrame.

    Parameters:
    data (pd.DataFrame): Dataset to analyze.
    file_name (str): Name of the dataset.
    """

    print("\n" + "=" * 60)
    print(f"DATASET: {file_name}")
    print("=" * 60)

    # Dataset dimensions
    print("\nDimensions:")
    print(f"Rows: {data.shape[0]}")
    print(f"Columns: {data.shape[1]}")

    # Column names
    print("\nColumns:")
    print(data.columns.tolist())

    # Data types
    print("\nData types:")
    print(data.dtypes)

    # Missing values
    print("\nMissing values:")
    print(data.isnull().sum())

    # Duplicate rows
    print("\nDuplicate rows:")
    print(data.duplicated().sum())
    
    

# --------------------------------------------------
# 4. Exécution du programme
# --------------------------------------------------

if __name__ == "__main__":

    data_directory = Path("data/raw")
    csv_files = get_csv_files(data_directory)
    datasets = {}

    for file_path in csv_files:
        
        file_name = file_path.stem
        print(f"\nLoading {file_name}...")
        try:
            df = load_data(file_path)
            # df = rename_columns(df)
            datasets[file_name] = df
            inventory_data(df, file_name)
        except Exception as e:
            print(f"Unable to process {file_name}: {e}")

    print("\nInventory completed.")
    print(f"Number of datasets loaded: {len(datasets)}")
    

