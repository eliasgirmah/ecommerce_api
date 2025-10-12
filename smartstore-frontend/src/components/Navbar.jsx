import React from "react";
import { Link, useNavigate } from "react-router-dom";

const Navbar = () => {
  const navigate = useNavigate();

  const handleLogout = () => {
    localStorage.removeItem("access_token");
    localStorage.removeItem("refresh_token");
    navigate("/");
  };

  return (
    <nav style={styles.nav}>
      <Link to="/dashboard" style={styles.link}>Dashboard</Link>
      <Link to="/products" style={styles.link}>Products</Link>
      <Link to="/orders" style={styles.link}>Orders</Link>
      <button onClick={handleLogout} style={styles.logout}>Logout</button>
    </nav>
  );
};

const styles = {
  nav: {
    display: "flex",
    justifyContent: "center",
    background: "#222",
    padding: "10px",
  },
  link: {
    color: "white",
    margin: "0 15px",
    textDecoration: "none",
  },
  logout: {
    background: "red",
    color: "white",
    border: "none",
    padding: "5px 10px",
    cursor: "pointer",
    marginLeft: "15px",
  },
};

export default Navbar;
