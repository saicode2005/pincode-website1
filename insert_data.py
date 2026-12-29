import sqlite3
import csv

conn = sqlite3.connect("pincode.db")
cursor = conn.cursor()

with open("all_india_pincodes.csv", "r", encoding="utf8") as file:
    reader = csv.DictReader(file)

    states = {}
    districts = {}

    for row in reader:

        state = row["statename"]
        district = row["district"]

        # insert state
        if state not in states:
            cursor.execute("INSERT INTO states (name) VALUES (?)", (state,))
            states[state] = cursor.lastrowid

        state_id = states[state]

        # insert district
        district_key = state + district
        if district_key not in districts:
            cursor.execute(
                "INSERT INTO districts (state_id, name) VALUES (?, ?)",
                (state_id, district)
            )
            districts[district_key] = cursor.lastrowid

        district_id = districts[district_key]

        # insert area
        cursor.execute("""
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
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            district_id,
            row["circlename"],
            row["regionname"],
            row["divisionname"],
            row["officename"],
            row["pincode"],
            row["officetype"],
            row["delivery"],
            row["district"],
            row["statename"],
            row["latitude"],
            row["longitude"]
        ))

conn.commit()
conn.close()

print("Data inserted successfully!")