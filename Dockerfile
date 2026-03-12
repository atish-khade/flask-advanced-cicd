FROM python:3.9 AS builder

WORKDIR /app

COPY requirements.txt .
RUN pip install --prefix=/install -r requirements.txt

COPY app/ .

FROM python:3.9-slim

WORKDIR /app

COPY --from=builder /install /usr/local
COPY app/ .

CMD ["python","app.py"]
