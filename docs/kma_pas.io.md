# Table of Contents

* [kma\_pas.io](#io)
  * [load\_rdata](#load_rdata)
  * [load\_json](#load_json)
  * [load\_csv](#load_csv)
  * [save\_rdata](#save_rdata)
  * [save\_json](#save_json)
  * [save\_csv](#save_csv)


---
<h3 id="io">kma_pas.io</h3>


---
<h3 id="load_rdata">load_rdata</h3>

```python
def load_rdata(filepath: str) -> Dict[str, pd.DataFrame]
```

Loads RData and returns a dict of DataFrames.


---
<h3 id="load_json">load_json</h3>

```python
def load_json(filepath: str) -> pd.DataFrame
```

Loads JSON file into a DataFrame.


---
<h3 id="load_csv">load_csv</h3>

```python
def load_csv(filepath: str) -> pd.DataFrame
```

Loads CSV file into a DataFrame.


---
<h3 id="save_rdata">save_rdata</h3>

```python
def save_rdata(data: Dict[str, pd.DataFrame], filepath: str)
```

Saves dict of DataFrames to RData file.


---
<h3 id="save_json">save_json</h3>

```python
def save_json(data: Any, filepath: str)
```

Saves dict to JSON, handling Numpy types automatically.


---
<h3 id="save_csv">save_csv</h3>

```python
def save_csv(data: pd.DataFrame, filepath: str)
```

Saves DataFrame to CSV.

