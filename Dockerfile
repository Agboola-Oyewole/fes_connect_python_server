# ======= Base Image =======
FROM python:3.11-slim

# ======= Set working directory =======
WORKDIR /app

# ======= Copy dependencies first =======
COPY requirements.txt .

# ======= Install dependencies =======
RUN pip install --no-cache-dir -r requirements.txt

# ======= Copy the rest of your code =======
COPY . .

# ======= Expose the port Cloud Run expects =======
EXPOSE 8080

# ======= Run Uvicorn using the PORT env variable, default to 8080 =======
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "${PORT:-8080}"]
