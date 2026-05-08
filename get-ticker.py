import yfinance as yf


def main():
    interval = "1mo"
    data = yf.Ticker("SPY").history(period="max", interval=interval)
    data.to_csv(f"SPY-{interval}.csv")


if __name__ == "__main__":
    main()
