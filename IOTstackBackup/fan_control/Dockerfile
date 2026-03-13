FROM python:3.9-slim 

# install gcc, Python dev headers, pip and RPi.GPIO
RUN apt-get update && apt-get install -y \
    python3-dev \
    build-essential \
    python3-pip \
    && pip install RPi.GPIO \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY fan_control.py /app/
CMD ["python3", "fan_control.py"]
