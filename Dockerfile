# Lightweight Python image
FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Install system dependencies for PostgreSQL
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Install dependencies first (better layer caching)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the source
COPY . .

# Expose FastAPI server port
EXPOSE 8036

# Run Uvicorn server, binding to 0.0.0.0 for container access
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8036"]
