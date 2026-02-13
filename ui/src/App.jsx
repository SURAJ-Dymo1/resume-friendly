import Predict from "./components/Predict";
import Train from "./components/Train";

function App() {
  return (
    <div style={pageStyle}>
      {/* Header */}
      <header style={headerStyle}>
        <h1 style={titleStyle}>Fraud Detection Dashboard</h1>
        <p style={subtitleStyle}>
          Real-time prediction and model retraining powered by ML
        </p>
      </header>

      {/* Main Content */}
      <div style={cardContainer}>
        <Predict />
        <Train />
      </div>

      {/* Footer */}
      <footer style={footerStyle}>
        <span>⚡ FastAPI • React • MLOps</span>
      </footer>
    </div>
  );
}

/* ---------- Styles ---------- */

const pageStyle = {
  minHeight: "100vh",
  width:"100vw",
  background: "linear-gradient(135deg, #eef2ff, #f8fafc)",
  display: "flex",
  flexDirection: "column",
  alignItems: "center",
};

const headerStyle = {
  marginTop: "40px",
  marginBottom: "30px",
  textAlign: "center",
};

const titleStyle = {
  fontSize: "32px",
  fontWeight: "700",
  color: "#1e293b",
  marginBottom: "8px",
};

const subtitleStyle = {
  fontSize: "15px",
  color: "#475569",
};

const cardContainer = {
  display: "flex",
  gap: "40px",
  justifyContent: "center",
  flexWrap: "wrap",
};

const footerStyle = {
  marginTop: "40px",
  paddingBottom: "20px",
  fontSize: "13px",
  color: "#64748b",
};

export default App;
