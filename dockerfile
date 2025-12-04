# 1. Start with a standard Linux + Airflow machine
FROM apache/airflow:2.7.1

# 2. Switch users (boilerplate to ensure permissions work)
USER root
USER airflow

# 3. Take the "Recipe" from your Mac...
COPY requirements.txt /requirements.txt

# 4. ...and build FRESH libraries specifically for Linux
RUN pip install --no-cache-dir -r /requirements.txt