from flask import Flask, render_template, request, jsonify
import sqlite3

app = Flask(__name__)

DB_FILE = "pincode.db"  # SQLite database file

def get_db_connection():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row  # So we can access columns by name
    return conn

def get_states():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name FROM states ORDER BY name")
    states = cursor.fetchall()
    conn.close()
    return states

def get_districts(state_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name FROM districts WHERE state_id=? ORDER BY name", (state_id,))
    districts = [{"id": row["id"], "name": row["name"]} for row in cursor.fetchall()]
    conn.close()
    return districts

def get_areas(district_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, office_name FROM areas WHERE district_id=? ORDER BY office_name", (district_id,))
    areas = [{"id": row["id"], "name": row["office_name"]} for row in cursor.fetchall()]
    conn.close()
    return areas

@app.route("/")
def home():
    return render_template("index.html",
                           states=get_states(),
                           districts=[],
                           areas=[],
                           results=[],
                           selected_state=None,
                           selected_district=None,
                           selected_area=None,
                           entered_pincode=None)

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")

@app.route("/privacy")
def privacy():
    return render_template("privacy.html")

@app.route("/get_districts/<state_id>")
def ajax_districts(state_id):
    return jsonify(get_districts(state_id))

@app.route("/get_areas/<district_id>")
def ajax_areas(district_id):
    return jsonify(get_areas(district_id))

@app.route("/search", methods=["POST"])
def search():
    state_id = request.form.get("state")
    district_id = request.form.get("district")
    area_id = request.form.get("area")

    conn = get_db_connection()
    cursor = conn.cursor()
    results = []

    if area_id:
        cursor.execute("SELECT state_name, district_name, office_name, pincode FROM areas WHERE id=?", (area_id,))
        results = cursor.fetchall()
    elif district_id:
        cursor.execute("SELECT state_name, district_name, office_name, pincode FROM areas WHERE district_id=?", (district_id,))
        results = cursor.fetchall()
    elif state_id:
        cursor.execute("""SELECT a.state_name, a.district_name, a.office_name, a.pincode
                          FROM areas a
                          JOIN districts d ON a.district_id = d.id
                          WHERE d.state_id=?""", (state_id,))
        results = cursor.fetchall()

    conn.close()
    return render_template("index.html",
                           states=get_states(),
                           districts=get_districts(state_id) if state_id else [],
                           areas=get_areas(district_id) if district_id else [],
                           results=results,
                           selected_state=int(state_id) if state_id else None,
                           selected_district=int(district_id) if district_id else None,
                           selected_area=int(area_id) if area_id else None,
                           entered_pincode=None)

@app.route("/search_pincode", methods=["POST"])
def search_pincode():
    pincode = request.form.get("pincode")
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT state_name, district_name, office_name, pincode FROM areas WHERE pincode=?", (pincode,))
    results = cursor.fetchall()
    conn.close()
    return render_template("index.html",
                           states=get_states(),
                           districts=[],
                           areas=[],
                           results=results,
                           selected_state=None,
                           selected_district=None,
                           selected_area=None,
                           entered_pincode=pincode)

if __name__ == "__main__":
    app.run(debug=True)