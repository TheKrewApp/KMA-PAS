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

| Function       | Description                             |
| -------------- | --------------------------------------- |
| `freq_abs`     | Calculate absolute frequency            |
| `freq_rel`     | Calculate relative frequency            |
| `freq_cum_abs` | Calculate cumulative absolute frequency |
| `freq_cum_rel` | Calculate cumulative relative frequency |

### 🔢 [Utilities](kma_pas.utilities.md) `SEMI-STABLE`

> [!NOTE]
> Table of functions will be added as soon as the utilities module is marked as stable.

### 📋 [Table Functions](kma_pas.table.md) `SEMI-STABLE`

> [!NOTE]
> Table of functions will be added as soon as the table module is marked as stable.

### 📈 [Graphs](kma_pas.graphs.md) `SEMI-STABLE`

> [!NOTE]
> Table of functions will be added as soon as the graphs module is marked as stable.

---

**Generate docs:** `poetry run python pydoc-generation.py`

**Run tests:** `poetry run pytest`
