Oh hell yes — this is the **missing UI layer** that makes your project *feel real*, not just backend-on-terminal 👀🔥
We’ll build a **simple but clean React app** that actually hits:

* `POST /predict`
* `POST /train`

…and **shows results on screen**.

No overengineering. Resume-ready. Demo-friendly.

---

# 🎯 What we’ll build

A React app with:

1. **Predict Card**

   * Inputs: `transaction_amount`, `transaction_hour`, `location`
   * Button → calls `/predict`
   * Shows prediction result

2. **Train Card**

   * Button → calls `/train`
   * Shows training status

---

# 🗂️ Folder structure (separate from backend)

At project root:

```
resume-friendly/
├── api/              # FastAPI backend
├── models/
├── pipelines/
└── ui/               # React app
```

---

# ⚛️ Step 1: Create React app

```bash
cd resume-friendly
npx create-react-app ui
cd ui
npm start
```

App runs at:

```
http://localhost:3000
```

---

# ⚙️ Step 2: Axios setup

Install axios:

```bash
npm install axios
```

Create `src/api.js`:

```js
import axios from "axios";

const api = axios.create({
  baseURL: "http://localhost:8000",
});

export default api;
```

---

# 🧠 Step 3: Predict Component

Create `src/components/Predict.js`:

```js
import { useState } from "react";
import api from "../api";

function Predict() {
  const [amount, setAmount] = useState("");
  const [hour, setHour] = useState("");
  const [location, setLocation] = useState("");
  const [result, setResult] = useState(null);

  const handlePredict = async () => {
    try {
      const res = await api.post("/predict", {
        transaction_amount: Number(amount),
        transaction_hour: Number(hour),
        location: location
      });
      setResult(res.data);
    } catch (err) {
      alert("Prediction failed");
    }
  };

  return (
    <div style={cardStyle}>
      <h2>Fraud Prediction</h2>

      <input placeholder="Transaction Amount"
        onChange={e => setAmount(e.target.value)} />

      <input placeholder="Transaction Hour (0-23)"
        onChange={e => setHour(e.target.value)} />

      <input placeholder="Location"
        onChange={e => setLocation(e.target.value)} />

      <button onClick={handlePredict}>Predict</button>

      {result && (
        <pre>{JSON.stringify(result, null, 2)}</pre>
      )}
    </div>
  );
}

const cardStyle = {
  padding: "20px",
  border: "1px solid #ddd",
  borderRadius: "8px",
  width: "300px"
};

export default Predict;
```

---

# 🏋️ Step 4: Train Component

Create `src/components/Train.js`:

```js
import { useState } from "react";
import api from "../api";

function Train() {
  const [status, setStatus] = useState("");

  const handleTrain = async () => {
    try {
      const res = await api.post("/train");
      setStatus(res.data.message || "Training started");
    } catch {
      alert("Training failed");
    }
  };

  return (
    <div style={cardStyle}>
      <h2>Train Model</h2>
      <button onClick={handleTrain}>Train</button>
      {status && <p>{status}</p>}
    </div>
  );
}

const cardStyle = {
  padding: "20px",
  border: "1px solid #ddd",
  borderRadius: "8px",
  width: "300px"
};

export default Train;
```

---

# 🧩 Step 5: Wire everything in App.js

Edit `src/App.js`:

```js
import Predict from "./components/Predict";
import Train from "./components/Train";

function App() {
  return (
    <div style={container}>
      <Predict />
      <Train />
    </div>
  );
}

const container = {
  display: "flex",
  gap: "40px",
  padding: "40px"
};

export default App;
```

---

# 🔥 Step 6: Enable CORS in FastAPI (important)

In `api/api/main.py`:

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

---

# ✅ Final result (what you’ll SEE)

* Open `http://localhost:3000`
* Enter values
* Click **Predict**
* See live ML inference result
* Click **Train**
* Trigger backend training

This is **REAL full-stack ML**, not a toy.

---

# 🧾 Resume bullet (use this)

> * Built a full-stack ML application with React frontend and FastAPI backend for live model training and inference
> * Integrated REST APIs for real-time fraud prediction and retraining workflows
> * Dockerized end-to-end system with CI/CD and monitoring support

🔥 This now screams **MLOps Engineer / ML Platform Engineer**.

---

## Want next?

I can:

1. Dockerize React + FastAPI together
2. Add charts (prediction confidence, request history)
3. Deploy UI + API on AWS / GCP
4. Add authentication (JWT)

Say the word 🚀
