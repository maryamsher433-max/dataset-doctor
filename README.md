# Dataset Doctor

An interactive CSV data quality inspector built with **Python**, **Streamlit**, **Pandas**, and **Matplotlib**.

## Features
- Overview metrics (rows, columns, missing cells, duplicate rows)
- Dataset preview and column-level data types, missing counts, percentages, and unique values
- Automated quality warnings (missing values, duplicates, constant columns)
- Numeric summary statistics and interactive histograms

## Run Locally
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
