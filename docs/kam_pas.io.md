# Table of Contents

- [kma_pas.io](#kma_pas.io)
  - [load_rdata](#kma_pas.io.load_rdata)
  - [load_json](#kma_pas.io.load_json_df)
  - [load_csv](#kma_pas.io.load_csv)
  - [save_rdata](#kma_pas.io.save_rdata)
  - [save_json](#kma_pas.io.save_json)
  - [save_csv](#kma_pas.io.save_csv)

<a id="kma_pas.io"></a>

# kma_pas.io

<a id="kma_pas.io.load_rdata"></a>

#### load_rdata

```python
def load_rdata(filepath: str) -> Dict[str, pd.DataFrame]
```

Loads RData and returns a dict of DataFrames.

<a id="kma_pas.io.load_json_df"></a>

#### load_json

```python
def load_json(filepath: str) -> pd.DataFrame
```

Loads JSON file into a DataFrame.

<a id="kma_pas.io.load_csv"></a>

#### load_csv

```python
def load_csv(filepath: str) -> pd.DataFrame
```

Loads CSV file into a DataFrame.

<a id="kma_pas.io.save_rdata"></a>

#### save_rdata

```python
def save_rdata(data: Dict[str, pd.DataFrame], filepath: str)
```

Saves dict of DataFrames to RData file.

<a id="kma_pas.io.save_json"></a>

#### save_json

```python
def save_json(data: Any, filepath: str)
```

Saves dict to JSON, handling Numpy types automatically.

<a id="kma_pas.io.save_csv"></a>

#### save_csv

```python
def save_csv(data: pd.DataFrame, filepath: str)
```

Saves DataFrame to CSV.
