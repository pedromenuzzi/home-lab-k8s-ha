# Imagem pequena Python
FROM python:3.9-alpine

# Work directory dentro do container
WORKDIR /app

# Copiar o arquivo de requisitos e instalar as dependências
COPY app.py .

# Expor a porta que a aplicação irá rodar
EXPOSE 8080


# O comando para rodar a aplicação
CMD ["python", "app.py"]