# Table of Contents

* [kma\_pas.io](#io)
  * [load\_rdata](#load_rdata)
  * [load\_json](#load_json)
  * [load\_csv](#load_csv)
  * [save\_rdata](#save_rdata)
  * [save\_json](#save_json)
  * [save\_csv](#save_csv)


---
### kma_pas.io


---
### load_rdata

```python
def load_rdata(filepath: str) -> Dict[str, pd.DataFrame]
```

Load RData file and return dictionary of DataFrames.

Reads R data files (.rda, .RData) and extracts all DataFrame objects.

<h4>Arguments:</h4>

- `filepath` _str_ - Path to the RData file
  

<h4>Returns:</h4>

  Dict[str, pd.DataFrame]: Dictionary mapping object names to DataFrames.
  If file contains a single DataFrame, returns {"data": DataFrame}.
  If file contains multiple objects, returns only the DataFrames.
  

<h4>Example:</h4>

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
  

<h4>Notes:</h4>

  - Uses cp1250 encoding for Czech/Central European characters
  - Non-DataFrame objects are filtered out
  - Returns empty dict if file cannot be loaded


---
### load_json

```python
def load_json(filepath: str) -> pd.DataFrame
```

Load JSON file into a DataFrame.

<h4>Arguments:</h4>

- `filepath` _str_ - Path to the JSON file
  

<h4>Returns:</h4>

- `pd.DataFrame` - DataFrame containing the JSON data.
  Returns empty DataFrame if file cannot be loaded.
  

<h4>Example:</h4>

```python
df = load_json("data.json")
```
  

<h4>Notes:</h4>

  - Uses UTF-8 encoding
  - Expects JSON format compatible with pandas (array of objects or nested structure)


---
### load_csv

```python
def load_csv(filepath: str) -> pd.DataFrame
```

Load CSV file into a DataFrame.

<h4>Arguments:</h4>

- `filepath` _str_ - Path to the CSV file
  

<h4>Returns:</h4>

- `pd.DataFrame` - DataFrame containing the CSV data.
  Returns empty DataFrame if file cannot be loaded.
  

<h4>Example:</h4>

```python
df = load_csv("data.csv")
```
  

<h4>Notes:</h4>

  - Uses UTF-8 encoding
  - Assumes standard CSV format with comma separator
  - First row is treated as column headers


---
### save_rdata

```python
def save_rdata(data: Dict[str, pd.DataFrame], filepath: str)
```

Save DataFrame(s) to RData file.

<h4>Arguments:</h4>

- `data` _Dict[str, pd.DataFrame]_ - Dictionary with DataFrame name as key
  and DataFrame as value. Currently supports single DataFrame only.
- `filepath` _str_ - Path where RData file will be saved
  

<h4>Returns:</h4>

- `None` - Prints success or error message
  

<h4>Example:</h4>

```python
df = pd.DataFrame({'a': [1, 2, 3], 'b': [4, 5, 6]})
save_rdata({"mydata": df}, "output.rda")
# ✅ Exported to output.rda
```
  

<h4>Notes:</h4>

  - Currently supports single DataFrame only
  - Multiple DataFrames support is not yet implemented
  - Compatible with R's load() function


---
### save_json

```python
def save_json(data: Any, filepath: str)
```

Save data to JSON file, handling NumPy types automatically.

Converts NumPy integers, floats, and arrays to standard Python types
before saving to ensure JSON compatibility.

<h4>Arguments:</h4>

- `data` _Any_ - Data to save (dict, list, DataFrame, Series, etc.)
- `filepath` _str_ - Path where JSON file will be saved
  

<h4>Returns:</h4>

- `None` - Prints success message
  

<h4>Example:</h4>

```python
data = {"values": np.array([1, 2, 3]), "mean": np.float64(2.5)}
save_json(data, "output.json")
# ✅ Exported to output.json
```
  

<h4>Notes:</h4>

  - Automatically converts NumPy int64/float64 to Python int/float
  - Converts NumPy arrays to lists
  - Uses UTF-8 encoding
  - Pretty-prints with 2-space indentation


---
### save_csv

```python
def save_csv(data: pd.DataFrame, filepath: str)
```

Save DataFrame to CSV file.

<h4>Arguments:</h4>

- `data` _pd.DataFrame_ - DataFrame to save
- `filepath` _str_ - Path where CSV file will be saved
  

<h4>Returns:</h4>

- `None` - Prints success message
  

<h4>Example:</h4>

```python
df = pd.DataFrame({'a': [1, 2, 3], 'b': [4, 5, 6]})
save_csv(df, "output.csv")
# ✅ Exported to output.csv
```
  

<h4>Notes:</h4>

  - Does not save index column
  - Uses UTF-8 encoding
  - Uses comma as separator

