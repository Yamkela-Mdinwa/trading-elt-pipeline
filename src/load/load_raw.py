from src.load.db_utils import insert_trade
from src.extract.extract_from_csv import extract_trades

# Absolute path to your CSV file
CSV_FILE = "/home/yamkela/trading-elt-pipeline/data/simulated_trades.csv"

# Extract trades from CSV
trades = extract_trades(CSV_FILE)

# Insert each trade into raw_trades table
for trade in trades:
    insert_trade(trade)
    print(f"Inserted {trade['trade_id']}")

print("All trades loaded into raw_trades.")

