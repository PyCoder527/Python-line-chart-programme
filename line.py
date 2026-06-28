import subprocess
import sys

def update_dependencies():
    """Automatically upgrades yfinance to the latest version to handle Yahoo updates."""
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "--upgrade", "yfinance"])
        print("yfinance is up to date!")
    except Exception as e:
        print(f"Could not automatically update yfinance: {e}")

# Run the update before importing the rest of your logic
update_dependencies()

import datetime as dt
import numpy as np
import yfinance as yf
import matplotlib.pyplot as plt

endDate = dt.datetime.now()
startDate = endDate - dt.timedelta(days=365*5)
# print(endDate)
# print(startDate)

ticker = ["RBLX", 'TATAPOWER.NS']

df = yf.download(ticker, start=startDate, end=endDate, auto_adjust=False)

close = df["Adj Close"]
# print(close.head())

dr = np.log(close/close.shift(1))
# print(dr.head())

cum_returns = np.exp(dr.cumsum()) - 1
print(cum_returns)

# cum_return = cum_returns.plot(title="Cumulative Return", figsize=(10,6))
# plt.show()

