import pandas as pd
from src.aqew.features import make_lag_features

def test_lags_use_past_rows_only():
    frame=pd.DataFrame({"City":["A"]*4,"Datetime":pd.date_range("2020-01-01",periods=4,freq="h"),"PM2.5":[10,20,30,40]})
    out=make_lag_features(frame,lags=(1,))
    assert pd.isna(out.loc[0,"PM25_lag_1h"])
    assert out.loc[1,"PM25_lag_1h"] == 10
