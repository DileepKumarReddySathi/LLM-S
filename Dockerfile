# Use an official Python runtime as a parent image
FROM python:3.9-slim

# Set the working directory in the container
WORKDIR /app

# Copy the current directory contents into the container at /app
COPY . /app

# Install any needed packages specified in requirements.txt
RUN pip install --no-cache-dir openai python-dotenv

# Define environment variable
# API keys should be passed at runtime, e.g., via -e or .env file
ENV PYTHONUNBUFFERED=1

# Run the test script when the container launches
CMD ["python", "test_router.py"]
