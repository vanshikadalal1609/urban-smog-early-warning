# Deployment Checklist

This project is a research prototype. Do not deploy as an operational alerting service until the required gates below are met.

## Data and quality
- [ ] Verify dataset provenance, licence and refresh cadence.
- [ ] Validate schema, timestamp timezone, station identifiers and duplicate keys.
- [ ] Add sensor flags for negative/impossible readings, flatlines and isolated uncorroborated spikes.
- [ ] Preserve raw observations and genuine pollution peaks.
- [ ] Monitor missingness, station availability and freshness.

## AQI correctness
- [ ] Implement CPCB pollutant sub-indices and averaging/sufficiency rules independently.
- [ ] Reconcile Python outputs against trusted CPCB reference examples.
- [ ] Document treatment of missing pollutants and station/city aggregation.

## Model validation
- [ ] Confirm issue-time feature availability and no target leakage.
- [ ] Retain chronological partitions and embargo.
- [ ] Improve AQI >=401 recall to the agreed target while tracking precision.
- [ ] Evaluate by city, season and event severity.
- [ ] Add block-bootstrap confidence intervals and probability calibration.
- [ ] Record model version, data window and reproducible metrics.

## Application and operations
- [ ] Complete PostgreSQL integration and reconciliation tests.
- [ ] Complete Streamlit city/station views and sensor-health display.
- [ ] Label GRAP outputs as non-official advisory scenarios.
- [ ] Add authentication/authorization if private operational data is used.
- [ ] Add logging, latency, uptime, drift and failure monitoring.
- [ ] Test stale/missing feeds and safe fallback behaviour.
- [ ] Obtain domain-owner sign-off before any operational use.

## Secrets
Never commit API keys, database passwords, tokens or raw restricted data. Use deployment environment variables/secrets.
