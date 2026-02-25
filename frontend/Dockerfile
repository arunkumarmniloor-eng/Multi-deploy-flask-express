FROM python:3.10-alpine

WORKDIR /app

COPY req.txt .
RUN pip install -r req.txt

COPY . .

EXPOSE 5000

CMD ["python", "app.py"]
