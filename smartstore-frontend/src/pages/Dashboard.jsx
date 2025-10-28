import React from "react";
import Navbar from "../components/Navbar";

const Dashboard = () => {
  return (
    <div>
      <Navbar />
      <h2 style={{ textAlign: "center", marginTop: "50px" }}>
        Welcome to SmartStore Dashboard!
      </h2>
    </div>
  );
};

export default Dashboard;
