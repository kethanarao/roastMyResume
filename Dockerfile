FROM python:3.11-slim

WORKDIR /app

# System deps for PyPDF2 wheels build cleanly on slim images
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV SERVER_NAME=0.0.0.0
ENV SERVER_PORT=7860

EXPOSE 7860

CMD ["python", "app.py"]
