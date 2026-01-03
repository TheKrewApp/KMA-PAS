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

Loads RData and returns a dict of DataFrames.


---
### load_json

```python
def load_json(filepath: str) -> pd.DataFrame
```

Loads JSON file into a DataFrame.


---
### load_csv

```python
def load_csv(filepath: str) -> pd.DataFrame
```

Loads CSV file into a DataFrame.


---
### save_rdata

```python
def save_rdata(data: Dict[str, pd.DataFrame], filepath: str)
```

Saves dict of DataFrames to RData file.


---
### save_json

```python
def save_json(data: Any, filepath: str)
```

Saves dict to JSON, handling Numpy types automatically.


---
### save_csv

```python
def save_csv(data: pd.DataFrame, filepath: str)
```

Saves DataFrame to CSV.

