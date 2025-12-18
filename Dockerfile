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

# ======= Use shell form to allow $PORT expansion =======
CMD ["sh", "-c", "uvicorn main:app --host 0.0.0.0 --port $PORT"]

