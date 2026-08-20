import sqlite3

conn = sqlite3.connect("db/nifty100.db")
cur = conn.cursor()

cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = cur.fetchall()

print("Tables:")
for t in tables:
    print("-", t[0])

print("\nRow Counts:")
for t in tables:
    table = t[0]
    try:
        cur.execute(f"SELECT COUNT(*) FROM {table}")
        print(f"{table}: {cur.fetchone()[0]}")
    except Exception as e:
        print(table, e)

conn.close()