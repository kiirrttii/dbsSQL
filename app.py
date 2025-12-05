from flask import Flask, jsonify
from database import get_db_connection
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# --------------------------
# Helper functions
# --------------------------
def rows_to_dicts(rows, cursor):
    """Convert sqlite3.Row results to list of dicts."""
    if rows is None:
        return []
    headers = [col[0] for col in cursor.description] if cursor.description else []
    return [{headers[i]: row[i] for i in range(len(headers))} for row in rows]

def enable_foreign_keys(conn):
    """Enable foreign key enforcement in SQLite."""
    try:
        conn.execute("PRAGMA foreign_keys = ON;")
    except Exception:
        pass
@app.route("/")
def home():
    return {"message": "Backend running successfully!"}
# ==========================
# 1. INNER JOIN — Flood probability per region
# ==========================
@app.route("/q1_flood_probabilities")
def q1_flood_probabilities():
    conn = get_db_connection()
    enable_foreign_keys(conn)
    cur = conn.cursor()
    cur.execute("""
        SELECT L.region_name, F.FloodProbability
        FROM Locations L
        JOIN FloodOutcome F ON L.location_id = F.location_id;
    """)
    resp = rows_to_dicts(cur.fetchall(), cur)
    conn.close()
    return jsonify(resp)

# ==========================
# 2. LEFT JOIN — Full summary of a location
# ==========================
@app.route("/q2_location_summary")
def q2_location_summary():
    conn = get_db_connection()
    enable_foreign_keys(conn)
    cur = conn.cursor()
    cur.execute("""
        SELECT L.region_name, H.Deforestation, E.MonsoonIntensity,
               I.DrainageSystems, N.Elevation, F.FloodProbability
        FROM Locations L
        LEFT JOIN HumanFactors H ON L.location_id = H.location_id
        LEFT JOIN EnvironmentalFactors E ON L.location_id = E.location_id
        LEFT JOIN InfrastructureFactors I ON L.location_id = I.location_id
        LEFT JOIN NaturalFactors N ON L.location_id = N.location_id
        LEFT JOIN FloodOutcome F ON L.location_id = F.location_id;
    """)
    resp = rows_to_dicts(cur.fetchall(), cur)
    conn.close()
    return jsonify(resp)

# ==========================
# 3. ORDER BY — Highest flood probability
# ==========================
@app.route("/q3_highest_flood")
def q3_highest_flood():
    conn = get_db_connection()
    enable_foreign_keys(conn)
    cur = conn.cursor()
    cur.execute("""
        SELECT L.region_name, F.FloodProbability
        FROM Locations L
        JOIN FloodOutcome F ON L.location_id = F.location_id
        ORDER BY F.FloodProbability DESC;
    """)
    resp = rows_to_dicts(cur.fetchall(), cur)
    conn.close()
    return jsonify(resp)

# ==========================
# 4. GROUP BY — Avg human factor
# ==========================
@app.route("/q4_avg_human_factor")
def q4_avg_human_factor():
    conn = get_db_connection()
    enable_foreign_keys(conn)
    cur = conn.cursor()
    cur.execute("""
        SELECT L.region_name, AVG(H.Deforestation) AS avg_deforestation
        FROM Locations L
        JOIN HumanFactors H ON L.location_id = H.location_id
        GROUP BY L.location_id;
    """)
    resp = rows_to_dicts(cur.fetchall(), cur)
    conn.close()
    return jsonify(resp)

# ==========================
# 5. GROUP BY + ORDER BY — Environmental risk
# ==========================
@app.route("/q5_env_risk")
def q5_env_risk():
    conn = get_db_connection()
    enable_foreign_keys(conn)
    cur = conn.cursor()
    cur.execute("""
        SELECT L.region_name, AVG(E.MonsoonIntensity) AS avg_monsoon
        FROM Locations L
        JOIN EnvironmentalFactors E ON L.location_id = E.location_id
        GROUP BY L.location_id
        ORDER BY avg_monsoon DESC;
    """)
    resp = rows_to_dicts(cur.fetchall(), cur)
    conn.close()
    return jsonify(resp)

