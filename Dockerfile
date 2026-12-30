FROM python:3.12-slim
WORKDIR /app
COPY sentinel/ sentinel/
# pas root dans le conteneur
USER nobody
ENTRYPOINT ["python", "-m", "sentinel"]
