# Architecture Overview

## Current research pipeline
1. **Ingestion:** CPCB station-hour observations and station metadata.
2. **Audit:** schema, time coverage, missingness, station coverage and key checks.
3. **Cohort:** ten-city selection and station-to-city mapping.
4. **Feature engineering:** city-hour aggregation, lags and rolling temporal features; features must be available at forecast issue time.
5. **Validation:** chronological train/validation/test partitions with a 48-hour embargo.
6. **Modelling:** PM2.5 regression at 6h/12h/24h and 24h AQI hazard classification.
7. **Evaluation:** regression errors, PR-AUC, precision, recall and F1; city/season breakdowns and block-bootstrap intervals are planned validation additions.
8. **Presentation:** planned Streamlit decision-support dashboard with city overview, station drill-down, sensor health and GRAP scenario simulation.

## Target deployment architecture (not yet complete)
- **Storage:** PostgreSQL staging, reference and analytics schemas.
- **Batch/stream ingestion:** validated CPCB-compatible observations with provenance and freshness metadata.
- **Quality layer:** physically invalid values, flatlines, missingness and corroboration flags; preserve raw values and avoid blanket removal of high readings.
- **Forecast service:** versioned models with issue time, horizon, prediction, uncertainty and model version.
- **Dashboard:** map/overview, city and station details, sensor-health status and clearly labelled advisory scenarios.
- **Monitoring:** data freshness, schema drift, feature drift, prediction drift, latency and failure alerts.

## Safety boundary
The GRAP component is a scenario/advisory prototype only. It must not publish or imply official orders. Any operational deployment requires domain-owner approval, independent validation and human oversight.
