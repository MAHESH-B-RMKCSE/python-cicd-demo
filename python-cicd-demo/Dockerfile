FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .

EXPOSE 8000

CMD ["python", "app.py"]


# Instruction	What happens
# FROM	Downloads the Python base image
# WORKDIR	Creates and selects /app
# COPY requirements.txt .	Copies dependency file
# RUN	Installs Python dependencies
# COPY app.py .	Copies application code
# EXPOSE	Documents the application port
# CMD	Starts the Python application