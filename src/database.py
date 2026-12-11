import sqlite3

def create_database(df, db_path="sales.db"):
    conn = sqlite3.connect(db_path)

    df.to_sql(
        "sales",
        conn,
        if_exists="replace",
        index=False
    )

    return conn