# Table of Contents

* [kma\_pas.frequency](#kma_pas.frequency)
  * [freq\_abs](#kma_pas.frequency.freq_abs)
  * [freq\_rel](#kma_pas.frequency.freq_rel)
  * [freq\_cum\_abs](#kma_pas.frequency.freq_cum_abs)
  * [freq\_cum\_rel](#kma_pas.frequency.freq_cum_rel)
  * [freq\_dist](#kma_pas.frequency.freq_dist)
  * [freq\_dist\_grouped](#kma_pas.frequency.freq_dist_grouped)

<a id="kma_pas.frequency"></a>

# kma_pas.frequency

<a id="kma_pas.frequency.freq_abs"></a>

#### kma_pas.frequency.freq_abs

```python
def freq_abs(data: pd.Series) -> pd.Series
```

Calculate absolute frequency of elements in the list.

<a id="kma_pas.frequency.freq_rel"></a>

#### kma_pas.frequency.freq_rel

```python
def freq_rel(data: pd.Series,
             decimal: int = 2,
             percentile: bool = True) -> pd.Series
```

Calculate relative frequency of elements in the list.

<a id="kma_pas.frequency.freq_cum_abs"></a>

#### kma_pas.frequency.freq_cum_abs

```python
def freq_cum_abs(data: pd.Series) -> pd.Series
```

Calculate cumulative absolute frequency of elements in the list.

<a id="kma_pas.frequency.freq_cum_rel"></a>

#### kma_pas.frequency.freq_cum_rel

```python
def freq_cum_rel(data: pd.Series,
                 decimal: int = 2,
                 percentile: bool = True) -> pd.Series
```

Calculate cumulative relative frequency of elements in the list.

<a id="kma_pas.frequency.freq_dist"></a>

#### kma_pas.frequency.freq_dist

```python
def freq_dist(data: pd.Series,
              labels: List[str] = ["n(i)", "N(i)", "f(i)", "F(i)"],
              decimal: int | None = None,
              percentile=False) -> pd.DataFrame
```

Generate a frequency distribution table.

<a id="kma_pas.frequency.freq_dist_grouped"></a>

#### kma_pas.frequency.freq_dist_grouped

```python
def freq_dist_grouped(data: pd.Series,
                      labels: List[str] = ["n(i)", "N(i)", "f(i)", "F(i)"],
                      decimal: int | None = None,
                      percentile=False) -> pd.DataFrame
```

Generate a frequency distribution table with grouping.

