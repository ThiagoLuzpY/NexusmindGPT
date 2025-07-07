# Dockerfile - Backend Flask (flask_api_runner.py)

# Imagem base
FROM python:3.10-slim

# Variável de ambiente para evitar criação de arquivos pyc
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Diretório de trabalho no container
WORKDIR /app

# Copia os arquivos do projeto para o container
COPY ../src /app/src
COPY ../data /app/data
COPY ../requirements.txt /app/

# Instala as dependências
RUN pip install --upgrade pip && pip install -r requirements.txt

# Expõe a porta usada pelo Flask (5050)
EXPOSE 5050

# Comando padrão para iniciar o backend
CMD ["python", "-m", "src.api.flask_api_runner"]
