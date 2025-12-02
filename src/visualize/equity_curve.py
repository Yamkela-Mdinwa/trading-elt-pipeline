import psycopg2
import matplotlib.pyplot as plt
from dotenv import load_dotenv
import os

load_dotenv()

conn = psycopg2.connect(
    dbname=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST")
)

cursor = conn.cursor()
cursor.execute("""
    SELECT trade_day, SUM(pnl) OVER (ORDER BY trade_day)
    FROM clean_trades
    ORDER BY trade_day;
""")

rows = cursor.fetchall()
cursor.close()
conn.close()

days = [r[0] for r in rows]
equity = [r[1] for r in rows]

plt.plot(days, equity)
plt.xlabel("Date")
plt.ylabel("Equity (cumulative PnL)")
plt.title("Equity Curve")
plt.grid(True)
plt.show()

