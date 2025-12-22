import pandas as pd
import numpy as np
import os
import json
from kma_pas.io import (
    load_rdata,
    load_json_df,
    load_csv,
    save_rdata,
    save_json,
    save_csv,
)


def test_load_rdata():
    """Test loading RData file."""
    data = load_rdata("data/Kojeni.RData")
    assert isinstance(data, dict)
    assert "Kojeni" in data
    assert isinstance(data["Kojeni"], pd.DataFrame)
    assert len(data["Kojeni"]) > 0


def test_load_rdata_nonexistent():
    """Test loading non-existent RData file."""
    data = load_rdata("nonexistent.RData")
    assert data == {}


def test_load_csv(tmp_path):
    """Test loading CSV file."""
    test_file = tmp_path / "test.csv"
    test_df = pd.DataFrame({"a": [1, 2, 3], "b": ["x", "y", "z"]})
    test_df.to_csv(test_file, index=False)

    result = load_csv(str(test_file))
    assert isinstance(result, pd.DataFrame)
    assert len(result) == 3
    assert list(result.columns) == ["a", "b"]


def test_load_csv_nonexistent():
    """Test loading non-existent CSV file."""
    result = load_csv("nonexistent.csv")
    assert isinstance(result, pd.DataFrame)
    assert len(result) == 0


def test_save_and_load_csv(tmp_path):
    """Test saving and loading CSV file."""
    test_file = tmp_path / "output.csv"
    test_df = pd.DataFrame({"col1": [1, 2, 3], "col2": ["a", "b", "c"]})

    save_csv(test_df, str(test_file))
    assert os.path.exists(test_file)

    loaded_df = load_csv(str(test_file))
    pd.testing.assert_frame_equal(loaded_df, test_df)


def test_save_json_with_numpy_types(tmp_path):
    """Test saving JSON with numpy types."""
    test_file = tmp_path / "test.json"
    test_data = {
        "int64": np.int64(42),
        "float64": np.float64(3.14),
        "array": np.array([1, 2, 3]),
        "regular": "string",
    }

    save_json(test_data, str(test_file))
    assert os.path.exists(test_file)

    with open(test_file, "r") as f:
        loaded = json.load(f)

    assert loaded["int64"] == 42
    assert isinstance(loaded["int64"], int)
    assert loaded["float64"] == 3.14
    assert isinstance(loaded["float64"], float)
    assert loaded["array"] == [1, 2, 3]
    assert loaded["regular"] == "string"


def test_save_json_regular_dict(tmp_path):
    """Test saving regular dict to JSON."""
    test_file = tmp_path / "regular.json"
    test_data = {"name": "test", "value": 123, "list": [1, 2, 3]}

    save_json(test_data, str(test_file))
    assert os.path.exists(test_file)

    with open(test_file, "r") as f:
        loaded = json.load(f)

    assert loaded == test_data


def test_load_json_df(tmp_path):
    """Test loading JSON as DataFrame."""
    test_file = tmp_path / "test.json"
    test_data = {"a": [1, 2, 3], "b": [4, 5, 6]}

    with open(test_file, "w") as f:
        json.dump(test_data, f)

    result = load_json_df(str(test_file))
    assert isinstance(result, pd.DataFrame)
    assert len(result) == 3
    assert list(result.columns) == ["a", "b"]


def test_load_json_df_nonexistent():
    """Test loading non-existent JSON file."""
    result = load_json_df("nonexistent.json")
    assert isinstance(result, pd.DataFrame)
    assert len(result) == 0


def test_save_rdata_single_dataframe(tmp_path):
    """Test saving single DataFrame to RData."""
    test_file = tmp_path / "output.RData"
    test_df = pd.DataFrame({"x": [1, 2, 3], "y": [4, 5, 6]})
    test_data = {"TestData": test_df}

    save_rdata(test_data, str(test_file))
    assert os.path.exists(test_file)

    loaded = load_rdata(str(test_file))
    assert "TestData" in loaded
    assert list(loaded["TestData"].columns) == ["x", "y"]
    assert loaded["TestData"]["x"].tolist() == [1, 2, 3]
    assert loaded["TestData"]["y"].tolist() == [4, 5, 6]
