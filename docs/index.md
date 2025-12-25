# 📚 KMA-PAS Documentation

> Python statistical library for UJEP KMA PAS course - R-compatible functions

## Quick Links

- [📖 API Reference](#api-reference)

## API Reference

### 📥 [I/O Functions](kma_pas.io.md) `STABLE`

| Function     | Description                             |
| ------------ | --------------------------------------- |
| `load_rdata` | Load RData file into dict of DataFrames |
| `load_json`  | Load JSON file into DataFrame           |
| `load_csv`   | Load CSV file into DataFrame            |
| `save_rdata` | Save dict of DataFrames to RData file   |
| `save_json`  | Save data to JSON file                  |
| `save_csv`   | Save DataFrame to CSV file              |

### 📊 [Frequency Analysis](kma_pas.frequency.md) `STABLE`

| Function            | Description                                                |
| ------------------- | ---------------------------------------------------------- |
| `freq_abs`          | Calculate absolute frequency                               |
| `freq_rel`          | Calculate relative frequency                               |
| `freq_cum_abs`      | Calculate cumulative absolute frequency                    |
| `freq_cum_rel`      | Calculate cumulative relative frequency                    |
| `freq_dist`         | Create frequency distribution table                        |
| `freq_dist_grouped` | Create frequency distribution table with interval grouping |

### 🔢 [Utilities](kma_pas.utilities.md) `SEMI-STABLE`

> [!NOTE]
> Table of functions will be added as soon as the utilities module is marked as stable.

### 📋 [Table Functions](kma_pas.table.md) `STABLE-ISH`

| Function     | Description                                       |
| ------------ | ------------------------------------------------- |
| `unique`     | Get unique values from a list or Series           |
| `table`      | Create a frequency table from a list or Series    |
| `prop_table` | Create a proportional table from a list or Series |
| `cbind`      | Column bind two or more DataFrames                |
| `droplevels` | Drop unused levels from a categorical Series      |
| `crosstab`   | Create a cross-tabulation table from two Series   |
| `pivot`      | Create a pivot table from a DataFrame             |
| `tapply`     | Apply a function over subsets of a DataFrame      |

> [!NOTE]
> module is stable, API will not change, but functions may be added in future or inner implementation may be improved.

### 📈 [Graphs](kma_pas.graphs.md) `STABLE-ISH`

| Function            | Description                                                              |
| ------------------- | ------------------------------------------------------------------------ |
| `plot_bar`          | Create a bar plot from a Series or DataFrame                             |
| `plot_pie`          | Create a pie chart from a Series or DataFrame                            |
| `plot_hist`         | Create a histogram from a Series or DataFrame                            |
| `plot_line`         | Create a line plot from a Series or DataFrame                            |
| `plot_scatter`      | Create a scatter plot from two Series or DataFrame                       |
| `plot_box`          | Create a box plot from a Series or DataFrame                             |
| `plot_distribution` | Create a distribution plot from a Series or DataFrame !! MIGHT CHANGE !! |
| `plot_poly`         | Create a frequency polygon from a Series or DataFrame                    |

> [!NOTE]
> module is stable, API will not change, but functions may be added in future or inner implementation may be improved.

---

**Generate docs:** `poetry run python pydoc-generation.py`

**Run tests:** `poetry run pytest`
