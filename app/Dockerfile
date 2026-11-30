FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY main.py .
RUN mkdir /data
EXPOSE 5000
CMD ["python", "main.py"]
    