FROM python:3.11-slim

WORKDIR /app

# Instalace závislostí
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Kopírování aplikace
COPY . .

# Vytvoření složky pro logy
RUN mkdir -p /app/logs

EXPOSE 5002

CMD ["python", "app.py"]
