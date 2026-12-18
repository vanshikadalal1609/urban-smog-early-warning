"""Past-only time-series feature helpers."""
import pandas as pd
def make_lag_features(frame, group_col="City", time_col="Datetime", target_col="PM2.5", lags=(1,3,6,12,24)):
    missing={group_col,time_col,target_col}-set(frame.columns)
    if missing: raise ValueError(f"Missing required columns: {sorted(missing)}")
    out=frame.copy(); out[time_col]=pd.to_datetime(out[time_col],errors="coerce"); out=out.sort_values([group_col,time_col])
    grouped=out.groupby(group_col,sort=False)[target_col]
    for lag in lags: out[f"PM25_lag_{lag}h"]=grouped.shift(lag)
    return out
