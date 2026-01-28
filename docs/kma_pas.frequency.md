# Table of Contents

* [kma\_pas.frequency](#frequency)
  * [freq\_abs](#freq_abs)
  * [freq\_rel](#freq_rel)
  * [freq\_cum\_abs](#freq_cum_abs)
  * [freq\_cum\_rel](#freq_cum_rel)
  * [freq\_dist](#freq_dist)
  * [freq\_dist\_grouped](#freq_dist_grouped)


---
### kma_pas.frequency


---
### freq_abs

```python
def freq_abs(data: pd.Series) -> pd.Series
```

Calculate absolute frequency (count) of each unique value.

<h4>Arguments:</h4>

- `data` _pd.Series_ - Input data series
  

<h4>Returns:</h4>

- `pd.Series` - Frequency table with unique values as index and counts as values
  

<h4>Example:</h4>

```python
data = pd.Series(['A', 'B', 'A', 'C', 'B', 'A'])
freq_abs(data)
# A    3
# B    2
# C    1
```


---
### freq_rel

```python
def freq_rel(data: pd.Series,
             decimal: int = 2,
             percentile: bool = True) -> pd.Series
```

Calculate relative frequency (proportion or percentage) of each unique value.

<h4>Arguments:</h4>

- `data` _pd.Series_ - Input data series
- `decimal` _int, optional_ - Number of decimal places for rounding. Default: 2
- `percentile` _bool, optional_ - If True, returns percentages (0-100);
  if False, returns proportions (0-1). Default: True
  

<h4>Returns:</h4>

- `pd.Series` - Relative frequency table with unique values as index
  

<h4>Example:</h4>

```python
data = pd.Series(['A', 'B', 'A', 'C', 'B', 'A'])
freq_rel(data, percentile=True)
# A    50.0
# B    33.33
# C    16.67
```
  
```python
freq_rel(data, percentile=False)
# A    0.50
# B    0.33
# C    0.17
```


---
### freq_cum_abs

```python
def freq_cum_abs(data: pd.Series) -> pd.Series
```

Calculate cumulative absolute frequency (running total of counts).

<h4>Arguments:</h4>

- `data` _pd.Series_ - Input data series
  

<h4>Returns:</h4>

- `pd.Series` - Cumulative frequency table with running totals
  

<h4>Example:</h4>

```python
data = pd.Series(['A', 'B', 'A', 'C', 'B', 'A'])
freq_cum_abs(data)
# A    3
# B    5
# C    6
```
  

<h4>Notes:</h4>

  The last value equals the total number of observations.


---
### freq_cum_rel

```python
def freq_cum_rel(data: pd.Series,
                 decimal: int = 2,
                 percentile: bool = True) -> pd.Series
```

Calculate cumulative relative frequency (running total of proportions/percentages).

<h4>Arguments:</h4>

- `data` _pd.Series_ - Input data series
- `decimal` _int, optional_ - Number of decimal places for rounding. Default: 2
- `percentile` _bool, optional_ - If True, returns percentages (0-100);
  if False, returns proportions (0-1). Default: True
  

<h4>Returns:</h4>

- `pd.Series` - Cumulative relative frequency table
  

<h4>Example:</h4>

```python
data = pd.Series(['A', 'B', 'A', 'C', 'B', 'A'])
freq_cum_rel(data, percentile=True)
# A    50.0
# B    83.33
# C   100.0
```
  

<h4>Notes:</h4>

  The last value is always 1.0 (100%) representing the entire dataset.


---
### freq_dist

```python
def freq_dist(data: pd.Series,
              labels: List[str] = ["n(i)", "N(i)", "f(i)", "F(i)"],
              decimal: int | None = None,
              percentile=False) -> pd.DataFrame
```

Generate a complete frequency distribution table with all frequency types.

Creates a comprehensive frequency table with absolute frequencies, cumulative
absolute frequencies, relative frequencies, and cumulative relative frequencies.

<h4>Arguments:</h4>

- `data` _pd.Series_ - Input data series
- `labels` _List[str], optional_ - Column names for the output table. Default:
  - "n(i)": Absolute frequency
  - "N(i)": Cumulative absolute frequency
  - "f(i)": Relative frequency
  - "F(i)": Cumulative relative frequency
- `decimal` _int, optional_ - Number of decimal places for relative frequencies.
  If None, uses full precision. Default: None
- `percentile` _bool, optional_ - If True, shows relative frequencies as percentages;
  if False, as proportions. Default: False
  

<h4>Returns:</h4>

- `pd.DataFrame` - Frequency distribution table with 4 columns
  

<h4>Example:</h4>

```python
data = pd.Series(['A', 'B', 'A', 'C', 'B', 'A'])
freq_dist(data, percentile=True, decimal=2)
#    n(i)  N(i)   f(i)   F(i)
# A     3     3  50.00  50.00
# B     2     5  33.33  83.33
# C     1     6  16.67 100.00
```


---
### freq_dist_grouped

```python
def freq_dist_grouped(data: pd.Series,
                      labels: List[str] = ["n(i)", "N(i)", "f(i)", "F(i)"],
                      decimal: int | None = None,
                      percentile=False) -> pd.DataFrame
```

Generate a frequency distribution table for continuous data using bins/intervals.

Automatically groups continuous data into bins using histogram algorithm,
then creates a frequency distribution table for the binned data.

<h4>Arguments:</h4>

- `data` _pd.Series_ - Input data series (continuous values)
- `labels` _List[str], optional_ - Column names for the output table. Default:
  - "n(i)": Absolute frequency per bin
  - "N(i)": Cumulative absolute frequency
  - "f(i)": Relative frequency per bin
  - "F(i)": Cumulative relative frequency
- `decimal` _int, optional_ - Number of decimal places for relative frequencies.
  If None, uses full precision. Default: None
- `percentile` _bool, optional_ - If True, shows relative frequencies as percentages;
  if False, as proportions. Default: False
  

<h4>Returns:</h4>

- `pd.DataFrame` - Frequency distribution table with bins as row labels
  

<h4>Example:</h4>

```python
data = pd.Series([23, 45, 67, 34, 56, 78, 89, 12, 34, 56])
freq_dist_grouped(data, percentile=True, decimal=1)
#              n(i)  N(i)  f(i)   F(i)
# (10, 30]        1     1  10.0   10.0
# (30, 50]        3     4  30.0   40.0
# (50, 70]        4     8  40.0   80.0
# (70, 90]        2    10  20.0  100.0
```
  

<h4>Notes:</h4>

  Bins are created using histogram algorithm (Sturges' formula by default).
  Bin labels show intervals in format (lower, upper].

