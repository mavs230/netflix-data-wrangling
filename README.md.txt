# Netflix Data Wrangling with Pandas

This project focuses on the crucial process of data wrangling and cleaning. Using a dataset of Netflix titles, this script leverages the Python Pandas library to transform raw, messy data into a clean, structured, and analysis-ready format.

---

## Key Data Cleaning & Transformation Tasks

- **Data Loading & Inspection:** Loaded the raw `.csv` dataset and performed an initial inspection of its structure, columns, and data types.
- **Column Renaming:** Standardized all column names to a consistent and readable format (e.g., `show_id` to `Show Id`).
- **Handling Missing Values:** Identified and systematically removed rows containing null or empty values to ensure data integrity.
- **Data Type Conversion:** Converted columns to their appropriate data types, such as transforming the `Date Added` string into a proper `datetime` object and `Release Year` into an integer.
- **Data Standardization:** Cleaned the `Country` column by mapping multiple country entries to a single, primary country based on a predefined list, or categorizing them as "Other".
- **Feature Engineering:** Extracted numerical values from the `Duration` column (e.g., "1 Season" -> `1`) and created separate, clean columns for movie minutes and TV show seasons.
- **Data Filtering & Subsetting:** Implemented functions to filter the dataset based on various criteria, such as actor names, keywords in titles, release year, and genre.

---

## Technologies Used

- Python 3
- Pandas
- NumPy

---

## Dataset

This project uses the "Netflix Movies and TV Shows" dataset. A copy of the dataset (`netflix_titles.csv`) is included in this repository.