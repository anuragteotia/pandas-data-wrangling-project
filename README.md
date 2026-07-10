# Data Cleaning with Pandas — Week 3 Assignment

## 📌 Overview
This project is part of my Data Analytics internship (Week 3: Python & Data Wrangling). The task was to clean a messy real-world-style dataset using Python and Pandas — handling missing values, filtering rows, and creating new derived columns.

## 📂 Files
| File | Description |
|---|---|
| `data - data.csv` | Raw, uncleaned dataset (fitness tracking data: duration, date, pulse, calories) |
| `data wrangling.py` | Python script that cleans the dataset |
| `data_cleaned.csv` | Final cleaned dataset (output of the script) |

## 🧹 Issues Found in the Raw Data
- Inconsistent date formats (e.g. `2020/12/01'` with a stray quote, and one row as `20201226` with no separators)
- Missing values in the `Date` and `Calories` columns
- A duplicate row (`2020/12/12` appeared twice)
- An outlier in `Duration` (450 minutes vs. a normal range of 30–60)
- No sanity check on `Pulse` values

## 🛠️ Cleaning Steps
1. **Standardized the `Date` column** — stripped stray characters and converted to proper `datetime` using `pd.to_datetime()` with `format='mixed'` to handle inconsistent formats.
2. **Removed duplicate rows** using `drop_duplicates()`.
3. **Dropped the row with a missing date**, since it couldn't be reliably inferred.
4. **Filled missing `Calories` values** with the column mean.
5. **Handled the `Duration` outlier** by capping it at the median instead of removing the row entirely.
6. **Filtered rows** to keep only realistic `Pulse` values (between 0 and 200).

## ➕ New Columns Created
- **`Calories_per_Minute`** — Calories burned divided by workout duration.
- **`Pulse_Range`** — Difference between `Maxpulse` and `Pulse`.
- **`Intensity`** — Categorized workout as `High`, `Medium`, or `Low` based on `Calories_per_Minute`.

## ▶️ How to Run
1. Make sure Python and Pandas are installed:
   ```
   pip install pandas
   ```
2. Place `data wrangling.py` and `data - data.csv` in the same folder.
3. Run the script:
   ```
   python "data wrangling.py"
   ```
4. The cleaned dataset will be saved as `data_cleaned.csv` in the same folder.

## 📊 Before vs. After
| Metric | Before | After |
|---|---|---|
| Rows | 32 | 30 |
| Missing values | 3 (Date: 1, Calories: 2) | 0 |
| Duplicate rows | 1 | 0 |
| Columns | 5 | 8 |

## 🔧 Tools Used
- Python
- Pandas

## 📝 Notes
This is an early portfolio project as part of my data analyst learning path (SQL → Python/Pandas → Power BI/Tableau → portfolio projects). Next step: data visualization using Matplotlib and Seaborn.
