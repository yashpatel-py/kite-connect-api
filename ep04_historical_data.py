from kite_auth import get_kite
import pandas as pd
from datetime import datetime, timedelta
import time

kite = get_kite()

# get full instruments list for NSE
instruments = kite.instruments("NSE")
df_instruments = pd.DataFrame(instruments)
print(df_instruments[["tradingsymbol", "instrument_token", "name"]])

# Fetch daily candels for Reliance (last 1 year)
historical = kite.historical_data(
    instrument_token=738561,
    from_date = datetime.now() - timedelta(days=365),
    to_date=datetime.now(),
    interval="day"
)

# conver to dataframe and also save in csv file

df = pd.DataFrame(historical)
df.to_csv("reliance_daily.csv", index=False)
print(f"Saved {len(df)} candles")

# Milti-stocks fetch with rate limiting
stocks = {"RELIANCE": 738561, "TCS": 2953217, "INFY": 408065, "HDFCBANK": 341249}

for name, token in stocks.items():
    data = kite.historical_data(
        instrument_token=token,
        from_date = datetime.now() - timedelta(days=365),
        to_date=datetime.now(),
        interval="day"
    )
    
    pd.DataFrame(data).to_csv(f"{name}_daily.csv", index=False)
    time.sleep(0.5)