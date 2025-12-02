import csv

def extract_trades(csv_file):
    trades = []
    with open(csv_file, newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            trade = {
                "trade_id": row["trade_id"],
                "trade_time": row["trade_time"],
                "instrument": row["instrument"],
                "side": row["side"],
                "quantity": float(row["quantity"]),
                "price": float(row["price"]),
                "fees": float(row["fees"]),
                "account_balance": float(row["account_balance"])
            }
            trades.append(trade)
    return trades

# Optional test block
if __name__ == "__main__":
    CSV_FILE = "/home/yamkela/trading-elt-pipeline/data/simulated_trades.csv"
    trades = extract_trades(CSV_FILE)
    for t in trades:
        print(t)

