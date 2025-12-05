import React, { useState } from "react";


function App() {
  const [selectedQuery, setSelectedQuery] = useState(null);
  const [results, setResults] = useState([]);
  const [sql, setSql] = useState("");
  const [description, setDescription] = useState("");

  const queries = {
  q1: {
    name: "Region + Flood Probability",
    desc: "Fetches each region with its flood probability using INNER JOIN.",
    sql: "SELECT L.region_name, F.FloodProbability FROM Locations L JOIN FloodOutcome F ON L.location_id = F.location_id;",
    endpoint: "/q1_region_floodprob"
  },
  q2: {
    name: "Full Summary of a Location",
    desc: "Provides a complete summary of each location with human, environmental, infrastructure, natural factors, and flood probability.",
    sql: `SELECT L.region_name, H.Deforestation, E.MonsoonIntensity, I.DrainageSystems, N.Elevation, F.FloodProbability
          FROM Locations L
          LEFT JOIN HumanFactors H ON L.location_id = H.location_id
          LEFT JOIN EnvironmentalFactors E ON L.location_id = E.location_id
          LEFT JOIN InfrastructureFactors I ON L.location_id = I.location_id
          LEFT JOIN NaturalFactors N ON L.location_id = N.location_id
          LEFT JOIN FloodOutcome F ON L.location_id = F.location_id;`,
    endpoint: "/q2_full_summary"
  },
  q3: {
    name: "Highest Flood Probability",
    desc: "Lists regions in descending order of flood probability.",
    sql: "SELECT L.region_name, F.FloodProbability FROM Locations L JOIN FloodOutcome F ON L.location_id = F.location_id ORDER BY F.FloodProbability DESC;",
    endpoint: "/q3_highest_floodprob"
  },
  q4: {
    name: "Average Human Factor per Region",
    desc: "Calculates average deforestation per region.",
    sql: "SELECT L.region_name, AVG(H.Deforestation) AS avg_deforestation FROM Locations L JOIN HumanFactors H ON L.location_id = H.location_id GROUP BY L.location_id;",
    endpoint: "/q4_avg_humanfactor"
  },
  q5: {
    name: "Regions Sorted by Environmental Risk",
    desc: "Sorts regions by average monsoon intensity (environmental risk).",
    sql: "SELECT L.region_name, AVG(E.MonsoonIntensity) AS avg_monsoon FROM Locations L JOIN EnvironmentalFactors E ON L.location_id = E.location_id GROUP BY L.location_id ORDER BY avg_monsoon DESC;",
    endpoint: "/q5_env_risk"
  },
  q6: {
    name: "All Factor Categories Combined",
    desc: "Combines human, environmental, infrastructure, natural factors, and flood probability for each region.",
    sql: "SELECT L.region_name, H.PopulationScore, E.ClimateChange, I.DeterioratingInfrastructure, N.SoilType, F.FloodProbability FROM Locations L JOIN HumanFactors H ON L.location_id = H.location_id JOIN EnvironmentalFactors E ON L.location_id = E.location_id JOIN InfrastructureFactors I ON L.location_id = I.location_id JOIN NaturalFactors N ON L.location_id = N.location_id JOIN FloodOutcome F ON L.location_id = F.location_id;",
    endpoint: "/q6_all_factors"
  },
  q7: {
    name: "High Urbanization Locations",
    desc: "Lists regions with urbanization greater than 0.5.",
    sql: "SELECT L.region_name, H.Urbanization FROM Locations L JOIN HumanFactors H ON L.location_id = H.location_id WHERE H.Urbanization > 0.5;",
    endpoint: "/q7_high_urban"
  },
  q8: {
    name: "Total Watershed Count per Region",
    desc: "Sums the number of watersheds for each region.",
    sql: "SELECT L.region_name, SUM(E.Watersheds) AS total_watersheds FROM Locations L JOIN EnvironmentalFactors E ON L.location_id = E.location_id GROUP BY L.location_id;",
    endpoint: "/q8_total_watersheds"
  },
  q9: {
    name: "Regions with Poor Drainage",
    desc: "Lists regions ordered by drainage system quality ascending (poorest first).",
    sql: "SELECT L.region_name, I.DrainageSystems FROM Locations L JOIN InfrastructureFactors I ON L.location_id = I.location_id ORDER BY I.DrainageSystems ASC;",
    endpoint: "/q9_poor_drainage"
  },
  q10: {
    name: "Regions with High Political Factors",
    desc: "Shows regions with average political instability above 0.2.",
    sql: "SELECT L.region_name, AVG(H.PoliticalFactors) AS avg_political_instability FROM Locations L JOIN HumanFactors H ON L.location_id = H.location_id GROUP BY L.location_id HAVING avg_political_instability > 0.2;",
    endpoint: "/q10_high_political"
  },
  q11: {
    name: "Environmental Summary",
    desc: "Shows average climate change and wetland loss per region.",
    sql: "SELECT L.region_name, AVG(E.ClimateChange) AS climate_avg, AVG(E.WetlandLoss) AS wetlandloss_avg FROM Locations L JOIN EnvironmentalFactors E ON L.location_id = E.location_id GROUP BY L.location_id;",
    endpoint: "/q11_env_summary"
  },
  q12: {
    name: "Natural Vulnerability Ranking",
    desc: "Ranks regions based on elevation and vegetation cover (lowest vulnerability first).",
    sql: "SELECT L.region_name, N.Elevation, N.VegetationCover FROM Locations L JOIN NaturalFactors N ON L.location_id = N.location_id ORDER BY N.Elevation ASC, N.VegetationCover ASC;",
    endpoint: "/q12_natural_vulnerability"
  },
  q13: {
    name: "Update Flood Probability",
    desc: "Updates flood probability for a specific location (POST request).",
    sql: "UPDATE FloodOutcome SET FloodProbability = ? WHERE location_id = ?;",
    endpoint: "/q13_update_floodprob"
  },
  q14: {
    name: "Add New Column to FloodOutcome",
    desc: "Adds a new column to the FloodOutcome table (POST request).",
    sql: "ALTER TABLE FloodOutcome ADD COLUMN FloodSeverity REAL;",
    endpoint: "/q14_add_column"
  }
};


  const runQuery = async (key) => {
    setSelectedQuery(key);
    setSql(queries[key].sql);
    setDescription(queries[key].desc);

    try {
      const res = await fetch(`http://127.0.0.1:5000${queries[key].endpoint}`);
      const data = await res.json();
      setResults(data);
    } catch (err) {
      console.error("Error fetching:", err);
    }
  };

  return (
    <div style={styles.container}>
      <h1 style={styles.heading}>Flood Analysis Dashboard</h1>

      <div style={styles.cardContainer}>
        {Object.keys(queries).map((key) => (
          <div
            key={key}
            style={styles.card}
            onClick={() => runQuery(key)}
          >
            <h3>{queries[key].name}</h3>
            <p style={{ fontSize: "13px", opacity: 0.7 }}>
              {queries[key].desc}
            </p>
          </div>
        ))}
      </div>

      {selectedQuery && (
        <div style={styles.outputBox}>
          <h2>{queries[selectedQuery].name}</h2>

          {/* Description */}
          <p style={styles.descriptionText}><b>Description:</b> {description}</p>

          {/* SQL Query */}
          <p style={styles.sqlLabel}><b>SQL Query:</b></p>
          <pre style={styles.sqlBox}>{sql}</pre>

          {/* Results */}
          <h3>Results:</h3>
          {results.length > 0 ? (
            <table style={styles.table}>
              <thead>
                <tr>
                  {Object.keys(results[0]).map((col, idx) => (
                    <th key={idx} style={styles.th}>{col}</th>
                  ))}
                </tr>
              </thead>
              <tbody>
                {results.map((row, i) => (
                  <tr key={i}>
                    {Object.values(row).map((val, j) => (
                      <td key={j} style={styles.td}>{val}</td>
                    ))}
                  </tr>
                ))}
              </tbody>
            </table>
          ) : (
            <p>No results available.</p>
          )}
        </div>
      )}
    </div>
  );
}

