# -------------------------------
# Dockerfile do serviço ATIVIDADES
# -------------------------------
FROM python:3.11-slim

WORKDIR /app

# Copiar dependências
COPY requirements.txt requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copiar a aplicação
COPY app /app/app

# Porta padrão do serviço
EXPOSE 5003

# Comando de inicialização
CMD ["python", "-m", "app.main"]
