# Hotel Booking Dashboard

A simple Streamlit dashboard to explore hotel booking demand and cancellations. Filters update the KPI cards, charts and table together.

## Data

The original `data/H1.csv` and `data/H2.csv` contain resort and city hotel bookings from July 2015 to August 2017, including canceled bookings.
Source: Antonio, de Almeida and Nunes, "Hotel booking demand datasets", Data in Brief 22 (2019), 41-49. https://doi.org/10.1016/j.dib.2018.11.126
Article and original files: https://pmc.ncbi.nlm.nih.gov/articles/PMC6297060/
The source article is available under CC BY 4.0: https://creativecommons.org/licenses/by/4.0/. The app combines the files and adds derived fields for analysis; the original CSVs are unchanged.

## Run locally

Install Python 3.10 or newer and add it to PATH. On Windows, open Command Prompt in this folder and run:

```text
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

On macOS or Linux, activate with `source .venv/bin/activate`. Open the local URL shown in the terminal.

## How to use

Choose an arrival-date range, hotel, market segments, lead-time range and optional country-code search in the sidebar. Reset filters restores the defaults.

## Method and interpretation

The loader joins the two files, trims text, handles missing country codes, builds an intended arrival date and adds week and weekend nights. Original CSVs are unchanged.
Cancellation rate is canceled bookings divided by all selected bookings. ADR is an average daily rate, not revenue. The scatter and violin plots use a reproducible sample of up to 2,000 records.
This is historical observational data from two hotels, not a representative forecast for all hotels. Arrival dates are intended dates even for cancellations. Missing values and extreme rates can affect comparisons; correlations do not prove causation.

## files

`app.py` builds the page, `filters.py` loads and filters data, and `charts.py` creates the plots. The notebook contains exploratory analysis.

## Quick demo

Start the app and explain that the cards summarize selected bookings, including cancellations. Select City hotel, add Online TA in Market segment and search for PRT. The cards, charts and table update together. Use Reset filters to return to all bookings. Explain that arrival dates are intended dates and the scatter and violin plots use a sample. Finish by showing the notebook and data source.
