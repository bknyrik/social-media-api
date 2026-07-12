FROM python:3.12.1-alpine3.18
LABEL maintainer="knyrikkolesnichenko2004@gmail.com"

ENV PYTHONBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

WORKDIR app/

COPY requirements.txt requirements.txt

RUN pip install -r requirements.txt

COPY . .
