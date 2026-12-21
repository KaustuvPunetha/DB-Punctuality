# DB-Punctuality 🚆

An exploratory data analysis project investigating the punctuality of Deutsche Bahn passenger rail services in Germany using Python, DuckDB, Pandas and data visualisation.

## 1. Project Overview

Train punctuality is an important measure of railway service reliability. This project analyses Deutsche Bahn passenger rail data to understand delay patterns, cancellation rates and daily punctuality trends.

The current analysis focuses on **December 1–31, 2025**, using train-level operational data.

The project specifically focuses on services operated by Deutsche Bahn rather than treating all German railway operators as Deutsche Bahn.

### Project Objectives

- Analyse arrival and departure punctuality.
- Investigate train delays and cancellations.
- Identify daily punctuality trends.
- Examine unusually high and negative delay values.
- Explore patterns that may affect railway service reliability.
- Develop meaningful visualisations and an interactive dashboard.

## 2. Dataset

**Data source:** [Bahn-Vorhersage – Parsed Train Delays](https://bahnvorhersage.de/en/open-data/parsed-train-delays/)

The dataset consists of daily Parquet files containing train operational information, including scheduled and actual times, delay values, train information and station details.

### Dataset Scope

| Attribute | Details |
|---|---|
| Analysis period | December 1–31, 2025 |
| Records | 19,670,928 |
| Columns | 29 |
| Operators | Deutsche Bahn passenger rail services |
| Format | Parquet |

Raw and processed datasets are kept separately and are not included in this GitHub repository because of their size.

## 3. Methodology

1. **Operator classification:** Identify Deutsche Bahn-operated services using operator reference mappings and a classification file.
2. **Data extraction:** Extract the relevant December 2025 records using DuckDB.
3. **Data validation and cleaning:** Investigate missing values, extreme delays, duplicate records and data consistency.
4. **Exploratory data analysis:** Analyse arrival, departure, cancellation and daily punctuality metrics.
5. **Visualisation:** Communicate punctuality trends through charts and other visual outputs.
6. **Dashboard development:** Develop an interactive way to explore the results.

## 4. Punctuality Definition

For this project, a train event is considered punctual when its delay is less than **360 seconds (6 minutes)**.

- **Punctual:** Delay below 360 seconds.
- **Delayed:** Delay of 360 seconds or more.
- **Cancelled events:** Excluded from the punctuality calculation denominator and analysed separately.

This is the analytical threshold used in this project, not a claim about Deutsche Bahn's official punctuality definition.

## 5. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| DuckDB | Efficient querying of large datasets |
| Pandas | Data manipulation |
| PyArrow | Parquet data handling |
| Matplotlib and Seaborn | Data visualisation |
| Plotly and Altair | Interactive visualisation |
| Streamlit | Dashboard development |
| GeoPandas and Folium | Geospatial tools |

Package versions are available in `requirements.txt`.

## 6. Project Structure

```text
DB-Punctuality/
│
├── data/
│   └── reference/
│       ├── operator_classification.csv
│       ├── iris-owner-mappings.json
│       └── top20_operators.csv
│
├── src/
│   ├── eda_arrivals.py
│   ├── eda_departures.py
│   ├── eda_daily.py
│   ├── extract_db_data.py
│   ├── clean_data.py
│   ├── investigate_extreme_delays.py
│   └── visualise_daily.py
│
├── visualisations/
│   └── daily_punctuality.png
│
├── classify_operators.py
├── operator_mapping.py
├── prepare_operator_review.py
├── update_operator_classification.py
├── requirements.txt
├── .gitignore
└── README.md