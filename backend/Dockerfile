FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY erp ./erp
USER 65532:65532
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "erp.wsgi:application"]
