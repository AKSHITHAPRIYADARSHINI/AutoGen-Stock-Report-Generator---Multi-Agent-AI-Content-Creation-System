# filename: fetch_nvidia_stock_data.py
import yfinance as yf

# Define the stock symbol and date range
symbol = 'NVDA'
start_date = '2025-08-11'
end_date = '2025-09-11'

# Fetch the stock data
nvidia_data = yf.download(symbol, start=start_date, end=end_date)

# Output the data
print(nvidia_data)