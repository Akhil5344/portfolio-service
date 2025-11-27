# Base image for Python
FROM python:3.11-slim

# Set environment variables
ENV PYTHONUNBUFFERED 1
ENV APP_HOME /app
WORKDIR $APP_HOME

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the source code
COPY . .

# Expose the port the application runs on
EXPOSE 8000

# Command to run the application (using uvicorn for a production server)
# The host 0.0.0.0 is essential for running in a container
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
