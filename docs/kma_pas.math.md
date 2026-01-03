# Table of Contents

* [kma\_pas.math](#math)
  * [log](#log)
  * [log10](#log10)
  * [log2](#log2)
  * [sqrt](#sqrt)
  * [pow](#pow)
  * [exp](#exp)
  * [abs](#abs)
  * [round](#round)
  * [floor](#floor)
  * [ceil](#ceil)
  * [reciprocal](#reciprocal)


---
### kma_pas.math


---
### log

```python
def log(data: pd.Series | list | np.ndarray,
        base: Union[float, Literal["e", "natural"]] = "e") -> pd.Series
```

Apply logarithm transformation to data.

<h4>Arguments:</h4>

- `data` _pd.Series | list | np.ndarray_ - Input data to transform
- `base` _float | "e" | "natural", optional_ - Logarithm base. Default: "e"
  - "e" or "natural": Natural logarithm (ln)
  - 10: Common logarithm (log10)
  - 2: Binary logarithm (log2)
  - Any positive number: Custom base
  

<h4>Returns:</h4>

- `pd.Series` - Transformed data with logarithm applied
  

<h4>Notes:</h4>

  - Returns NaN for negative values and zero
  - Removes NA values before transformation
  

<h4>Example:</h4>

```python
data = pd.Series([1, 10, 100, 1000])
log(data, base=10)  # Returns [0, 1, 2, 3]
```
  
```python
log(data)  # Natural log (base e)
```


---
### log10

```python
def log10(data: pd.Series | list | np.ndarray) -> pd.Series
```

Apply base-10 logarithm transformation to data.

<h4>Arguments:</h4>

- `data` _pd.Series | list | np.ndarray_ - Input data to transform
  

<h4>Returns:</h4>

- `pd.Series` - Transformed data with log10 applied
  

<h4>Example:</h4>

```python
data = pd.Series([1, 10, 100, 1000])
log10(data)  # Returns [0, 1, 2, 3]
```


---
### log2

```python
def log2(data: pd.Series | list | np.ndarray) -> pd.Series
```

Apply base-2 logarithm transformation to data.

<h4>Arguments:</h4>

- `data` _pd.Series | list | np.ndarray_ - Input data to transform
  

<h4>Returns:</h4>

- `pd.Series` - Transformed data with log2 applied
  

<h4>Example:</h4>

```python
data = pd.Series([1, 2, 4, 8, 16])
log2(data)  # Returns [0, 1, 2, 3, 4]
```


---
### sqrt

```python
def sqrt(data: pd.Series | list | np.ndarray) -> pd.Series
```

Apply square root transformation to data.

<h4>Arguments:</h4>

- `data` _pd.Series | list | np.ndarray_ - Input data to transform
  

<h4>Returns:</h4>

- `pd.Series` - Transformed data with square root applied
  

<h4>Notes:</h4>

  Returns NaN for negative values
  

<h4>Example:</h4>

```python
data = pd.Series([1, 4, 9, 16, 25])
sqrt(data)  # Returns [1, 2, 3, 4, 5]
```


---
### pow

```python
def pow(data: pd.Series | list | np.ndarray, exponent: float) -> pd.Series
```

Raise data to a power (exponentiation).

<h4>Arguments:</h4>

- `data` _pd.Series | list | np.ndarray_ - Input data (base values)
- `exponent` _float_ - Power to raise data to
  

<h4>Returns:</h4>

- `pd.Series` - Transformed data raised to the specified power
  

<h4>Example:</h4>

```python
data = pd.Series([1, 2, 3, 4, 5])
pow(data, 2)  # Returns [1, 4, 9, 16, 25] (squares)
pow(data, 0.5)  # Returns [1, 1.414, 1.732, 2, 2.236] (square roots)
pow(data, 3)  # Returns [1, 8, 27, 64, 125] (cubes)
```


---
### exp

```python
def exp(data: pd.Series | list | np.ndarray) -> pd.Series
```

Apply exponential function (e^x) to data.

<h4>Arguments:</h4>

- `data` _pd.Series | list | np.ndarray_ - Input data (exponents)
  

<h4>Returns:</h4>

- `pd.Series` - Transformed data with e^x applied
  

<h4>Example:</h4>

```python
data = pd.Series([0, 1, 2, 3])
exp(data)  # Returns [1, 2.718, 7.389, 20.086]
```


---
### abs

```python
def abs(data: pd.Series | list | np.ndarray) -> pd.Series
```

Apply absolute value transformation to data.

<h4>Arguments:</h4>

- `data` _pd.Series | list | np.ndarray_ - Input data to transform
  

<h4>Returns:</h4>

- `pd.Series` - Transformed data with absolute values
  

<h4>Example:</h4>

```python
data = pd.Series([-5, -3, 0, 3, 5])
abs(data)  # Returns [5, 3, 0, 3, 5]
```


---
### round

```python
def round(data: pd.Series | list | np.ndarray, decimals: int = 0) -> pd.Series
```

Round data to specified number of decimal places.

<h4>Arguments:</h4>

- `data` _pd.Series | list | np.ndarray_ - Input data to round
- `decimals` _int, optional_ - Number of decimal places. Default: 0
  

<h4>Returns:</h4>

- `pd.Series` - Rounded data
  

<h4>Example:</h4>

```python
data = pd.Series([1.234, 5.678, 9.012])
round(data, 2)  # Returns [1.23, 5.68, 9.01]
round(data)  # Returns [1, 6, 9]
```


---
### floor

```python
def floor(data: pd.Series | list | np.ndarray) -> pd.Series
```

Round down to nearest integer (floor function).

<h4>Arguments:</h4>

- `data` _pd.Series | list | np.ndarray_ - Input data to floor
  

<h4>Returns:</h4>

- `pd.Series` - Data rounded down to nearest integer
  

<h4>Example:</h4>

```python
data = pd.Series([1.2, 2.7, -1.5, -2.8])
floor(data)  # Returns [1, 2, -2, -3]
```


---
### ceil

```python
def ceil(data: pd.Series | list | np.ndarray) -> pd.Series
```

Round up to nearest integer (ceiling function).

<h4>Arguments:</h4>

- `data` _pd.Series | list | np.ndarray_ - Input data to ceil
  

<h4>Returns:</h4>

- `pd.Series` - Data rounded up to nearest integer
  

<h4>Example:</h4>

```python
data = pd.Series([1.2, 2.7, -1.5, -2.8])
ceil(data)  # Returns [2, 3, -1, -2]
```


---
### reciprocal

```python
def reciprocal(data: pd.Series | list | np.ndarray) -> pd.Series
```

Calculate reciprocal (1/x) of data.

<h4>Arguments:</h4>

- `data` _pd.Series | list | np.ndarray_ - Input data
  

<h4>Returns:</h4>

- `pd.Series` - Reciprocal values (1/x)
  

<h4>Notes:</h4>

  Returns infinity for zero values
  

<h4>Example:</h4>

```python
data = pd.Series([1, 2, 4, 5, 10])
reciprocal(data)  # Returns [1, 0.5, 0.25, 0.2, 0.1]
```

