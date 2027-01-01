FROM python:3.13-slim
WORKDIR /app
RUN pip install flask "psycopg[binary]"
COPY app.py .
CMD ["flask", "--app", "app", "run", "--host=0.0.0.0", "--port=5000"]
