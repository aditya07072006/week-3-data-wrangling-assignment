# Week 3 – Python & Data Wrangling

This folder contains the files needed for the Week 3 assignment in the supplied **Week 3: Python & Data Wrangling** PDF.

## Assignment covered

- Load the supplied CSV dataset with Pandas.
- Handle missing values.
- Remove duplicate records.
- Filter rows using conditions.
- Create new columns from existing data.

## Files

- `data.csv` – original dataset supplied for the assignment.
- `week3_data_wrangling.py` – Python/Pandas solution.
- `cleaned_data.csv` – output generated after cleaning the dataset.
- `filtered_data.csv` – output generated after applying the row filter.

## How to run

1. Install Python if it is not already installed.
2. Open Command Prompt or the VS Code terminal in this folder.
3. Install Pandas:

   ```bash
   python -m pip install pandas
   ```

4. Run the assignment:

   ```bash
   python week3_data_wrangling.py
   ```

The script reads `data.csv` from the same folder and creates/updates `cleaned_data.csv` and `filtered_data.csv`.

## Cleaning decisions

- Exact duplicate rows are removed.
- Date values are normalized, including the date written as `YYYYMMDD`.
- The one row with a missing date is removed because it cannot be placed on a timeline reliably.
- Missing `Calories` values are filled with the median of the available `Calories` values.
- `Calories_per_Minute` and `Pulse_Category` are added as derived columns.
- The filtered output keeps rows where `Duration` is at least 45 minutes and `Pulse` is at least 100.

The source dataset contains a `Duration` value of 450. It is retained rather than silently changed because the assignment does not provide a verified correction for it.
