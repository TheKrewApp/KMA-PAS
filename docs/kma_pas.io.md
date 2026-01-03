# Table of Contents

* [kma\_pas.io](#kma_pas_io)
  * [load\_rdata](#kma_pas_io_load_rdata)
  * [load\_json](#kma_pas_io_load_json)
  * [load\_csv](#kma_pas_io_load_csv)
  * [save\_rdata](#kma_pas_io_save_rdata)
  * [save\_json](#kma_pas_io_save_json)
  * [save\_csv](#kma_pas_io_save_csv)


---
<h3 id="kma_pas_io">kma\_pas.io</h3>


---
<h3 id="kma_pas_io_load_rdata">load\_rdata</h3>

```python
def load_rdata(filepath: str) -> Dict[str, pd.DataFrame]
```

Loads RData and returns a dict of DataFrames.


---
<h3 id="kma_pas_io_load_json">load\_json</h3>

```python
def load_json(filepath: str) -> pd.DataFrame
```

Loads JSON file into a DataFrame.


---
<h3 id="kma_pas_io_load_csv">load\_csv</h3>

```python
def load_csv(filepath: str) -> pd.DataFrame
```

Loads CSV file into a DataFrame.


---
<h3 id="kma_pas_io_save_rdata">save\_rdata</h3>

```python
def save_rdata(data: Dict[str, pd.DataFrame], filepath: str)
```

Saves dict of DataFrames to RData file.


---
<h3 id="kma_pas_io_save_json">save\_json</h3>

```python
def save_json(data: Any, filepath: str)
```

Saves dict to JSON, handling Numpy types automatically.


---
<h3 id="kma_pas_io_save_csv">save\_csv</h3>

```python
def save_csv(data: pd.DataFrame, filepath: str)
```

Saves DataFrame to CSV.

