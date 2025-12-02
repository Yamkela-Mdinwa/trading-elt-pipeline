import psycopg2

def run_sql_file(path):
    with open(path, "r") as f:
        sql = f.read()

    conn = psycopg2.connect(
        dbname="trade_db",
        user="postgres",
        password="Yamkela@19",
        host="localhost"
    )
    cursor = conn.cursor()

    cursor.execute(sql)
    conn.commit()

    cursor.close()
    conn.close()

if __name__ == "__main__":
    run_sql_file("src/transform/transform_clean.sql")
    print("Transformations applied successfully!")

