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

CMD ["uvicorn", "api.api.main:app", "--host", "0.0.0.0", "--port", "8000"]
