import pandas as pd
from pathlib import Path

from data_inventory import get_csv_files, load_data


# --------------------------------------------------
# 1. Renommer les colonnes
# --------------------------------------------------

def rename_columns(dataset):

    columns_mapping = {
        "Date": "date_match",
        "HomeTeam": "equipe_domicile",
        "AwayTeam": "equipe_exterieur",
        "FTHG": "buts_domicile",
        "FTAG": "buts_exterieur",
        "FTR": "resultat_final",
        "HTHG": "buts_mi_temps_domicile",
        "HTAG": "buts_mi_temps_exterieur",
        "HTR": "resultat_mi_temps",
        "Referee": "arbitre",
        "HS": "tirs_domicile",
        "AS": "tirs_exterieur",
        "HST": "tirs_cadres_domicile",
        "AST": "tirs_cadres_exterieur",
        "HF": "fautes_domicile",
        "AF": "fautes_exterieur",
        "HC": "corners_domicile",
        "AC": "corners_exterieur",
        "HY": "cartons_jaunes_domicile",
        "AY": "cartons_jaunes_exterieur",
        "HR": "cartons_rouges_domicile",
        "AR": "cartons_rouges_exterieur"
    }

    return dataset.rename(columns=columns_mapping)


# --------------------------------------------------
# 2. Nettoyer et enregistrer le dataset
# --------------------------------------------------

def clean_dataset(input_file, output_file):

    print(f"\nLoading {input_file.name}...")
    
    dataset = pd.read_csv(input_file)
    dataset = rename_columns(dataset)
    dataset = drop_columns(dataset, ["arbitre"])
    dataset = convert_date_column(dataset, "date_match")
    output_file.parent.mkdir(parents=True, exist_ok=True)
    dataset.to_csv(output_file, index=False)
    
    print(f"Cleaned dataset saved: {output_file}")
    print(dataset.dtypes)
    print(dataset.isnull().sum())
    
    
    
def convert_date_column(dataset, date_column):
    """
    Convertit la colonne de date en format datetime.

    Args:
        dataset (pd.DataFrame): Le DataFrame contenant la colonne de date.
        date_column (str): Le nom de la colonne de date à convertir.

    Returns:
        pd.DataFrame: Le DataFrame avec la colonne de date convertie.
    """
    dataset[date_column] = pd.to_datetime(dataset[date_column], format="%Y-%m-%d", errors='coerce')
    return dataset


def drop_columns(dataset, columns_to_drop):
    """
    Supprime les colonnes spécifiées du DataFrame.

    Args:
        dataset (pd.DataFrame): Le DataFrame à modifier.
        columns_to_drop (list): Liste des noms de colonnes à supprimer.

    Returns:
        pd.DataFrame: Le DataFrame avec les colonnes supprimées.
    """
    return dataset.drop(columns=columns_to_drop, errors='ignore')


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
    
    print("\nDate range:")
    print(data["date_match"].min(), "to", data["date_match"].max())
    
    
    
def load_processed_dataset():

    project_directory = Path(__file__).resolve().parent.parent
    data_file = project_directory / "data" / "processed" / "season_23_24_cleaning.csv"
    dataset = pd.read_csv(data_file)
    return dataset


# --------------------------------------------------
# 3. Exécution du programme
# --------------------------------------------------

if __name__ == "__main__":

    project_directory = Path(__file__).resolve().parent.parent
    input_file = project_directory / "data" / "raw" / "season-2324.csv"
    output_file = project_directory / "data" / "processed" / "season_23_24_cleaning.csv"
    clean_dataset(input_file, output_file)
    data_directory = Path("data/processed")
    csv_files = get_csv_files(data_directory)
    datasets = {}
    
    for file_path in csv_files:
    
        file_name = file_path.stem
        print(f"\nLoading {file_name}...")
        try:
            df = load_data(file_path)
            df = convert_date_column(df, "date_match")
            datasets[file_name] = df
            inventory_data(df, file_name)
        except Exception as e:
            print(f"Unable to process {file_name}: {e}")
