# Step 1: Choose base image
FROM python:3.11-slim

# Step 2: Set environment variables  
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Step 3: Set working directory
WORKDIR /app

# Step 4: Install system dependencies (if needed)
RUN apt-get update && apt-get install -y --no-install-recommends \
    && rm -rf /var/lib/apt/lists/*

# Step 5: Copy and install Python dependencies
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

# Step 6: Copy project files
COPY . /app/

# Step 7: Expose port
EXPOSE 8000

# Step 8: Command to run the app
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]