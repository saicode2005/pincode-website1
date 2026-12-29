import pandas as pd
import oracledb

# CSV path
csv_file = "C:/oracle/all_india_pincodes.csv"

print("Reading CSV...")
df = pd.read_csv(csv_file, low_memory=False)

print("Connecting to Oracle...")

connection = oracledb.connect(
    user="system",
    password="loader123",
    dsn="localhost/XE"
)

cursor = connection.cursor()

print("Loading districts into memory...")

# Correct query for your districts table
cursor.execute("""
SELECT d.id, d.name, s.name
FROM districts d
JOIN states s ON d.state_id = s.id
""")

district_map = {}

for row in cursor.fetchall():
    district_id = row[0]
    district_name = row[1].lower().strip()
    state_name = row[2].lower().strip()

    district_map[(district_name, state_name)] = district_id

print("Starting inserts...")

insert_sql = """
INSERT INTO areas (
    district_id,
    circle_name,
    region_name,
    division_name,
    office_name,
    pincode,
    office_type,
    delivery,
    district_name,
    state_name,
    latitude,
    longitude
)
VALUES (:1,:2,:3,:4,:5,:6,:7,:8,:9,:10,:11,:12)
"""

rows = []

for index, row in df.iterrows():

    district = str(row["district"]).lower().strip()
    state = str(row["statename"]).lower().strip()

    district_id = district_map.get((district, state))

    if district_id is None:
        continue
    district_id = int(district_id)

    rows.append((
        int(district_id),
        str(row["circlename"]),
        str(row["regionname"]),
        str(row["divisionname"]),
        str(row["officename"]),
        str(row["pincode"]),
        str(row["officetype"]),
        str(row["delivery"]),
        str(row["district"]),
        str(row["statename"]),
        str(row["latitude"]),
        str(row["longitude"])
    ))

    # Insert every 1000 rows
    if len(rows) == 1000:
        cursor.executemany(insert_sql, rows)
        connection.commit()
        print(index, "rows inserted")
        rows = []

# Insert remaining rows
if rows:
    cursor.executemany(insert_sql, rows)
    connection.commit()

print("All rows inserted!")

cursor.close()
connection.close()