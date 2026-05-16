# Start with a tiny Python base image
FROM python:3.9-alpine

# Set the working directory inside the container
WORKDIR /app

# Copy our app code into the container
COPY app.py .

# Expose the port the app runs on
EXPOSE 8080


# The command to run when the container starts
CMD ["python", "app.py"]