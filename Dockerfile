FROM python:3.10-slim

# libs that osmnx/shapely need
RUN apt-get update && apt-get install -y \
    build-essential libgeos-dev libproj-dev proj-data proj-bin \
    && rm -rf /var/lib/apt/lists/*

# Python deps
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# copy source
COPY . /app
WORKDIR /app

# run main.py by default
ENTRYPOINT ["python", "main.py"]
