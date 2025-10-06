FROM python:3.12-slim
ENV TZ="Europe/Madrid"

WORKDIR /usr/src/app

COPY src /usr/src/app/src
COPY requirements.txt /usr/src/app/

RUN pip install -r requirements.txt

ENTRYPOINT [ "python", "./src/client_credentials_main.py"]
