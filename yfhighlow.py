import yfinance as yf
from datetime import date, timedelta

end_date = date.today()
start_date = end_date - timedelta(days=365)

ticker = yf.Ticker("olaelec.ns")
hist = ticker.history(start=start_date, end=end_date)

high_52week = hist['High'].max()
low_52week = hist['Low'].min()

print(f"52 Week High: {high_52week}")
print(f"52 Week Low: {low_52week}")
