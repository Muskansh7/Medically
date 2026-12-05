
FROM python:3.11-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

COPY requirements-backend.txt .

# Install CPU-only PyTorch (avoid downloading CUDA libraries)
RUN pip install --no-cache-dir \
    --timeout=1000 \
    --retries=10 \
    --index-url https://download.pytorch.org/whl/cpu \
    --extra-index-url https://pypi.org/simple \
    torch

# Install remaining backend dependencies
RUN pip install --no-cache-dir \
    --timeout=1000 \
    --retries=10 \
    -r requirements-backend.txt

COPY . .

EXPOSE 8000

CMD ["uvicorn", "backend.app.main:app", "--host", "0.0.0.0", "--port", "8000"]