const styles = {
  container: {
    padding: "20px",
    fontFamily: "Arial",
    background: "#f7f7f7",
    minHeight: "100vh",
  },
  heading: {
    textAlign: "center",
    marginBottom: "30px",
  },
  cardContainer: {
    display: "flex",
    gap: "20px",
    justifyContent: "center",
    flexWrap: "wrap"
  },
  card: {
    width: "280px",
    padding: "20px",
    background: "white",
    borderRadius: "12px",
    boxShadow: "0 3px 10px rgba(0, 0, 0, 0.15)",
    cursor: "pointer",
    transition: "0.2s",
  },
  outputBox: {
    marginTop: "40px",
    padding: "20px",
    background: "#fff",
    borderRadius: "12px",
    boxShadow: "0 3px 10px rgba(0,0,0,0.15)",
  },
  sqlLabel: {
    marginTop: "10px",
    fontWeight: "bold",
  },
  sqlBox: {
    background: "#392c2cff",
    color: "rgba(89, 205, 229, 1)",
    padding: "12px",
    borderRadius: "8px",
    overflowX: "auto",
  },
  descriptionText: {
    background: "#eef7ff",
    padding: "10px",
    borderRadius: "8px",
  },
  table: {
    width: "100%",
    borderCollapse: "collapse",
    marginTop: "15px",
  },
  th: {
    border: "1px solid #ccc",
    padding: "8px",
    background: "#eee",
  },
  td: {
    border: "1px solid #ccc",
    padding: "8px",
  }
};


export default App;
