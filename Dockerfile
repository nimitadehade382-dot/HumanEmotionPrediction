FROM python:3.11-slim

# System deps (OpenCV needs these)
RUN apt-get update && apt-get install -y --no-install-recommends \
    libgl1 libglib2.0-0 libsm6 libxext6 libxrender1 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Pre-download DeepFace emotion weights at build time (corrected)
RUN python -c "from deepface import DeepFace; DeepFace.build_model(task='facial_attribute', model_name='Emotion')"

# Render provides $PORT; default to 8000 for local Docker
ENV PORT=8000
EXPOSE 8000

CMD ["sh", "-c", "gunicorn -w 2 -b 0.0.0.0:${PORT} --timeout 120 app_flask:app"]
