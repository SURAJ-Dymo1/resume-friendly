import { useState } from "react";
import api from "../api";

function Train() {
  const [status, setStatus] = useState("");
  const [loading, setLoading] = useState(false);

  const handleTrain = async () => {
    setLoading(true);
    setStatus("");
    try {
      const res = await api.post("/train");
      setStatus(res.data.message || "Training completed");
    } catch {
      setStatus("Training failed ❌");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={cardStyle}>
      <h2 style={titleStyle}>Model Training</h2>

      <button
        style={{
          ...buttonStyle,
          backgroundColor: loading ? "#999" : "#16a34a",
        }}
        onClick={handleTrain}
        disabled={loading}
      >
        {loading ? "Training..." : "Train Model"}
      </button>

      {status && (
        <p
          style={{
            marginTop: "14px",
            fontSize: "14px",
            color: status.includes("failed") ? "#b91c1c" : "#065f46",
          }}
        >
          {status}
        </p>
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

const buttonStyle = {
  width: "100%",
  padding: "10px",
  borderRadius: "6px",
  border: "none",
  color: "#fff",
  fontWeight: "600",
  cursor: "pointer",
};

export default Train;
