import sqlite3

conn = sqlite3.connect("pincode.db")
cursor = conn.cursor()

# Create states table
cursor.execute("""
CREATE TABLE IF NOT EXISTS states (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL
)
""")

# Create districts table
cursor.execute("""
CREATE TABLE IF NOT EXISTS districts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    state_id INTEGER NOT NULL,
    name TEXT NOT NULL,
    FOREIGN KEY (state_id) REFERENCES states(id)
)
""")

# Create areas table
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

conn.commit()
conn.close()
print("SQLite database and tables created successfully!")