FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Copy requirements file
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy application files
COPY app/ ./app/

# Create logs directory
RUN mkdir -p logs

# Set environment variable
ENV PYTHONUNBUFFERED=1

# Run tests by default
CMD ["python", "-m", "pytest", "tests/", "-v"]
