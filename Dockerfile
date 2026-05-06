# ================================
# Stage 1 — Base image
# ================================
FROM python:3.10-slim

# Prevent Python from writing .pyc files and buffering stdout
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# ================================
# Stage 2 — System setup
# ================================
WORKDIR /app



# ================================
# Stage 3 — Install Python packages
# ================================
# Copy only requirements first to leverage Docker cache
COPY requirements.txt /app/

# Install dependencies
RUN pip install --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# ================================
# Stage 4 — Copy project files
# ================================
COPY . /app/

# Expose Flask port
EXPOSE 5000

# ================================
# Stage 5 — Start Flask app
# ================================
CMD ["python", "app.py"]
