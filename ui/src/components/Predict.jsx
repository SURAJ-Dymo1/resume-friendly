import { useState } from "react";
import api from "../api";

function Predict() {
  const [amount, setAmount] = useState("");
  const [hour, setHour] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handlePredict = async () => {
    setLoading(true);
    setResult(null);
    try {
      const res = await api.post("/predict", {
        transaction_amount: Number(amount),
        transaction_hour: Number(hour),
      });
      setResult(res.data);
    } catch (err) {
      alert("Prediction failed");
    } finally {
      setLoading(false);
    }
  };

  const isFraud = result?.is_fraud === 1;

  return (
    <div style={cardStyle}>
      <h2 style={titleStyle}>Fraud Prediction</h2>

      <input
        style={inputStyle}
        placeholder="Transaction Amount"
        type="number"
        value={amount}
        onChange={(e) => setAmount(e.target.value)}
      />

      <input
        style={inputStyle}
        placeholder="Transaction Hour (0–23)"
        type="number"
        min="0"
        max="23"
        value={hour}
        onChange={(e) => setHour(e.target.value)}
      />

      <button
        style={{
          ...buttonStyle,
          backgroundColor: loading ? "#999" : "#2563eb",
        }}
        onClick={handlePredict}
        disabled={loading || !amount || !hour}
      >
        {loading ? "Predicting..." : "Predict"}
      </button>

      {result && (
        <div
          style={{
            marginTop: "16px",
            padding: "12px",
            borderRadius: "6px",
            backgroundColor: isFraud ? "#fee2e2" : "#dcfce7",
            color: isFraud ? "#991b1b" : "#166534",
            textAlign: "center",
          }}
        >
          <strong>
            Fraud: {isFraud ? "YES 🚨" : "NO ✅"}
          </strong>
          <div style={{ fontSize: "14px", marginTop: "4px" }}>
            Confidence: {(result.confidence * 100).toFixed(2)}%
          </div>
        </div>
      )}
    </div>
  );
}

/* ---------- Styles ---------- */

const cardStyle = {
  padding: "24px",
  borderRadius: "12px",
  width: "320px",
  background: "#ffffff",
  boxShadow: "0 10px 25px rgba(0,0,0,0.08)",
};

const titleStyle = {
  marginBottom: "16px",
  fontSize: "20px",
  fontWeight: "600",
};

const inputStyle = {
  width: "100%",
  padding: "10px",
  marginBottom: "12px",
  borderRadius: "6px",
  border: "1px solid #ccc",
  fontSize: "14px",
};

const buttonStyle = {
  width: "100%",
  padding: "10px",
  borderRadius: "6px",
  border: "none",
  color: "#fff",
  fontWeight: "600",
  cursor: "pointer",
};

export default Predict;
