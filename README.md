Deutsche Bahn Punctuality Analysis

An exploratory data analysis project investigating the punctuality of Deutsche Bahn passenger rail services in Germany using Python, DuckDB, Pandas, Matplotlib and data visualisation.

Project Overview

Train punctuality is an important measure of railway service reliability. This project analyses Deutsche Bahn passenger rail data to understand delay patterns, cancellation rates, and daily punctuality trends.

The current analysis focuses on December 1–31, 2025, using train-level operational data.

The project specifically focuses on services operated by Deutsche Bahn rather than treating all German railway operators as Deutsche Bahn.

Project Objectives

* Analyse arrival and departure punctuality.
* Investigate train delays and cancellations.
* Identify daily punctuality trends.
* Examine unusually high and negative delay values.
* Explore patterns that may affect railway service reliability.
* Develop meaningful visualisations and, eventually, an interactive dashboard.

Dataset

Data source: Bahn-Vorhersage – Parsed Train Delays

The dataset consists of daily Parquet files containing train operational information, including scheduled and actual times, delay values, train information, and station details.

Current dataset scope

Attribute	Details
Analysis period	December 1–31, 2025
Records	19,670,928
Columns	29
Operators	Deutsche Bahn passenger rail services
Format	Parquet

Raw and processed datasets are kept separately and are not included in this GitHub repository because of their size.

Methodology

The project follows these main stages:

1. Operator classification: Identify Deutsche Bahn-operated services using operator reference mappings and a classification file.
2. Data extraction: Extract the relevant December 2025 records using DuckDB.
3. Data validation and cleaning: Investigate missing values, extreme delays, duplicate records, and data consistency.
4. Exploratory data analysis: Analyse arrival, departure, cancellation, and daily punctuality metrics.
5. Visualisation: Communicate punctuality trends through charts and other visual outputs.
6. Dashboard development: Develop an interactive way to explore the results.

Punctuality Definition

For this project, a train event is considered punctual when its delay is less than 360 seconds (6 minutes).

* Punctual: delay below 360 seconds.
* Delayed: delay of 360 seconds or more.
* Cancelled events: excluded from the punctuality calculation denominator and analysed separately.

This is the analytical threshold used in this project, not a claim about Deutsche Bahn’s official punctuality definition.

Technology Stack

* Python – Data processing and analysis
* DuckDB – Efficient querying of large datasets
* Pandas – Data manipulation
* PyArrow – Parquet data handling
* Matplotlib and Seaborn – Data visualisation
* Plotly and Altair – Interactive visualisation
* Streamlit – Dashboard development
* GeoPandas and Folium – Geospatial tools

The complete package versions are available in requirements.txt.

Project Structure

deutsche-bahn-punctuality-analysis/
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
│   ├── investigate_extremem_delays.py
│   └── visualise_daily.py
│
├── visualisations/
│   └── daily_punctuality.png
│
├── dashboard/
├── notebooks/
│
├── classify_operators.py
├── operator_mapping.py
├── prepare_operator_review.py
├── update_operator_classification.py
│
├── requirements.txt
├── .gitignore
└── README.md

Installation

Clone the repository:

git clone https://github.com/YOUR_USERNAME/deutsche-bahn-punctuality-analysis.git
cd deutsche-bahn-punctuality-analysis

Create and activate a virtual environment:

python3 -m venv .venv
source .venv/bin/activate

Install the dependencies:

pip install -r requirements.txt

Note: The raw and processed datasets are not included in this repository. You will need to obtain the source data separately and configure the expected local data paths before running the analysis scripts.

Current Visualisation

Daily Arrival and Departure Punctuality

The chart compares daily arrival and departure punctuality throughout December 2025.

Project Status

The project is under active development.

* [x]	Dataset selection and extraction
* [x]	Operator classification workflow
* [x]	Initial arrival and departure analysis
* [x]	Daily punctuality analysis
* [x]	Initial daily punctuality visualisation
* [ ]	Complete data validation and cleaning
* [ ]	Further exploratory analysis
* [ ]	Additional visualisations
* [ ]	Interactive dashboard
* [ ]	Final project report

Future Work

* Investigate delay distributions and extreme delay events.
* Compare punctuality across train categories and stations.
* Explore time-of-day and day-of-week patterns.
* Develop an interactive Streamlit dashboard.
* Summarise findings and identify key trends in railway punctuality.

Disclaimer

This is an independent data analysis project for educational and analytical purposes. The analysis is based on the referenced dataset and its available operator classifications.