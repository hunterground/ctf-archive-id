FROM python:3.11-slim

RUN apt-get update -y \
 && apt-get install -y --no-install-recommends socat ca-certificates \
 && rm -rf /var/lib/apt/lists/*

COPY src /app
WORKDIR /app
RUN pip install --no-cache-dir -r requirements.txt
RUN chmod 555 /app/app.py

EXPOSE 10091
USER nobody
CMD socat TCP-LISTEN:10091,reuseaddr,fork EXEC:./app.py
