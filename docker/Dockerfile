# Mayo Manifold Machine Docker Image
FROM python:3.10-slim

LABEL maintainer="Mac Mayo <macmarlins@gmail.com>"
LABEL description="Mayo Manifold Machine: Computing the Mayo constant k*"

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    git \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first for caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the package
COPY . .

# Install the package
RUN pip install --no-cache-dir -e .

# Run validation on startup
CMD ["python", "scripts/validate_installation.py"]
