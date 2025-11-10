FROM python:3.11-slim

WORKDIR /app

# dependências do sistema (SQLite + build essentials mínimos)
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc libpq5 curl && \
    rm -rf /var/lib/apt/lists/*

# requirements
COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# código
COPY app /app/app

# variáveis padrão (cada serviço sobrescreve via compose)
ENV FLASK_APP=app.main:app \
    FLASK_RUN_HOST=0.0.0.0 \
    PYTHONUNBUFFERED=1

EXPOSE 5000
CMD ["python", "-m", "app.main"]
