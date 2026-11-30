FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
	PYTHONUNBUFFERED=1 \
	PORT=8000

WORKDIR /app

COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

COPY main.py /app/main.py

EXPOSE 8000

CMD ["gunicorn", "-b", "0.0.0.0:8000", "--workers", "10", "--threads", "5", "--worker-class", "gthread", "--timeout", "60", "--keep-alive", "5", "--backlog", "2048", "--access-logfile", "-", "main:app"]
