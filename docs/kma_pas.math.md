# Table of Contents

* [kma\_pas.math](#kma_pas.math)
  * [log](#kma_pas.math.log)
  * [log10](#kma_pas.math.log10)
  * [log2](#kma_pas.math.log2)
  * [sqrt](#kma_pas.math.sqrt)
  * [pow](#kma_pas.math.pow)
  * [exp](#kma_pas.math.exp)
  * [abs](#kma_pas.math.abs)
  * [round](#kma_pas.math.round)
  * [floor](#kma_pas.math.floor)
  * [ceil](#kma_pas.math.ceil)
  * [reciprocal](#kma_pas.math.reciprocal)

<a id="kma_pas.math"></a>

# kma_pas.math

<a id="kma_pas.math.log"></a>

#### kma_pas.math.log

```python
def log(data: pd.Series | list | np.ndarray,
        base: Union[float, Literal["e", "natural"]] = "e") -> pd.Series
```

Apply logarithm transformation to data.

**Arguments**:

- `data` _pd.Series | list | np.ndarray_ - Input data to transform
- `base` _float | "e" | "natural", optional_ - Logarithm base. Default: "e"
  - "e" or "natural": Natural logarithm (ln)
  - 10: Common logarithm (log10)
  - 2: Binary logarithm (log2)
  - Any positive number: Custom base
  

**Returns**:

- `pd.Series` - Transformed data with logarithm applied
  

**Notes**:

  - Returns NaN for negative values and zero
  - Removes NA values before transformation
  

**Example**:

    ```python
    data = pd.Series([1, 10, 100, 1000])
    log(data, base=10)  # Returns [0, 1, 2, 3]
    ```
  
    ```python
    log(data)  # Natural log (base e)
    ```

<a id="kma_pas.math.log10"></a>

#### kma_pas.math.log10

```python
def log10(data: pd.Series | list | np.ndarray) -> pd.Series
```

Apply base-10 logarithm transformation to data.

**Arguments**:

- `data` _pd.Series | list | np.ndarray_ - Input data to transform
  

**Returns**:

- `pd.Series` - Transformed data with log10 applied
  

**Example**:

    ```python
    data = pd.Series([1, 10, 100, 1000])
    log10(data)  # Returns [0, 1, 2, 3]
    ```

<a id="kma_pas.math.log2"></a>

#### kma_pas.math.log2

```python
def log2(data: pd.Series | list | np.ndarray) -> pd.Series
```

Apply base-2 logarithm transformation to data.

**Arguments**:

- `data` _pd.Series | list | np.ndarray_ - Input data to transform
  

**Returns**:

- `pd.Series` - Transformed data with log2 applied
  

**Example**:

    ```python
    data = pd.Series([1, 2, 4, 8, 16])
    log2(data)  # Returns [0, 1, 2, 3, 4]
    ```

<a id="kma_pas.math.sqrt"></a>

#### kma_pas.math.sqrt

```python
def sqrt(data: pd.Series | list | np.ndarray) -> pd.Series
```

Apply square root transformation to data.

**Arguments**:

- `data` _pd.Series | list | np.ndarray_ - Input data to transform
  

**Returns**:

- `pd.Series` - Transformed data with square root applied
  

**Notes**:

  Returns NaN for negative values
  

**Example**:

    ```python
    data = pd.Series([1, 4, 9, 16, 25])
    sqrt(data)  # Returns [1, 2, 3, 4, 5]
    ```

<a id="kma_pas.math.pow"></a>

#### kma_pas.math.pow

```python
def pow(data: pd.Series | list | np.ndarray, exponent: float) -> pd.Series
```

Raise data to a power (exponentiation).

**Arguments**:

- `data` _pd.Series | list | np.ndarray_ - Input data (base values)
- `exponent` _float_ - Power to raise data to
  

**Returns**:

- `pd.Series` - Transformed data raised to the specified power
  

**Example**:

    ```python
    data = pd.Series([1, 2, 3, 4, 5])
    pow(data, 2)  # Returns [1, 4, 9, 16, 25] (squares)
    pow(data, 0.5)  # Returns [1, 1.414, 1.732, 2, 2.236] (square roots)
    pow(data, 3)  # Returns [1, 8, 27, 64, 125] (cubes)
    ```

<a id="kma_pas.math.exp"></a>

#### kma_pas.math.exp

```python
def exp(data: pd.Series | list | np.ndarray) -> pd.Series
```

Apply exponential function (e^x) to data.

**Arguments**:

- `data` _pd.Series | list | np.ndarray_ - Input data (exponents)
  

**Returns**:

- `pd.Series` - Transformed data with e^x applied
  

**Example**:

    ```python
    data = pd.Series([0, 1, 2, 3])
    exp(data)  # Returns [1, 2.718, 7.389, 20.086]
    ```

<a id="kma_pas.math.abs"></a>

#### kma_pas.math.abs

```python
def abs(data: pd.Series | list | np.ndarray) -> pd.Series
```

Apply absolute value transformation to data.

**Arguments**:

- `data` _pd.Series | list | np.ndarray_ - Input data to transform
  

**Returns**:

- `pd.Series` - Transformed data with absolute values
  

**Example**:

    ```python
    data = pd.Series([-5, -3, 0, 3, 5])
    abs(data)  # Returns [5, 3, 0, 3, 5]
    ```

<a id="kma_pas.math.round"></a>

#### kma_pas.math.round

```python
def round(data: pd.Series | list | np.ndarray, decimals: int = 0) -> pd.Series
```

Round data to specified number of decimal places.

**Arguments**:

- `data` _pd.Series | list | np.ndarray_ - Input data to round
- `decimals` _int, optional_ - Number of decimal places. Default: 0
  

**Returns**:

- `pd.Series` - Rounded data
  

**Example**:

    ```python
    data = pd.Series([1.234, 5.678, 9.012])
    round(data, 2)  # Returns [1.23, 5.68, 9.01]
    round(data)  # Returns [1, 6, 9]
    ```

<a id="kma_pas.math.floor"></a>

#### kma_pas.math.floor

```python
def floor(data: pd.Series | list | np.ndarray) -> pd.Series
```

Round down to nearest integer (floor function).

**Arguments**:

- `data` _pd.Series | list | np.ndarray_ - Input data to floor
  

**Returns**:

- `pd.Series` - Data rounded down to nearest integer
  

**Example**:

    ```python
    data = pd.Series([1.2, 2.7, -1.5, -2.8])
    floor(data)  # Returns [1, 2, -2, -3]
    ```

<a id="kma_pas.math.ceil"></a>

#### kma_pas.math.ceil

```python
def ceil(data: pd.Series | list | np.ndarray) -> pd.Series
```

Round up to nearest integer (ceiling function).

**Arguments**:

- `data` _pd.Series | list | np.ndarray_ - Input data to ceil
  

**Returns**:

- `pd.Series` - Data rounded up to nearest integer
  

**Example**:

    ```python
    data = pd.Series([1.2, 2.7, -1.5, -2.8])
    ceil(data)  # Returns [2, 3, -1, -2]
    ```

<a id="kma_pas.math.reciprocal"></a>

#### kma_pas.math.reciprocal

```python
def reciprocal(data: pd.Series | list | np.ndarray) -> pd.Series
```

Calculate reciprocal (1/x) of data.

**Arguments**:

- `data` _pd.Series | list | np.ndarray_ - Input data
  

**Returns**:

- `pd.Series` - Reciprocal values (1/x)
  

**Notes**:

  Returns infinity for zero values
  

**Example**:

    ```python
    data = pd.Series([1, 2, 4, 5, 10])
    reciprocal(data)  # Returns [1, 0.5, 0.25, 0.2, 0.1]
    ```

