# Table of Contents

* [kma\_pas.frequency](#kma_pas_frequency)
  * [freq\_abs](#kma_pas_frequency_freq_abs)
  * [freq\_rel](#kma_pas_frequency_freq_rel)
  * [freq\_cum\_abs](#kma_pas_frequency_freq_cum_abs)
  * [freq\_cum\_rel](#kma_pas_frequency_freq_cum_rel)
  * [freq\_dist](#kma_pas_frequency_freq_dist)
  * [freq\_dist\_grouped](#kma_pas_frequency_freq_dist_grouped)


---
<h3 id="kma_pas_frequency">kma\_pas.frequency</h3>


---
<h3 id="kma_pas_frequency_freq_abs">freq\_abs</h3>

```python
def freq_abs(data: pd.Series) -> pd.Series
```

Calculate absolute frequency of elements in the list.


---
<h3 id="kma_pas_frequency_freq_rel">freq\_rel</h3>

```python
def freq_rel(data: pd.Series,
             decimal: int = 2,
             percentile: bool = True) -> pd.Series
```

Calculate relative frequency of elements in the list.


---
<h3 id="kma_pas_frequency_freq_cum_abs">freq\_cum\_abs</h3>

```python
def freq_cum_abs(data: pd.Series) -> pd.Series
```

Calculate cumulative absolute frequency of elements in the list.


---
<h3 id="kma_pas_frequency_freq_cum_rel">freq\_cum\_rel</h3>

```python
def freq_cum_rel(data: pd.Series,
                 decimal: int = 2,
                 percentile: bool = True) -> pd.Series
```

Calculate cumulative relative frequency of elements in the list.


---
<h3 id="kma_pas_frequency_freq_dist">freq\_dist</h3>

```python
def freq_dist(data: pd.Series,
              labels: List[str] = ["n(i)", "N(i)", "f(i)", "F(i)"],
              decimal: int | None = None,
              percentile=False) -> pd.DataFrame
```

Generate a frequency distribution table.


---
<h3 id="kma_pas_frequency_freq_dist_grouped">freq\_dist\_grouped</h3>

```python
def freq_dist_grouped(data: pd.Series,
                      labels: List[str] = ["n(i)", "N(i)", "f(i)", "F(i)"],
                      decimal: int | None = None,
                      percentile=False) -> pd.DataFrame
```

Generate a frequency distribution table with grouping.

