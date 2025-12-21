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
    """Loads RData and returns a dict of DataFrames."""
    try:
        parsed = rdata.parser.parse_file(filepath)
        converted = rdata.conversion.convert(parsed, default_encoding="cp1250")
        if isinstance(converted, pd.DataFrame):
            return {"data": converted}
        return {k: v for k, v in converted.items() if isinstance(v, pd.DataFrame)}
    except Exception as e:
        print(f"❌ Error loading {filepath}: {e}")
        return {}


def load_json_df(filepath: str) -> pd.DataFrame:
    """Loads JSON file into a DataFrame."""
    try:
        df = pd.read_json(filepath, encoding="utf-8")
        return df
    except Exception as e:
        print(f"❌ Error loading {filepath}: {e}")
        return pd.DataFrame()


def load_csv(filepath: str) -> pd.DataFrame:
    """Loads CSV file into a DataFrame."""
    try:
        df = pd.read_csv(filepath, encoding="utf-8")
        return df
    except Exception as e:
        print(f"❌ Error loading {filepath}: {e}")
        return pd.DataFrame()


def save_rdata(data: Dict[str, pd.DataFrame], filepath: str):
    """Saves dict of DataFrames to RData file."""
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
    """Saves dict to JSON, handling Numpy types automatically."""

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
    """Saves DataFrame to CSV."""
    data.to_csv(filepath, index=False, encoding="utf-8")
    print(f"✅ Exported to {filepath}")
