# syntax=docker/dockerfile:1

FROM python:3.12-slim
WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    GALLERY_HOST=0.0.0.0 \
    GALLERY_PORT=8797

COPY requirements.core.txt ./
RUN pip install --no-cache-dir -r requirements.core.txt

COPY . /app

RUN useradd -m -u 10001 studio \
 && mkdir -p /app/data /app/logs \
 && chown -R studio:studio /app

USER studio
EXPOSE 8797

HEALTHCHECK --interval=15s --timeout=3s --retries=3 \
  CMD python3 -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8797/api/config', timeout=2)"

CMD ["python3", "server.py"]
