import yfinance as yf
import matplotlib.pyplot as plt

# Fetch stock data for OLA Electric (using NSE suffix .NS)
ticker = yf.Ticker("olaelec.ns")

# Get 1 year historical daily price data
hist = ticker.history(period="1y")

# Plot Closing prices
plt.figure(figsize=(10, 6))
plt.plot(hist.index, hist['Close'], label='Close Price')

plt.title('OLA Electric Close Price - Last 1 Year')
plt.xlabel('Date')
plt.ylabel('Price (INR)')
plt.legend()
plt.grid(True)
plt.show()
