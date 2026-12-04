FROM python:3.12-slim
WORKDIR /app
COPY main.py divisions_data.py divisions_data2.py divisions_data3.py divisions_data4.py sandbox_api.py honeypotx.py ./
COPY README.md ABOUT.txt ./
CMD ["python", "main.py"]
