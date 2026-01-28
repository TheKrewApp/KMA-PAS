import rdata
import pyreadr
import json
import pandas as pd
import numpy as np
from typing import Any, Dict

"""
I/O utilities for loading RData files and saving JSON.

Functions:
**Read**
- load_rdata: Load RData files into pandas DataFrames.
- load_json: Load JSON files.
- load_csv: Load CSV files into pandas DataFrames.
**Write**
- save_rdata: Save dict of DataFrames to RData file.
- save_json: Save data to JSON, handling Numpy types.
- save_csv: Save DataFrame to CSV file.
"""


def load_rdata(filepath: str) -> Dict[str, pd.DataFrame]:
    """Load RData file and return dictionary of DataFrames.

    Reads R data files (.rda, .RData) and extracts all DataFrame objects.

    Args:
        filepath (str): Path to the RData file

    Returns:
        Dict[str, pd.DataFrame]: Dictionary mapping object names to DataFrames.
            If file contains a single DataFrame, returns {"data": DataFrame}.
            If file contains multiple objects, returns only the DataFrames.

    Example:
        ```python
        # Load single dataset
        data = load_rdata("diamonds.rda")
        df = data["data"]  # Access the DataFrame
        ```

        ```python
        # Load file with multiple datasets
        datasets = load_rdata("multiple_data.rda")
        df1 = datasets["dataset1"]
        df2 = datasets["dataset2"]
        ```

    Note:
        - Uses cp1250 encoding for Czech/Central European characters
        - Non-DataFrame objects are filtered out
        - Returns empty dict if file cannot be loaded
    """
    try:
        parsed = rdata.parser.parse_file(filepath)
        converted = rdata.conversion.convert(parsed, default_encoding="cp1250")
        if isinstance(converted, pd.DataFrame):
            return {"data": converted}
        return {k: v for k, v in converted.items() if isinstance(v, pd.DataFrame)}
    except Exception as e:
        print(f"❌ Error loading {filepath}: {e}")
        return {}


def load_json(filepath: str) -> pd.DataFrame:
    """Load JSON file into a DataFrame.

    Args:
        filepath (str): Path to the JSON file

    Returns:
        pd.DataFrame: DataFrame containing the JSON data.
            Returns empty DataFrame if file cannot be loaded.

    Example:
        ```python
        df = load_json("data.json")
        ```

    Note:
        - Uses UTF-8 encoding
        - Expects JSON format compatible with pandas (array of objects or nested structure)
    """
    try:
        df = pd.read_json(filepath, encoding="utf-8")
        return df
    except Exception as e:
        print(f"❌ Error loading {filepath}: {e}")
        return pd.DataFrame()


def load_csv(filepath: str) -> pd.DataFrame:
    """Load CSV file into a DataFrame.

    Args:
        filepath (str): Path to the CSV file

    Returns:
        pd.DataFrame: DataFrame containing the CSV data.
            Returns empty DataFrame if file cannot be loaded.

    Example:
        ```python
        df = load_csv("data.csv")
        ```

    Note:
        - Uses UTF-8 encoding
        - Assumes standard CSV format with comma separator
        - First row is treated as column headers
    """
    try:
        df = pd.read_csv(filepath, encoding="utf-8")
        return df
    except Exception as e:
        print(f"❌ Error loading {filepath}: {e}")
        return pd.DataFrame()


def save_rdata(data: Dict[str, pd.DataFrame], filepath: str):
    """Save DataFrame(s) to RData file.

    Args:
        data (Dict[str, pd.DataFrame]): Dictionary with DataFrame name as key
            and DataFrame as value. Currently supports single DataFrame only.
        filepath (str): Path where RData file will be saved

    Returns:
        None: Prints success or error message

    Example:
        ```python
        df = pd.DataFrame({'a': [1, 2, 3], 'b': [4, 5, 6]})
        save_rdata({"mydata": df}, "output.rda")
        # ✅ Exported to output.rda
        ```

    Note:
        - Currently supports single DataFrame only
        - Multiple DataFrames support is not yet implemented
        - Compatible with R's load() function
    """
    try:
        if len(data) == 1:
            df_name, df = next(iter(data.items()))
            pyreadr.write_rdata(filepath, df, df_name=df_name)
        else:
            raise NotImplementedError("Multiple DataFrames not yet supported")
        print(f"✅ Exported to {filepath}")
    except Exception as e:
        print(f"❌ Error saving to {filepath}: {e}")


def save_json(data: Any, filepath: str):
    """Save data to JSON file, handling NumPy types automatically.

    Converts NumPy integers, floats, and arrays to standard Python types
    before saving to ensure JSON compatibility.

    Args:
        data (Any): Data to save (dict, list, DataFrame, Series, etc.)
        filepath (str): Path where JSON file will be saved

    Returns:
        None: Prints success message

    Example:
        ```python
        data = {"values": np.array([1, 2, 3]), "mean": np.float64(2.5)}
        save_json(data, "output.json")
        # ✅ Exported to output.json
        ```

    Note:
        - Automatically converts NumPy int64/float64 to Python int/float
        - Converts NumPy arrays to lists
        - Uses UTF-8 encoding
        - Pretty-prints with 2-space indentation
    """

    class NumpyEncoder(json.JSONEncoder):
        def default(self, o):
            if isinstance(o, (np.integer, np.int64)):  # type: ignore
                return int(o)
            if isinstance(o, (np.floating, np.float64)):  # type: ignore
                return float(o)
            if isinstance(o, np.ndarray):
                return o.tolist()
            return super().default(o)

    with open(filepath, "w", encoding="utf-8") as f:
        json.dump(data, f, cls=NumpyEncoder, indent=2)
    print(f"✅ Exported to {filepath}")


def save_csv(data: pd.DataFrame, filepath: str):
    """Save DataFrame to CSV file.

    Args:
        data (pd.DataFrame): DataFrame to save
        filepath (str): Path where CSV file will be saved

    Returns:
        None: Prints success message

    Example:
        ```python
        df = pd.DataFrame({'a': [1, 2, 3], 'b': [4, 5, 6]})
        save_csv(df, "output.csv")
        # ✅ Exported to output.csv
        ```

    Note:
        - Does not save index column
        - Uses UTF-8 encoding
        - Uses comma as separator
    """
    data.to_csv(filepath, index=False, encoding="utf-8")
    print(f"✅ Exported to {filepath}")
