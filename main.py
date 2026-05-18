import os
from dotenv import load_dotenv
import psycopg2

load_dotenv()

db_url = os.getenv("DATABASE_URL")

print("DEBUG:", db_url)

conn = psycopg2.connect(db_url)
cur = conn.cursor()

# CREATE TABLE
cur.execute("""
CREATE TABLE IF NOT EXISTS test_table (
    id SERIAL PRIMARY KEY,
    name TEXT
);
""")

# INSERT DATA
cur.execute("INSERT INTO test_table (name) VALUES (%s)", ("Karina",))

# FETCH DATA
cur.execute("SELECT * FROM test_table;")
rows = cur.fetchall()

print("Data in table:", rows)

conn.commit()

cur.close()
conn.close()
