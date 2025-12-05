import sqlite3
import pandas as pd
import os

# --------------------------
# Paths
# --------------------------
DB_PATH = os.path.join(os.path.dirname(__file__), "flood.db")
CSV_PATH = os.path.join(os.path.dirname(__file__), "flood.csv")  # optional, for future CSV loading

# --------------------------
# DB connection
# --------------------------
def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

# --------------------------
# Initialize DB and tables
# --------------------------
def initialize_db():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("PRAGMA foreign_keys = ON;")

    # --------------------------
    # 1. Locations table
    # --------------------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Locations (
        location_id INTEGER PRIMARY KEY AUTOINCREMENT,
        region_name TEXT
    );
    """)

    # --------------------------
    # 2. Human Factors
    # --------------------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS HumanFactors (
        human_id INTEGER PRIMARY KEY AUTOINCREMENT,
        location_id INTEGER NOT NULL,
        Deforestation REAL,
        Urbanization REAL,
        AgriculturalPractices REAL,
        Encroachments REAL,
        PopulationScore REAL,
        InadequatePlanning REAL,
        PoliticalFactors REAL,
        IneffectiveDisasterPreparedness REAL,
        FOREIGN KEY(location_id) REFERENCES Locations(location_id)
    );
    """)

    # --------------------------
    # 3. Environmental Factors
    # --------------------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS EnvironmentalFactors (
        env_id INTEGER PRIMARY KEY AUTOINCREMENT,
        location_id INTEGER NOT NULL,
        MonsoonIntensity REAL,
        ClimateChange REAL,
        WetlandLoss REAL,
        Landslides REAL,
        Watersheds REAL,
        FOREIGN KEY(location_id) REFERENCES Locations(location_id)
    );
    """)

    # --------------------------
    # 4. Infrastructure Factors
    # --------------------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS InfrastructureFactors (
        infra_id INTEGER PRIMARY KEY AUTOINCREMENT,
        location_id INTEGER NOT NULL,
        TopographyDrainage REAL,
        DrainageSystems REAL,
        DamsQuality REAL,
        DeterioratingInfrastructure REAL,
        CoastalVulnerability REAL,
        Siltation REAL,
        FOREIGN KEY(location_id) REFERENCES Locations(location_id)
    );
    """)

    # --------------------------
    # 5. Natural Factors
    # --------------------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS NaturalFactors (
        natural_id INTEGER PRIMARY KEY AUTOINCREMENT,
        location_id INTEGER NOT NULL,
        RiverManagement REAL,
        Elevation REAL,
        SoilType REAL,
        VegetationCover REAL,
        FOREIGN KEY(location_id) REFERENCES Locations(location_id)
    );
    """)

    # --------------------------
    # 6. Flood Outcome
    # --------------------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS FloodOutcome (
        outcome_id INTEGER PRIMARY KEY AUTOINCREMENT,
        location_id INTEGER NOT NULL,
        FloodProbability REAL,
        FOREIGN KEY(location_id) REFERENCES Locations(location_id)
    );
    """)

    conn.commit()

    # --------------------------
    # Optional: Insert sample data for testing
    # --------------------------
    for i in range(1, 1000): 
        cursor.execute("INSERT INTO Locations (region_name) VALUES (?)", (f"Region {i}",))
        location_id = cursor.lastrowid

        # HumanFactors
        cursor.execute("""
        INSERT INTO HumanFactors (
            location_id, Deforestation, Urbanization, AgriculturalPractices,
            Encroachments, PopulationScore, InadequatePlanning, PoliticalFactors,
            IneffectiveDisasterPreparedness
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (location_id, 0.1*i, 0.2*i, 0.15*i, 0.05*i, 0.3*i, 0.1*i, 0.05*i, 0.07*i))

        # EnvironmentalFactors
        cursor.execute("""
        INSERT INTO EnvironmentalFactors (
            location_id, MonsoonIntensity, ClimateChange, WetlandLoss, Landslides, Watersheds
        ) VALUES (?, ?, ?, ?, ?, ?)
        """, (location_id, 100*i, 0.05*i, 0.1*i, 0.02*i, 5*i))

        # InfrastructureFactors
        cursor.execute("""
        INSERT INTO InfrastructureFactors (
            location_id, TopographyDrainage, DrainageSystems, DamsQuality,
            DeterioratingInfrastructure, CoastalVulnerability, Siltation
        ) VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (location_id, 0.8*i, 0.7*i, 0.9*i, 0.2*i, 0.1*i, 0.05*i))

        # NaturalFactors
        cursor.execute("""
        INSERT INTO NaturalFactors (
            location_id, RiverManagement, Elevation, SoilType, VegetationCover
        ) VALUES (?, ?, ?, ?, ?)
        """, (location_id, 0.6*i, 50*i, 2*i, 0.5*i))

        # FloodOutcome
        cursor.execute("""
        INSERT INTO FloodOutcome (location_id, FloodProbability)
        VALUES (?, ?)
        """, (location_id, 0.1*i))

    conn.commit()
    conn.close()
    print("Database initialized with tables and sample data!")


# --------------------------
# Run initialization
# --------------------------
if __name__ == "__main__":
    initialize_db()
    print("\n.\n.\nDATABASE SETUP COMPLETE.")