FROM python:3.11-slim

# Evita crear pyc y forzar stdout/stderr sin buffer
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Instalar dependencias
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copiar código
COPY app ./app

# Puerto interno de la app
EXPOSE 5000

# Comando: gunicorn escuchando en 0.0.0.0:5000
CMD ["gunicorn", "--chdir", "app", "--bind", "0.0.0.0:5000", "app:app"]
