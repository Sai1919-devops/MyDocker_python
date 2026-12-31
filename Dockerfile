FROM python:3.12-slim
WORKDIR /Mypythonapp
COPY requirements.txt .
RUN PIP install -r requirements.txt
COPY . .
CMD ["python","app.py"]
