import React, { useState, useEffect } from "react";
import axios from "axios";
import Navbar from "../components/Navbar";

const Orders = () => {
  const [products, setProducts] = useState([]);
  const [productId, setProductId] = useState("");
  const [quantity, setQuantity] = useState(1);
  const [message, setMessage] = useState("");
  const token = localStorage.getItem("access_token");

  useEffect(() => {
    axios
      .get("http://127.0.0.1:8000/api/products/", {
        headers: { Authorization: `Bearer ${token}` },
      })
      .then((res) => setProducts(res.data));
  }, [token]);

  const handleOrder = async () => {
    try {
      const res = await axios.post(
        "http://127.0.0.1:8000/api/orders/",
        { product: productId, quantity },
        { headers: { Authorization: `Bearer ${token}` } }
      );
      setMessage(res.data.message);
    } catch (err) {
      setMessage(err.response?.data?.error || "Order failed");
    }
  };

  return (
    <div>
      <Navbar />
      <h2 style={{ textAlign: "center" }}>Place New Order</h2>
      <div style={{ display: "flex", flexDirection: "column", alignItems: "center" }}>
        <select onChange={(e) => setProductId(e.target.value)} style={styles.select}>
          <option value="">Select Product</option>
          {products.map((p) => (
            <option key={p.id} value={p.id}>{p.name}</option>
          ))}
        </select>
        <input
          type="number"
          value={quantity}
          onChange={(e) => setQuantity(e.target.value)}
          style={styles.input}
          placeholder="Quantity"
        />
        <button onClick={handleOrder} style={styles.button}>Submit Order</button>
        {message && <p style={{ marginTop: "20px" }}>{message}</p>}
      </div>
    </div>
  );
};

const styles = {
  select: { padding: "10px", margin: "10px" },
  input: { padding: "10px", margin: "10px" },
  button: {
    backgroundColor: "#007bff",
    color: "white",
    padding: "10px 15px",
    border: "none",
    cursor: "pointer",
  },
};

export default Orders;
