import psycopg2
from dotenv import load_dotenv
import os

load_dotenv()  # Load variables from .env

def get_connection():
    return psycopg2.connect(
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT")
    )

def insert_trade(trade):
    """
    trade is a dictionary containing:
    {
        "trade_id": "...",
        "trade_time": "...",
        "instrument": "...",
        "side": "...",
        "quantity": float,
        "price": float,
        "fees": float,
        "account_balance": float
    }
    """
    conn = get_connection()
    cur = conn.cursor()

    sql = """
    INSERT INTO trades (trade_id, trade_time, instrument, side, quantity, price, fees, account_balance)
    VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
    ON CONFLICT (trade_id) DO NOTHING;
    """

    cur.execute(sql, (
        trade["trade_id"],
        trade["trade_time"],
        trade["instrument"],
        trade["side"],
        trade["quantity"],
        trade["price"],
        trade["fees"],
        trade["account_balance"]
    ))

    conn.commit()
    cur.close()
    conn.close()

