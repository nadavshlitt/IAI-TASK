# ----------- Stage 1: Build Stage -----------
FROM python:3.10-slim AS build

WORKDIR /app

# Copy requirements and install dependencies
COPY requirements.txt .
RUN pip install --upgrade pip
RUN pip install --prefix=/install --no-cache-dir -r requirements.txt

# Copy the rest of the app
COPY . .

# ----------- Stage 2: Runtime Stage -----------
FROM python:3.10-slim

WORKDIR /app

# Copy installed dependencies from build stage
COPY --from=build /install /usr/local

# Copy application code
COPY --from=build /app .

# Create a non-root user for security
RUN useradd -m appuser
USER appuser

# Expose port
EXPOSE 5000

# Run the app
CMD ["gunicorn", "--bind", "0.0.0.0:5000", "app:app", "--workers", "2", "--threads", "2", "--access-logfile", "-", "--error-logfile", "-", "--log-level", "info"]
