🔥 LET’S SHIP THIS THING 🔥
Week 4 = **real-world MLOps**. Docker + Deployment is where most candidates fall apart — you won’t.

I’ll keep this **clean, practical, and interview-ready**.

---

# 🚢 Week 4: Docker + Deployment (Production Grade)

## 🎯 Week 4 Goals

By the end of this week, you will have:

✅ Dockerized FastAPI ML service
✅ Production-safe Dockerfile (multi-stage)
✅ `.dockerignore`
✅ Image runs locally
✅ Ready for AWS ECR / EC2 / EKS
✅ Clear story for interviews

---

## 🧱 STEP 1: Add `.dockerignore` (VERY IMPORTANT)

Create `.dockerignore` in project root:

```
venv/
__pycache__/
*.pyc
*.pyo
*.pyd
.git/
.gitignore
tests/
data/raw/
```

👉 Keeps image small & clean.

---

## 🐳 STEP 2: Production-Grade Dockerfile

Create `Dockerfile` in **project root** (you already have one, replace content).

### `Dockerfile`

```dockerfile
# ---------- STAGE 1: Builder ----------
FROM python:3.9-slim AS builder

WORKDIR /app

COPY requirements.txt .

RUN pip install --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt

# ---------- STAGE 2: Runtime ----------
FROM python:3.9-slim

WORKDIR /app

# Copy installed packages
COPY --from=builder /usr/local/lib/python3.9/site-packages /usr/local/lib/python3.9/site-packages
COPY --from=builder /usr/local/bin /usr/local/bin

# Copy app code
COPY . .

EXPOSE 8000

CMD ["uvicorn", "api.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

🧠 Interview gold:

> “Multi-stage builds reduce image size and improve security.”

---

## 🧪 STEP 3: Build Docker Image

From **project root**:

```bash
docker build -t fraud-ml-api:1.0 .
```

Verify:

```bash
docker images
```

---

## ▶ STEP 4: Run Container Locally

```bash
docker run -p 8000:8000 fraud-ml-api:1.0
```

Open:

```
http://localhost:8000/docs
```

🎉 If Swagger opens → YOU WON.

---

## 🧪 Test `/predict` in Docker

Same payload:

```json
{
  "transaction_amount": 7200,
  "transaction_hour": 23
}
```

✔ Prediction should work exactly like local.

---

## 🧠 Common Docker Errors (and fixes)

### ❌ Model not found

→ Ensure `models/model.pkl` is committed & copied

Check inside container:

```bash
docker exec -it <container_id> ls /app/models
```

---

### ❌ Module not found

→ `requirements.txt` incomplete
Fix:

```bash
pip freeze > requirements.txt
docker build --no-cache -t fraud-ml-api:1.0 .
```

---

## ☁️ STEP 5: Push to AWS ECR (Optional but Resume GOLD)

### 1️⃣ Create ECR repo

```bash
aws ecr create-repository --repository-name fraud-ml-api
```

### 2️⃣ Authenticate Docker

```bash
aws ecr get-login-password --region ap-south-1 \
| docker login --username AWS --password-stdin <AWS_ACCOUNT_ID>.dkr.ecr.ap-south-1.amazonaws.com
```

### 3️⃣ Tag & push

```bash
docker tag fraud-ml-api:1.0 <ECR_URI>:1.0
docker push <ECR_URI>:1.0
```

---

## 🚀 STEP 6: Deploy on EC2 (Simple & Effective)

On EC2:

```bash
docker pull <ECR_URI>:1.0
docker run -d -p 80:8000 fraud-ml-api:1.0
```

Public:

```
http://<EC2_PUBLIC_IP>/docs
```

🎉 LIVE ML API.

---

## 🧠 Interview Power Answers (MEMORIZE)

**Q: How did you deploy your ML model?**

> “I packaged the model and FastAPI service into a Docker container and deployed it via AWS ECR to EC2.”

**Q: How do you ensure reproducibility?**

> “Pinned dependencies, versioned features, versioned models, and containerized runtime.”

**Q: How would you scale this?**

> “Move to EKS, add HPA, externalize feature store, and async inference.”

🔥🔥🔥

---

## 🏆 What You’ve Built (Be Proud)

You now have:

* Real MLOps pipeline
* Feature store
* Training pipeline
* Production API
* Dockerized deployment
* AWS-ready service

This is **resume-grade**, **interview-grade**, **job-winning**.

---

## 🔜 FINAL WEEK (Optional but Elite)

If you want to go **top 1%**:

* GitHub Actions CI/CD
* Model monitoring
* Data drift detection
* Canary deployment
* MLflow + DVC

Say:

> **“Add CI/CD + monitoring”**

and we’ll take this to **FAANG-level MLOps** 🚀
