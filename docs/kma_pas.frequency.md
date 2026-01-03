# Table of Contents

* [kma\_pas.frequency](#kma_pas_frequency)
  * [freq\_abs](#kma_pas_frequency_freq_abs)
  * [freq\_rel](#kma_pas_frequency_freq_rel)
  * [freq\_cum\_abs](#kma_pas_frequency_freq_cum_abs)
  * [freq\_cum\_rel](#kma_pas_frequency_freq_cum_rel)
  * [freq\_dist](#kma_pas_frequency_freq_dist)
  * [freq\_dist\_grouped](#kma_pas_frequency_freq_dist_grouped)


---
<h3 id="kma_pas_frequency">kma_pas.frequency</h3>


---
<h3 id="kma_pas_frequency_freq_abs">freq_abs</h3>

```python
def freq_abs(data: pd.Series) -> pd.Series
```

Calculate absolute frequency of elements in the list.


---
<h3 id="kma_pas_frequency_freq_rel">freq_rel</h3>

```python
def freq_rel(data: pd.Series,
             decimal: int = 2,
             percentile: bool = True) -> pd.Series
```

Calculate relative frequency of elements in the list.


---
<h3 id="kma_pas_frequency_freq_cum_abs">freq_cum_abs</h3>

```python
def freq_cum_abs(data: pd.Series) -> pd.Series
```

Calculate cumulative absolute frequency of elements in the list.


---
<h3 id="kma_pas_frequency_freq_cum_rel">freq_cum_rel</h3>

```python
def freq_cum_rel(data: pd.Series,
                 decimal: int = 2,
                 percentile: bool = True) -> pd.Series
```

Calculate cumulative relative frequency of elements in the list.


---
<h3 id="kma_pas_frequency_freq_dist">freq_dist</h3>

```python
def freq_dist(data: pd.Series,
              labels: List[str] = ["n(i)", "N(i)", "f(i)", "F(i)"],
              decimal: int | None = None,
              percentile=False) -> pd.DataFrame
```

Generate a frequency distribution table.


---
<h3 id="kma_pas_frequency_freq_dist_grouped">freq_dist_grouped</h3>

```python
def freq_dist_grouped(data: pd.Series,
                      labels: List[str] = ["n(i)", "N(i)", "f(i)", "F(i)"],
                      decimal: int | None = None,
                      percentile=False) -> pd.DataFrame
```

Generate a frequency distribution table with grouping.

