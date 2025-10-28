import React, { useEffect, useState } from "react";
import axios from "axios";
import Navbar from "../components/Navbar";

const Savings = () => {
  const [savings, setSavings] = useState([]);
  const token = localStorage.getItem("access_token");

  useEffect(() => {
    axios
      .get("http://127.0.0.1:8000/api/savings/", {
        headers: { Authorization: `Bearer ${token}` },
      })
      .then((res) => setSavings(res.data))
      .catch((err) => console.error(err));
  }, [token]);

  return (
    <div>
      <Navbar />
      <h2 style={{ textAlign: "center", marginTop: "20px" }}>My Product Savings</h2>
      <div style={styles.container}>
        {savings.length === 0 ? (
          <p>No savings records found.</p>
        ) : (
          savings.map((s) => (
            <div key={s.id} style={styles.card}>
              <h3>{s.product_name}</h3>
              <p>Saved: ${s.saved_amount}</p>
              <p>Goal: ${s.goal_amount}</p>
            </div>
          ))
        )}
      </div>
    </div>
  );
};

const styles = {
  container: {
    display: "flex",
    flexWrap: "wrap",
    justifyContent: "center",
    padding: "20px",
  },
  card: {
    border: "1px solid #ddd",
    borderRadius: "10px",
    padding: "15px",
    margin: "10px",
    width: "200px",
  },
};

export default Savings;
