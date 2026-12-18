# Model Card — Urban Smog Early Warning

## Intended use
Research and prototype decision support for exploring city-level PM2.5 forecasts and elevated-AQI risk from historical CPCB monitoring data. Not approved for public alerts, clinical decisions, regulatory enforcement or operational GRAP activation.

## Data
CPCB Air Quality Data in India distributed through Kaggle. The evaluated cohort covers ten cities, 88 stations and 2,136,336 station-hour records (2015–2020). Missingness is substantial and station coverage is uneven.

## Tasks
- PM2.5 regression at 6h, 12h and 24h horizons.
- 24h AQI hazard classification at AQI >=301 and AQI >=401.

## Evaluation design
Chronological 70/15/15 split with a 48-hour embargo. Threshold selection used validation data only; the test partition was reserved for final evaluation.

## Reported milestone performance
| Task | MAE | RMSE | R² |
|---|---:|---:|---:|
| PM2.5 +6h | 18.30 | 32.53 | 0.733 |
| PM2.5 +12h | 19.48 | 35.19 | 0.688 |
| PM2.5 +24h | 20.84 | 36.90 | 0.657 |

| Hazard | PR-AUC | Precision | Recall | F1 |
|---|---:|---:|---:|---:|
| AQI >=301 | 0.841 | 0.748 | 0.799 | 0.773 |
| AQI >=401 | 0.615 | 0.554 | 0.667 | 0.605 |

## Known limitations
- AQI targets use source-provided AQI values; independent CPCB sub-index/averaging reconciliation remains required.
- Severe-event recall (0.667) is below the PRD target (0.75).
- Missingness and uneven station coverage affect reliability; Ahmedabad has one station in the cohort.
- Historical data ends in 2020 and does not establish current performance.
- Weather, emissions, sensor maintenance and policy changes can cause distribution shift.

## Fairness and safety
Report performance by city, season and event severity before broader use. Do not suppress genuine pollution peaks through blanket clipping. Communicate uncertainty and missing-data status. Human review is mandatory.

## Next validation gates
CPCB AQI reconciliation, complete sensor QC, independent temporal robustness analysis, calibrated probabilities, uncertainty intervals, live-feed validation and operational monitoring.
