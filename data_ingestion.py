import yfinance as yf
import sqlite3

symbols = ["^NDX", "AAPL", "MSFT", "AMZN", "NVDA", "META", "GOOGL", "GOOG", "AVGO", "TSLA", "COST"]
conn = sqlite3.connect("ndx_analysis.db")

for symbol in symbols:
    data = yf.download(symbol, start="2000-01-01")
    data.reset_index(inplace=True)
    table = "ndx_daily" if symbol == "^NDX" else "company_daily"
    data['Symbol'] = symbol
    data.to_sql(table, conn, if_exists='append', index=False)
