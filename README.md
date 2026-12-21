# financial-fraud-intelligence-lab

An exploratory financial fraud analytics project
investigating Ponzi scheme trends, economic instability,
technological developments and fraud detection.

## Current Features

- Historical data ingestion using Python and pandas
- Descriptive statistical analysis
- Year-over-year percentage change calculations
- Raw and processed data separation

## Data Sources

Ponzitracker:
- https://www.ponzitracker.com/2019-ponzi-schemes
- https://www.ponzitracker.com/2020-ponzi-schemes
- https://www.ponzitracker.com/2021-ponzi-schemes
- https://www.ponzitracker.com/home/ponzi-scheme-discoveries-hit-7-year-high-in-2023

## Limitations

The initial dataset covers 2019–2023 and primarily
large US Ponzi schemes. Counts represent discoveries,
not the total number of schemes operating.

The 2022 count uses the later published figure of 58.
The data has not been independently verified.

## Project Status

Early-stage development. Predictive models and
risk indicators have not yet been validated.

## Usage

From the project root, run:

python src/explore_data.py