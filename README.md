# Urban Smog Early-Warning System

A CPCB-data research prototype for 6h/12h/24h PM2.5 forecasting and 24-hour AQI hazard classification across ten Indian cities.

> Not an official CPCB service and not for operational or public-health decisions.

## Dataset
[Kaggle — Air Quality Data in India](https://www.kaggle.com/datasets/rohanrao/air-quality-data-in-india). Expected inputs: stations.csv, station_hour.csv, station_day.csv, city_day.csv (city_hour.csv optional). Raw data is not included in this repository.

Initial audit: 2,589,083 source station-hour rows; 2,136,336 records across 88 stations in Delhi, Gurugram, Lucknow, Patna, Jaipur, Ahmedabad, Mumbai, Kolkata, Chennai and Bengaluru. Coverage 2015-01-01 to 2020-07-01. Missingness is material: PM2.5 ~25%, PM10 ~46%, Xylene ~88%. Ahmedabad has one station in this cohort.

## Milestone results
Chronological 70/15/15 city-hour split with a 48-hour embargo. PM2.5 regression:

| Horizon | MAE | RMSE | R² |
|---|---:|---:|---:|
| 6h | 18.30 | 32.53 | 0.733 |
| 12h | 19.48 | 35.19 | 0.688 |
| 24h | 20.84 | 36.90 | 0.657 |

24-hour hazard classification (source AQI values aggregated to city-hour medians):

| Threshold | PR-AUC | Precision | Recall | F1 |
|---|---:|---:|---:|---:|
| AQI >=301 | 0.841 | 0.748 | 0.799 | 0.773 |
| AQI >=401 | 0.615 | 0.554 | 0.667 | 0.605 |

Thresholds selected on validation only. Severe-event recall is below the PRD target of 0.75. Source AQI labels still need independent CPCB AQI-engine reconciliation; these are milestone metrics, not production claims.

## Workflow
- Audit station-hour data and join station metadata.
- Preserve genuine pollution peaks; avoid blanket percentile clipping.
- Aggregate to city-hour and engineer time-series features.
- Use chronological partitions and an embargo to reduce leakage.
- Evaluate multiple forecast horizons and AQI hazard classifiers.
- Add explainability, PostgreSQL analytics and a Streamlit decision-support dashboard.

## Planned structure
`notebooks/` Colab workflow · `src/` reusable Python package · `sql/` PostgreSQL · `app/` Streamlit · `tests/` validation · `docs/` model card and architecture · `reports/` metrics and figures.

## Remaining work
Independent CPCB AQI implementation/reconciliation; complete sensor QC; improve severe-event recall; city/season robustness and block-bootstrap uncertainty; PostgreSQL integration; complete dashboard and GRAP scenario simulator; validate live ingestion, drift and latency.

## Reproducibility
Download CPCB data from Kaggle, upload required files to Google Colab, and run the notebook from top to bottom. Do not commit raw data or secrets. Binary model artifacts are not included in this initial commit.

## Disclaimer
Forecasts are estimates affected by missing observations, sensor faults, station coverage, weather and changing emissions. They require expert review and must not be represented as official regulatory alerts.
