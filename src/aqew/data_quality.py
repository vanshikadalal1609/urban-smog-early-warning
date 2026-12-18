"""Conservative sensor QC flags; never overwrite raw measurements."""
import pandas as pd
POLLUTANTS=["PM2.5","PM10","NO","NO2","NOx","NH3","CO","SO2","O3","Benzene","Toluene","Xylene"]
def flag_quality(frame, flatline_window=24):
    out=frame.copy(); cols=[c for c in POLLUTANTS if c in out.columns]
    out["qc_negative_value"]=out[cols].lt(0).any(axis=1) if cols else False
    out["qc_flatline"]=False
    if "StationId" in out and "Datetime" in out:
        out=out.sort_values(["StationId","Datetime"])
        for col in cols:
            run=out.groupby("StationId",dropna=False)[col].transform(lambda s:s.eq(s.shift()).rolling(flatline_window,min_periods=flatline_window).sum())
            out["qc_flatline"] |= run.ge(flatline_window-1).fillna(False)
    out["qc_review_required"]=out["qc_negative_value"] | out["qc_flatline"]
    return out
