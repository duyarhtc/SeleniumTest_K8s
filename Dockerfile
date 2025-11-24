FROM python:3.10-slim

# System dependencies
RUN apt-get update && apt-get install -y \
    wget \
    unzip \
    curl \
    && rm -rf /var/lib/apt/lists/*

# 
WORKDIR /app

# Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Project files
COPY . .

# SELENIUM_HUB_URL environment (override edilebilir)
ENV SELENIUM_HUB_URL=http://host.docker.internal:4444/wd/hub

# start all tests when the container starting
CMD ["pytest", "-v", "-s"]