# ==========================
# 6. Multiple JOIN — All factors combined
# ==========================
@app.route("/q6_all_factors")
def q6_all_factors():
    conn = get_db_connection()
    enable_foreign_keys(conn)
    cur = conn.cursor()
    cur.execute("""
        SELECT L.region_name, H.PopulationScore, E.ClimateChange,
               I.DeterioratingInfrastructure, N.SoilType, F.FloodProbability
        FROM Locations L
        JOIN HumanFactors H ON L.location_id = H.location_id
        JOIN EnvironmentalFactors E ON L.location_id = E.location_id
        JOIN InfrastructureFactors I ON L.location_id = I.location_id
        JOIN NaturalFactors N ON L.location_id = N.location_id
        JOIN FloodOutcome F ON L.location_id = F.location_id;
    """)
    resp = rows_to_dicts(cur.fetchall(), cur)
    conn.close()
    return jsonify(resp)

# ==========================
# 7. WHERE + JOIN — High urbanization
# ==========================
@app.route("/q7_high_urban")
def q7_high_urban():
    conn = get_db_connection()
    enable_foreign_keys(conn)
    cur = conn.cursor()
    cur.execute("""
        SELECT L.region_name, H.Urbanization
        FROM Locations L
        JOIN HumanFactors H ON L.location_id = H.location_id
        WHERE H.Urbanization > 0.5;
    """)
    resp = rows_to_dicts(cur.fetchall(), cur)
    conn.close()
    return jsonify(resp)

# ==========================
# 8. SUM + GROUP BY — Total watersheds
# ==========================
@app.route("/q8_total_watersheds")
def q8_total_watersheds():
    conn = get_db_connection()
    enable_foreign_keys(conn)
    cur = conn.cursor()
    cur.execute("""
        SELECT L.region_name, SUM(E.Watersheds) AS total_watersheds
        FROM Locations L
        JOIN EnvironmentalFactors E ON L.location_id = E.location_id
        GROUP BY L.location_id;
    """)
    resp = rows_to_dicts(cur.fetchall(), cur)
    conn.close()
    return jsonify(resp)

# ==========================
# 9. ORDER BY — Poor drainage
# ==========================
@app.route("/q9_poor_drainage")
def q9_poor_drainage():
    conn = get_db_connection()
    enable_foreign_keys(conn)
    cur = conn.cursor()
    cur.execute("""
        SELECT L.region_name, I.DrainageSystems
        FROM Locations L
        JOIN InfrastructureFactors I ON L.location_id = I.location_id
        ORDER BY I.DrainageSystems ASC;
    """)
    resp = rows_to_dicts(cur.fetchall(), cur)
    conn.close()
    return jsonify(resp)

# ==========================
# 10. GROUP BY + HAVING — High political factors
# ==========================
@app.route("/q10_high_political")
def q10_high_political():
    conn = get_db_connection()
    enable_foreign_keys(conn)
    cur = conn.cursor()
    cur.execute("""
        SELECT L.region_name, AVG(H.PoliticalFactors) AS avg_political_instability
        FROM Locations L
        JOIN HumanFactors H ON L.location_id = H.location_id
        GROUP BY L.location_id
        HAVING avg_political_instability > 0.2;
    """)
    resp = rows_to_dicts(cur.fetchall(), cur)
    conn.close()
    return jsonify(resp)

# ==========================
# 11. AVG + JOIN — Environmental summary
# ==========================
@app.route("/q11_env_summary")
def q11_env_summary():
    conn = get_db_connection()
    enable_foreign_keys(conn)
    cur = conn.cursor()
    cur.execute("""
        SELECT L.region_name,
               AVG(E.ClimateChange) AS climate_avg,
               AVG(E.WetlandLoss) AS wetlandloss_avg
        FROM Locations L
        JOIN EnvironmentalFactors E ON L.location_id = E.location_id
        GROUP BY L.location_id;
    """)
    resp = rows_to_dicts(cur.fetchall(), cur)
    conn.close()
    return jsonify(resp)

