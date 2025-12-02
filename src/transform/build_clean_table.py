# src/transform/build_clean_table.py

import psycopg2
from dotenv import load_dotenv
import os

# Load .env variables
load_dotenv()

def get_connection():
    """Return a psycopg2 connection using credentials from .env"""
    return psycopg2.connect(
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT")
    )

def run_sql_file(path):
    """Run SQL commands from a file"""
    with open(path, "r") as f:
        sql = f.read()

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(sql)
    conn.commit()
    cursor.close()
    conn.close()

if __name__ == "__main__":
    # Use absolute path relative to this script
    base_dir = os.path.dirname(os.path.abspath(__file__))
    sql_path = os.path.join(base_dir, "transform_clean.sql")
    run_sql_file(sql_path)
    print("Transformations applied successfully!")

