import React, { useEffect, useState } from "react";
import axios from "axios";
import Navbar from "../components/Navbar";

const AdminDashboard = () => {
  const [users, setUsers] = useState([]);
  const [orders, setOrders] = useState([]);
  const [logs, setLogs] = useState([]);
  const token = localStorage.getItem("access_token");

  useEffect(() => {
    const headers = { Authorization: `Bearer ${token}` };

    axios.get("http://127.0.0.1:8000/api/users/", { headers }).then((r) => setUsers(r.data));
    axios.get("http://127.0.0.1:8000/api/orders/", { headers }).then((r) => setOrders(r.data));
    axios.get("http://127.0.0.1:8000/api/auditlogs/", { headers }).then((r) => setLogs(r.data));
  }, [token]);

  return (
    <div>
      <Navbar />
      <h2 style={{ textAlign: "center" }}>Admin Dashboard</h2>
      <div style={styles.container}>
        <div style={styles.section}>
          <h3>Users</h3>
          {users.map((u) => (
            <p key={u.id}>
              {u.username} ({u.role})
            </p>
          ))}
        </div>

        <div style={styles.section}>
          <h3>Orders</h3>
          {orders.map((o) => (
            <p key={o.id}>
              Order #{o.id} - {o.product_name} - {o.status}
            </p>
          ))}
        </div>

        <div style={styles.section}>
          <h3>Audit Logs</h3>
          {logs.map((l) => (
            <p key={l.id}>
              [{l.action_type}] {l.description}
            </p>
          ))}
        </div>
      </div>
    </div>
  );
};

const styles = {
  container: {
    display: "grid",
    gridTemplateColumns: "repeat(3, 1fr)",
    gap: "20px",
    padding: "20px",
  },
  section: {
    border: "1px solid #ccc",
    padding: "15px",
    borderRadius: "10px",
  },
};

export default AdminDashboard;
