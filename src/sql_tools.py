import pandas as pd
import re

def run_query(conn, query):
    query = query.strip()

    # Allow only SELECT queries
    if not re.match(r"(?is)^SELECT\b", query):
        raise ValueError("Only SELECT queries are allowed.")

    # Block multiple SQL statements
    if ";" in query.rstrip(";"):
        raise ValueError("Only one SQL query is allowed.")

    # Block potentially unsafe SQL operations
    blocked = r"\b(INSERT|UPDATE|DELETE|DROP|ALTER|CREATE|ATTACH|DETACH|PRAGMA)\b"

    if re.search(blocked, query, re.IGNORECASE):
        raise ValueError("Unsafe SQL operation detected.")

    return pd.read_sql_query(query, conn)