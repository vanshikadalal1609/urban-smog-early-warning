CREATE SCHEMA IF NOT EXISTS staging;
CREATE SCHEMA IF NOT EXISTS ref;
CREATE SCHEMA IF NOT EXISTS analytics;
CREATE TABLE IF NOT EXISTS ref.stations (station_id TEXT PRIMARY KEY, station_name TEXT, city TEXT NOT NULL, state TEXT, status TEXT);
CREATE TABLE IF NOT EXISTS staging.station_hour (station_id TEXT NOT NULL, observed_at TIMESTAMP NOT NULL, pm25 DOUBLE PRECISION, pm10 DOUBLE PRECISION, no_value DOUBLE PRECISION, no2 DOUBLE PRECISION, nox DOUBLE PRECISION, nh3 DOUBLE PRECISION, co DOUBLE PRECISION, so2 DOUBLE PRECISION, o3 DOUBLE PRECISION, aqi DOUBLE PRECISION, aqi_bucket TEXT, source_file TEXT, ingested_at TIMESTAMPTZ DEFAULT now(), PRIMARY KEY(station_id, observed_at));
CREATE INDEX IF NOT EXISTS idx_station_hour_time ON staging.station_hour(observed_at);
CREATE INDEX IF NOT EXISTS idx_station_hour_station_time ON staging.station_hour(station_id, observed_at);
CREATE TABLE IF NOT EXISTS analytics.city_hour_forecast (city TEXT NOT NULL, issued_at TIMESTAMPTZ NOT NULL, target_at TIMESTAMPTZ NOT NULL, horizon_hours INTEGER NOT NULL CHECK(horizon_hours IN (6,12,24)), pm25_prediction DOUBLE PRECISION, model_version TEXT NOT NULL, created_at TIMESTAMPTZ DEFAULT now(), PRIMARY KEY(city, issued_at, horizon_hours, model_version));
