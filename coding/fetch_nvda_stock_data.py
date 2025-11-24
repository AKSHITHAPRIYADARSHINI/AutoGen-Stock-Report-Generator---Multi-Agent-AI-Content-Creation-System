# filename: fetch_nvda_stock_data.py
import yfinance as yf
import datetime

# Define the stock symbol and the date range
ticker = "NVDA"
end_date = datetime.datetime(2025, 9, 11)
start_date = end_date - datetime.timedelta(days=30)

# Get historical data for Nvidia (NVDA)
nvda_data = yf.download(ticker, start=start_date, end=end_date)

# Display the fetched data
print(nvda_data)