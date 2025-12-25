# Table of Contents

* [kma\_pas.frequency](#kma_pas.frequency)
  * [freq\_abs](#kma_pas.frequency.freq_abs)
  * [freq\_rel](#kma_pas.frequency.freq_rel)
  * [freq\_cum\_abs](#kma_pas.frequency.freq_cum_abs)
  * [freq\_cum\_rel](#kma_pas.frequency.freq_cum_rel)

<a id="kma_pas.frequency"></a>

# kma\_pas.frequency

<a id="kma_pas.frequency.freq_abs"></a>

#### freq\_abs

```python
def freq_abs(data: pd.Series, dropna: bool = False) -> pd.Series
```

Calculate absolute frequency of elements in the list.

<a id="kma_pas.frequency.freq_rel"></a>

#### freq\_rel

```python
def freq_rel(data: pd.Series,
             round: int = 2,
             percentile: bool = True,
             dropna: bool = False) -> pd.Series
```

Calculate relative frequency of elements in the list.

<a id="kma_pas.frequency.freq_cum_abs"></a>

#### freq\_cum\_abs

```python
def freq_cum_abs(data: pd.Series, dropna: bool = False) -> pd.Series
```

Calculate cumulative absolute frequency of elements in the list.

<a id="kma_pas.frequency.freq_cum_rel"></a>

#### freq\_cum\_rel

```python
def freq_cum_rel(data: pd.Series,
                 round: int = 2,
                 percentile: bool = True,
                 dropna: bool = False) -> pd.Series
```

Calculate cumulative relative frequency of elements in the list.