# ==========================
# 12. Natural vulnerability ranking
# ==========================
@app.route("/q12_natural_ranking")
def q12_natural_ranking():
    conn = get_db_connection()
    enable_foreign_keys(conn)
    cur = conn.cursor()
    cur.execute("""
        SELECT L.region_name, N.Elevation, N.VegetationCover
        FROM Locations L
        JOIN NaturalFactors N ON L.location_id = N.location_id
        ORDER BY N.Elevation ASC, N.VegetationCover ASC;
    """)
    resp = rows_to_dicts(cur.fetchall(), cur)
    conn.close()
    return jsonify(resp)

# ==========================
# 13. UPDATE example
# ==========================
@app.route("/q13_update_flood/<int:location_id>/<float:prob>")
def q13_update_flood(location_id, prob):
    conn = get_db_connection()
    enable_foreign_keys(conn)
    cur = conn.cursor()
    cur.execute("UPDATE FloodOutcome SET FloodProbability = ? WHERE location_id = ?", (prob, location_id))
    conn.commit()
    conn.close()
    return jsonify({"message": f"Flood probability updated for location {location_id}."})

# ==========================
# 14. ALTER TABLE — Add new column
# ==========================
@app.route("/q14_add_column")
def q14_add_column():
    conn = get_db_connection()
    enable_foreign_keys(conn)
    cur = conn.cursor()
    try:
        cur.execute("ALTER TABLE FloodOutcome ADD COLUMN FloodSeverity REAL;")
        conn.commit()
        message = "Column FloodSeverity added."
    except Exception as e:
        message = str(e)
    conn.close()
    return jsonify({"message": message})



# ==========================
# Run Flask
# ==========================
if __name__ == "__main__":
    app.run(debug=True)


"""
from flask import Flask, jsonify, request
app = Flask(__name__)

@app.route("/")
def home():
    return {"message": "Backend running successfully!"}

if __name__ == "__main__":
    app.run(debug=True)


from flask import Flask, jsonify,request
from database import get_db_connection

app = Flask(__name__)

def rows_to_dicts(rows, cursor):
    Convert sqlite3.Row results to list of dicts using cursor.description.
    if rows is None:
        return []
    headers = [col[0] for col in cursor.description] if cursor.description else []
    return [ {headers[i]: row[i] for i in range(len(headers))} for row in rows ]

def enable_foreign_keys(conn):
    try:
        conn.execute("PRAGMA foreign_keys = ON;")
    except Exception:
        pass

@app.route("/")
def home():
    return {"message": "Backend running successfully!"}

# Get all locations
@app.route("/locations")
def get_locations():
    conn = get_db_connection()
    rows = conn.execute("SELECT * FROM Locations").fetchall()
    conn.close()
    return jsonify([dict(row) for row in rows])

# Get all human factors
@app.route("/human_factors")
def get_human_factors():
    conn = get_db_connection()
    rows = conn.execute("SELECT * FROM HumanFactors").fetchall()
    conn.close()
    return jsonify([dict(row) for row in rows])

@app.route("/query1")
def query1():
   conn=get_db_connection()
   enable_foreign_keys(conn)
   cur=conn.cursor()
   rows=cur.execute("SELECT L.region_name, F.FloodProbability FROM Locations L JOIN FloodOutcome F ON L.location_id = F.location_id;").fetchall()
   res=rows_to_dicts(rows,cur)
   conn.close()
   return jsonify(res)

#query-3 Rank locations by MonsoonIntensity
@app.route("/query3")
def query3():
    conn=get_db_connection()
    enable_foreign_keys(conn)
    cur=conn.cursor()
    row=cur.execute("SELECT L.region_name, N.MonsoonIntensity FROM Locations L JOIN NaturalFactors N ON L.location_id = N.location_id ORDER BY N.MonsoonIntensity DESC").fetchall()
    res=rows_to_dicts(row,cur)
    cur.close()
    return jsonify(res)

#query-4Identify high-risk regions (FloodProbability > 0.4)
@app.route("/query4")
def query4():
    conn=get_db_connection()
    enable_foreign_keys(conn)
    cur=conn.cursor()
    rows=cur.execute("SELECT L.region_name , F.FloodProbability FROM Locations L JOIN FloodOutcome F ON L.location_id=F.location_id WHERE F.FloodProbability>=0.4 ").fetchall()
    res=rows_to_dicts(rows,cur)
    cur.close()
    return jsonify(res)


if __name__ == "__main__":
    app.run(debug=True)
    """
