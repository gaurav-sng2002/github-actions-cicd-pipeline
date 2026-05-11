# Stage 1: Builder
FROM python:3.11-slim as builder
WORKDIR /app
COPY requirements.txt .
RUN pip install --user -r requirements.txt

# Stage 2: Runtime
FROM python:3.11-slim as runtime
WORKDIR /app
COPY --from=builder /root/.local /root/.local
COPY src/ ./src/
ENV PATH=/root/.local/bin:$PATH
# Run as non-root user
RUN useradd -m appuser && chown -R appuser /app
USER appuser
CMD ["python", "src/main.py"]

# Stage 3: Dev
FROM python:3.11-slim as dev
WORKDIR /app
COPY requirements.txt requirements-dev.txt* ./
RUN pip install -r requirements.txt &&     if [ -f requirements-dev.txt ]; then pip install -r requirements-dev.txt; fi
COPY . .
CMD ["python", "src/main.py"]
