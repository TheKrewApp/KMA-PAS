# Table of Contents

* [kma\_pas.io](#kma_pas.io)
  * [load\_rdata](#kma_pas.io.load_rdata)
  * [load\_json](#kma_pas.io.load_json)
  * [load\_csv](#kma_pas.io.load_csv)
  * [save\_rdata](#kma_pas.io.save_rdata)
  * [save\_json](#kma_pas.io.save_json)
  * [save\_csv](#kma_pas.io.save_csv)


---
<a id="kma_pas_io"></a>

### kma\_pas.io


---
<a id="kma_pas_io_load_rdata"></a>

### load\_rdata

```python
def load_rdata(filepath: str) -> Dict[str, pd.DataFrame]
```

Loads RData and returns a dict of DataFrames.


---
<a id="kma_pas_io_load_json"></a>

### load\_json

```python
def load_json(filepath: str) -> pd.DataFrame
```

Loads JSON file into a DataFrame.


---
<a id="kma_pas_io_load_csv"></a>

### load\_csv

```python
def load_csv(filepath: str) -> pd.DataFrame
```

Loads CSV file into a DataFrame.


---
<a id="kma_pas_io_save_rdata"></a>

### save\_rdata

```python
def save_rdata(data: Dict[str, pd.DataFrame], filepath: str)
```

Saves dict of DataFrames to RData file.


---
<a id="kma_pas_io_save_json"></a>

### save\_json

```python
def save_json(data: Any, filepath: str)
```

Saves dict to JSON, handling Numpy types automatically.


---
<a id="kma_pas_io_save_csv"></a>

### save\_csv

```python
def save_csv(data: pd.DataFrame, filepath: str)
```

Saves DataFrame to CSV.

