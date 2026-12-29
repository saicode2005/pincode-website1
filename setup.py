import sqlite3
import pandas as pd

# Connect to SQLite (creates pincode.db)
conn = sqlite3.connect('pincode.db')
cursor = conn.cursor()

# Create tables
cursor.execute("""
CREATE TABLE IF NOT EXISTS states (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS districts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    state_id INTEGER NOT NULL,
    name TEXT NOT NULL,
    FOREIGN KEY(state_id) REFERENCES states(id)
)
""")

cursor.execute("""
CREATE TABLE IF NOT EXISTS areas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    district_id INTEGER NOT NULL,
    circle_name TEXT,
    region_name TEXT,
    division_name TEXT,
    office_name TEXT,
    pincode TEXT,
    office_type TEXT,
    delivery TEXT,
    district_name TEXT,
    state_name TEXT,
    latitude TEXT,
    longitude TEXT,
    FOREIGN KEY(district_id) REFERENCES districts(id)
)
""")

# Load CSVs and insert data
for table, csv_file in [
    ('states', 'states.csv'),
    ('districts', 'districts.csv'),
    ('areas', 'areas.csv')
]:
    df = pd.read_csv(csv_file)
    df.to_sql(table, conn, if_exists='replace', index=False)
    print(f"{table} loaded successfully!")

conn.close()
print("Database setup complete.")