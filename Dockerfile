FROM python:3.12-slim
WORKDIR /app
COPY mortgage.py main.py ./
ENTRYPOINT ["python", "main.py"]