FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt /app
RUN pip install --no-cache-dir -r requirements.txt

# ✅ Add this block to fix apt-get issues
RUN apt-get update \
  && apt-get install -y --no-install-recommends netcat-openbsd \
  && apt-get clean \
  && rm -rf /var/lib/apt/lists/*
  
COPY /app /app

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]