# Multi-stage Docker setup for QGR Terminal
FROM python:3.12-slim AS builder
WORKDIR /app
COPY requirements.txt* ./
RUN pip install --no-cache-dir -r requirements.txt || true

FROM python:3.12-slim
WORKDIR /app
COPY --from=builder /usr/local/lib/python3.12/site-packages /usr/local/lib/python3.12/site-packages
COPY . /app

EXPOSE 8765
CMD ["python", "-m", "http.server", "8765", "--bind", "0.0.0.0"]
